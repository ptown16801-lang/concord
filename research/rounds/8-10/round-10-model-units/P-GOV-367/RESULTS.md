# P-GOV-367 · Batch 3

> [Study index](../../README.md) · [367 sources](../../README.md#p-gov-367) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | five stages, current dialogue plus cross-stage summaries | 5 stages, both summaries | 5 stages, both summaries | MATCH | MATCH | One exchange per stage using court logging and response methods. Both summaries reached judgement. The judgement prompt used summaries only. Also checked the native stage sequence with its longer scripted dialogue. |
| T2 | A | Kimi-Fact | No direct method | One judge call containing FACTS alone | BLOCKED | MATCH | Checked after the hearing so any leaked history or verdict would be visible. |
| T3 | C | 5.11 vs 5.19 | — | — | NOT TESTED | NOT TESTED | Kimi fact vs simulation totals. Excluded because this requires Kimi and 100-case test set (inference). |

Original — BLOCKED 1, MATCH 1, MISS 0, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 2, MISS 0, REDUCED 0, NOT TESTED 1.

Reversing 3 removed the direct call. Reversing 5 restored the extra retrieval calls without changing either score. Fixed marker replies tested context transfer without legal judgement or a model.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
