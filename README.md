<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" height="96" alt="Investor Lenses logo">

# Investor Lenses

**Ask Claude or Codex whether a U.S. company is worth owning, with SEC figures you can check.**

[한국어](https://github.com/elfenomenokim/investor-lenses/blob/main/README.ko.md) · [Install](#install) · [First use](#first-use) · [Details](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/details.md)

[![tests](https://github.com/elfenomenokim/investor-lenses/actions/workflows/tests.yml/badge.svg)](https://github.com/elfenomenokim/investor-lenses/actions/workflows/tests.yml) [![license](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](https://github.com/elfenomenokim/investor-lenses/blob/main/LICENSE)

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/dark.gif">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/light.gif" width="900" alt="Reading Coca-Cola’s revenue from its SEC filings, then the agent’s answer ending in Watch">
  </picture>
</p>

A coding agent will happily give you a stock opinion from memory. Investor Lenses is two free agent skills that make it read the filings and show its assumptions: `buffett-lens` judges the business, `damodaran-lens` values it.

Try asking:

- "Use buffett-lens: does Costco's moat show up in its numbers?"
- "Use buffett-lens on Coca-Cola. What price leaves a margin of safety?"
- "Use damodaran-lens: Coca-Cola trades at $70. What growth does that need?"

## Why use it

- **You can check the numbers.** A bundled script pulls annual 10-K figures from SEC EDGAR, each with its filing number and date. No API key.
- **You get a call, not a tour.** The lens aims to end in Buy, Hold, Watch, Pass or **Too hard**, with the fact that would change it.
- **It can say it doesn't know.** Given one year of earnings and a press release, the plain model offered a $4B–$15B value range. With the skill it said Too hard and listed the documents it needed.
- **It was tested blind.** In 30 paired answers the skill did better 15 times, tied 14 and lost once. A small, [model-graded test](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/details.md#how-it-was-tested).
- **Valuations show their arithmetic.** `damodaran-lens` runs a cash-flow model that prints each step and works back from a price to the growth it requires.

## Install

The skills are free. You need Claude Code or Codex (with their own plans), Python 3.10 or later, and [Node.js](https://nodejs.org/) for these commands. Run them in the folder you work in.

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent claude-code --yes
npx skills add elfenomenokim/investor-lenses --skill damodaran-lens --agent claude-code --yes
```

For Codex, use `--agent codex` in both.

Without Node.js, type these inside Claude Code instead:

```text
/plugin marketplace add elfenomenokim/investor-lenses
/plugin install buffett-lens@investor-lenses
/plugin install damodaran-lens@investor-lenses
```

Then quit Claude Code and go on with step 2 below.

## First use

**1. Install the skills** as above.

**2. Tell the SEC who is asking.** The SEC wants a name and an email with every request. Put in your own; the script sends them to the SEC. In the same terminal:

```sh
export SEC_USER_AGENT="Your Name you@example.com"
```

In Windows PowerShell:

```powershell
$env:SEC_USER_AGENT="Your Name you@example.com"
```

**3. Start your agent from that terminal, in the same folder:** `claude` or `codex`. A new terminal needs step 2 again.

**4. Ask.** Allow the script to run when the agent asks.

```text
Use buffett-lens on Coca-Cola. Does the moat show up in its numbers, and what price leaves a margin of safety?
```

The answer should name the 10-K it read, with its filing date, and end in one call. The demo's run ended in **Watch**.

## Before you use it

- **It is research help, not investment advice.** Check the figures against the filing.
- **U.S. 10-K filers only.** The script reads annual figures and has no share price. Give a price and its date when you want one judged.
- **The value range is a judgment.** The agent picks the growth and discount rates, so two runs can differ.
- **If it never ran the script, the figures may be from memory.** Ask it to run the script.
- **Tried on macOS.** On Linux and Windows only the SEC script's help text is tested.
- **Your agent's provider sees the conversation.** Don't put private holdings in it unless you're fine with that.

[Sample answers, valuation commands and all limits](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/details.md) · [Changes](https://github.com/elfenomenokim/investor-lenses/blob/main/CHANGELOG.md) · [Contributing](https://github.com/elfenomenokim/investor-lenses/blob/main/CONTRIBUTING.md)

---

If it helps you read a company better, a star helps other investors find it. Got a wrong figure? [Open an issue](https://github.com/elfenomenokim/investor-lenses/issues).

[MIT](https://github.com/elfenomenokim/investor-lenses/blob/main/LICENSE) · Not affiliated with or endorsed by Warren Buffett, Berkshire Hathaway, Aswath Damodaran or NYU. See [NOTICE](https://github.com/elfenomenokim/investor-lenses/blob/main/NOTICE.md).
