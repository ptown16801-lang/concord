# P-GOV-350 — printed material

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 350](../../../README.md#p-gov-350) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.
Local reconstruction only.  See runs/lead.txt for assertions and output. Each patch applies in numeric order with patch -p0 from this folder. Source and line references are in expected.md and the phase 1 table. All model responses and private records are synthetic. Added policies, choices of constants and tie rules are (inference). Fixed means the named mechanism on the fixture only. No paper result replicated.

| id | status | evidence and limits |
|---|---|---|
| 1 | blocked | Top 25 per synthetic speaker retain offsets. True identities absent. |
| 2 | blocked | Ordered whitespace chunks and multilabel checks only. Actual tokenizer and learned taxonomy absent. |
| 3 | not a defect | HTML 3219, 3223 and 3245 mark the times and instruction red. Markdown lost colour. Kept the local ablation as a transcription aid. |
| 4 | blocked | No adapters, held-out data or training/evaluation bundle. |

DCAppeals, Albemarle and Waipā meeting turns, speaker links, tagging and model training artifacts for comparison.
## Reduced run (historical)

The source is a Markdown transcription with no supplied project entry point or test suite. No original application could start. The second pass runs `timeout 135 bash second.sh` from this unit, entering patched/ and executing pipeline.py. It imports the full local mechanics module and writes and rereads runs/pipeline.json. See runs/pipeline.log. This extends the first pass's isolated checks with a connected reconstruction (inference).

Speaker ranking through chunking and a paired clock comparison. Simulated inputs or decisions include turns, whitespace tokens, topic labels and generated utterances. The gap table still limits what can be inferred about the authors' actual experiment.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 2 distinct prompts.  See runs/live/answers.jsonl, try*.log and result.json.

Only the time-aware turn supplied the time and agenda marker. Both short budget utterances were chunked. The original speaker data and learned tags remain unavailable.

Small printed-code reconstruction (inference). Roles, context or response constraints were supplied locally where needed. See expected.md for paper references. Only result.json counts as live output. Imported mechanics also print their fixed self-checks. No Llama 2 or replication claim.

No live-only failure observed in this scope.

## Correction, 2026-12-18

Retained partial patches for 1, 2, 4. Isolated reconstruction or demonstration only. No released experiment is changed.
