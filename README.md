<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="Investor Lenses circular chart mark">

# Investor Lenses

Agent skills that give Claude Code and Codex a great investor's judgment, starting with buffett-lens: Buffett's framework grounded in SEC filings.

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

## What it does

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

## Install

- **Skills CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens`
- **Claude Code marketplace:** `/plugin marketplace add elfenomenokim/investor-lenses`, then
  `/plugin install buffett-lens@investor-lenses`
- **Manual:** copy the whole `skills/buffett-lens/` folder into your project's `.claude/skills/`
  (Claude Code) or `.agents/skills/` (Codex). Keep `references/` and `scripts/` with `SKILL.md`.

## Quick start

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
export SEC_USER_AGENT="Your Name you@example.com"   # the SEC asks every client for a contact
python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 5
```

Then ask your agent:

> Use buffett-lens on Apple. Pull the latest annual SEC data, test whether the moat shows up in the
> numbers, estimate owner earnings, and tell me what price would give a margin of safety.

## Does it actually help?

We tested it blind. The same model (Claude Sonnet) answered 15 investing questions twice each, once with
the skill and once without, in a clean setup with no other instructions. A different model (GPT) graded
each pair against fixed answer keys without knowing which answer used the skill.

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

## How it differs

Prompting an agent to "act like Buffett" produces confident prose without checking the business. OpenBB
and FinRobot are broad data and multi-agent research platforms. buffett-lens is one investor's decision
framework that drops into the agent you already use, grounded in primary filings, with no dependencies
beyond the Python standard library.

## Reference

| File | Contents |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | When the lens applies and how it reaches a call |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | Principles, thresholds, dated views and voice |
| [`references/work.md`](skills/buffett-lens/references/work.md) | Valuation formulas, industry playbooks, checklists, worked cases |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | SEC fundamentals with provenance; `--help` for options |

## Limits

- U.S. domestic 10-K filers only (no 20-F/40-F, no quarterly data) and no stock-price feed: give a price
  and its date for any price-dependent call.
- A missing figure is not zero, and total capex is not maintenance capex.
- Research assistance, not personalized investment advice. Check figures against the filing.

**Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and checks.  
**License:** [MIT](LICENSE).  
**Unofficial:** Not affiliated with or endorsed by Warren Buffett or Berkshire Hathaway. See [NOTICE.md](NOTICE.md).
