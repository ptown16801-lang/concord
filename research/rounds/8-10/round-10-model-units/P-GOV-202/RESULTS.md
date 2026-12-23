# P-GOV-202 · Batch 1

> [Study index](../../README.md) · [202 sources](../../README.md#p-gov-202) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 1 | 0, .96, 1 | 0, .96, 1 | MATCH | MATCH | 25, 49 and 50 of 50. Only 50 qualifies. |
| T2 | B | “an increasing function of m” | k chosen 10/10 vs 0/10 | k chosen 10/10 vs 0/10 | MATCH | MATCH | Exploratory. 39 vs 10 k supporters among 49 peers. |
| T3 | A | 10 per agent on average | 500 | 500 | MATCH | MATCH | Single-agent calls with unchanged focal vote. |
| T4 | C | “Some models always fully coordinate, while the others never do so” | — | — | NOT TESTED | NOT TESTED | Final coordination across five models. Excluded because this requires 20 trajectories per model (inference). |

Original — 3 MATCH, 1 NOT TESTED. Patched — 3 MATCH, 1 NOT TESTED. All other counts zero.

Direct simulation with T=.2 and the source 10N budget. The original top-level caller omits T. The schedule check supplies it explicitly. Paired seeds 1–10. The prompt and part of the parser were visible during source inspection before answering. I chose the majority from each list. The temperature is recorded input, not a control on this worker. No decision changed.

Seed 1 unless specified. Codex gpt-6.3-astra, medium, answered all B prompts. Both trees replayed the same answers by prompt hash. A uses fixtures or the recorded ballots.
