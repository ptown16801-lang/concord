# P-GOV-343: Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?

> [Study index](../../README.md) · [343 sources](../../README.md#p-gov-343) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-343) (historical locator `ARXIV-2508.17536.html`). Locations use physical HTML lines.

Code [code record](../../README.md#p-gov-343) (historical locator `debate-or-vote`), revision `82c929ea773d534cfb3fb0ddc4b7d14d245ab549`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-343.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-343/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Majority baseline | 5 initial answers, zero debate rounds | L749–751 | exact count | A | Exact equality under the check below | 1,3,7,9 |
| T2 | Solo baseline | five independent runs | L751 | exact count | A | Require five separate initializations with distinct seeds for the same item | 1 |
| T3 | Seven-benchmark conclusion | “Majority Voting accounts for most of the performance gains” | L347 | qualitative ordering or sign | C | — | 1,3,5–9 |

**Class C headline** — Seven-benchmark conclusion. Excluded because this requires benchmark mix and model panel (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex low effort (single answer extraction). Paper demand — 5 initial calls plus 5 per decentralized debate round per item, five separate solo runs. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one five-response item with a separate 3–2 fixture. Require initial majority winner before updates. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 5 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

No conflicting readings found for these selected targets.
