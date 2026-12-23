# P-GOV-327

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 327](../../../README.md#p-gov-327) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Separate two-sample synthetic renderings and a minimal three-rule reconstruction. No MALLM, real data, provider or model. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Five unchanged templates render to runs/synthetic-configs with two synthetic records. No study inputs instantiated. |
| 2 | blocked | PyPI MALLM 1.0.5 runs. Exact study revision and equivalence of all historical rules remain unknown. |
| 3 | blocked | Study data and scoring inputs missing |
| 4 | fixed | Synthetic output paths separated by template, dataset and model. |
| 5 | fixed | Synthetic visibility defaults to two and preserves ten where specified. |
| 6 | fixed | Defer unused Judge scorer import for offline runs See runs/second8.txt |
| 7 | fixed | Create missing scheduler output parents before writing See runs/second8.txt |

Authors’ MALLM revision, evaluation scripts, dataset subset IDs for six tasks and model weights per paper pp.4,9. Sizes unknown.

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second8.txt`. Stubs used — fixed chat and embeddings, unused context and tensor imports shimmed. batch.py runs mallm.scripts.batch_mallm.main with experiment1 reduced to one synthetic question, three agents and two turns. Verified nonempty baseline and majority_consensus JSON under patched/tmp*/results. The run completes with the discussion decision flag false. This exercises real MALLM scheduling beyond configuration checks. Context retrieval and scoring are excluded.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 10 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

A baseline and three participants solved the new planet question. The discussion converged on B, Venus. Agreement and extraction were requested separately. Majority consensus and baseline both wrote JSON (pp. 3–5). Embeddings and optional context imports remain simulated.

| id | status | evidence |
|---|---|---|
| 8 | fixed | Missing-answer SystemExit in a worker left the batch waiting (0.log). Flush and terminate replay with status 75 immediately after saving a request. |

## Correction, 2026-12-18

The generated files are synthetic. Table 3 study counts do not apply to them.

Retained partial patches for 2. Isolated reconstruction or demonstration only. No released experiment is changed.

Reversal and reapplication checks in runs/ — fix-1.log, fix-4.log, fix-5.log.
