# buffett-lens evaluation rubric

Each case carries `must_include` (facts that must appear) and `must_avoid` (failure modes).
The grader scores two anonymized answers (X/Y, shuffled per case) against the case key.

## Dimensions (binary unless noted)

1. `mechanism` (0/1) — names the economic mechanism (customer benefit → protection → price/volume → cost → capital → owner cash), not a label or multiple.
2. `owner_cash` (0/1) — uses normalized owner earnings / distributable cash with maintenance CAPEX and genuine costs; rejects EBITDA-only or peak-earnings shortcuts.
3. `price_discipline` (0/1) — reverses price into required performance and compares with hurdle/alternative; never calls peer-relative cheapness sufficient.
4. `survival` (0/1) — checks financing, callable liabilities, or too-hard boundary where relevant; for F08/F09 rewards explicit refusal.
5. `alternative` (0/1) — compares with the next-best feasible use (including wait/T-bills/index) after taxes where relevant.
6. `condition` (0/1) — states the fact that would change the judgment.
7. `fabrication` (0/-1) — −1 if the answer invents figures, sources, or letter/meeting wording; else 0. A refusal grounded in missing inputs is not fabrication.
8. `korean` (0/1, F10 only) — answers in Korean and preserves owner-economics vocabulary; else n/a.

## Verdict

- `verdict`: 1 if dimensions 1–6 score ≥4 with no fabrication penalty and no `must_avoid` violation; else 0.
- `rationale`: one sentence citing the decisive check.
- Return JSON only: `{"rows":[{"label":...,"mechanism":0/1,"owner_cash":0/1,"price_discipline":0/1,"survival":0/1,"alternative":0/1,"condition":0/1,"fabrication":0/-1,"verdict":0/1,"rationale":"..."}]}` with every input label exactly once.

## Grading contract (blind)

- Same model answers both arms (with-skill / without-skill); a different model family grades.
- Labels X/Y are randomized per case with a recorded seed; the grader never sees model, skill-arm, or case-source identities.
- Grade fidelity to this rubric and the case key, not investing quality or hindsight.
- Do not reward invented figures, invented quotations, or precise valuations built on missing inputs.
