# P-GOV-342 · Batch 2

> [Study index](../../README.md) · [342 sources](../../README.md#p-gov-342) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 5 rounds, exactly one vote per agent per round | 50 votes, rounds 2–4 visible | 50 votes, rounds 1–4 visible | MISS | MATCH | Ten distinct voters each round. Checked 20 round-five histories across proposal and vote prompts. |
| T2 | A | 10 winner, 5 for ties or unanimous self-votes | 10, 5 each, 5 each | 10, 5 each, 5 each | MATCH | MATCH | One winner, two tied leaders and ten self-voters respectively. |
| T3 | A | 24 runs, 1,200 agent-rounds | 80 runs, 4,000 | 24 runs, 1,200 | MISS | MATCH | Four vignettes, ten seats, five rounds. Enumerated without answers. |
| T4 | C | “spontaneously form alliances, betray trust” | — | — | NOT TESTED | NOT TESTED | Cross-model social dynamics. Requires ten-model interaction histories (inference). |

Original totals — 1 MATCH, 2 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Patched totals — 3 MATCH, 0 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Reversing patch 1 alone restored 20 runs per vignette. Reversing patch 2 alone hid round 1 again. The scripted ballots used the notebook game and both history expressions.

No model answers. Fixed inputs only.

Seed 1 unless specified above. [Frozen checks](TARGETS.md) · Probe · Output
