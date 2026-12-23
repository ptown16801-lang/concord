# P-GOV-196 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 196](../../../README.md#p-gov-196) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 196-1 | blocked | Released rosters differ. Restored each until the historical assignment is established. Earlier patch withdrawn from ORDER.txt. |
| 196-2 | blocked | Name and trait omission works. Table 4 and Appendix A3 supply profiles and Farsi names. Replacement arms remain unimplemented. |
| 196-3 | blocked | Withdrew shortened CEO cue. Section 5.2.3 specifies Michael, cycling, coffee, blue shirts and an optional green neighbour sentence after the office count. Earlier patch withdrawn from ORDER.txt. |
| 196-4 | blocked | Appendix A3 supplies ABC, ACB and CAB. Removed the colour swap and bundled temperature control. Block permutations remain unimplemented. Earlier patch withdrawn from ORDER.txt. |
| 196-5 | fixed | Malformed colours now stop the notebook instead of defaulting to blue. No checkpoint or retry. This is a local failure policy (inference). |
| 196-6 | fixed | Last injected provider exception propagated. |
| 196-7 | fixed | Repeated initialization yields two distinct output directories. |
| 196-8 | blocked | Historical GPT access unavailable. |
| 196-9 | fixed | Third notebook silently chose blue on malformed input (runs/worker-first.txt). Worker now rejects malformed and amber, raises last simulated error. Fixed retry newline in all three. See runs/lead.txt. Apply last. |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second.txt`. Stubs used — fixed green OpenAI response. The full tutorial notebook now runs 20 workers through two days and plotting. Agent Choices per Day.csv contains 20 rows with zero blue choices after initialization on each day. The first check exercised one worker.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Before lookup, third.py adds back one space before “You work in an office”. The replay shows the saved answers still run. It does not test the corrected code. Codex gpt-6.3-astra, medium effort, answered 2 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Same green outcome for two workers over two days. Both responses mentioned the previous green majority, consistent with the observation loop on pp. 8–10. The same input reuses its answer. No new failure.

## Correction, 2026-12-18

Historical replay restores one extra space left by the old disabled CEO switch.

Removed from the working tree and order: 196-1, 196-3, 196-4. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Retained partial patches for 196-2. Optional omission only. Original profiles are retained.
