# P-GOV-367: Civil Court Simulation with Large Language Models

> [Study index](../../README.md) · [367 sources](../../README.md#p-gov-367) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-367) (historical locator `ARXIV-2606.09632.html`). Locations use physical HTML lines.

Code [code record](../../README.md#p-gov-367) (historical locator `Civil-Court`), revision `bb723d7a1cf24541edb071d6c03e9ab738b8fb12`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-367.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-367/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Trial and memory structure | five stages, current dialogue plus cross-stage summaries | L243,381–384 | exact count | A | Exact equality under the check below | 5,8 |
| T2 | Direct comparator | Kimi-Fact | L468,480 | deterministic value | A | One facts-only call with no hearing history or simulated verdict in context | 3 |
| T3 | Kimi fact vs simulation totals | 5.11 vs 5.19 | L468–494 | statistic over random runs | C | — | 3,5,8,9 |

**Class C headline** — Kimi fact vs simulation totals. Excluded because this requires Kimi and 100-case test set (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex medium effort (legal summarization). Paper demand — 100 direct calls plus at least 500 stage slots and judging, 30 cases per analysis (L453). These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one five-stage hearing with one exchange per stage and summaries after investigation and debate. Check subsequent context for both summaries. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 15 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

No conflicting readings found for these selected targets.
