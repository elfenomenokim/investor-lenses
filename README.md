<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="Investor Lenses circular chart mark">

# Investor Lenses

Agent skills that give Claude Code and Codex a great investor's judgment: `buffett-lens` on business quality and owner earnings, `damodaran-lens` on valuation, cost of capital and pricing.

[한국어](README.ko.md) · Python 3.10+ for SEC data · Node.js for the skills CLI

[![license](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](LICENSE)

[What it does](#what-it-does) · [Install](#install) · [Quick start](#quick-start) · [Does it help?](#does-it-actually-help)

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/dark.gif">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/light.gif" width="900" alt="Terminal demo: verify the Codex install, read Coca-Cola’s SEC revenue with filing provenance, and see how the agent reaches a Watch conclusion">
  </picture>
</p>

**Give your coding agent the judgment of a value investor.** `buffett-lens` is an Agent Skill for
Claude Code, Codex and other Agent Skills agents. Ask about a company and the agent works through it
the way Warren Buffett's shareholder letters describe: is the business understandable, does the moat
show up in the numbers, what does the owner actually earn, and what price would leave a margin of
safety. It pulls the figures straight from SEC filings, and it says **Too hard** when the evidence
isn't there instead of inventing a value.

`damodaran-lens` is the same idea from the valuation side. It turns a business story into revenue
growth, margins, reinvestment and risk, discounts the cash flows, and tells you what the price
requires instead of what you hope it means. It reads Aswath Damodaran's own published datasets — the
implied equity risk premium, country risk premiums, cost of capital by industry — with the date of
each one, and refuses to run a FCFF model on a bank.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/diagrams/lens-flow-dark.svg">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/diagrams/lens-flow-light.svg" width="640" alt="Flowchart: a question about a company goes to sec_facts.py for 10-K figures; buffett-lens checks the moat and owner earnings for a value range and margin of safety; damodaran-lens adds damodaran_data.py and dcf.py for value per share and what the price requires; with enough evidence the answer ends in one call, otherwise Too hard with the missing data named">
  </picture>
</p>

## What it does

### buffett-lens

- **Thinks like an owner, step by step.** Circle of competence → moat → owner earnings → intrinsic value
  range → margin of safety → comparison with cash, index funds and buybacks. Every answer ends with one
  call — Buy, Hold, Watch, Pass or **Too hard** — plus the fact that would change it and when to check again.
- **Reads the real numbers.** A bundled helper (`scripts/sec_facts.py`, standard-library Python, no API key)
  pulls up to ten years of 10-K figures from SEC EDGAR — revenue, margins, cash flow, capex, debt, buybacks —
  and computes owner-earnings proxies, ROE and ROIC. Every value carries its filing, accession number and
  date, and banks and insurers get the metrics that fit them instead of meaningless ones.
- **Knows the valuation toolkit.** Owner earnings, look-through earnings, the retained-dollar test,
  buyback accretion, stock-paid acquisitions, real after-tax returns and event-driven investments.
- **Knows the industries.** Playbooks for insurance and float, reinsurance, banks, consumer brands,
  railroads, utilities, energy, housing, media and technology, plus market-level checks such as interest
  rates, inflation and market cap to GNP.
- **Learns from dated cases.** Fifteen worked examples from Buffett's own decisions — BNSF, Bank of America,
  the Japanese trading houses, PetroChina, Tesco, Dexter and more — with what each one teaches.
- **Cites its sources.** Quotes are checked against the Berkshire Hathaway letters and labelled with the
  year; anything that could not be verified is paraphrased, not put in quotation marks.
- **Talks like an analyst.** It explains in plain language by default and speaks in Buffett's first
  person only when you ask for it.

### damodaran-lens

- **Bridges the story and the numbers.** Life cycle → story → revenue growth, target margin,
  sales-to-capital, tax, cost of capital, terminal growth → value range → what the price requires.
  Every assumption is named, and the answer shows the arithmetic that uses it.
- **Reads his own datasets.** A bundled helper (`scripts/damodaran_data.py`, standard-library Python)
  fetches the implied equity risk premium, country risk premiums, cost of capital and betas and
  margins by industry — US and global — from his NYU page. Every value prints its source URL and the
  dataset's as-of date, and nothing is cached in the repository.
- **Shows its work in a DCF.** `scripts/dcf.py` runs a FCFF model with a growth path, a margin path,
  reinvestment, a cost of capital path, stable-growth reinvestment and a failure probability, and
  prints every intermediate line. `--solve growth` reverses a price into the growth it needs.
- **Keeps price and value apart.** Pricing evidence (multiples, comparables, mood) is labelled as
  pricing. Intrinsic value comes from cash flows. When the two disagree, the answer says which
  assumption the price is really paying for.
- **Respects the model's boundary.** No FCFF DCF on a bank, no point value on one year of adjusted
  EBITDA, no terminal value from an EBITDA multiple, and terminal growth cannot exceed the risk-free
  rate without a stated reason.
- **Talks like a teacher.** Plain, assumption-exposing language by default; his first person only when
  you ask for it.

## What an answer looks like

Asked about Coca-Cola with the SEC helper's output (FY2021–FY2025 10-K data, no share price supplied):

> **Moat in the numbers:** Operating margin held at 21–29% and ROIC (proxy) at 14–17% for five years.
> Revenue grew about 5.5% a year, from $38.7B to $47.9B, with the diluted share count flat at about 4.3B.
>
> **Owner earnings:** NI + D&A − capex ran $9.3–10.0B for four years, then $12.0B in FY2025. OCF − capex
> was weaker: $4.7B in FY2024 and $5.3B in FY2025, below the $8.8B of dividends. Capex now runs about twice
> D&A, so maintenance capex probably exceeds D&A. My range is **$8–10B**, base about $9B.
>
> **Margin of safety (my assumptions):** Net debt about $35B. At an 8% discount rate and 3% growth, $9B of
> owner earnings is worth about $180B, or **roughly $42 a share**; a 20–25% cushion puts the entry
> threshold near **$32–34**.
>
> **Call: Watch.** Toward Buy if the price reaches the threshold or owner earnings hold at $12B once cash
> conversion is explained; toward Pass if OCF − capex stays near $5B or debt keeps rising.

(Claude Sonnet with the skill, 2026-12-03, lightly trimmed. Research assistance, not investment advice.)

Asked to value Coca-Cola from supplied inputs (revenue $47.9B, 28% operating margin, 5% growth for five
years, 7.5% cost of capital, 2.5% terminal growth, $35B net debt, 4.3B shares, $70 price):

> **Coca-Cola: about $31 a share against a $70 price.** A mature, very profitable franchise that grows
> 5% for five years, then 2.5% forever, with new investment earning only its cost of capital in the
> terminal period.
>
> Revenue reaches $61.1B in year 5; after-tax operating income $13.5B; reinvestment $2.4B at
> sales-to-capital 1.2, so FCFF is $11.1B. Terminal FCFF is $13.86B × (1 − 2.5/7.5) = $9.24B, a terminal
> value of $184.8B. Discounted: $40.5B from years 1–5 plus $128.7B from the terminal value gives **$169.3B
> of operating value**; less $35B of net debt, **$31.23 a share**. The terminal value is 76% of the total.
>
> **What $70 requires.** The price implies about $336B of operating value, roughly double the estimate.
> One input at a time: a 54% operating margin in every year, or a cost of capital just under 4%. No
> terminal return on capital is enough on its own.
>
> **Judgment: substantially overvalued** on these inputs, about 2.2 times value. Not a short, because
> nothing here says when the gap closes. The assumption I would challenge first is terminal return on
> capital equal to the cost of capital, which says the brand earns no excess return on new investment.

(Claude Sonnet with the skill, 2026-12-03, from an empty directory with no other instructions. Inputs
supplied by the question; no filing data was fetched. Research assistance, not investment advice.)

## Install

- **Skills CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens` or
  `--skill damodaran-lens`
- **Claude Code marketplace:** `/plugin marketplace add elfenomenokim/investor-lenses`, then
  `/plugin install buffett-lens@investor-lenses` or `/plugin install damodaran-lens@investor-lenses`
- **Manual:** copy the whole `skills/buffett-lens/` or `skills/damodaran-lens/` folder into your
  project's `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex). Keep `references/` and
  `scripts/` with `SKILL.md`.

## Quick start

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
export SEC_USER_AGENT="Your Name you@example.com"   # the SEC asks every client for a contact
python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 5
```

Then ask your agent:

> Use buffett-lens on Apple. Pull the latest annual SEC data, test whether the moat shows up in the
> numbers, estimate owner earnings, and tell me what price would give a margin of safety.

For the valuation side:

```sh
npx skills add elfenomenokim/investor-lenses --skill damodaran-lens --agent codex --yes
python3 .agents/skills/damodaran-lens/scripts/damodaran_data.py erp
python3 .agents/skills/damodaran-lens/scripts/damodaran_data.py industry --industry Semiconductor
python3 .agents/skills/damodaran-lens/scripts/dcf.py --revenue 47900 --growth 5 --margin 28 \
  --years 5 --sales-to-capital 1.2 --tax 21 --wacc 7.5 --terminal-growth 2.5 --riskfree 4.2 \
  --debt 35000 --shares 4300 --price 70
```

> Use damodaran-lens on Coca-Cola. Build the cost of capital from his current datasets, turn the growth
> story into a FCFF model, and tell me what the price is actually paying for.

## Does it actually help?

We tested `buffett-lens` blind. The same model (Claude Sonnet) answered 15 investing questions twice each,
once with the skill and once without, in a clean setup with no other instructions. A different model (GPT)
graded each pair against fixed answer keys without knowing which answer used the skill.

| Out of 30 pairs | Count |
| --- | --- |
| The answer with buffett-lens was better | **15** |
| Both were equally good | 14 |
| The answer without it was better | 1 |

The biggest gap came where a confident answer is the wrong answer. Given one year of earnings and a press
release, the plain model produced a "provisional" $4B–$15B value range; with the skill it said **Too hard**
and listed the documents it would need. On simple valuation arithmetic both did well. The single loss came
from the skill citing a source it could not back up. It is a small, model-graded sample — details, keys and
the runner are in [evals/](evals/results-v0.1.0.md) (`evals/run_eval.py` needs the `claude` and
`codex` CLIs or your own commands).

`damodaran-lens` adds tools rather than a different style of reasoning. Valuation method is well
covered in a modern model's training, so on self-contained textbook questions a plain model already does
well. What the skill adds is current data with dates and sources (his equity risk premium, country risk
and industry cost of capital tables), company figures from SEC filings, and a DCF calculator that prints
every step and reverses a price into the growth it requires, so the numbers can be checked.

## How it differs

Prompting an agent to "act like Buffett" or "do a DCF like Damodaran" produces confident prose without
checking the business. OpenBB and FinRobot are broad data and multi-agent research platforms. These are
two investors' decision frameworks that drop into the agent you already use, grounded in primary filings
and his published datasets, with no dependencies beyond the Python standard library.

## Reference

| File | Contents |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | When the lens applies and how it reaches a call |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | Principles, thresholds, dated views and voice |
| [`references/work.md`](skills/buffett-lens/references/work.md) | Valuation formulas, industry playbooks, checklists, worked cases |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | SEC fundamentals with provenance; `--help` for options |
| [`SKILL.md`](skills/damodaran-lens/SKILL.md) | When the valuation lens applies and how it reaches a value |
| [`references/persona.md`](skills/damodaran-lens/references/persona.md) | Principles, dated views, thresholds and voice |
| [`references/work.md`](skills/damodaran-lens/references/work.md) | Formulas, cost of capital and ERP construction, sector modules, checklists, worked applications |
| [`scripts/damodaran_data.py`](skills/damodaran-lens/scripts/damodaran_data.py) | His public datasets with source URL and as-of date; `--help` for options |
| [`scripts/dcf.py`](skills/damodaran-lens/scripts/dcf.py) | Transparent FCFF DCF and reverse DCF; `--help` for options |

## Limits

- U.S. domestic 10-K filers only (no 20-F/40-F, no quarterly data) and no stock-price feed: give a price
  and its date for any price-dependent call.
- A missing figure is not zero, and total capex is not maintenance capex.
- `damodaran-lens` reads his published datasets, not a live market feed: every value carries the dataset's
  as-of date, and his global industry data is published only as a spreadsheet, which the helper reads
  directly from the source. Give a price and its date for any price-dependent call.
- A DCF is a set of assumptions with arithmetic attached. The value is only as good as the story behind
  the growth, margin and reinvestment inputs, and the model refuses a bank, a pre-revenue company and a
  single year of adjusted EBITDA for that reason.
- Research assistance, not personalized investment advice. Check figures against the filing and the source.

**Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and checks.  
**License:** [MIT](LICENSE).  
**Unofficial:** Not affiliated with or endorsed by Warren Buffett, Berkshire Hathaway, Aswath Damodaran or NYU. See [NOTICE.md](NOTICE.md).
