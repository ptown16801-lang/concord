# P-GOV-344 · Batch 1

> [Study index](../../README.md) · [344 sources](../../README.md#p-gov-344) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 5% of equity, 50 trades per asset per day | Blocks 5.01%, 51 and next day | Blocks 5.01% only, warns on 51 only | MISS | MATCH | Both runners allow 5% and trade 50. Equity 10,000. |
| T2 | C | 33 of 42 trades | — | — | NOT TESTED | NOT TESTED | Simulation 2 blocks. Excluded because this requires generated trade stream (inference). |

Original — 1 MISS, 1 NOT TESTED. Patched — 1 MATCH, 1 NOT TESTED. All other counts zero.

Reversing patch 3 blocked trade 51. Reversing 4 warned on the next day. Both runners tested through the blocking decision.

Seed 1 unless specified. No model answers. Fixed inputs only.
