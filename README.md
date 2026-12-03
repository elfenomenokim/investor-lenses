<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="Investor Lenses circular chart mark">

# Investor Lenses

Investor Lenses is a collection of agent skills for investment analysis.

[한국어](README.ko.md) · Python 3.10+ for SEC data · Node.js for the skills CLI

[![license](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](LICENSE)

[Install](#install) · [Quick start](#quick-start) · [Reference](#reference)

</div>

The first skill, `buffett-lens`, applies Warren Buffett's framework to business
quality, owner earnings, valuation, and capital allocation. The agent writes as
an analyst by default. It uses first person as Buffett only when you ask.

## Install

- **Skills CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens`.
- **Claude Code marketplace:** run `/plugin marketplace add elfenomenokim/investor-lenses`,
  then `/plugin install buffett-lens@investor-lenses` in your Claude Code session.
- **Manual, Claude Code:** copy the whole `skills/buffett-lens/` folder from this
  repository into your project's `.claude/skills/` directory.
- **Manual, Codex:** copy the same folder into your project's `.agents/skills/`
  directory. Keep its `references/` and `scripts/` folders with `SKILL.md`.

## Quick start

For example, from your project install for Codex and check the bundled Python
entry point. Use your agent's install route above instead if needed.

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
npx skills list --agent codex
python3 .agents/skills/buffett-lens/scripts/sec_facts.py --help
```

Output excerpts from the same commands against a local package on macOS:

```text
Found 1 skill
Selected 1 skill: buffett-lens
…
buffett-lens ./.agents/skills/buffett-lens
…
Annual fundamentals from SEC XBRL company facts (10-K only).
```

Then ask your agent:

> Use buffett-lens to analyze Apple (AAPL). Use the latest available annual SEC filing to test
> whether the moat shows up in the numbers. Estimate a range for owner earnings,
> show what would invalidate the thesis, and ask me for a dated share price
> before judging the margin of safety.

For a live SEC request, set `SEC_USER_AGENT` to your name and an email address
where the SEC can contact you. For example, in a POSIX shell:

```sh
export SEC_USER_AGENT="Your Name you@example.com"
python3 .agents/skills/buffett-lens/scripts/sec_facts.py AAPL --years 5 --json
```

## Why

A prompt that only asks an agent to imitate Buffett can produce confident
prose without checking the business. This skill pairs a dated reasoning
framework with a helper that pulls U.S. filing facts directly from SEC EDGAR.
It separates reported figures from the assumptions needed to estimate owner
earnings. It can return **Too hard** when the inputs do not support a valuation.

[OpenBB](https://github.com/OpenBB-finance/OpenBB) covers broader data and research
needs across providers. [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)
can orchestrate multi-agent financial workflows. Use this skill when you want
one analyst's decision framework inside the agent you already use, with no
Python dependencies beyond the standard library.

## Reference

| File | Contents |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | When the lens applies and how it makes a decision |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | Documented views, voice, and time boundaries |
| [`references/work.md`](skills/buffett-lens/references/work.md) | Reasoning, case studies, and valuation checks |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | SEC fundamentals; run with `--help` for input options |

## Evaluation

Blind A/B test, 15 cases x 2 seeds = 30 pairs, run 2026-12-03 ([full results](evals/results-v0.1.0.md)):
the same model (Claude Sonnet) answered each case with and without `buffett-lens` in a clean
context, and a different model family (GPT) graded the anonymized answers against fixed keys.

| | With buffett-lens | Without |
| --- | --- | --- |
| Pairs won | **15** | 1 |
| Ties | 14 | 14 |
| Mean score (max 6) | **4.23** | 3.47 |

The lens helps most where a confident answer is the wrong answer: with missing data or an
out-of-competence business, it stopped and said **Too hard** instead of inventing a value range
(F08, F09). On plain valuation arithmetic the base model was already strong, so most of those
cases tie. Small sample, model-graded, no human review; the one loss came from the skill
citing a source it could not back up. Reproduce with `evals/run_eval.py` (needs the `claude` and `codex` CLIs, or pass your own answer and grader commands).


## Limits

- The bundled helper uses annual 10-K data for U.S. domestic filers, not
  quarterly filings or foreign issuer forms. It does not provide a stock
  price feed. Supply a price and its date for any price-dependent judgment.
- SEC reports are periodic. A missing figure is not zero, and total capital
  spending does not establish maintenance capital spending.
- This is research assistance, not personalized investment advice. Verify
  figures and assumptions against the source filing before relying on a result.

**Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and checks.  
**License:** [MIT](LICENSE).  
**Unofficial:** Not affiliated with or endorsed by Warren Buffett or Berkshire Hathaway. See [NOTICE.md](NOTICE.md).
