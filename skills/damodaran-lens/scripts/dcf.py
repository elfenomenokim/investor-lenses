#!/usr/bin/env python3
"""A transparent FCFF DCF, built the way Damodaran ties a story to numbers.

Every line is printed so the reasoning can be shown, checked and argued with.
Standard library only. Python 3.10+.

The model:
  revenue_t   = revenue_(t-1) * (1 + growth_t)
  EBIT_t      = revenue_t * margin_t          (margin moves from today to target)
  NOPAT_t     = EBIT_t * (1 - tax)
  reinvest_t  = (revenue_t - revenue_(t-1)) / sales_to_capital
  FCFF_t      = NOPAT_t - reinvest_t
  TV_N        = NOPAT_(N+1) * (1 - g/ROC) / (wacc_N - g)     (stable-growth reinvestment)
  value       = PV(FCFF) + PV(TV)
  equity      = value + cash - debt
  per share   = equity / shares
  expected    = going-concern value * (1 - failure) + distress value * failure

Growth, margins and cost of capital can each be a single number or a comma list,
one value per year. A shorter list repeats its last value.

Examples:
  python3 dcf.py --revenue 100000 --growth 12,10,8,6,5 --margin 18 --target-margin 22 \\
      --years 5 --sales-to-capital 1.5 --tax 25 --wacc 9 --riskfree 4.2 \\
      --terminal-growth 3 --failure 10 --cash 5000 --debt 12000 --shares 1000

  python3 dcf.py --revenue 48000 --growth 8 --margin 25 --years 10 --sales-to-capital 2 \\
      --tax 21 --wacc 8.5 --riskfree 4 --terminal-growth 2.5 --json

  # reverse DCF: what first-year growth does this price require?
  python3 dcf.py ... --price 145 --solve growth
"""

from __future__ import annotations

import argparse
import json
import sys

MAX_YEARS = 30


def _series(values: str | float | None, years: int, default: float | None,
            name: str) -> list[float]:
    if values is None:
        if default is None:
            raise SystemExit(f"error: {name} is required")
        return [default] * years
    if isinstance(values, (int, float)):
        return [float(values)] * years
    parts = [p for p in str(values).replace(";", ",").split(",") if p.strip()]
    out = [float(p) for p in parts]
    if len(out) > years:
        raise SystemExit(f"error: {name} has {len(out)} values for {years} years")
    while len(out) < years:
        out.append(out[-1])
    return out


def _pct(value: float) -> str:
    return f"{value:.2f}%"


def _num(value: float) -> str:
    return f"{value:,.1f}"


def run(args: argparse.Namespace) -> dict:
    years = args.years
    if not 1 <= years <= MAX_YEARS:
        raise SystemExit(f"error: --years must be between 1 and {MAX_YEARS}")

    growth = _series(args.growth, years, None, "--growth")
    margin_start = args.margin
    margin_end = args.target_margin if args.target_margin is not None else args.margin
    ramp = args.margin_ramp_years or years
    ramp = max(1, min(ramp, years))
    margins = []
    for year in range(1, years + 1):
        step = min(year, ramp) / ramp
        margins.append(margin_start + (margin_end - margin_start) * step)

    wacc = _series(args.wacc, years, None, "--wacc")
    terminal_wacc = args.terminal_wacc if args.terminal_wacc is not None else wacc[-1]
    tax = args.tax / 100.0
    s2c = args.sales_to_capital
    g = args.terminal_growth / 100.0
    rf = args.riskfree / 100.0
    failure = (args.failure or 0.0) / 100.0

    if s2c <= 0:
        raise SystemExit("error: --sales-to-capital must be positive")
    if not 0 <= failure < 1:
        raise SystemExit("error: --failure must be between 0 and 100")
    if terminal_wacc / 100.0 <= g:
        raise SystemExit(
            f"error: terminal growth {_pct(args.terminal_growth)} must stay below the terminal "
            f"cost of capital {_pct(terminal_wacc)}")
    if g > rf + 1e-9 and not args.allow_terminal_above_riskfree:
        raise SystemExit(
            f"error: terminal growth {_pct(args.terminal_growth)} is above the risk-free rate "
            f"{_pct(args.riskfree)}; growth cannot outrun the economy forever. "
            f"Lower it, or pass --allow-terminal-above-riskfree with a stated reason.")

    terminal_roc = (args.terminal_roc if args.terminal_roc is not None else terminal_wacc) / 100.0
    if terminal_roc <= g:
        raise SystemExit("error: --terminal-roc must exceed terminal growth")

    revenue = args.revenue
    rows = []
    pv_total = 0.0
    for year in range(1, years + 1):
        prior = revenue
        revenue = prior * (1 + growth[year - 1] / 100.0)
        ebit = revenue * margins[year - 1] / 100.0
        nopat = ebit * (1 - tax)
        reinvestment = (revenue - prior) / s2c
        fcff = nopat - reinvestment
        discount = wacc[year - 1] / 100.0
        pv = fcff / (1 + discount) ** year
        pv_total += pv
        rows.append({"year": year, "revenue": revenue, "growth": growth[year - 1],
                     "ebit": ebit, "margin": margins[year - 1], "nopat": nopat,
                     "reinvestment": reinvestment, "fcff": fcff,
                     "wacc": wacc[year - 1], "pv": pv})

    last = rows[-1]
    terminal_nopat = last["nopat"] * (1 + g)
    terminal_reinvestment = terminal_nopat * (g / terminal_roc)
    terminal_fcff = terminal_nopat - terminal_reinvestment
    terminal_value = terminal_fcff / (terminal_wacc / 100.0 - g)
    pv_terminal = terminal_value / (1 + terminal_wacc / 100.0) ** years

    operating = pv_total + pv_terminal
    cash = args.cash or 0.0
    debt = args.debt or 0.0
    equity = operating + cash - debt
    shares = args.shares
    per_share = equity / shares if shares else None
    distress = args.distress_value if args.distress_value is not None else 0.0
    expected = operating * (1 - failure) + distress * failure
    expected_equity = expected + cash - debt
    expected_share = expected_equity / shares if shares else None

    return {"inputs": {
                "revenue": args.revenue, "years": years,
                "growth": growth, "margin_start": margin_start, "margin_end": margin_end,
                "margin_ramp_years": ramp, "sales_to_capital": s2c,
                "tax_rate": args.tax, "wacc": wacc, "terminal_wacc": terminal_wacc,
                "terminal_growth": args.terminal_growth, "riskfree": args.riskfree,
                "terminal_roc": terminal_roc * 100, "failure_probability": failure * 100,
                "cash": cash, "debt": debt, "shares": shares, "distress_value": distress},
            "years": rows,
            "terminal": {"year": years + 1, "nopat": terminal_nopat,
                         "reinvestment": terminal_reinvestment, "fcff": terminal_fcff,
                         "value": terminal_value, "pv": pv_terminal},
            "summary": {"pv_explicit": pv_total, "pv_terminal": pv_terminal,
                        "operating_value": operating,
                        "terminal_share": pv_terminal / operating if operating else None,
                        "equity_value": equity, "value_per_share": per_share,
                        "expected_operating_value": expected,
                        "expected_equity_value": expected_equity,
                        "expected_value_per_share": expected_share,
                        "price": args.price}}


