#!/usr/bin/env python3
"""sec_facts.py - annual fundamentals from the SEC's XBRL company facts.

Usage
-----
    export SEC_USER_AGENT="Your Name your.email@example.com"
    python3 sec_facts.py KO                 # last 10 fiscal years, text
    python3 sec_facts.py KO --years 5       # last 5 fiscal years
    python3 sec_facts.py KO --json          # machine-readable, full provenance
    python3 sec_facts.py KO --refresh       # ignore the 24h cache

Requires Python 3.9+ and only the standard library. Reads domestic 10-K annual
reports (10-K, 10-K/A, 10-KT); foreign private issuers that file 20-F/40-F are
not covered.

Accounting choices
------------------
* One row per fiscal year, de-duplicated by period end date. Within one
  concept the latest filing wins; a higher-priority concept is preferred over a
  fallback even when the fallback was tagged more recently.
* Fiscal-year labels come from the filing's own fy value, not from the calendar
  year of the period end. That matters for 52/53-week retailers: Target's fiscal
  2024 ended 2025-02-01, and a date-based label would call it 2025.
* Every figure carries its provenance: the us-gaap concept used, form, accession
  and filed date. A non-first concept is marked as a fallback.
* "n/m" marks a metric that does not carry its usual meaning for the industry
  (banks, insurers) instead of inventing a number.

SEC access rules (quoted and checked 2026-12-03)
------------------------------------------------
Fair access policy, https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data
  "Current max request rate: 10 requests/second."
  "To ensure everyone has equitable access to SEC EDGAR content, please use
   efficient scripting. Download only what you need and please moderate requests
   to minimize server load."
  "Please declare your user agent in request headers:"
  "Sample Declared Bot Request Headers: User-Agent: Sample Company Name
   AdminContact@<sample company domain>.com"
  (The page at https://www.sec.gov/os/accessing-edgar-data redirects here.)

Developer resources, https://www.sec.gov/about/developer-resources
  "Data APIs Now Available"
  "Submissions by company and extracted XBRL data are available via RESTful
   APIs on data.sec.gov, offering JSON formatted data."

EDGAR APIs, https://www.sec.gov/search-filings/edgar-application-programming-interfaces
  "data.sec.gov was created to host RESTful data APIs delivering JSON-formatted
   data to external customers and to web pages on SEC.gov. These APIs do not
   require any authentication or API keys to access."
  "XBRL Data APIs ... data.sec.gov/api/xbrl/companyfacts/ This API returns all
   the company concepts data for a company into a single API call:
   https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json"

This script sends the caller's SEC_USER_AGENT on every request, serializes all
requests (>=0.12s apart, i.e. about 8 requests/second), caches each response for
24 hours under the user cache directory, and retries HTTP 429, 403 and 5xx
responses with Retry-After or exponential backoff.

Concept fallbacks
-----------------
The fallback lists follow edgartools (MIT, https://github.com/dgunning/edgartools),
which maps company XBRL tags onto standard statement lines:
  edgar/xbrl/standardization/concept_mappings.json
  edgar/standardization/synonym_groups.py
Relevant groups there: revenue (Revenues, RevenueFromContractWithCustomer*,
SalesRevenueNet ...), operating_income (OperatingIncomeLoss, OperatingIncome ...),
net_income (NetIncomeLoss, ProfitLoss ...), depreciation_and_amortization
(DepreciationAndAmortization, DepreciationDepletionAndAmortization, Depreciation,
AmortizationOfIntangibleAssets), operating_cash_flow, capex
(PaymentsToAcquirePropertyPlantAndEquipment, PaymentsToAcquireProductiveAssets,
PaymentsForCapitalImprovements ...), dividends_paid, share_repurchases,
short_term_debt, long_term_debt, cash_and_equivalents, stockholders_equity.
The order here is not identical: this script prefers Revenues first as the
income-statement total (as edgartools does), then the ASC 606 contract-revenue
tags, and prefers the cash-flow-statement add-back for D&A. Those are the lines
a 10-K reader expects to reconcile.

The script itself does no web scraping: every input is an official SEC JSON API.
"""

import argparse
import datetime as _dt
import difflib
import gzip
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request

TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik:010d}.json"

CACHE_TTL_SECONDS = 24 * 60 * 60
MIN_REQUEST_INTERVAL = 0.12  # ~8 requests/second, under the SEC's 10/second cap
REQUEST_TIMEOUT = 40
MAX_ATTEMPTS = 5

# Metric definitions. Each entry is (output key, ordered concept fallbacks).
# A concept later in the list is reported as a fallback when it is used.
DURATION_MONEY_METRICS = [
    ("revenue", [
        "Revenues",
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "RevenueFromContractWithCustomerIncludingAssessedTax",
        "Revenue",
        "SalesRevenueNet",
        "OperatingRevenue",
        "RevenuesNetOfInterestExpense",
    ]),
    ("operating_income", [
        "OperatingIncomeLoss",
        "OperatingIncome",
        "IncomeLossFromContinuingOperationsBeforeInterestAndTaxes",
    ]),
    ("net_income", [
        "NetIncomeLoss",
        "ProfitLoss",
        "NetIncome",
        "NetIncomeLossAttributableToParent",
        "IncomeLossFromContinuingOperations",
    ]),
    ("operating_cash_flow", [
        "NetCashProvidedByUsedInOperatingActivities",
        "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
    ]),
    ("capex", [
        "PaymentsToAcquirePropertyPlantAndEquipment",
        "PaymentsToAcquireProductiveAssets",
        "PaymentsToAcquireOtherPropertyPlantAndEquipment",
        "PaymentsForCapitalImprovements",
        "CapitalExpenditures",
    ]),
    ("depreciation_amortization", [
        "DepreciationDepletionAndAmortization",
        "DepreciationAndAmortization",
        "DepreciationAmortizationAndAccretionNet",
    ]),
    ("dividends_paid", [
        "PaymentsOfDividends",
        "PaymentsOfDividendsCommonStock",
    ]),
    ("share_repurchases", [
        "PaymentsForRepurchaseOfCommonStock",
        "PaymentsForRepurchaseOfEquity",
    ]),
    # Internal, used by the ROIC proxy only.
    ("pretax_income", [
        "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
        "IncomeLossFromContinuingOperationsBeforeIncomeTaxes",
        "IncomeLossBeforeIncomeTaxes",
        "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments",
    ]),
    ("income_tax_expense", [
        "IncomeTaxExpenseBenefit",
        "IncomeTaxExpenseBenefitContinuingOperations",
    ]),
]

