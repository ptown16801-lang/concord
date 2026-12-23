# P-GOV-326

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 326](../../../README.md#p-gov-326) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Offline tally with strict profile admission and explicit partial-profile override per phase 2 update. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Added consult.py with the public MMLU split, three synthetic ranked ballots, peer review by a selected dictator and scoring on five items. See runs/consult.json. Historical ballots remain unknown. |
| 2 | fixed | Malformed and empty profiles excluded. Check — test.py:6–7. |
| 3 | fixed | Preserves CAB order, enforces length and explicit exception |
| 4 | fixed | Single select dispatched and validated |

GEDI author benchmark pipeline, study ballots and model access (paper pp.5–7, sizes unknown).

## End-to-end run

Run `timeout 180 bash second.sh` in this unit. See `runs/second.txt`. Stubs used — none. The real election demonstration now runs alongside the earlier profile checks. See runs/showcase-*.txt for tallies including Nashville at 3 under ranked pairs.

Project checks — showcase_examples.py runs in both trees. No separate suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.
The released showcase uses no stubs. A separate new consultation driver uses fixed model replies and calls the actual cdm on public data. Its prompt and voter-selection policy are reconstructions (inference). No historical scores reproduced.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 4 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Three agents ranked B first with differing lower choices. After seeing two peers the dictator retained BCDA. Plurality and consultation both selected B correctly on one real algebra item (runs/live/consult.json). The two-stage driver is reconstructed, as in the fixed test, now with an explicit JSON ballot request. No new failure.
