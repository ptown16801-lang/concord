# P-GOV-352 — printed material

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 352](../../../README.md#p-gov-352) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.
Local reconstruction only.  See runs/lead.txt for assertions and output. Each patch applies in numeric order with patch -p0 from this folder. Source and line references are in expected.md and the phase 1 table. All model responses and private records are synthetic. Added policies, choices of constants and tie rules are (inference). Fixed means the named mechanism on the fixture only. No paper result replicated.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Two simultaneous submissions per round, capacity guard, 30-round price, quantity, share and profit histories plus reloaded notes over 32 rounds. Firm 2 costs inferred. |
| 2 | blocked | All four indicator types tested with illustrative thresholds. Calibration missing. |
| 3 | blocked | Only active to warning specified. |
| 4 | blocked | Local digest only. No canonical bytes or semantic hash policy. |
| 5 | fixed | Repeated warning writes once across file reopens. Single writer only, penalty reconciliation unavailable. |
| 6 | blocked | Printed example unchanged. With costs 40 and 50, displayed prices 40 and 55 imply 0 + 100. Eq. 2 with beta 2 gives 70 and 77.5 and profits 900 + 550. Unit slope gives the displayed prices. Neither gives 900 + 700. Earlier patch withdrawn from ORDER.txt. |

Resolved Oracle graph, threshold settings, timing, digests and profit histories to reconcile enforcement.
## Reduced run (historical)

The source is a Markdown transcription with no supplied project entry point or test suite. No original application could start. The second pass runs `timeout 135 bash second.sh` from this unit, entering patched/ and executing pipeline.py. It imports the full local mechanics module and writes and rereads runs/pipeline.json. See runs/pipeline.log. This extends the first pass's isolated checks with a connected reconstruction (inference).

Simultaneous 32-round trace, signal windows and deduplicated warning journal. Simulated inputs or decisions include quantity responses, thresholds and warning policy. The gap table still limits what can be inferred about the authors' actual experiment.

## Live-answer run

live_driver.py rebuilds the old arithmetic example from withdrawn patch 6 in memory. The replay shows the saved answers still run. It does not test the corrected code. Codex gpt-6.3-astra, medium effort, answered 6 distinct prompts.  See runs/live/answers.jsonl, try*.log and result.json.

Three rounds reloaded strategy notes, beginning at 18/23 and 21/17. Signals one and two fired in the final window. Both notes and totals were readable. Both roles used the printed costs, unlike the previous assumed second cost schedule. No calibration claim.

Small printed-code reconstruction (inference). Roles, context or response constraints were supplied locally where needed. See expected.md for paper references. Only result.json counts as live output. Imported mechanics also print their fixed self-checks. No Llama 2 or replication claim.

| id | status | evidence |
|---|---|---|
| 7 | fixed | Additional regression probe on the first answer. Reversing JSON member order swapped product quantities (order.log). Select by name. retest.log preserves 18/23. The original live answers themselves parsed. |

## Correction, 2026-12-18

live_driver.py recreates the old illustrative prompt in memory for exact replay only. Its arithmetic is not evidence about the paper.

Removed from the working tree and order: 6. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Retained partial patches for 2, 3, 4. Isolated reconstruction or demonstration only. No released experiment is changed.