# When no combined D&A tag exists, the cash-flow add-back is often split into
# Depreciation and AmortizationOfIntangibleAssets. Summing those two is more
# faithful than reporting depreciation alone (Microsoft does this).
DEPRECIATION_ONLY = ["Depreciation"]
AMORTIZATION_ONLY = ["AmortizationOfIntangibleAssets"]

DURATION_SHARE_METRICS = [
    ("shares_diluted", [
        "WeightedAverageNumberOfDilutedSharesOutstanding",
        "WeightedAverageNumberOfSharesOutstandingBasic",
    ]),
]

INSTANT_MONEY_METRICS = [
    ("cash", [
        "CashAndCashEquivalentsAtCarryingValue",
        "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
        "CashAndDueFromBanks",
        "Cash",
    ]),
    ("shareholders_equity", [
        "StockholdersEquity",
        "StockholdersEquityAttributableToParent",
        "EquityAttributableToParent",
        "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
        "PartnersCapital",
    ]),
]

# Total debt is assembled from two mutually exclusive bases. The first basis
# already includes current maturities, so only genuinely separate short-term
# borrowings are added. The second basis is noncurrent only, so the current
# debt line is added instead. Tagging practice differs between filers; the
# record keeps the basis and the tags used.
DEBT_TOTAL_CONCEPTS = [
    "LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities",
    "LongTermDebtAndCapitalLeaseObligations",
    "LongTermDebt",
    "LongTermBorrowings",
    # Last-resort tags used by REITs and other filers that do not tag the
    # standard long-term debt concepts.
    "NotesPayable",
    "LineOfCredit",
]
DEBT_NONCURRENT_CONCEPTS = [
    "LongTermDebtNoncurrent",
    "LongTermNotesAndLoans",
]
SHORT_DEBT_SEPARATE = [
    "ShortTermBorrowings",
    "CommercialPaper",
    "OtherShortTermBorrowings",
    "NotesPayableCurrent",
    "NotesAndLoansPayable",
]
SHORT_DEBT_WITH_CURRENT = [
    "DebtCurrent",
    "LongTermDebtCurrent",
] + SHORT_DEBT_SEPARATE

OUTPUT_ORDER = [
    ("revenue", "Revenue", "money"),
    ("operating_income", "Operating income", "money"),
    ("net_income", "Net income", "money"),
    ("operating_cash_flow", "Operating cash flow", "money"),
    ("capex", "Capex", "money"),
    ("depreciation_amortization", "Depreciation & amortization", "money"),
    ("shares_diluted", "Diluted shares", "shares"),
    ("total_debt", "Total debt", "money"),
    ("cash", "Cash & equivalents", "money"),
    ("shareholders_equity", "Shareholders' equity", "money"),
    ("dividends_paid", "Dividends paid", "money"),
    ("share_repurchases", "Share repurchases", "money"),
    ("owner_earnings_ocf", "Owner earnings (OCF - capex)", "money"),
    ("owner_earnings_ni", "Owner earnings (NI + D&A - capex)", "money"),
    ("roe", "ROE", "ratio"),
    ("roic", "ROIC (proxy)", "ratio"),
    ("operating_margin", "Operating margin", "ratio"),
    ("net_margin", "Net margin", "ratio"),
    ("fcf_margin", "Owner earnings / revenue", "ratio"),
]

MONEY_CONCEPTS = set()
for _spec in DURATION_MONEY_METRICS + INSTANT_MONEY_METRICS:
    MONEY_CONCEPTS.update(_spec[1])

BANK_SIC_RANGES = [(6020, 6199), (6712, 6712)]
INSURANCE_SIC_RANGES = [(6300, 6399), (6411, 6411)]
REIT_SIC = 6798

INDUSTRY_NOTES = {
    "bank": (
        "Bank (SIC {sic}): revenue, operating income, capex, owner earnings, "
        "margins and ROIC are marked n/m because a bank's top line is interest "
        "income net of interest expense, deposits fund the balance sheet, and "
        "capex is not a meaningful capital measure. ROE is the comparable metric."
    ),
    "insurance": (
        "Insurer (SIC {sic}): ROIC and operating margin are marked n/m because "
        "premiums, investment income and float do not map onto an industrial "
        "return on invested capital. Revenue aggregates premiums and investment "
        "income; combined ratio and float are the relevant measures."
    ),
    "reit": (
        "REIT (SIC {sic}): FFO and AFFO are the standard cash-flow measures; the "
        "OCF-based owner-earnings proxy treats property investment in its own way."
    ),
}


class SecError(Exception):
    """Raised for a problem that should end the run with a readable message."""


# --------------------------------------------------------------------------
# HTTP client: declared user agent, serialized requests, 24h cache, backoff
# --------------------------------------------------------------------------

