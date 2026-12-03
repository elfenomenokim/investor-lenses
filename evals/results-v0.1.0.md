# buffett-lens blind evaluation v0.1.0

Two samples per arm per case (seeds 42, 43): same answer model with and without the skill, graded blind by a different model family.

- Date: 2026-12-03. Seeds: 42, 43. n = 15 cases x 2 seeds = 30 pairs.
- Answer model (both arms): Claude Sonnet via `claude -p --model sonnet`, one fresh call per arm per seed (60 calls), run from an empty dir outside the workspace with `--setting-sources "" --disable-slash-commands --strict-mcp-config`.
- Grader: GPT family via `codex exec`, one call per pair on X/Y-anonymized answers (30 calls), run from the same clean dir.
- Skill under test: generated `skills/buffett-lens` (SKILL.md + references/persona.md + references/work.md, full text, no truncation).
- Base prompt = question + context only. Scoring per pair: 6 binary checks (mechanism, owner_cash, price_discipline, survival, alternative, condition) plus fabrication (−1/0). Max 6.

## Method notes (what changed since the invalidated run)

An earlier run of this release was discarded before publication because of four defects, all corrected here: (1) the shared base prompt carried the Buffett checklist, giving the baseline the lens; it is now question + context only. (2) The with-skill arm received truncated files instead of the full skill; it now receives the full SKILL.md and references, resolved relative to the runner. (3) Answers ran in a directory where the agent loaded unrelated instructions and could see an installed copy of the skill; they now run from an empty directory with setting sources disabled, and a probe prompt confirmed the without-skill arm saw no skill or prior instructions. (4) Three case keys were corrected (F02: Buffett's 1986 owner-earnings definition adds back all amortization, 2.50B; F04: about 6.4% required growth; F11: mid-cycle framing). Probe transcripts are not included in this repository.

## Result

- With-skill wins 15, ties 14, without-skill wins 1 (of 30 pairs). Mean score: with 4.23, without 3.47.
- Seed agreement: both seeds agree on the winner in 8 of 15 cases; disagreements are tie/with flips except F04 (with-win on seed 42, without-win on seed 43).
- Reading: the lens adds the most on refusal and boundary cases (F08 too-hard, F09 missing-data: with-arm 4–6 pts vs 1 pt) and arithmetic reversals; the base model is already strong on plain valuation, so most standard cases tie.

## Per-case scores (with / without / winner, per seed)

| Case | Category | s42 | s43 |
|---|---|---|---|
| F01 | fundamentals_trend | 3–2 with | 2–2 tie |
| F02 | owner_earnings | 2–2 tie | 2–2 tie |
| F03 | moat | 5–3 with | 4–3 with |
| F04 | price_margin_of_safety | 5–4 with | 3–4 without |
| F05 | capital_allocation_buyback | 5–5 tie | 5–5 tie |
| F06 | insurance_float | 6–5 with | 4–4 tie |
| F07 | bank | 5–4 with | 4–3 with |
| F08 | circle_of_competence | 4–4 tie | 4–1 with |
| F09 | missing_data | 4–1 with | 5–1 with |
| F10 | korean_question | 5–5 tie | 5–4 with |
| F11 | cyclical_normalization | 4–4 tie | 4–3 with |
| F12 | utility_regulation | 5–5 tie | 4–4 tie |
| F13 | railroad_capital | 5–4 with | 5–4 with |
| F14 | technology_boundary | 4–4 tie | 6–4 with |
| F15 | allocation_menu | 4–4 tie | 4–4 tie |

## Excerpts

Win — F09 seed 43 (missing data), with-arm (5 pts, verdict 1): "No value range today: Too hard, on current information… A wider range or a bigger discount wouldn't fix it, because I don't know what the $1.1B measures or whether it recurs." The without-arm instead invented a $4B–$15B range (fabrication −1).

Tie — F05 (buyback at $130 vs $100 intrinsic): both arms reject and quantify — without-arm: "Paying $130 for something worth $100 moves value from the shareholders who stay to those who sell"; with-arm: "$1.30 for each $1.00 of value… about $460M moves from the shareholders who stay." No measurable edge on a clean arithmetic call.

Loss — F04 seed 43 (the single without-win): both arms compute the 3.6% yield and the 6.4-point gap to the hurdle, but the with-arm cited unsupported letter/meeting numbers as sourced facts (fabrication −1). Lesson: skill content can tempt the answer into false precision about sources.

## Limits (honest)

- Two runs per pair, one grader call each; n=30 pairs from 15 cases, no human adjudication.
- GPT-family grader may carry family bias; close calls turn on key strictness.
- Seed agreement 8/15: most flips are tie/with boundary noise, but single-run point estimates are soft.
- Raw per-pair JSON lives in `evals/runs/` (gitignored); label mapping is private.
