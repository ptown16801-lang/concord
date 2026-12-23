# P-GOV-331: LLM Voting: Human Choices and AI Collective Decision-Making

> [Study index](../../README.md) · [331 sources](../../README.md#p-gov-331) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-331) (historical locator `ARXIV-2402.01766__LLM_Voting_Human_Choices_and_AI_Collective_Decision-Making.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-331) (historical locator `LLM_voting`), revision `409d41c322f77ad0929d8316b623d4814331a34c`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-331.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-331/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Ranked point vector | 5,4,3,2,1 | L291–292 | deterministic value | A | Exact equality under the check below | 4,5,6,7 |
| T2 | Stand-in behaviour | “presentation order influenced LLM voting outcomes” | L16 | qualitative ordering or sign | B | top project ID changes in at least two of three independently answered forward/reverse pairs | 4,5,6,7 |
| T3 | Cumulative weighting | normalized for equal weight | L238–241 | deterministic value | A | Two ballots allocating 10 points as 10/0 and 5/5 must have equal totals and preserve shares | 6 |
| T4 | Persona alignment and reasoning | “did not improve prediction accuracy” | L16–20 | qualitative ordering or sign | C | — | 3–8 |

**Class C headline** — Persona alignment and reasoning. Excluded because this requires human reference and model comparisons (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN** for the checks above. Answerer — Codex low effort (project ranking). Paper demand — 180 votes per setting (L236–243), 3,600 for four formats × five temperatures per model. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — three pairs of five-choice ranked ballots in forward and reversed presentation, same IDs. Check points by returned rank. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 6 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

A change in one person’s first choice is a reduced sensitivity probe only. Use the same project descriptions and fixed persona.
