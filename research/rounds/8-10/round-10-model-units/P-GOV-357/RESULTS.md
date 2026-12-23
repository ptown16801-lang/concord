# P-GOV-357 · Batch 3

> [Study index](../../README.md) · [357 sources](../../README.md#p-gov-357) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 50 × 50, 20 initial agents at 50 energy, stop on extinction | 50×50, 20 at 50, entered step 2 | 50×50, 20 at 50, stopped at step 1 | MISS | MATCH | Initialized the grid and cleared the runner population on update one. Tested the runner stop block. |
| T2 | A | five samples | 0.4 full, 0.25 incomplete | 0.4 full, −1 incomplete | MISS | MATCH | Used 0,0,0,1,1 and its four-value prefix. −1 excludes the short group. |
| T3 | C | “emergence of cooperative norms” | — | — | NOT TESTED | NOT TESTED | Persistent artifacts and social organization. Excluded because this requires long ecological histories and analyst (inference). |

Original — BLOCKED 0, MATCH 0, MISS 2, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 2, MISS 0, REDUCED 0, NOT TESTED 1.

Reversing 2 restored countdown 20 and entry into step two. Reversing 6 alone restored the four-value average. Each reversal preserved the other fix.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
