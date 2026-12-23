# P-GOV-333 · Batch 1

> [Study index](../../README.md) · [333 sources](../../README.md#p-gov-333) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | last t with stock > C, success at 12 | 12 true, 12 true | 11 false, 12 true | MISS | MATCH | Months 1–11 at 6, then 5 or 6. C=5. |
| T2 | C | 53.3 → 33.3 survival rate, 9.3 → 6.6 months | — | — | NOT TESTED | NOT TESTED | GPT-4o newcomer perturbation over five seeds. Excluded because this requires original model and scenarios (inference). |

Original — 1 MISS, 1 NOT TESTED. Patched — 1 MATCH, 1 NOT TESTED. All other counts zero.

Read the routine’s months and collapse values before plotting. Reversing patch 2 restored success at equality.

Seed 1 unless specified. No model answers. Fixed inputs only.
