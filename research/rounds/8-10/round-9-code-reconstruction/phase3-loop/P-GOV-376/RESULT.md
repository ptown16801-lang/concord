# P-GOV-376 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 376](../../../README.md#p-gov-376) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 376-1 | blocked | AwardBox adds one to bike pot and preserves two for matching riders and one otherwise. Java arithmetic probe only. Unity unavailable. |
| 376-2 | blocked | No historical invalid-vote fallback rule |
| 376-3 | blocked | Need confirmed scope across bikes |
| 376-4 | blocked | Edited resignation before retries, needs Unity |
| 376-5 | blocked | Added fallback event, needs log replay |
| 376-6 | blocked | Edited tally comparers, needs runtime |
| 376-7 | blocked | Preserved leanings around reset, needs runtime |
| 376-8 | blocked | Reused parsed offer, needs runtime |
| 376-9 | blocked | Added quit checks after awaits, needs runtime |
| 376-10 | blocked | Need original before and after rule snapshots |
| 376-11 | blocked | Missing weights and forty session logs |

| 376-12 | blocked | Unity 6000.3.17f1 unavailable. Editor requires activation before compilation or EditMode tests. runs/cli.log. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-376. Completion — no. Substitution — none. Unity batch editor startup attempted for both trees. Both exit 127. Two bundled editor test files identified in ZIP.

runs/cli.log records actual Unity -batchmode attempts and the fallback static verification. The editor requires license activation, so no editor install or runtime claim. No attempt to replace the physics or scene loader.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

Not applicable. The unavailable Unity editor prevented script execution. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

Retained partial patches for 376-1, 376-4, 376-5, 376-6, 376-7, 376-8, 376-9. Explicit rule or runtime safeguards only. No Unity verification.

Reversal and reapplication checks in runs/ — fix-376-1.log.
