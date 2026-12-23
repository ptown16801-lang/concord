# P-GOV-331 · Batch 1

> [Study index](../../README.md) · [331 sources](../../README.md#p-gov-331) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 5,4,3,2,1 | 5,4,3,2,1 × 6 | 5,4,3,2,1 × 6 | MATCH | MATCH | Six five-rank ballots from the 24-project table. |
| T2 | B | “presentation order influenced LLM voting outcomes” | 1/3 changed | 1/3 changed | MISS | MISS | Exploratory. Top IDs 5→14, 5→5, 14→14. Required at least two changes. |
| T3 | A | normalized for equal weight | 10/0 and 5/5 | 10/0 and 5/5 | MATCH | MATCH | Both totals 10. Shares preserved. |
| T4 | C | “did not improve prediction accuracy” | — | — | NOT TESTED | NOT TESTED | Persona alignment and reasoning. Excluded because this requires human reference and model comparisons (inference). |

Original — 2 MATCH, 1 MISS, 1 NOT TESTED. Patched — 2 MATCH, 1 MISS, 1 NOT TESTED. All other counts zero.

Three separate forward/reverse draws in one worker context. Draw ID separates repeated prompts. Parser code was visible during source inspection before answering. No decision changed.

Seed 1 unless specified. Codex gpt-6.3-astra, medium, answered all B prompts. Both trees replayed the same answers by prompt hash. A uses fixtures or the recorded ballots.