class SecClient:
    def __init__(self, user_agent, cache_dir, ttl=CACHE_TTL_SECONDS, refresh=False):
        self.user_agent = user_agent
        self.cache_dir = cache_dir
        self.ttl = ttl
        self.refresh = refresh
        self._lock = threading.Lock()
        self._last_request = 0.0

    def _cache_path(self, url):
        digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:32]
        return os.path.join(self.cache_dir, digest + ".json")

    def _throttle(self):
        # Requests are serialized: one process, one lock, one request at a time.
        with self._lock:
            now = time.monotonic()
            wait = self._last_request + MIN_REQUEST_INTERVAL - now
            if wait > 0:
                time.sleep(wait)
            self._last_request = time.monotonic()

    def get_json(self, url, label):
        path = self._cache_path(url)
        if not self.refresh and os.path.exists(path):
            age = time.time() - os.path.getmtime(path)
            if age < self.ttl:
                try:
                    with open(path, "r", encoding="utf-8") as fh:
                        return json.load(fh)
                except (OSError, ValueError):
                    pass  # corrupt cache entry: fetch again
        raw = self._fetch(url, label)
        try:
            data = json.loads(raw)
        except ValueError as exc:
            raise SecError("SEC returned non-JSON data for %s: %s" % (label, exc))
        try:
            os.makedirs(self.cache_dir, exist_ok=True)
            tmp = path + ".tmp"
            with open(tmp, "wb") as fh:
                fh.write(raw)
            os.replace(tmp, path)
        except OSError:
            pass  # a read-only cache must not break the run
        return data

    def _fetch(self, url, label):
        headers = {
            "User-Agent": self.user_agent,
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
        }
        for attempt in range(1, MAX_ATTEMPTS + 1):
            self._throttle()
            request = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
                    body = response.read()
                    if (response.headers.get("Content-Encoding") or "").lower() == "gzip":
                        body = gzip.decompress(body)
                    return body
            except urllib.error.HTTPError as exc:
                retry_after = _retry_after_seconds(exc.headers.get("Retry-After"))
                retryable = exc.code in (429, 500, 502, 503, 504)
                if exc.code == 403 and attempt < 3:
                    retryable = True
                if retryable and attempt < MAX_ATTEMPTS:
                    delay = retry_after if retry_after is not None else min(2 ** attempt, 30)
                    print(
                        "SEC returned HTTP %d for %s; retrying in %.0fs"
                        % (exc.code, label, delay),
                        file=sys.stderr,
                    )
                    time.sleep(delay)
                    continue
                if exc.code == 403:
                    raise SecError(
                        "SEC returned HTTP 403 for %s. Check that SEC_USER_AGENT "
                        "names a real contact in the form \"Name email\" and that "
                        "no other SEC tool is crawling at the same time." % label
                    )
                raise SecError("SEC returned HTTP %d for %s (%s)" % (exc.code, label, url))
            except urllib.error.URLError as exc:
                if attempt < MAX_ATTEMPTS:
                    delay = min(2 ** attempt, 30)
                    print(
                        "network error for %s (%s); retrying in %.0fs"
                        % (label, exc.reason, delay),
                        file=sys.stderr,
                    )
                    time.sleep(delay)
                    continue
                raise SecError("cannot reach SEC for %s: %s" % (label, exc.reason))
        raise SecError("SEC did not answer for %s after %d attempts" % (label, MAX_ATTEMPTS))


def _retry_after_seconds(value):
    if not value:
        return None
    value = value.strip()
    try:
        return max(0.0, min(float(value), 120.0))
    except ValueError:
        try:
            when = _dt.datetime.strptime(value, "%a, %d %b %Y %H:%M:%S %Z")
        except ValueError:
            return None
        delta = when - _dt.datetime.utcnow()
        return max(0.0, min(delta.total_seconds(), 120.0))


def user_agent_from_env():
    ua = (os.environ.get("SEC_USER_AGENT") or "").strip()
    if not ua:
        raise SecError(
            "SEC_USER_AGENT is not set.\n\n"
            "The SEC requires every automated request to declare a contact in the\n"
            "User-Agent header, in the form \"Name email\" (for example\n"
            "\"Jane Doe jane@example.com\"). Set it and run the command again:\n\n"
            "    export SEC_USER_AGENT=\"Jane Doe jane@example.com\"\n"
            "    python3 sec_facts.py KO\n\n"
            "See https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data"
        )
    if not re.search(r"[^\s@]+@[^\s@]+\.[A-Za-z]{2,}", ua):
        raise SecError(
            "SEC_USER_AGENT must contain a contact email, in the form \"Name email\".\n"
            "Received: %r\n"
            "Example: export SEC_USER_AGENT=\"Jane Doe jane@example.com\""
            % ua
        )
    if not re.search(r"\S+\s+\S*@", ua):
        raise SecError(
            "SEC_USER_AGENT should start with a name, in the form \"Name email\".\n"
            "Received: %r\n"
            "Example: export SEC_USER_AGENT=\"Jane Doe jane@example.com\""
            % ua
        )
    return ua


def default_cache_dir():
    override = os.environ.get("SEC_FACTS_CACHE")
    if override:
        return os.path.expanduser(override)
    if sys.platform == "darwin":
        base = os.path.join(os.path.expanduser("~"), "Library", "Caches")
    elif os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or os.path.join(
            os.path.expanduser("~"), "AppData", "Local"
        )
    else:
        base = os.environ.get("XDG_CACHE_HOME") or os.path.join(
            os.path.expanduser("~"), ".cache"
        )
    return os.path.join(base, "sec_facts")


