# P-GOV-357 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 357](../../../README.md#p-gov-357) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check2.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 1 | blocked | Restored lifespan distribution. The paper does not establish the proposed 80–100 interval. Earlier patch withdrawn from ORDER.txt. |
| 2 | fixed | Core preset terminates on first empty step |
| 3 | blocked | Restored original RNG sequence. Paper describes random execution but the appropriate shuffle stage is unresolved. Earlier patch withdrawn from ORDER.txt. |
| 4 | blocked | Restored configured memory limit. The 150 prompt and 250 hard limit need separate controls. Earlier patch withdrawn from ORDER.txt. |
| 5 | blocked | Need author's stable artifact identity and rename collision policy |
| 6 | fixed | Four answers rejected with sentinel, five averaged. Check — check.py:30. |

| 7 | fixed | runs/mcp.log shows MCP 2.3 removed FastMCP. Both manifests constrain MCP below 2. Version 1.30.0 passes the upstream suite. |
| 8 | fixed | Original callback server attempted all interfaces and was blocked in runs/all-original.log. TERRALINGUA_CALLBACK_HOST set to 127.0.0.1 permits local tests in runs/final-patched.log. |
| 9 | fixed | Four persona tests failed on stale StubWorld. Bound real BaseWorld.agent_identity_settled with no mechanics. Assertions unchanged. runs/final-patched.log passes. |
| 10 | not a defect | Withdrawn round 9 change. Removed the single-action workaround with the extra shuffle that caused it. Earlier patch withdrawn from ORDER.txt. |
| 11 | fixed | Live harness assumed a mandatory model argument. The execution trace showed failed calls even though checkpointing succeeded. Accept the actual client signatures and verify action receipts. |
| 12 | fixed | Repeated initialization changed persona traits in the first pending prompts. Explicit seed 71 and seeded host generators now reproduce two non-default action receipts. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-357. Completion — yes. Substitution — AgentClient sync and async replies. Real terralingua paper_core CLI, two agents moving in place for two steps, environment and checkpoints saved. Original 964 passed and 4 failed, patched 968 passed with 20 warnings.

runs/cli4.log verifies env_state.pkl and checkpoint_latest.pkl for a fresh simulation. A fixed openai/fixture model label bypasses discovery, no endpoints used. Earlier function tests are repeated in runs/recheck.log. Full suites run from source using longtests.sh (runs/all-original.log and final-patched.log). Initial setup failures resolved by installing declared zstandard, cdlib, pyhocon, project version metadata and the public cl100k_base tokenizer cache, then allowing loopback only. The model client returns four stay actions. The run does not reach long-term novelty analysis.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

third.py rebuilds the old lifespan draw in memory by setting the upper bound to the base lifespan. The replay shows the saved answers still run. It does not test the corrected code. Two beings moved up and down instead of staying still.

The one-step replay saved the environment and checkpoint. Both action receipts show executed moves without defaults. The first adapter assumed a required model argument when callers only supplied messages. It now accepts either form. Random initialization changed exact prompts, so third.py uses the published seed option plus Python and NumPy seeds. Five answers include three earlier worlds. Neither issue involved parsing model output.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 5. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Correction, 2026-12-18

third.py scopes the old lifespan draw to historical replay. Earlier suite counts predate withdrawal.

Removed from the working tree and order: 1, 10, 3, 4. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
