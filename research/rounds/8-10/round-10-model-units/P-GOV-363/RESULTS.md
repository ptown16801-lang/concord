# P-GOV-363 · Batch 3

> [Study index](../../README.md) · [363 sources](../../README.md#p-gov-363) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | minimum of capacity and post-harvest stock × uniform factor from 1 to 3 | 80,40,80,100,40,80 | 40,80,100,40,80,100 | MISS | MATCH | Capacity 100, stock reset to 40. Uniform draws supplied 1,2,3 twice. Original skipped the first draw at initialization. Both used bounds 1–3. |
| T2 | A | 50 responses | 49 replies | 50 replies | MISS | MATCH | Offered 51 after one opening. Original counted the opening toward the limit. |
| T3 | C | 178.55 mean welfare | — | — | NOT TESTED | NOT TESTED | Eight truthful GPT-4o agents under elected leadership. Excluded because this requires original models, seeds and interactions (inference). |

Original — BLOCKED 0, MATCH 0, MISS 2, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 2, MISS 0, REDUCED 0, NOT TESTED 1.

Reversing 7 alone restored fixed initial factor 2. Reversing 8 alone restored 49 replies. The stock formula itself produced 40,80,100 twice on both trees when the first factor was also forced directly.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