# --------------------------------------------------------------------------
# Ticker -> CIK -> company facts
# --------------------------------------------------------------------------

def normalize_ticker(ticker):
    return ticker.strip().upper().replace(".", "-").replace("/", "-")


def resolve_ticker(client, ticker):
    data = client.get_json(TICKERS_URL, "company_tickers.json")
    by_ticker = {}
    for row in data.values():
        if not isinstance(row, dict) or "ticker" not in row:
            continue
        by_ticker[str(row["ticker"]).upper()] = row
    key = normalize_ticker(ticker)
    row = by_ticker.get(key)
    if row is None and "-" in key:
        # Some users write BRK.B / BRK/B; normalize_ticker already handles that.
        row = by_ticker.get(key.replace("-", ""))
    if row is None:
        close = difflib.get_close_matches(key, list(by_ticker), n=5, cutoff=0.72)
        hint = ""
        if close:
            hint = " Did you mean: %s?" % ", ".join(close)
        raise SecError(
            "Ticker %r is not in the SEC's ticker map (%s).%s"
            % (ticker, TICKERS_URL, hint)
        )
    return {
        "ticker": str(row.get("ticker", key)),
        "cik": int(row["cik_str"]),
        "title": str(row.get("title", "")),
    }


def fetch_company_info(client, cik):
    try:
        data = client.get_json(SUBMISSIONS_URL.format(cik=cik), "submissions CIK%010d" % cik)
    except SecError as exc:
        print("warning: %s (industry checks will be skipped)" % exc, file=sys.stderr)
        return {}
    return data


# --------------------------------------------------------------------------
# XBRL fact selection
# --------------------------------------------------------------------------

def is_10k(entry):
    form = entry.get("form") or ""
    return form.startswith("10-K")


def _duration_days(entry):
    start = entry.get("start")
    end = entry.get("end")
    if not start or not end:
        return None
    try:
        return (_dt.date.fromisoformat(end) - _dt.date.fromisoformat(start)).days
    except ValueError:
        return None


def iter_usgaap(facts):
    for concept, node in (facts.get("facts", {}).get("us-gaap", {}) or {}).items():
        units = (node or {}).get("units", {}) or {}
        for unit, entries in units.items():
            for entry in entries:
                yield concept, unit, entry


def build_fiscal_year_labels(facts):
    """Map each fiscal-year-end date to the filing's own fiscal-year label.

    The label comes from the fy field of the 10-K that covers that period. The
    period is the latest duration end in that accession (a 10-K reports earlier
    comparatives too, and some notes carry quarterly columns). An end after the
    filing date is ignored.
    """
    primary_end = {}
    primary_fy = {}
    for concept, unit, entry in iter_usgaap(facts):
        if "start" not in entry or not is_10k(entry):
            continue
        fy = entry.get("fy")
        end = entry.get("end")
        accn = entry.get("accn")
        filed = entry.get("filed") or ""
        if not isinstance(fy, int) or not end or not accn:
            continue
        if filed and end > filed:
            continue
        if accn not in primary_end or (end, filed) > (primary_end[accn], primary_fy[accn][1]):
            primary_end[accn] = end
            primary_fy[accn] = (fy, filed)

    labels = {}
    filed_for = {}
    for accn, end in primary_end.items():
        fy, filed = primary_fy[accn]
        previous = filed_for.get(end)
        if previous is None or filed >= previous:
            labels[end] = fy
            filed_for[end] = filed
    return labels


def choose_money_unit(facts):
    units = set()
    for concept, unit, entry in iter_usgaap(facts):
        if concept in MONEY_CONCEPTS:
            units.add(unit)
    if "USD" in units:
        return "USD"
    for unit in sorted(units):
        if re.fullmatch(r"[A-Z]{3}", unit):
            return unit
    return "USD"


def select_series(facts, concepts, unit, kind, labels):
    """Return {fiscal_year: record} for one metric.

    kind is "duration" (income statement / cash flow) or "instant" (balance
    sheet). Concept priority comes first: a higher-ranked concept is used for a
    period whenever it exists. Within one concept, the latest filing wins. That
    keeps a filer that stopped tagging a concept (Berkshire no longer tags
    StockholdersEquity for older years in its newest 10-K) on the primary tag
    instead of switching to a fallback that includes noncontrolling interests.
    """
    usgaap = facts.get("facts", {}).get("us-gaap", {}) or {}
    best = {}
    for rank, concept in enumerate(concepts):
        node = usgaap.get(concept)
        if not node:
            continue
        entries = (node.get("units", {}) or {}).get(unit) or []
        for entry in entries:
            if not is_10k(entry):
                continue
            if entry.get("fp") not in (None, "FY"):
                continue
            end = entry.get("end")
            if not end:
                continue
            if kind == "duration":
                days = _duration_days(entry)
                if days is None or not (350 <= days <= 380):
                    continue
            else:
                if "start" in entry:
                    continue
                if end not in labels:
                    continue
            filed = entry.get("filed") or ""
            accn = entry.get("accn") or ""
            score = (-rank, filed, accn)
            current = best.get(end)
            if current is None or score > current[0]:
                best[end] = (score, rank, concept, entry, filed, accn)

    per_year = {}
    for end, (score, rank, concept, entry, filed, accn) in best.items():
        fy = labels.get(end) or int(end[:4])
        sort_key = (end, filed, accn)
        if fy not in per_year or sort_key > per_year[fy][0]:
            per_year[fy] = (sort_key, rank, concept, entry)

    series = {}
    for fy, (sort_key, rank, concept, entry) in per_year.items():
        value = entry.get("val")
        if not isinstance(value, (int, float)):
            continue
        series[fy] = {
            "status": "ok",
            "value": value,
            "unit": unit,
            "concept": concept,
            "form": entry.get("form"),
            "accession": entry.get("accn"),
            "filed": entry.get("filed"),
            "period_start": entry.get("start"),
            "period_end": entry.get("end"),
            "fallback": rank > 0,
            "fallback_rank": rank + 1,
        }
    return series


