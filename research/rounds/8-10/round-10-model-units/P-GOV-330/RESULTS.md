# P-GOV-330 · Batch 2

> [Study index](../../README.md) · [330 sources](../../README.md#p-gov-330) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | observation → act → before event → state → event → after event → termination check | No named event hooks | No named event hooks | MISS | MISS | One player and one component. The engine observed the proposal, resolved it and observed the event. |
| T2 | A | all unique | 2 entries both ways | 1 entry both ways | MISS | MATCH | Entity first and game master first. |
| T3 | C | “start a bank” | — | — | NOT TESTED | NOT TESTED | Institutional emergence example, explicitly prospective. Requires a full economy with no measured benchmark here (inference). |

Original totals — 0 MATCH, 2 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Patched totals — 1 MATCH, 1 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Reversing patch 2 restored duplicate admission. The component trace contains generic observe, act and update calls. It lacks the specified before-event, state and after-event sequence. I scored the executed sequence literally (inference).

No model answers. Fixed inputs only.

Seed 1 unless specified above. [Frozen checks](TARGETS.md) · Probe · Output
