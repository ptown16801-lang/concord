# P-GOV-339 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 339](../../../README.md#p-gov-339) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | After eleven invalid judge replies the task stops instead of recording four. No partial tally. This is a local failure policy (inference). Check — verify.py:21–22. |
| 2 | fixed | Missing explanation and score 12 discarded before atomic append. Check — verify.py:24. |
| 3 | fixed | Formula preset rejects 20/3 and accepts 6.67. Fraction interpretation also plausible (inference). Check — verify.py:28. |
| 4 | fixed | Both runner branches write same explanation key with synthetic task outputs. Check — verify.py:50–53. |
| 5 | fixed | Empty batch yields no writes, two populated runs write summaries. Skip path checks summary existence. Interrupted summary writes still need manual validation. Check — verify.py:45–46. |
| 6 | fixed | No Python imports reference aclpubcheck. Same pin downloaded over HTTPS (INSTALL-LOG.txt), listed separately in publication.txt. Runner completes without publication tooling. |
| 8 | fixed | CPU stand-in moved to entry.py and agent3.py. No fixture branch in config.py. Earlier patch withdrawn from ORDER.txt. |
| 7 | blocked | Restored more than 50% in both instructions per paper. Inclusive score boundary remains different. No policy chosen. Earlier patch withdrawn from ORDER.txt. |

| 9 | fixed | Serial execution moved to replay adapter. Production evaluator retains its pool. Earlier patch withdrawn from ORDER.txt. |

## Reduced run (historical)

The real runner/task_runner.py runs on the smallest released task file with synthetic resolution and judge clients. Real voting and output checks found the summary and detail files (runs/task.log) retained under runs/task-results. Earlier isolated score checks only. The GPU environment and publication checker were not installed.

Tests — No released tests. Stubbed — model and evaluation clients. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

Before lookup, agent3.py changes “more than 50%” back to “at least 50%”. The replay shows the saved answers still run. It does not test the corrected code. 6 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. One historical budget resolution was replayed. The saved output holds party scores 6 and 5 with weights 0.7 and 0.3, giving 5.699999999999999 (5.7): simple majority passed and two thirds failed (runs/live/results/policon_logs/2/development/simple_majority/gpt-fixture.json). It was produced with the earlier inclusive wording. Five answers used by the final one-item run. One extra resolution was answered during initial discovery before reducing the dataset. Results in runs/live/results. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

agent3.py restores the old inclusive wording solely for the saved answers. The corrected prompt has no matching answer set.

Removed from the working tree and order: 7, 8, 9. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
