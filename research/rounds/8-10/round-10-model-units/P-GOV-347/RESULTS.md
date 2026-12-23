# P-GOV-347 · Batch 2

> [Study index](../../README.md) · [347 sources](../../README.md#p-gov-347) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | “strict JSON output contract” mapping to valid action | 0/3 valid, malformed rejected | 3/3 valid, malformed rejected | MISS | MATCH | Motion, proceeding and authority tokens are valid. The printed examples omit required reasoning. |
| T2 | C | 10.92 ± 2.558 and 10.38 ± 2.650 SE, 60 each | — | — | NOT TESTED | NOT TESTED | LLM composite under permissive and strict judges. Requires GPT-4o and missing judge engine (inference). |

Original totals — 0 MATCH, 1 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Patched totals — 1 MATCH, 0 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

The original is an excerpt. The probe checked the printed contract directly with JSON decoding. Patch 2 adds reasoning fields and a validator. Reversing both edits restored the three failures. Malformed JSON failed at decoding in each case.

No model answers. Fixed inputs only.

Seed 1 unless specified above. [Frozen checks](TARGETS.md) · Probe · Output