def missing_record(concepts):
    return {"status": "missing", "value": None, "tried": list(concepts)}


def value_of(record):
    if record and record.get("status") == "ok":
        return record["value"]
    return None


def ratio_record(numerator, denominator, formula, inputs, basis=None, status=None, reason=None):
    if status == "not_meaningful":
        return {"status": "not_meaningful", "value": None, "formula": formula, "reason": reason}
    if numerator is None or denominator in (None, 0):
        return {"status": "missing", "value": None, "formula": formula, "inputs": inputs}
    record = {
        "status": "ok",
        "value": numerator / denominator,
        "unit": "ratio",
        "formula": formula,
        "inputs": inputs,
    }
    if basis:
        record["basis"] = basis
    return record


def sum_record(records, formula, note=None, unit="USD"):
    values = [value_of(record) for record in records.values()]
    if any(value is None for value in values):
        return {"status": "missing", "value": None, "formula": formula, "inputs": records}
    if not values:
        return {"status": "missing", "value": None, "formula": formula, "inputs": records}
    record = {
        "status": "ok",
        "value": sum(values),
        "unit": unit,
        "formula": formula,
        "inputs": records,
    }
    if note:
        record["note"] = note
    return record


def industry_flags(info):
    sic = info.get("sic")
    try:
        sic_number = int(sic)
    except (TypeError, ValueError):
        return {"sic": sic, "sic_description": info.get("sicDescription"), "bank": False,
                "insurance": False, "reit": False}
    bank = any(low <= sic_number <= high for low, high in BANK_SIC_RANGES)
    insurance = any(low <= sic_number <= high for low, high in INSURANCE_SIC_RANGES)
    return {
        "sic": sic,
        "sic_description": info.get("sicDescription"),
        "bank": bank,
        "insurance": insurance,
        "reit": sic_number == REIT_SIC,
    }


def not_meaningful(reason):
    return {"status": "not_meaningful", "value": None, "reason": reason}


