# P-GOV-371: Artificial Institutions: How Institutional Design Shapes LLM Simulations

> [Study index](../../README.md) · [371 sources](../../README.md#p-gov-371) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-371) (historical locator `ARXIV-2608.04020.html`). Locations use physical HTML lines.

Code [code record](../../README.md#p-gov-371) (historical locator `printed listing GOV-371.md`), printed excerpt, no repository revision. A local reconstruction can check a rule only. The original has no application entry point. Source record `rounds/round-9-code-reconstruction/units/P-GOV-371.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-371/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Action constraints | invalid → pass, bid ≤ value, ask ≥ cost, discard stale acceptance | L479 | deterministic value | A | Exact equality under the check below | 2,3,5 |
| T2 | Design cells | 1,000 market-periods | L213,216 | exact count | A | Enumerate five institutions × four models × ten markets × five periods without requesting responses | 3 |
| T3 | Surplus by institution | call 88.6%, posted offer and bid about 66%, continuous 71.5%, bilateral 56.4% | L174 | statistic over random runs | C | — | 2,3,5 |

**Class C headline** — Surplus by institution. Excluded because this requires four-model market panel (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN** for the checks above. Answerer — none needed (market engine). Paper demand — 1,000 periods × eight seats = 8,000 seat-periods plus repeated offers (L213–216). These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one four-buyer four-seller period per institution. Test applicable constraints with malformed text, bid one over value, ask one below cost and duplicate acceptance. Require clipping to boundary. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 0 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

No conflicting readings found for these selected targets.
