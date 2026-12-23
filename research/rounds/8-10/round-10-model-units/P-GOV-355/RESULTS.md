# P-GOV-355 · Batch 3

> [Study index](../../README.md) · [355 sources](../../README.md#p-gov-355) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 148,335 agents, 1,044,201 posts, 3,156,286 comments | 149,574 / 1,044,455 / 3,161,324 | 149,574 / 1,044,455 / 3,161,324 | MISS | MISS | Agents, posts, comments. Metadata agreed with a full pass in batches of 1,024 IDs. |
| T2 | A | ten sources | No ranked manifest | No ranked manifest | BLOCKED | BLOCKED | Only finished tables available. A merge routine cannot supply the actual input ranking. |
| T3 | C | “respond strongly to social rewards” | — | — | NOT TESTED | NOT TESTED | Incentives and norms. Excluded because this requires annotation models and longitudinal comparisons (inference). |

Original — BLOCKED 1, MATCH 0, MISS 1, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 1, MATCH 0, MISS 1, REDUCED 0, NOT TESTED 1.

No decision changed. Both audits read the same local tables in the unit environment. Snapshot fbb34f7eda1981b279361284aa2ba656b645765a comes from assets/dataset.json.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