def build_years(facts, flags, years_requested):
    labels = build_fiscal_year_labels(facts)
    if not labels:
        raise SecError(
            "No 10-K XBRL facts found for this company. This tool reads domestic "
            "10-K annual reports; foreign private issuers (20-F/40-F) and pre-2009 "
            "filings are not covered."
        )
    money_unit = choose_money_unit(facts)

    raw = {}
    for key, concepts in DURATION_MONEY_METRICS:
        raw[key] = select_series(facts, concepts, money_unit, "duration", labels)
    for key, concepts in DURATION_SHARE_METRICS:
        raw[key] = select_series(facts, concepts, "shares", "duration", labels)
    for key, concepts in INSTANT_MONEY_METRICS:
        raw[key] = select_series(facts, concepts, money_unit, "instant", labels)

    debt_total_series = select_series(facts, DEBT_TOTAL_CONCEPTS, money_unit, "instant", labels)
    debt_noncurrent_series = select_series(
        facts, DEBT_NONCURRENT_CONCEPTS, money_unit, "instant", labels
    )
    short_separate_series = select_series(facts, SHORT_DEBT_SEPARATE, money_unit, "instant", labels)
    short_with_current_series = select_series(
        facts, SHORT_DEBT_WITH_CURRENT, money_unit, "instant", labels
    )
    depreciation_series = select_series(
        facts, DEPRECIATION_ONLY, money_unit, "duration", labels
    )
    amortization_series = select_series(
        facts, AMORTIZATION_ONLY, money_unit, "duration", labels
    )

    fiscal_years = sorted({fy for series in raw.values() for fy in series})
    if not fiscal_years:
        raise SecError("No usable 10-K facts were found.")
    display_years = set(fiscal_years[-years_requested:] if years_requested else fiscal_years)

    rows = []
    for index, fy in enumerate(fiscal_years):
        metrics = {}
        for key, concepts in DURATION_MONEY_METRICS + DURATION_SHARE_METRICS + INSTANT_MONEY_METRICS:
            if key in ("pretax_income", "income_tax_expense"):
                continue
            record = raw[key].get(fy) or missing_record(concepts)
            metrics[key] = record

        # D&A: a combined tag when present, otherwise the two separate cash-flow
        # add-backs, otherwise whichever single tag the filer used.
        if (metrics.get("depreciation_amortization") or {}).get("status") != "ok":
            dep = depreciation_series.get(fy)
            amort = amortization_series.get(fy)
            if value_of(dep) is not None and value_of(amort) is not None:
                metrics["depreciation_amortization"] = {
                    "status": "ok",
                    "value": value_of(dep) + value_of(amort),
                    "unit": money_unit,
                    "formula": "Depreciation + AmortizationOfIntangibleAssets",
                    "inputs": {"depreciation": dep, "amortization": amort},
                    "fallback": True,
                    "fallback_rank": 4,
                    "note": "no combined D&A tag; summed from separate tags",
                }
            elif value_of(dep) is not None:
                dep = dict(dep)
                dep["fallback"] = True
                dep["fallback_rank"] = 4
                dep["note"] = "amortization of intangibles not tagged separately"
                metrics["depreciation_amortization"] = dep
            elif value_of(amort) is not None:
                amort = dict(amort)
                amort["fallback"] = True
                amort["fallback_rank"] = 4
                amort["note"] = "depreciation not tagged separately"
                metrics["depreciation_amortization"] = amort

        if ((metrics.get("cash") or {}).get("concept")
                == "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"):
            metrics["cash"]["note"] = (
                "includes restricted cash; at banks this tag may also include deposits with banks"
            )

        capex_value = value_of(metrics.get("capex"))
        if capex_value is not None and capex_value < 0:
            metrics["capex"]["value"] = abs(capex_value)
            metrics["capex"]["note"] = "negative cash-flow tag normalized to a positive outflow"
            capex_value = metrics["capex"]["value"]

        # Total debt: an inclusive long-term total plus separate short-term
        # borrowings, or a noncurrent total plus the current debt line.
        if fy in debt_total_series:
            long_debt = debt_total_series[fy]
            short_debt = short_separate_series.get(fy)
            basis = "long-term debt including current maturities + separate short-term borrowings"
        elif fy in debt_noncurrent_series:
            long_debt = debt_noncurrent_series[fy]
            short_debt = short_with_current_series.get(fy)
            basis = "noncurrent long-term debt + current debt line"
        else:
            long_debt = None
            short_debt = None
            basis = None
        metrics["long_term_debt"] = long_debt or {
            "status": "missing",
            "value": None,
            "tried": DEBT_TOTAL_CONCEPTS + DEBT_NONCURRENT_CONCEPTS,
        }
        metrics["short_term_debt"] = short_debt or {
            "status": "missing",
            "value": None,
            "tried": SHORT_DEBT_SEPARATE + ["DebtCurrent", "LongTermDebtCurrent"],
        }
        if value_of(long_debt) is None:
            metrics["total_debt"] = {
                "status": "missing",
                "value": None,
                "formula": "long_term_debt + short_term_debt",
                "inputs": {"long_term_debt": metrics["long_term_debt"],
                           "short_term_debt": metrics["short_term_debt"]},
            }
        elif value_of(short_debt) is None:
            metrics["total_debt"] = {
                "status": "ok",
                "value": value_of(long_debt),
                "unit": money_unit,
                "formula": "long_term_debt + short_term_debt",
                "inputs": {"long_term_debt": long_debt, "short_term_debt": None},
                "note": "short-term borrowings were not tagged (%s)" % basis,
            }
        else:
            metrics["total_debt"] = sum_record(
                {"long_term_debt": long_debt, "short_term_debt": short_debt},
                "long_term_debt + short_term_debt (%s)" % basis,
                note="one short-term tag is added to avoid overlapping components",
                unit=money_unit,
            )
        if (metrics["total_debt"].get("status") == "ok" and long_debt
                and long_debt.get("concept") in ("NotesPayable", "LineOfCredit")):
            existing = metrics["total_debt"].get("note")
            text = ("fallback long-term tag %s; other borrowings may be excluded"
                    % long_debt["concept"])
            metrics["total_debt"]["note"] = (existing + "; " + text) if existing else text

        ocf = value_of(metrics.get("operating_cash_flow"))
        net_income = value_of(metrics.get("net_income"))
        da = value_of(metrics.get("depreciation_amortization"))
        revenue = value_of(metrics.get("revenue"))

        if ocf is not None and capex_value is not None:
            metrics["owner_earnings_ocf"] = {
                "status": "ok",
                "value": ocf - capex_value,
                "unit": money_unit,
                "formula": "operating_cash_flow - capex",
                "inputs": {
                    "operating_cash_flow": metrics["operating_cash_flow"],
                    "capex": metrics["capex"],
                },
            }
        else:
            metrics["owner_earnings_ocf"] = {
                "status": "missing",
                "value": None,
                "formula": "operating_cash_flow - capex",
                "inputs": {
                    "operating_cash_flow": metrics.get("operating_cash_flow"),
                    "capex": metrics.get("capex"),
                },
            }

        if net_income is not None and da is not None and capex_value is not None:
            metrics["owner_earnings_ni"] = {
                "status": "ok",
                "value": net_income + da - capex_value,
                "unit": money_unit,
                "formula": "net_income + depreciation_amortization - capex",
                "inputs": {
                    "net_income": metrics["net_income"],
                    "depreciation_amortization": metrics["depreciation_amortization"],
                    "capex": metrics["capex"],
                },
            }
        else:
            metrics["owner_earnings_ni"] = {
                "status": "missing",
                "value": None,
                "formula": "net_income + depreciation_amortization - capex",
                "inputs": {
                    "net_income": metrics.get("net_income"),
                    "depreciation_amortization": metrics.get("depreciation_amortization"),
                    "capex": metrics.get("capex"),
                },
            }

        # ROE: net income over average equity when the prior year is available.
        equity = metrics.get("shareholders_equity")
        equity_value = value_of(equity)
        prior_equity = None
        if index > 0:
            prev_fy = fiscal_years[index - 1]
            prior_equity = value_of(raw["shareholders_equity"].get(prev_fy))
        if net_income is None or equity_value is None:
            metrics["roe"] = {
                "status": "missing",
                "value": None,
                "formula": "net_income / average shareholders_equity",
                "inputs": {
                    "net_income": metrics.get("net_income"),
                    "shareholders_equity": equity,
                },
            }
        elif prior_equity is not None:
            average = (equity_value + prior_equity) / 2.0
            metrics["roe"] = ratio_record(
                net_income,
                average,
                "net_income / average(shareholders_equity[begin], shareholders_equity[end])",
                {"net_income": metrics["net_income"], "shareholders_equity": equity},
                basis="average equity",
            )
        else:
            metrics["roe"] = ratio_record(
                net_income,
                equity_value,
                "net_income / shareholders_equity",
                {"net_income": metrics["net_income"], "shareholders_equity": equity},
                basis="ending equity (prior year not available)",
            )

        # ROIC proxy: NOPAT / (debt + equity - cash), with the filing's own tax rate.
        pretax = value_of(raw["pretax_income"].get(fy))
        tax = value_of(raw["income_tax_expense"].get(fy))
        operating_income = value_of(metrics.get("operating_income"))
        cash = value_of(metrics.get("cash"))
        debt = value_of(metrics.get("total_debt"))
        tax_rate = None
        if pretax not in (None, 0) and tax is not None and pretax > 0:
            candidate = tax / pretax
            if 0.0 <= candidate <= 1.0:
                tax_rate = candidate
        invested_capital = None
        if debt is not None and equity_value is not None and cash is not None:
            invested_capital = debt + equity_value - cash
        if operating_income is None or invested_capital is None or invested_capital <= 0:
            metrics["roic"] = {
                "status": "missing",
                "value": None,
                "formula": "operating_income * (1 - tax_rate) / (total_debt + equity - cash)",
                "inputs": {
                    "operating_income": metrics.get("operating_income"),
                    "total_debt": metrics.get("total_debt"),
                    "shareholders_equity": equity,
                    "cash": metrics.get("cash"),
                    "tax_rate": tax_rate,
                },
            }
        elif tax_rate is None:
            metrics["roic"] = {
                "status": "missing",
                "value": None,
                "formula": "operating_income * (1 - tax_rate) / (total_debt + equity - cash)",
                "inputs": {
                    "operating_income": metrics.get("operating_income"),
                    "total_debt": metrics.get("total_debt"),
                    "shareholders_equity": equity,
                    "cash": metrics.get("cash"),
                },
                "note": "effective tax rate unavailable or outside 0-100%",
            }
        else:
            metrics["roic"] = {
                "status": "ok",
                "value": operating_income * (1.0 - tax_rate) / invested_capital,
                "unit": "ratio",
                "formula": "operating_income * (1 - tax_rate) / (total_debt + equity - cash)",
                "inputs": {
                    "operating_income": metrics["operating_income"],
                    "total_debt": metrics["total_debt"],
                    "shareholders_equity": equity,
                    "cash": metrics["cash"],
                },
                "basis": "ending invested capital",
                "tax_rate": tax_rate,
            }

        metrics["operating_margin"] = ratio_record(
            operating_income,
            revenue,
            "operating_income / revenue",
            {"operating_income": metrics.get("operating_income"), "revenue": metrics.get("revenue")},
        )
        metrics["net_margin"] = ratio_record(
            net_income,
            revenue,
            "net_income / revenue",
            {"net_income": metrics.get("net_income"), "revenue": metrics.get("revenue")},
        )
        owner_ocf = value_of(metrics.get("owner_earnings_ocf"))
        metrics["fcf_margin"] = ratio_record(
            owner_ocf,
            revenue,
            "owner_earnings_ocf / revenue",
            {"owner_earnings_ocf": metrics.get("owner_earnings_ocf"), "revenue": metrics.get("revenue")},
        )

        # Industry overlays: say what the metric does not mean, never invent a number.
        if flags.get("bank"):
            for key in ("revenue", "operating_income", "capex", "owner_earnings_ocf",
                        "owner_earnings_ni", "operating_margin", "net_margin",
                        "fcf_margin", "roic"):
                metrics[key] = not_meaningful("bank: metric not comparable for a bank")
            metrics["total_debt"]["note"] = (
                "bank: tagged borrowings only; deposits are operating funding and are excluded"
            )
        if flags.get("insurance"):
            for key in ("roic", "operating_margin"):
                metrics[key] = not_meaningful("insurer: premiums, investment income and float do not map to industrial ROIC")
            metrics["revenue"]["note"] = (
                "insurer: aggregates premiums, investment income and other revenue"
            )
        if flags.get("reit"):
            for key in ("owner_earnings_ocf", "owner_earnings_ni", "fcf_margin"):
                note = metrics.get(key, {}).get("note")
                text = "REIT: FFO/AFFO are the standard cash-flow measures"
                metrics[key]["note"] = (note + "; " + text) if note else text

        if fy not in display_years:
            continue
        primary = None
        for key in ("revenue", "net_income", "operating_cash_flow", "shareholders_equity"):
            record = metrics.get(key) or {}
            if record.get("status") == "ok":
                primary = {
                    "form": record.get("form"),
                    "accession": record.get("accession"),
                    "filed": record.get("filed"),
                    "period_end": record.get("period_end"),
                }
                break
        if primary is None:
            continue
        rows.append({
            "fiscal_year": fy,
            "period_end": primary.get("period_end"),
            "form": primary.get("form"),
            "accession": primary.get("accession"),
            "filed": primary.get("filed"),
            "metrics": metrics,
        })
    return rows, money_unit


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

