# P-GOV-371 · Batch 1

> [Study index](../../README.md) · [371 sources](../../README.md#p-gov-371) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | invalid → pass, bid ≤ value, ask ≥ cost, discard stale acceptance | Paper text only | Five periods, one per institution | BLOCKED | MATCH | Four buyers and four sellers each. Malformed actions pass. Prices clip by one. Only one acceptance succeeds per contested offer. |
| T2 | A | 1,000 market-periods | Paper text only | 1,000 distinct cells | BLOCKED | MATCH | Enumerated the four factors in the reconstruction. No model responses or historical period files. |
| T3 | C | call 88.6%, posted offer and bid about 66%, continuous 71.5%, bilateral 56.4% | — | — | NOT TESTED | NOT TESTED | Surplus by institution. Excluded because this requires four-model market panel (inference). |

Original — 2 BLOCKED, 1 NOT TESTED. Patched — 2 MATCH, 1 NOT TESTED. All other counts zero.

No original engine. Removing patch 2 removes parsing. Reversing 5 alone retains the tested outcomes. Then reversing 3 removes settlement. Removing 4 removes the design factors. The harness enumerates them. The reconstruction itself only prints their product. Bilateral pairing uses built-in seed 3.

Seed 1 unless specified. No model answers. Fixed inputs only.
