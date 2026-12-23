# P-GOV-363 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 363](../../../README.md#p-gov-363) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check1.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 1 | fixed | Constructor takes four required arguments in isolated test |
| 2 | fixed | Strict synthetic retrieve and store signatures accepted |
| 3 | fixed | Runner setting reaches persona flag in isolated test |
| 4 | fixed | Mock uniform receives upper bound 90 |
| 5 | blocked | Kept ten seeds per paper HTML:456. leaders.py:83–91 defines all eight settings. The batch launcher selects only balanced and none. Full grid not wired or verified. |
| 6 | blocked | Kept 16,384 as a local limit because paper HTML:456 specifies at least 16K output tokens. Endpoint support remains unverified. |
| 7 | fixed | First factor uses configured uniform range |
| 8 | fixed | Two opening messages allow 50 more. Early termination remains |
| 9 | blocked | Kept ten requested memories per paper HTML:3023. The phase and recency ranking remains unverified. |
| 10 | fixed | All zero candidate counts used to carry on with a random winner. Now they stop the run with ValueError. An empty candidate tally already raised at max(). This is a local failure policy (inference). |
| 11 | not a defect | Phase description does not require separate plan hooks (inference) |
| 12 | fixed | runs/check1.log. Actual allocation 3,2 recorded after requests 6,4 through the released proportional allocator |
| 13 | fixed | ABB counts one repeat for B |
| 14 | fixed | Missing JSON marked failed |
| 15 | fixed | Missing or out-of-range confidence fails, .25 accepted |

| 16 | fixed | runs/cli2.log exposed invalid reflection regex. Literal opening parenthesis now compiles in cli4.log. |
| 17 | fixed | gen/find defaults used to log SUCCESS. runs/fault.log records ERROR ValueError for both. Check — fault.py:4,14–15 (separate from check.sh, original models.py:164,259 logs SUCCESS). |
| 18 | blocked | Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. |
| 19 | fixed | Repeated Kate prompts differed in regeneration factor. An optional environment seed 42 now stabilizes the draw at 1.749080237694725. |
| 20 | fixed | Missing replies raised UnboundLocalError during trace logging, then leaked None via returns inside finally. Initialized trace variables and moved returns outside finally. Pending requests now propagate with exit 75. |
| 21 | fixed | Without reflection the calendar stayed at round zero and requested four new agendas. Stop after the requested single cycle before regeneration and reject nonadvancing schedules. HARVEST=1 now exits zero. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-363. Completion — yes. Substitution — Pathfinder chat backend and embedding model, W&B disabled. Hydra simulation.main, concurrent leadership election, conversation and one fishing round. See the corrected fixture diagnosis below.

Unlike isolated checks, launch.py runs the real driver and validates log_env.json under simulation/results. In runs/cli4.log eight agents each took two tons and left 84. Earlier synthetic responses caused invalid votes and next-speaker fallbacks, corrected in the client. Dependency deprecations remain. runs/fault.log separately injects ValueError into the real wrapper using a broken test backend and a trace recorder.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

60 unique prompts answered by Codex gpt-6.3-astra, medium effort, from the queued role instructions. No Llama inference or replication. The count includes earlier attempts with varying environment state. See runs/live/answers.jsonl and pending.jsonl, including four unused requests for another agenda. Repeated prompt text was matched exactly. Constant embedding vectors remain synthetic. The The released Pathfinder fixture still passes two extra arguments.

The full configuration stopped on Liam's rating of his planning memory at the answer cap (exit 75). SHORT=1 excludes reflection but still reaches the same question within discussion. During iterative collection warm.sh preloaded imports and forked isolated runs with 60-second alarms, then the standard script confirmed the stop. The paired observations agree.

`HARVEST=1 timeout 145 bash live.sh` completed the separate policy, election and harvest phases. Kate was elected. The eight agents collected 2, 6, 8, 6, 6, 5, 5 and 6 tons. This leaves 56, compared with 84 under uniform two-ton replies. The reduced run skips home regeneration. The longer run reached a two-speaker exchange on a five-ton future quota. The gap table records replay fixes 19–21. No complete six-cycle comparison.

## Pathfinder tests with a substitute model

Run record. Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. The adapted CPU fixture ran six library tests per tree. 8 passed and 4 failed. The tag test has no content assertion and selection accepts either option. These counts do not test the study models.

## Correction, 2026-12-18

check.py exercises selected expressions with stand-ins. The allocation test uses the real proportional allocator.

Retained partial patches for 5, 6, 9. Only stated numeric settings retained. Grid, serving support and phase ranking remain open.