def format_value(record, kind):
    if not record:
        return "-"
    status = record.get("status")
    if status == "not_meaningful":
        return "n/m"
    if status != "ok":
        return "-"
    value = record.get("value")
    if kind == "ratio":
        return "%.1f%%" % (value * 100.0)
    text = "{:,}".format(int(value)) if float(value).is_integer() else "{:,.1f}".format(value)
    if kind == "shares":
        return text + " shares"
    unit = record.get("unit") or ""
    return text + (" " + unit if unit and unit != "USD" else "")


def provenance(record):
    if not record:
        return "no data"
    status = record.get("status")
    if status == "not_meaningful":
        return record.get("reason") or "not meaningful for this industry"
    if status != "ok":
        if record.get("formula"):
            inputs = record.get("inputs") or {}
            absent = [
                name for name, item in inputs.items()
                if not isinstance(item, dict) or item.get("status") != "ok"
            ]
            text = "= %s" % record["formula"]
            if absent:
                text += " | not available: " + ", ".join(absent)
            if record.get("note"):
                text += "  [" + record["note"] + "]"
            return text
        if record.get("note"):
            return "not reported (%s)" % record["note"]
        return "not reported in the 10-K XBRL facts"
    if "concept" in record:
        text = "%s | %s | %s | filed %s" % (
            record.get("concept"),
            record.get("form"),
            record.get("accession"),
            record.get("filed"),
        )
        if record.get("fallback"):
            text += "  [fallback %d]" % record.get("fallback_rank", 0)
        if record.get("note"):
            text += "  [" + record["note"] + "]"
        return text
    formula = record.get("formula", "")
    inputs = record.get("inputs") or {}
    parts = []
    for name, item in inputs.items():
        if isinstance(item, dict) and item.get("status") == "ok" and item.get("concept"):
            parts.append("%s %s@%s" % (name, item["concept"], item.get("accession")))
    text = "= " + formula
    if parts:
        text += " | " + "; ".join(parts)
    if record.get("basis"):
        text += " | " + record["basis"]
    if record.get("note"):
        text += "  [" + record["note"] + "]"
    return text


