#!/usr/bin/env python3
"""Read Aswath Damodaran's free public datasets, with source URL and as-of date.

The datasets live on his NYU page (pages.stern.nyu.edu/~adamodar). This helper
downloads the HTML table pages he publishes, caches them locally, and prints the
values he published. It never bundles his data in a repository.

Standard library only. Python 3.10+.

Examples:
  python3 damodaran_data.py datasets
  python3 damodaran_data.py erp
  python3 damodaran_data.py country --country Brazil
  python3 damodaran_data.py industry --industry "Software (System & Application)"
  python3 damodaran_data.py industry --region global --industry "Semiconductor"
  python3 damodaran_data.py beta --industry "Retail (General)"
  python3 damodaran_data.py margin --industry "Airlines"
  python3 damodaran_data.py industry --json --industry "Banks (Regional)"

Exit codes: 0 success, 1 bad input or no match, 2 download or format problem.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import html as _html
import json
import os
import re
import struct
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/"
DATASETS = {
    "erp": {
        "title": "Implied equity risk premium, United States",
        "url": BASE + "histimpl.html",
        "columns": ["Year", "T.Bond Rate", "Implied ERP (FCFE)"],
    },
    "country": {
        "title": "Country default spreads and equity risk premiums",
        "url": BASE + "ctryprem.html",
        "columns": ["Country", "Moody's rating", "Adj. Default Spread",
                    "Country Risk Premium", "Equity Risk Premium"],
    },
    "industry": {
        "title": "Cost of capital by industry, United States",
        "url": BASE + "wacc.html",
        "columns": ["Industry Name", "Number of Firms", "Beta", "Cost of Equity",
                    "D/(D+E)", "Cost of Debt", "Tax Rate", "Cost of Capital"],
    },
    "beta": {
        "title": "Levered and unlevered betas by industry, United States",
        "url": BASE + "Betas.html",
        "columns": ["Industry Name", "Number of firms", "Beta", "D/E Ratio",
                    "Effective Tax rate", "Unlevered beta", "Cash/Firm value",
                    "Unlevered beta corrected for cash"],
    },
    "margin": {
        "title": "Operating and net margins by industry, United States",
        "url": BASE + "margin.html",
        "columns": ["Industry Name", "Number of firms", "Gross Margin", "Net Margin",
                    "Pre-tax Unadjusted Operating Margin",
                    "After-tax Unadjusted Operating Margin", "EBITDA/Sales"],
    },
    "global": {
        "title": "Cost of capital by industry, global",
        "url": "https://pages.stern.nyu.edu/~adamodar/pc/datasets/waccGlobal.xls",
        "columns": ["Industry Name", "Number of Firms", "Beta", "Cost of Equity",
                    "Cost of Capital"],
    },
}

CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "damodaran-lens"
CACHE_DAYS = 7
UA = "damodaran-lens/1.0 (public dataset reader)"


class FormatError(RuntimeError):
    """The published page no longer has the shape this helper expects."""


# ---------------------------------------------------------------- fetching

def _fetch(name: str, url: str, refresh: bool) -> tuple[bytes, Path, bool]:
    CACHE.mkdir(parents=True, exist_ok=True)
    suffix = ".xls" if url.endswith(".xls") else ".html"
    path = CACHE / f"{name}{suffix}"
    fresh = False
    if path.exists() and not refresh:
        age = _dt.datetime.now().timestamp() - path.stat().st_mtime
        fresh = age < CACHE_DAYS * 86400
    if fresh:
        return path.read_bytes(), path, True
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
        if path.exists():
            print(f"warning: download failed ({exc}); using cached copy from "
                  f"{_dt.datetime.fromtimestamp(path.stat().st_mtime):%Y-%m-%d}", file=sys.stderr)
            return path.read_bytes(), path, True
        raise SystemExit(f"error: cannot download {url}: {exc}") from exc
    path.write_bytes(data)
    return data, path, False


# ---------------------------------------------------------------- html tables

class _Tables(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[list[list[str]]] = []
        self._row: list[str] | None = None
        self._cell: list[str] | None = None
        self._depth = 0

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._depth += 1
            if self._depth == 1:
                self.tables.append([])
        elif tag == "tr" and self._depth == 1:
            self._row = []
        elif tag in ("td", "th") and self._depth == 1:
            self._cell = []

    def handle_endtag(self, tag):
        if tag == "table":
            self._depth = max(0, self._depth - 1)
        elif tag == "tr" and self._depth == 1 and self._row is not None:
            if any(c.strip() for c in self._row):
                self.tables[-1].append(self._row)
            self._row = None
        elif tag in ("td", "th") and self._depth == 1 and self._cell is not None:
            text = _html.unescape(" ".join("".join(self._cell).split()))
            if self._row is not None:
                self._row.append(text)
            self._cell = None

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)


def _tables(text: str) -> list[list[list[str]]]:
    parser = _Tables()
    parser.feed(text)
    return parser.tables


def _page_date(text: str) -> str:
    plain = _html.unescape(re.sub(r"<[^>]+>", " ", text))
    plain = " ".join(plain.split())
    patterns = [
        r"(?:Date of Analysis|Date)\s*:?\s*(?:Data used is as of\s*)?([A-Z][a-z]+ \d{4})",
        r"Last updated\s*:?\s*([A-Z][a-z]+ \d{1,2},? \d{4})",
        r"Update\s*:?\s*([A-Z][a-z]+ \d{4})",
    ]
    for pattern in patterns:
        match = re.search(pattern, plain)
        if match:
            return match.group(1).strip()
    raise FormatError("could not find the dataset date on the page")


def _header_row(rows: list[list[str]], needed: list[str]) -> tuple[int, dict[str, int]]:
    best: tuple[int, dict[str, int]] | None = None
    for index, row in enumerate(rows):
        found: dict[str, int] = {}
        for column in needed:
            key = _norm(column)
            exact = [pos for pos, cell in enumerate(row) if _norm(cell) == key]
            loose = [pos for pos, cell in enumerate(row)
                     if _norm(cell).startswith(key) or key.startswith(_norm(cell) or "\0")]
            hit = exact or loose
            if hit:
                found[column] = hit[0]
        if len(found) >= max(2, len(needed) // 2 + 1):
            if len(set(found.values())) == len(found):
                return index, found
            best = best or (index, found)
    if best:
        return best
    raise FormatError(f"no header row containing {needed}")


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def _records(text: str, dataset: dict) -> tuple[list[dict], str]:
    date = _page_date(text)
    tables = _tables(text)
    if not tables:
        raise FormatError("the page has no table")
    rows = max(tables, key=len)
    head, columns = _header_row(rows, dataset["columns"])
    out = []
    for row in rows[head + 1:]:
        if len(row) < len(columns):
            continue
        record = {name: row[pos] for name, pos in columns.items()}
        first = next(iter(columns))
        if not record.get(first) or not re.search(r"[A-Za-z0-9]", record[first]):
            continue
        out.append(record)
    if not out:
        raise FormatError("the table has a header but no data rows")
    return out, date


def _find(records: list[dict], field: str, needle: str) -> list[dict]:
    key = _norm(needle)
    exact = [r for r in records if _norm(r.get(field, "")) == key]
    if exact:
        return exact
    partial = [r for r in records if key in _norm(r.get(field, ""))]
    if not partial:
        raise SystemExit(f"error: no {field.lower()} matches {needle!r}; "
                         f"try `datasets` or a shorter name")
    return partial


# ---------------------------------------------------------------- BIFF8 (.xls)

class _Ole:
    """Minimal OLE2 compound-file reader: enough to pull the Workbook stream."""

    def __init__(self, data: bytes) -> None:
        if data[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
            raise FormatError("not an OLE2 compound file")
        self.data = data
        self.sector = 1 << struct.unpack_from("<H", data, 0x1E)[0]
        self.mini = 1 << struct.unpack_from("<H", data, 0x20)[0]
        self.cutoff = struct.unpack_from("<I", data, 0x38)[0]
        self.fat = self._fat()
        self.minifat = self._chain_array(struct.unpack_from("<I", data, 0x3C)[0])
        self.entries = self._directory()

    def _sector(self, index: int) -> bytes:
        start = 512 + index * self.sector
        return self.data[start:start + self.sector]

    def _fat(self) -> list[int]:
        header = self.data
        difat = list(struct.unpack_from("<109I", header, 0x4C))
        first, count = struct.unpack_from("<II", header, 0x44)
        index = first
        for _ in range(count):
            if index >= 0xFFFFFFFA:
                break
            block = self._sector(index)
            values = list(struct.unpack(f"<{self.sector // 4}I", block))
            difat.extend(values[:-1])
            index = values[-1]
        fat = []
        for sector in difat:
            if sector >= 0xFFFFFFFA:
                continue
            fat.extend(struct.unpack(f"<{self.sector // 4}I", self._sector(sector)))
        return fat

    def _chain_array(self, first: int) -> list[int]:
        if first >= 0xFFFFFFFA:
            return []
        out, index, seen = [], first, set()
        while index < 0xFFFFFFFA and index not in seen:
            seen.add(index)
            out.extend(struct.unpack(f"<{self.sector // 4}I", self._sector(index)))
            index = self.fat[index] if index < len(self.fat) else 0xFFFFFFFE
        return out

    def _chain(self, first: int) -> bytes:
        out, index, seen = [], first, set()
        while index < 0xFFFFFFFA and index not in seen:
            seen.add(index)
            out.append(self._sector(index))
            index = self.fat[index] if index < len(self.fat) else 0xFFFFFFFE
        return b"".join(out)

    def _directory(self) -> list[dict]:
        raw = self._chain(struct.unpack_from("<I", self.data, 0x30)[0])
        entries = []
        for offset in range(0, len(raw) - 127, 128):
            entry = raw[offset:offset + 128]
            size = struct.unpack_from("<I", entry, 0x78)[0]
            name_len = struct.unpack_from("<H", entry, 0x40)[0]
            name = entry[:max(0, name_len - 2)].decode("utf-16-le", "ignore")
            entries.append({"name": name, "type": entry[0x42],
                            "start": struct.unpack_from("<I", entry, 0x74)[0], "size": size})
        return entries

    def stream(self, name: str) -> bytes:
        root = next((e for e in self.entries if e["type"] == 5), None)
        for entry in self.entries:
            if entry["name"] != name:
                continue
            if entry["size"] >= self.cutoff or root is None:
                return self._chain(entry["start"])[:entry["size"]]
            mini_stream = self._chain(root["start"])
            out, index, seen = [], entry["start"], set()
            while index < 0xFFFFFFFA and index not in seen:
                seen.add(index)
                start = index * self.mini
                out.append(mini_stream[start:start + self.mini])
                index = self.minifat[index] if index < len(self.minifat) else 0xFFFFFFFE
            return b"".join(out)[:entry["size"]]
        raise FormatError(f"no {name} stream in the workbook")


def _rk(value: int) -> float:
    if value & 2:
        number = float(value >> 2 if value < 0x80000000 else (value >> 2) - (1 << 30))
    else:
        number = struct.unpack("<d", struct.pack("<Q", (value & 0xFFFFFFFC) << 32))[0]
    return number / 100.0 if value & 1 else number


class _Biff8:
    def __init__(self, data: bytes) -> None:
        self.data = data
        self.sheets = self._sheets()
        self.strings = self._sst()

    def _records(self, start: int = 0):
        pos = start
        while pos + 4 <= len(self.data):
            rid, size = struct.unpack_from("<HH", self.data, pos)
            yield pos, rid, self.data[pos + 4:pos + 4 + size]
            pos += 4 + size

    def _sheets(self) -> list[tuple[str, int]]:
        out = []
        for _, rid, body in self._records():
            if rid == 0x0085 and len(body) >= 8:
                offset = struct.unpack_from("<I", body, 0)[0]
                count = body[6]
                high = body[7] & 1
                raw = body[8:8 + count * (2 if high else 1)]
                name = raw.decode("utf-16-le" if high else "latin-1", "ignore")
                out.append((name, offset))
        return out

    def _sst(self) -> list[str]:
        chunks, collecting = [], False
        for _, rid, body in self._records():
            if rid == 0x00FC:
                collecting = True
                chunks = [body]
            elif collecting and rid == 0x003C:
                chunks.append(body)
            elif collecting:
                break
        if not chunks:
            return []
        blob = b"".join(chunks)
        bounds = []
        position = 0
        for chunk in chunks:
            bounds.append((position, position + len(chunk)))
            position += len(chunk)
        starts = {start for start, _ in bounds}
        strings, pos = [], 8
        total = struct.unpack_from("<I", blob, 4)[0] if len(blob) >= 8 else 0
        while len(strings) < total and pos + 3 <= len(blob):
            count = struct.unpack_from("<H", blob, pos)[0]
            flags = blob[pos + 2]
            pos += 3
            runs = 0
            ext = 0
            if flags & 0x08:
                runs = struct.unpack_from("<H", blob, pos)[0]
                pos += 2
            if flags & 0x04:
                ext = struct.unpack_from("<I", blob, pos)[0]
                pos += 4
            wide = flags & 0x01
            chars, remaining = [], count
            while remaining:
                end = next((e for s, e in bounds if s <= pos < e), len(blob))
                take = min(remaining, (end - pos) // (2 if wide else 1))
                if take <= 0:
                    pos = end
                    if pos >= len(blob):
                        break
                    wide = blob[pos] & 0x01
                    pos += 1
                    continue
                width = 2 if wide else 1
                chars.append(blob[pos:pos + take * width].decode(
                    "utf-16-le" if wide else "latin-1", "ignore"))
                pos += take * width
                remaining -= take
                if remaining and pos in starts:
                    wide = blob[pos] & 0x01
                    pos += 1
            strings.append("".join(chars))
            pos += runs * 4 + ext
        return strings

    def rows(self, index: int) -> list[dict[int, str]]:
        _, offset = self.sheets[index]
        out: list[dict[int, str]] = []
        for _, rid, body in self._records(offset):
            if rid == 0x000A:
                break
            if rid == 0x0203 and len(body) >= 14:
                row, col = struct.unpack_from("<HH", body, 0)
                value = struct.unpack_from("<d", body, 6)[0]
            elif rid == 0x027E and len(body) >= 10:
                row, col, value = *struct.unpack_from("<HH", body, 0), _rk(struct.unpack_from("<I", body, 6)[0])
            elif rid == 0x00BD and len(body) >= 6:
                row, first = struct.unpack_from("<HH", body, 0)
                count = (len(body) - 6) // 6
                for step in range(count):
                    value = _rk(struct.unpack_from("<I", body, 4 + step * 6 + 2)[0])
                    out.append({"row": row, "col": first + step, "value": value})
                continue
            elif rid == 0x00FD and len(body) >= 10:
                row, col, value = *struct.unpack_from("<HH", body, 0), self.strings[struct.unpack_from("<I", body, 6)[0]]
            elif rid == 0x0006 and len(body) >= 14:
                row, col = struct.unpack_from("<HH", body, 0)
                if body[12:14] == b"\xff\xff":
                    value = ""
                else:
                    value = struct.unpack_from("<d", body, 6)[0]
            else:
                continue
            out.append({"row": row, "col": col, "value": value})
        return out


PERCENT_CELLS = {"Beta": False, "Number of Firms": False, "Cost of Equity": True,
                 "Cost of Capital": True, "Cost of Debt": True, "Tax Rate": True,
                 "E/(D+E)": True, "D/(D+E)": True, "Std Dev in Stock": True,
                 "After-tax Cost of Debt": True}


def _xls_records(url: str, refresh: bool) -> tuple[list[dict], str]:
    data, path, _ = _fetch("global-wacc", url, refresh)
    try:
        book = _Biff8(_Ole(data).stream("Workbook"))
    except (FormatError, struct.error, IndexError) as exc:
        raise FormatError(
            f"cannot read the global workbook ({exc}). His global dataset is published only as a "
            f"binary .xls; open {url} directly or download the file.") from exc
    if not book.sheets:
        raise FormatError("the global workbook has no sheets")
    by_row: dict[int, dict[int, object]] = {}
    for cell in book.rows(0):
        by_row.setdefault(cell["row"], {})[cell["col"]] = cell["value"]

    header_row, columns = None, {}
    for row_index in sorted(r for r in by_row if r < 40):
        names = {_norm(str(v)): c for c, v in by_row[row_index].items() if isinstance(v, str)}
        if "industryname" in names and "costofcapital" in names:
            header_row = row_index
            for column in DATASETS["global"]["columns"]:
                position = names.get(_norm(column))
                if position is not None:
                    columns[column] = position
            break
    if header_row is None:
        raise FormatError("the global workbook no longer has an industry header row")

    records = []
    for row_index in sorted(r for r in by_row if r > header_row):
        cells = by_row[row_index]
        record = {}
        for column, position in columns.items():
            record[column] = _fmt_cell(cells.get(position), column)
        if re.search(r"[A-Za-z]", record.get("Industry Name", "")):
            records.append(record)
    if not records:
        raise FormatError("the global workbook has a header but no industry rows")

    stamp = ""
    for row_index in range(0, 8):
        value = by_row.get(row_index, {}).get(1)
        if isinstance(value, float) and 40000 < value < 80000:
            stamp = (_dt.date(1899, 12, 30) + _dt.timedelta(days=int(value))).isoformat()
            break
    if not stamp:
        stamp = "file last modified " + _dt.datetime.fromtimestamp(
            path.stat().st_mtime).strftime("%Y-%m-%d")
    return records, stamp


def _fmt_cell(value: object, column: str = "") -> str:
    if isinstance(value, float):
        if PERCENT_CELLS.get(column):
            return f"{value * 100:.2f}%"
        if column == "Number of Firms":
            return f"{value:.0f}"
        return f"{value:.2f}"
    return str(value)


# ---------------------------------------------------------------- output

def _emit(records: list[dict], dataset: dict, date: str, source: str, as_json: bool,
          limit: int | None) -> None:
    if limit:
        records = records[:limit]
    if as_json:
        print(json.dumps({"dataset": dataset["title"], "source": source,
                          "as_of": date, "records": records},
                         indent=2, ensure_ascii=False))
        return
    print(f"{dataset['title']}")
    print(f"source: {source}")
    print(f"as of:  {date}")
    print()
    for record in records:
        parts = [f"{name}: {value}" for name, value in record.items() if value]
        print("- " + " | ".join(parts))
    if len(records) > 1:
        print(f"\n{len(records)} rows. Add --limit or a narrower filter.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read Damodaran's public datasets with source URL and as-of date.",
        formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    parser.add_argument("dataset", nargs="?",
                        choices=["datasets", "erp", "country", "industry", "beta", "margin"])
    parser.add_argument("--industry", help="industry name or part of it")
    parser.add_argument("--country", help="country name or part of it")
    parser.add_argument("--region", choices=["us", "global"], default="us",
                        help="industry dataset region (default: us)")
    parser.add_argument("--limit", type=int, default=None, help="rows to print")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--refresh", action="store_true", help="ignore the local cache")
    parser.add_argument("--cache", action="store_true", help="print the cache directory")
    args = parser.parse_args(argv)

    if args.cache:
        print(CACHE)
        return 0
    if not args.dataset or args.dataset == "datasets":
        print("Datasets (values are his; this helper only reads them):\n")
        for name, meta in DATASETS.items():
            print(f"  {name:9} {meta['title']}\n            {meta['url']}")
        print("\nFilters: --industry NAME, --country NAME, --region us|global, --json")
        return 0 if args.dataset == "datasets" else 1

    name = args.dataset
    if name == "industry" and args.region == "global":
        dataset = DATASETS["global"]
        try:
            records, date = _xls_records(dataset["url"], args.refresh)
        except FormatError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
    else:
        dataset = DATASETS[name]
        try:
            data, _, _ = _fetch(name, dataset["url"], args.refresh)
            text = data.decode("latin-1")
            records, date = _records(text, dataset)
        except FormatError as exc:
            print(f"error: {dataset['url']} changed shape: {exc}", file=sys.stderr)
            return 2

    if name == "country":
        if not args.country:
            print("error: --country is required for the country dataset", file=sys.stderr)
            return 1
        records = _find(records, "Country", args.country)
    elif name in ("industry", "beta", "margin"):
        if not args.industry:
            print("error: --industry is required for an industry dataset", file=sys.stderr)
            return 1
        records = _find(records, "Industry Name", args.industry)
    elif name == "erp" and not args.limit:
        records = records[-1:]

    _emit(records, dataset, date, dataset["url"], args.json, args.limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
