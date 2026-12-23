# P-GOV-329 · Batch 1

> [Study index](../../README.md) · [329 sources](../../README.md#p-gov-329) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 0.995 | 1.010101… | 0.995 | MISS | MATCH | One hour old divided by current, oldest first. |
| T2 | A | all one | 0.5, 3, 2 | 1, 1, 1 | MISS | MATCH | Recency, relevance, importance including default multipliers. |
| T3 | C | “autonomously spread invitations” | — | — | NOT TESTED | NOT TESTED | Party diffusion and believability ablation. Excluded because this requires two-day world, embeddings and human judgments (inference). |

Original — 2 MISS, 1 NOT TESTED. Patched — 2 MATCH, 1 NOT TESTED. All other counts zero.

Reversing patch 5 restored the original ratio. Reversing 6 restored the original coefficients. Each left the other result unchanged.

Seed 1 unless specified. No model answers. Fixed inputs only.
