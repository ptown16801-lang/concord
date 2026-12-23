# P-GOV-196: Generative agent-based modeling: An introduction and tutorial

> [Study index](../../README.md) · [196 sources](../../README.md#p-gov-196) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-196) (historical locator `Generative_agent-based_modeling_An_introduction_and_tutorial.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-196) (historical locator `GABM-Tutorial-Models`), revision `a787f9660710`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-196.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-196/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Workers per daily tally | 20 | L972 | exact count | A | Exact equality under the check below | 196-5,196-6,196-9 |
| T2 | Stand-in behaviour | “does not converge to the extreme values” | L965–973 | qualitative ordering or sign | B | 0 < blue count < 20 on that day | 196-5,196-6,196-9 |
| T3 | Daily encoding | blue 1, green 0 | L297–298 | deterministic value | A | Compare every worker response with its recorded bit | 196-5,196-9 |
| T4 | E1 tail difference, 100 simulations | 13.3 workers, 95% CI 12.63–13.97 | L965–973 | statistic over random runs | C | — | 196-5,196-6,196-9 |

**Class C headline** — E1 tail difference, 100 simulations. Excluded because this requires historical model and roster (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex low effort (simple colour choice). Paper demand — 2,000 × decision days for E1, 14,000 if using days 1–7 (L325–339). These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — 20 workers, one decision day after initialization. Count unique workers and require blue plus green = 20. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 20 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L969 prints p<.000, an impossible literal bound. Use the reported interval descriptively. T2 uses one repetition. It is always REDUCED and checks only an early snapshot, with 11 initially blue as in L302. Roster differences remain unresolved (gap 196-1).
