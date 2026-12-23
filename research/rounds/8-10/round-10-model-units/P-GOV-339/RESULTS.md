# P-GOV-339 · Batch 2

> [Study index](../../README.md) · [339 sources](../../README.md#p-gov-339) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 0 to 9 | −1 through 10 | 0 through 9 | MISS | MATCH | Both judge branches tested once per integer with a nonempty explanation. |
| T2 | A | 2,225 deliberation records | 2,295 | 2,295 | MISS | MISS | 20 raw topic files, 2,295 distinct topic and ID pairs. Excluded 5,724 derived tasks. |
| T3 | C | “Commercial models typically outperform non-commercial models” | — | — | NOT TESTED | NOT TESTED | Commercial model advantage. Requires named models and benchmark (inference). |

Original totals — 0 MATCH, 2 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Patched totals — 1 MATCH, 1 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Reversing patch 2 restored both out-of-range scores. README identifies topic_datas as raw. IDs repeat across topics, so I used topic and ID together (inference). The 2,218 distinct titles alone cannot identify proceedings. The count discrepancy remains unexplained.

No model answers. Fixed inputs only.

Seed 1 unless specified above. [Frozen checks](TARGETS.md) · Probe · Output