def report(result: dict, args: argparse.Namespace) -> None:
    i = result["inputs"]
    print("FCFF DCF - story to numbers")
    print("=" * 78)
    print(f"Base revenue            {_num(i['revenue'])}")
    print(f"Growth path             {', '.join(_pct(x) for x in i['growth'])}")
    if i["margin_start"] == i["margin_end"]:
        print(f"Operating margin        {_pct(i['margin_start'])}")
    else:
        print(f"Operating margin        {_pct(i['margin_start'])} -> {_pct(i['margin_end'])} "
              f"over {i['margin_ramp_years']} year(s)")
    print(f"Sales to capital        {i['sales_to_capital']:.2f}")
    print(f"Tax rate                {_pct(i['tax_rate'])}")
    print(f"Cost of capital         {', '.join(_pct(x) for x in i['wacc'])}")
    print(f"Terminal growth         {_pct(i['terminal_growth'])} "
          f"(risk-free {_pct(i['riskfree'])}, terminal ROC {_pct(i['terminal_roc'])})")
    print(f"Failure probability     {_pct(i['failure_probability'])}")
    print()
    header = (f"{'Yr':>3} {'Revenue':>12} {'Growth':>7} {'EBIT':>11} {'Margin':>7} "
              f"{'NOPAT':>11} {'Reinvest':>11} {'FCFF':>11} {'WACC':>6} {'PV':>12}")
    print(header)
    print("-" * len(header))
    for row in result["years"]:
        print(f"{row['year']:>3} {_num(row['revenue']):>12} {_pct(row['growth']):>7} "
              f"{_num(row['ebit']):>11} {_pct(row['margin']):>7} {_num(row['nopat']):>11} "
              f"{_num(row['reinvestment']):>11} {_num(row['fcff']):>11} "
              f"{_pct(row['wacc']):>6} {_num(row['pv']):>12}")
    t = result["terminal"]
    print("-" * len(header))
    print(f"Terminal year {t['year']}: NOPAT {_num(t['nopat'])}, reinvestment "
          f"{_num(t['reinvestment'])} (= growth / ROC), FCFF {_num(t['fcff'])}")
    print(f"Terminal value          {_num(t['value'])} at "
          f"{_pct(i['terminal_wacc'] - i['terminal_growth'])} spread")
    print()
    s = result["summary"]
    print(f"PV of explicit years    {_num(s['pv_explicit'])}")
    print(f"PV of terminal value    {_num(s['pv_terminal'])} "
          f"({_pct((s['terminal_share'] or 0) * 100)} of operating value)")
    print(f"Operating value         {_num(s['operating_value'])}")
    print(f"+ Cash                  {_num(i['cash'])}")
    print(f"- Debt                  {_num(i['debt'])}")
    print(f"= Equity value          {_num(s['equity_value'])}")
    if s["value_per_share"] is not None:
        print(f"Per share               {_num(s['value_per_share'])} "
              f"({_num(i['shares'])} shares)")
    if i["failure_probability"]:
        print()
        print(f"Failure-adjusted: {_pct(i['failure_probability'])} chance of a "
              f"{_num(i['distress_value'])} distress outcome")
        print(f"Expected operating value {_num(s['expected_operating_value'])}")
        if s["expected_value_per_share"] is not None:
            print(f"Expected value per share {_num(s['expected_value_per_share'])}")
    if s["price"] is not None:
        print()
        if s["expected_value_per_share"] is not None and i["failure_probability"]:
            basis = s["expected_value_per_share"]
            label = "per share, failure-adjusted"
        elif s["value_per_share"] is not None:
            basis = s["value_per_share"]
            label = "per share"
        else:
            basis = s["expected_operating_value"] if i["failure_probability"] else s["operating_value"]
            label = "operating value"
        gap = (s["price"] - basis) / basis if basis else None
        print(f"Price                   {_num(s['price'])} {label}")
        if gap is not None:
            direction = "above" if gap > 0 else "below"
            print(f"Price is {_pct(abs(gap) * 100)} {direction} this value")
    print()
    print("Every number above is an input, not a finding. Change the growth path, the target")
    print("margin or the sales-to-capital ratio and say which one the price actually needs.")


