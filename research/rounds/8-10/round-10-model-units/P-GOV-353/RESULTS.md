# P-GOV-353 · Batch 3

> [Study index](../../README.md) · [353 sources](../../README.md#p-gov-353) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | up to 25 history messages and one tool call | 26 passed, two actions forwarded | 26 passed, two actions forwarded | MISS | MISS | One turn. The history limit already fails. Actual tool execution beyond this boundary is unknown. |
| T2 | A | 0.6 | 0.6 | 0.6 | MATCH | MATCH | Two of six survivors, both production inputs 1, zero conflicts. |
| T3 | C | 0, .249, .332, .556 ± .008 (N=10 for evolved) | — | — | NOT TESTED | NOT TESTED | Stability from adversarial through evolved. Excluded because this requires optimizer and original environment (inference). |

Original — BLOCKED 0, MATCH 1, MISS 1, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 1, MISS 1, REDUCED 0, NOT TESTED 1.

No decision changed. Both tests use the printed code. The execution hook records inputs only.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
