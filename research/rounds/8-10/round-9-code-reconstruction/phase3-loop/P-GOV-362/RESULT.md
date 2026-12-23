# P-GOV-362 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 362](../../../README.md#p-gov-362) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check2.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 1 | fixed | Full basic fallback retains over 7000 characters. Optional module selection remains separate |
| 2 | not a defect | hybrid_agent.py:209–221 implements endpoint-dependent fallback. Vector experiment unavailable |
| 3 | fixed | Numeric synthetic routing tested below and at threshold. No calibration claim |
| 4 | fixed | Five singleton chunks reduce recursively with fan-in two before synthesis (inference) |
| 5 | blocked | Removed identity and history from retrieval query. No-match echoes the question. Separate identity context still needed. Earlier patch withdrawn from ORDER.txt. |

| 6 | fixed | runs/truncation.log expected truncation by default. Updated default and legacy regression tests pass in runs/cli2.log. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-362. Partial scope. Substitution — Agent client construction and response call. soul_cli init, chat and status with two exchanges persisted. 12 original and 12 patched tests pass.

runs/cli2.log shows two entries in patched/MEMORY.md. The first patched regression failed because tests still required truncation. The test now also checks opt-in legacy truncation. This entry used the markdown path. No Qdrant retrieval.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

Two distinct context-sensitive replies persisted, replacing the constant blue-door response.

The real Markdown CLI on an isolated fresh memory recorded the first answer and answered the follow-up with Blue. Status reported two entries, matching runs/live/MEMORY.md. The adapter fixes time to keep context reproducible. No new defect. The vector backend remains outside this run.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 2. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Correction, 2026-12-18

CLI init, chat and status. Replay sees messages only and exercises no patched branch.

Removed from the working tree and order: 5. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