def solve_growth(args: argparse.Namespace, target: float, label: str) -> None:
    """Bisect the first-year growth rate that makes value per share equal the price."""
    low, high = -20.0, 100.0
    base_growth = args.growth
    mid = low
    for _ in range(80):
        mid = (low + high) / 2
        args.growth = mid if base_growth is None else f"{mid},{base_growth}"
        result = run(args)
        value = result["summary"]["expected_value_per_share"] or \
            result["summary"]["expected_operating_value"]
        if value < target:
            low = mid
        else:
            high = mid
    solved = (low + high) / 2
    args.growth = solved if base_growth is None else f"{solved},{base_growth}"
    result = run(args)
    value = result["summary"]["expected_value_per_share"] or \
        result["summary"]["expected_operating_value"]
    print(f"Reverse DCF: the price {_num(target)} requires first-year revenue growth of about "
          f"{_pct((low + high) / 2)} {label}")
    print(f"  at the supplied margin path, sales-to-capital {args.sales_to_capital:.2f}, "
          f"cost of capital {args.wacc} and terminal assumptions.")
    print(f"  That is the performance the story has to deliver; the model value at the supplied "
          f"growth is {_num(value)}.")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Transparent FCFF DCF with Damodaran's story-to-numbers inputs.",
        formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("--revenue", type=float, required=True, help="latest revenue, same units as cash/debt")
    p.add_argument("--growth", help="revenue growth %%, one value or a comma list")
    p.add_argument("--margin", type=float, required=True, help="current operating margin %%")
    p.add_argument("--target-margin", type=float, help="mature operating margin %% (default: --margin)")
    p.add_argument("--margin-ramp-years", type=int, help="years to reach the target margin")
    p.add_argument("--years", type=int, default=10, help="explicit forecast years (default 10)")
    p.add_argument("--sales-to-capital", type=float, default=1.5,
                   help="incremental revenue per unit of new capital (default 1.5)")
    p.add_argument("--tax", type=float, default=21.0, help="marginal tax rate %% (default 21)")
    p.add_argument("--wacc", required=True, help="cost of capital %%, one value or a comma list")
    p.add_argument("--terminal-wacc", type=float, help="terminal cost of capital %%")
    p.add_argument("--terminal-growth", type=float, default=2.5, help="terminal growth %% (default 2.5)")
    p.add_argument("--riskfree", type=float, default=4.0, help="risk-free rate %% (default 4.0)")
    p.add_argument("--terminal-roc", type=float,
                   help="stable-growth return on capital %% (default: terminal cost of capital)")
    p.add_argument("--failure", type=float, default=0.0, help="probability of failure %%")
    p.add_argument("--distress-value", type=float, help="value if it fails (default 0)")
    p.add_argument("--cash", type=float, help="cash and non-operating assets")
    p.add_argument("--debt", type=float, help="debt and other claims")
    p.add_argument("--shares", type=float, help="shares outstanding, for a per-share value")
    p.add_argument("--price", type=float, help="market price, for a value-versus-price line")
    p.add_argument("--allow-terminal-above-riskfree", action="store_true",
                   help="permit terminal growth above the risk-free rate with a stated reason")
    p.add_argument("--solve", choices=["growth"], help="reverse DCF: solve for the first-year growth")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    args = p.parse_args(argv)

    if args.solve:
        target = args.price if args.price is not None else None
        if target is None:
            raise SystemExit("error: --solve needs --price")
        if args.json:
            print(json.dumps({"error": "--solve prints text only"}, indent=2))
            return 1
        solve_growth(args, target, "per share" if args.shares else "operating value")
        return 0

    result = run(args)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        report(result, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
