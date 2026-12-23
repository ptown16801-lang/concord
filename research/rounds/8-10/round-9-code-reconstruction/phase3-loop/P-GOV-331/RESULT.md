# P-GOV-331

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 331](../../../README.md#p-gov-331) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

Synthetic single voter, two-stage ballot and actual parsers. No key or API module loaded. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Relative path resolves from script directory |
| 2 | fixed | dotenv dependency installed |
| 3 | fixed | Label derives from provider, local model explicitly unknown |
| 4 | fixed | Four formats by five temperatures configured and parsed |
| 5 | fixed | Invalid selection count now stops the voter loop. This is a local failure policy (inference). |
| 6 | fixed | Invalid IDs, duplicates, zero totals or invalid ranks can stop the run. Positive totals above ten are still normalized. This is a local failure policy (inference). |
| 7 | fixed | Reversed results agree with ballots |
| 8 | fixed | Exposed PB_VOTERS for a small run without changing the default. Three voters across four formats and five temperatures. |

Private study prompts and archived GPT-4 or local Llama deployment for behavioral comparison. Size unknown.

## End-to-end run

entry.py dispatches the real scripts/pb_voting_basic.py main script under a temporary output directory. Twenty JSON and CSV pairs parsed and checked with 24 rows per tally. See runs/ballots.json and voting.log. Previously only isolated parsers ran. First harness grouped by filename and lost temperatures. Now keyed by full relative path.

Tests — No released tests. Stubbed — llm.chat_request. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 5 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

One voter favored West cultural projects. Totals across each of five temperatures were 5 approvals, 5 selections, 10 points and 15 Borda units (runs/live/ballots.json), consistent with p. 4. Temperature is outside the exact text key, so this cannot establish temperature effects. No new failure.

## Correction, 2026-12-18

The active persona prompt at scripts/pb_voting_basic.py:174 says 50,000 CHF. The paper and the commented prompt at line 167 say 60,000. The historical treatment is unknown.
