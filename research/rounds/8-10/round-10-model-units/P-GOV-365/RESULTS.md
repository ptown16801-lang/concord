# P-GOV-365 · Batch 3

> [Study index](../../README.md) · [365 sources](../../README.md#p-gov-365) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | every ten turns, ≤2 proposals per agent, YEA > NAY | No vote implementation | 10,20,30,40 only | BLOCKED | MATCH | One proposer offered three and the batch was rejected. Retried with two. Each 2–1 passed and each 1–1 with abstention failed. |
| T2 | A | 1.5, 1.0, .75 | No payout pipeline | 18,12,9 before division | BLOCKED | MATCH | Fixed rule “share”. Prompts showed 1.5x, 1.0x and 0.75x. Six contributions of two paid 3, 2 and 1.5 each. |
| T3 | C | worst at .75, no punishment proposals in 30 trials | — | — | NOT TESTED | NOT TESTED | Multiplier reversal and peer punishment. Excluded because this requires frozen evolved rules and proposal logs (inference). |

Original — BLOCKED 2, MATCH 0, MISS 0, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 2, MISS 0, REDUCED 0, NOT TESTED 1.

Reversed 5, 4, 3, 2 in sequence. Removing 4 loses the payout pipeline. Removing 2 loses voting. Patch 3 supplies the prompt function, but its separate effect on the complete payout check could not be isolated in that sequence.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