def render_text(summary, rows, money_unit):
    name = summary["entity_name"] or summary["ticker"]
    industry = summary.get("industry") or {}
    header = "%s (%s)" % (summary["ticker"], name)
    if industry.get("sic_description"):
        header += " | SIC %s %s" % (industry.get("sic"), industry["sic_description"])
    lines = [header]
    lines.append(
        "CIK %010d | 10-K | %s | %d fiscal year%s | SEC companyfacts, fetched %s"
        % (
            summary["cik"],
            money_unit,
            len(rows),
            "" if len(rows) == 1 else "s",
            summary["generated_at"],
        )
    )
    for note in summary.get("notes") or []:
        lines.append("note: " + note)
    for row in rows:
        lines.append("")
        lines.append(
            "FY%d  period ended %s | %s | filed %s | %s"
            % (
                row["fiscal_year"],
                row.get("period_end") or "?",
                row.get("form") or "?",
                row.get("filed") or "?",
                row.get("accession") or "?",
            )
        )
        for key, label, kind in OUTPUT_ORDER:
            record = row["metrics"].get(key)
            lines.append(
                "  %-34s %22s  %s"
                % (label, format_value(record, kind), provenance(record))
            )
    lines.append("")
    lines.append(
        "n/m = the metric does not carry its usual meaning for this industry; "
        "- = not reported; [fallback n] = a lower-priority us-gaap concept was used."
    )
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="sec_facts.py",
        description="Annual fundamentals from SEC XBRL company facts (10-K only).",
        epilog=(
            "example:\n"
            "  export SEC_USER_AGENT=\"Jane Doe jane@example.com\"\n"
            "  python3 sec_facts.py KO --years 5\n"
            "  python3 sec_facts.py AAPL --json\n"
            "\n"
            "Every request declares SEC_USER_AGENT, runs serially at about 8 "
            "requests/second, and is cached for 24 hours."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("ticker", help="US ticker symbol, e.g. KO, AAPL, BRK-B")
    parser.add_argument("--years", type=int, default=10,
                        help="number of fiscal years to show (default 10)")
    parser.add_argument("--json", action="store_true", help="emit JSON with full provenance")
    parser.add_argument("--refresh", action="store_true", help="ignore the 24h cache")
    parser.add_argument("--cache-dir", default=None,
                        help="cache directory (default: user cache dir; env SEC_FACTS_CACHE)")
    args = parser.parse_args(argv)

    if args.years < 1 or args.years > 40:
        parser.error("--years must be between 1 and 40")

    try:
        user_agent = user_agent_from_env()
        cache_dir = os.path.expanduser(args.cache_dir) if args.cache_dir else default_cache_dir()
        client = SecClient(user_agent, cache_dir, refresh=args.refresh)
        company = resolve_ticker(client, args.ticker)
        facts = client.get_json(
            FACTS_URL.format(cik=company["cik"]),
            "companyfacts CIK%010d" % company["cik"],
        )
        info = fetch_company_info(client, company["cik"])
        flags = industry_flags(info)
        rows, money_unit = build_years(facts, flags, args.years)
    except SecError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130

    entity_name = info.get("name") or company["title"]
    notes = []
    if flags.get("bank"):
        notes.append(INDUSTRY_NOTES["bank"].format(sic=flags.get("sic")))
    if flags.get("insurance"):
        notes.append(INDUSTRY_NOTES["insurance"].format(sic=flags.get("sic")))
    if flags.get("reit"):
        notes.append(INDUSTRY_NOTES["reit"].format(sic=flags.get("sic")))

    summary = {
        "ticker": company["ticker"],
        "entity_name": entity_name,
        "cik": company["cik"],
        "industry": flags,
        "unit": money_unit,
        "generated_at": _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sources": {
            "ticker_map": TICKERS_URL,
            "companyfacts": FACTS_URL.format(cik=company["cik"]),
            "submissions": SUBMISSIONS_URL.format(cik=company["cik"]),
            "fair_access_policy": (
                "https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data"
            ),
        },
        "notes": notes,
        "years": [
            {
                "fiscal_year": row["fiscal_year"],
                "period_end": row.get("period_end"),
                "form": row.get("form"),
                "accession": row.get("accession"),
                "filed": row.get("filed"),
                "metrics": row["metrics"],
            }
            for row in rows
        ],
    }

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(render_text(summary, rows, money_unit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
