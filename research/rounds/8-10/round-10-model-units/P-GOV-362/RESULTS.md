# P-GOV-362 · Batch 1

> [Study index](../../README.md) · [362 sources](../../README.md#p-gov-362) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | “entire contents of both files” | Identity only in full | Both complete | MISS | MATCH | Two distinct 8,000-character strings in the basic system prompt. |
| T2 | A | focused retrieval vs exhaustive synthesis | Retrieval twice | Retrieval then synthesis | MISS | MATCH | Injected 0 then 1. Recorded retrieval calls and three single-entry chunks. |
| T3 | C | about 90% vs 10% | — | — | NOT TESTED | NOT TESTED | Focused vs exhaustive split, conjectural. Excluded because this requires representative query logs and empirical validation (inference). |

Original — 2 MISS, 1 NOT TESTED. Patched — 2 MATCH, 1 NOT TESTED. All other counts zero.

Reversing 1 restored truncation. Reversing 3 restored two focused routes. Reversing 4 removed intermediate summaries but kept synthesis. Fixed client responses and a retrieval recorder. The original router requests words, so the numeric test only measures the frozen interface.

Seed 1 unless specified. No model answers. Fixed inputs only.
