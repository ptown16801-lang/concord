# P-GOV-326: An Electoral Approach to Diversify LLM-based Multi-Agent Collective Decision-Making

> [Study index](../../README.md) · [326 sources](../../README.md#p-gov-326) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-326) (historical locator `ACL-2024.emnlp-main.158__An_Electoral_Approach_to_Diversify_LLM-based_Multi-Agent_Collective_Decision-Making.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-326) (historical locator `GEDI`), revision `0b13dc8c0204f5fc7cc0b19365673f84efd8bd42`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-326.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-326/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Rankings per profile | 10 | L582–587 | exact count | A | Exact equality under the check below | 1,2,3 |
| T2 | Informed dictator ordering | other votes supplied before decision | L579–581 | deterministic value | A | All ten ballots available before one extra consultation | 1,3 |
| T3 | MMLU gains for GLM, GPT-3.5 and GPT-4 | 2.9%, 4.9%, 6.5% | L1026–1033 | statistic over random runs | C | — | 1–4 |

**Class C headline** — MMLU gains for GLM, GPT-3.5 and GPT-4. Excluded because this requires backbones and full benchmarks (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex low effort (short ordinal ballot). Paper demand — 11,720 rankings for ARC alone (L1942), plus 1,172 consultations per informed rule. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one four-choice question with ten rankings and one informed consultation. Verify full permutation and top-only grading. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 11 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

No conflicting readings found for these selected targets.
