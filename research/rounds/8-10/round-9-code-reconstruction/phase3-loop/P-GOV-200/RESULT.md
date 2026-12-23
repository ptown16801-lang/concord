# P-GOV-200 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 200](../../../README.md#p-gov-200) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Driver issued 5000 and 10000 to synthetic recorder. |
| 2 | fixed | Twenty synthetic answers persisted and reloaded in a previously missing folder. |
| 3 | not a defect | Default config is a subset. No claim all treatments run by default. |
| 4 | fixed | Both response paths accept a valid third request. They now allow three tries instead of an unbounded loop. Each HTTP request has a 15-second timeout. A model loading reply consumes a try. At the hourly limit, after the existing 2.5-second pause, TimeoutError replaces the 450- or 900-second wait. Three unsuccessful tries also stop the run. Check — verify.py:33–41. |
| 5 | fixed | Corrupt checkpoint rejected by both loaders. Check — verify.py:20–21. |
| 6 | fixed | Decoder sees only generated Q after Q M prompt. Check — verify.py:48. |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second2.txt`. Stubs used — run_API.get_response returns Q. The runner bias path now writes both pickle files. Read back 10,000 individual answers and convergence in all four population records, extending the first recorder check.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 13 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Different choices. Both M and Q occurred in empty-memory probes. Four matching interactions in the final four-agent replay reached the configured threshold, consistent with the reward rule on p. 3. An earlier six-interaction run included disagreement (10.log).

| id | status | evidence |
|---|---|---|
| 7 | fixed | Replacing get_response directly put whole replies into the history, visible in pending #3. Inject at query instead to exercise the real option decoder. Limit individual probes to four. See 15.log. |

## Correction, 2026-12-18

Reversal and reapplication checks in runs/ — fix-4.log.
