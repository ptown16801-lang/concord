# P-GOV-340: Persona-driven Simulation of Voting Behavior in the European Parliament with Large Language Models

> [Study index](../../README.md) · [340 sources](../../README.md#p-gov-340) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-340) (historical locator `ARXIV-2506.11798.html`). Locations use physical HTML lines.

Code [code record](../../README.md#p-gov-340) (historical locator `european_parliament_simulation`), revision `be58babab35465b00fae23cc01a4627e376384b2`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-340.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-340/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Roll-call panel | 27,770 decisions, 710 members, 47 votes | L288 | exact count | A | Exact equality under the check below | 1,2,7,10,11 |
| T2 | Output vocabulary | FOR, AGAINST, ABSTENTION | L364 | deterministic value | A | Pass one complete three-generation fixture. Preserve all three labels before aggregation | 3,6 |
| T3 | Weighted F1 | approximately .793 | L233 | statistic over random runs | C | — | 1–4,6,7,10,11 |

**Class C headline** — Weighted F1. Excluded because this requires persona and model grid (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN** for the checks above. Answerer — none needed (data audit). Paper demand — 83,310 generations per setting at three per choice (L364). These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — stream all decisions and count distinct member and vote IDs after joining. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 0 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L253 says 0.80, but L233,259,433 give .793. Retain Table 1’s .793 for the reasoning and attribute setting. Three runs at temperature .6 (L364,372).
