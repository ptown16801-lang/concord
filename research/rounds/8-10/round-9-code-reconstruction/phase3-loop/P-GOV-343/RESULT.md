# P-GOV-343 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 343](../../../README.md#p-gov-343) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Five separate single-agent seeds and five debate seeds, shared labels, mean initial score zero (runs/mean.log). Fixed responses cannot establish variability. |
| 2 | not a defect | Empty parse dropped as demonstrated, paper does not specify tie policy. |
| 3 | fixed | Initial centralized evaluation now selects 2 against first response 1. |
| 4 | blocked | GSM8K main test split available. Historical Qwen generations and other task assets absent. |
| 5 | fixed | Two persona keys now yield two labels. Strict initial zip. |
| 6 | fixed | Synthetic metric selects highest and handles all zero. |
| 7 | fixed | Independent rounds yield 1 then 0. |
| 9 | fixed | Fixed answers now enter through fixture_runner.py only. Historical single and three-seat controls use the same answer. Earlier patch withdrawn from ORDER.txt. |
| 10 | fixed | Missing output folder raised FileNotFoundError (runs/debate2.log). Create before writing history and round scores. |
| 8 | fixed | Synthetic split loads both rows at zero and one at requested size one. |

| 11 | fixed | Missing datasets import stopped the loader (runs/gsm-first.log). Read the official cached Parquet test split directly. runs/gsm-0.log. |

## Reduced run (historical)

src/main.py runs the genuine seeded arithmetic generator, evaluator, round loop and history writer. runs/debate.log reports accuracy 0 for the fixed answer and history under patched/out. Previously extracted functions. Five seeds each for single and three agents produce ten GSM8K histories. baseline.py verifies the labels, agent counts and three round entries for both records. Historical outputs remain unavailable.

Tests — No released tests. Stubbed — fixed arithmetic model. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

3 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. One GSM8K question with three agents and two debate rounds scored 120 correctly in all three evaluations, versus zero accuracy for the fixed answer. The three seats received identical prompts per round. This exercises aggregation without independent answers. No parsing failure. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

Identical fixed replies cannot discriminate debate from voting.

Removed from the working tree and order: 9. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
