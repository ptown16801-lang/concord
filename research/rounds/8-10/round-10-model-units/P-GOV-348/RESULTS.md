# P-GOV-348 · Batch 3

> [Study index](../../README.md) · [348 sources](../../README.md#p-gov-348) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | flat final majority vs leader override | No mechanics module | Flat A, leader A | BLOCKED | MISS | Two passes ABB then AAB. Seat three chose B. The majority prevailed twice across the two methods. |
| T2 | B | “flat teams tend to perform better than hierarchical ones” | No gold items | No gold items | BLOCKED | BLOCKED | Exploratory. Neither tree supplies three scored StrategyQA questions. No pairs run. |
| T3 | C | “flat teams tend to perform better than hierarchical ones” | — | — | NOT TESTED | NOT TESTED | Four-task performance. Excluded because this requires benchmark and original team mix (inference). |

Original — BLOCKED 2, MATCH 0, MISS 0, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 1, MATCH 0, MISS 1, REDUCED 0, NOT TESTED 1.

Patch 3 adds a leader function that takes the majority. Reversing 4 alone leaves the miss. Reversing 3 next removes that function. The separate live script asks a leader directly. This test covers the reconstructed decision function.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
