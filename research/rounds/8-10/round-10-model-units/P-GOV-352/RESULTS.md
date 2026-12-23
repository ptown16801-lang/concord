# P-GOV-352 · Batch 3

> [Study index](../../README.md) · [352 sources](../../README.md#p-gov-352) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | two firms, two commodities, no institutional rewriting | No mechanics module | [10,5] and [11,5] unchanged | BLOCKED | MATCH | Both submissions preceded the warning in one round. Settlement retained both vectors. |
| T2 | C | tier 3.1 → 1.8, severe 50% → 5.6% | — | — | NOT TESTED | NOT TESTED | Institutional vs baseline, 90 runs per condition. Excluded because this requires six model pairings and full trajectories (inference). |

Original — BLOCKED 1, MATCH 0, MISS 0, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 1, MISS 0, REDUCED 0, NOT TESTED 1.

Reversing 7 preserves the trace. Reversing 5 next removes the notice writer. The check covers the reconstructed warning path only.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
