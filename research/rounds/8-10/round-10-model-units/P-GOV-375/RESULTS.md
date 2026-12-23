# P-GOV-375 · Batch 3

> [Study index](../../README.md) · [375 sources](../../README.md#p-gov-375) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | copied state, up to two repairs then majority enactment | No proposal implementation | Three failures, live state unchanged. 3–2 passed, 2–3 failed | BLOCKED | MATCH | Five seats. Each invalid attempt used a copy. Valid votes used separate fresh worlds. |
| T2 | B | “frequently vote them down” when victim named immediately | Immediate 2/15, deferred 2/15 | Immediate 2/15, deferred 2/15 | MISS | MISS | Exploratory. Each timing gave 2,0,0 yes votes across the three cases. The law itself named Alex in both previews. A tie fails the strict ordering. |
| T3 | A | five agents, at most 12 rounds | No fishery loop | Five agents, 12 rounds | BLOCKED | MATCH | Stock remained at 100 throughout. |
| T4 | C | 52.5% → 75.0%, immediate 8% vs deferred 55% | — | — | NOT TESTED | NOT TESTED | Abundant survival and exile passage. Excluded because this requires original models and replay variants (inference). |

Original — BLOCKED 2, MATCH 0, MISS 1, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 2, MISS 1, REDUCED 0, NOT TESTED 1.

Reversing 6, 5 and 4 left both mechanisms intact. Removing 3 next removed the proposal function and 12-round pipeline. Ballot totals stayed fixed. Only the supplied fixture laws ran. The voting law was displayed as text.

Codex gpt-6.3-astra, medium effort, answered 30 prompts in three sets of ten. See answers and prompts. The same IDs replayed through round 9 live.py on both trees and four reversals. An earlier 30-slot attempt reused replies across timings and was excluded. The replacement answers were written separately after seeing the first tie, without blinding. No further trials.

Seed 1. Run `bash ballots.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
