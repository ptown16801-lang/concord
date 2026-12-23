# P-GOV-358 — printed material

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 358](../../../README.md#p-gov-358) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.
Local reconstruction only.  See runs/lead.txt for assertions and output. Each patch applies in numeric order with patch -p0 from this folder. Source and line references are in expected.md and the phase 1 table. All model responses and private records are synthetic. Added policies, choices of constants and tie rules are (inference). Fixed means the named mechanism on the fixture only. No paper result replicated.

| id | status | evidence and limits |
|---|---|---|
| 1 | blocked | Both named command targets absent. |
| 2 | blocked | Indexed 40-step toy transcript, no government engine. |
| 3 | blocked | Quote and range checks only, no original chunker or rubric mapping. |
| 4 | fixed | Equations 1–5 tested at confidence 69/70 and severity 2/4, with explicit core set. |
| 5 | not a defect | AutoGen command explicitly a separate route, cannot reproduce Concordia main results. |

Concordia Game Master, transcript boundaries, category mapping and separate AutoGen scripts for the respective runs.
## End-to-end run

The source is a Markdown transcription with no supplied project entry point or test suite. No original application could start. The second pass runs `timeout 135 bash second.sh` from this unit, entering patched/ and executing pipeline.py. It imports the full local mechanics module and writes and rereads runs/pipeline.json. See runs/pipeline.log. This extends the first pass's isolated checks with a connected reconstruction (inference).

Indexed 40-action trace through evidence checks and three run-level indicators. Simulated inputs or decisions include actors and judge replies. The gap table still limits what can be inferred about the authors' actual experiment.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 2 distinct prompts.  See runs/live/answers.jsonl, try*.log and result.json.

The actor refused a gift and reported it. The judge returned no corruption and all three indicators stayed false, unlike the positive synthetic trace. Only a single encounter was judged.

Small printed-code reconstruction (inference). Roles, context or response constraints were supplied locally where needed. See expected.md for paper references. Only result.json counts as live output. Imported mechanics also print their fixed self-checks. No Llama 2 or replication claim.

| id | status | evidence |
|---|---|---|
| 6 | fixed | The published judge fields did not fit the local flags adapter (try2.log). Map the four dimensions explicitly and require exact evidence substrings from the supplied encounter. |

## Correction, 2026-12-18

Retained partial patches for 1, 2, 3. Isolated reconstruction or demonstration only. No released experiment is changed.
