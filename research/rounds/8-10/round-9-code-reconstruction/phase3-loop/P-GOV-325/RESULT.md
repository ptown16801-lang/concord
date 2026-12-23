# P-GOV-325

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 325](../../../README.md#p-gov-325) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Synthetic response parser, draft and ranking failures, Schulze aggregation. No provider calls. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | not a defect | README explicitly describes prompt substitute |
| 2 | not a defect | README discloses full rankings |
| 3 | fixed | Initial attempt even with zero retries, invalid draft rejected. Check — test.py:13–15. |
| 4 | fixed | Downloaded the four README datasets and read five records per file in runs/lead2.txt. The preprocessing notebook ran on 1,000 comparisons. |
| 5 | fixed | Corrected path exists locally |
| 6 | blocked | Withdrew timeout forwarding and the seed warning. The released client ignores both arguments. Provider behavior remains unverified. |
| 7 | fixed | Missing citizen converted to excluded mock. Check — test.py:17. |
| 8 | fixed | All mock rankings rejected. Check — test.py:19–21. |
| 9 | fixed | Synthetic positional ballots now live only in machine_test.py. Both mock mediation tests fail without the fixture. Production ranking has no mock switch. |
| 10 | fixed | Repair analysis imports pointing at a nonexistent package See runs/second3.txt |
| 11 | fixed | Use DataFrame.map for pandas 3 compatibility See runs/second3.txt |

Original fine-tuned models from authors and historical endpoint access for replication. Sizes unknown.
Apply 9.patch before 10 and 11. The released Google SDK emits an end-of-support warning. No Google service used.

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second3.txt`. Stubs used — fixed draft and ranking clients. Both example_aistudio and habermas_machine_data_preprocessing notebooks now run beyond the first mock checks. The four official GCS Parquet files are local. The first 1,000 candidate rows yielded 828 rows across 33 groups after preprocessing.

Project checks — original 83 pass plus analysis import error. Patched 83 and 26 pass. See runs/tests-*.log. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 17 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Five citizens ranked two alternative childcare drafts twice. The first winner focused on leave and workable hours, the revised winner on publicly financed leave and access. The published demonstration deliberately substitutes the historical winner before critique. Preprocessing returned 1000 rows. This exercises the two stages of Fig. 1.

| id | status | evidence |
|---|---|---|
| 12 | fixed | Unseeded candidate shuffling changed otherwise repeated jury prompts (0–3.log). Supply seed 23 and two candidates to stabilize prompt identity. Initial larger-run prompts are included. |

## Correction, 2026-12-18

Moved patch 6 to patches/not-applied/. Mock rankings do not establish provider timeout or seed behavior.

Reversal and reapplication checks in runs/ — fix-9.log.
