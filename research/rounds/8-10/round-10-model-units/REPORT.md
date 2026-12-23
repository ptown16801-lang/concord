# Round 10 · Model-dependent units · Report, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

40 units had targets frozen at `bf1ae73` (`TARGETS-SUMMARY.md`: 68 A, 8 B, 40 C). 35 units were run in three batches, one Codex worker at a time (gpt-6.3-astra, medium effort, stand-in answerer or fixed inputs, no hosted model, no downloads). 5 units were skipped on purpose as not worth running: P-GOV-335, 346, 350, 356, 361.

| Batch | Units | Results | Check | Commit |
|---|---:|---|---|---|
| 1 | 10 (RUN) | `REPORT-T4-1.md` | `CHECK-T4-1.md` | `50300f6`, `330fa46` |
| 2 | 13 (RUN PARTLY) | `REPORT-T4-2.md` | `CHECK-T4-2.md` | `56ed0ef` |
| 3 | 12 (RUN PARTLY) | `REPORT-T4-3.md` | `CHECK-T4-3.md` | `ae8145a` |

## What the results say
- Patched code (round 9) matches the paper's stated design on every class A row in 9 of 10 units of batch 1, 7 of 13 of batch 2 and 7 of 12 of batch 3. The original code misses or is blocked on many rows the patches repair (for example P-GOV-329, 333, 344, 357, 363).
- Where patched code still misses: P-GOV-331 (exploratory order comparison), 203, 330, 338, 339, 348, 353, 355, 375 (exploratory row); P-GOV-196, 327, 373 stay reduced or blocked for missing data.
- All 40 class C headline claims are NOT TESTED. A pass shows the code does what the paper says about its design, not that any finding replicates.
- Round 9 disagreement left open: P-GOV-203 month 6 voucher amount (`CHECK-T4-2.md`).

## Limits
Medium effort where low was planned; parser code was visible, so exploratory comparisons are not blind; I reran 2 units per batch and did not re-read the papers for result values.

## Not done
