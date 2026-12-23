# P-GOV-373 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 373](../../../README.md#p-gov-373) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check3.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. Local MiniLM only, no behavioral replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 373-1 | fixed | Default count 43. Historical sample unavailable |
| 373-2 | fixed | Flat manager sees latest worker output without injected old history |
| 373-3 | fixed | Fixed flat sequence and explicit critic approval tested with adversarial heading and negation. Check — check.py:21–24,34 (the injected Critic heading would skip Critic, and the old critic lacks the approval flag). |
| 373-4 | fixed | Count each worker plus manager (inference). Flat nine nodes and hierarchical boundary 15 |
| 373-5 | blocked | logger.py drops returned model metadata. Capture can be implemented offline. Historical provider IDs cannot be reconstructed from configured labels. |
| 373-6 | blocked | Restored resume and seed handling. Pair identity on resume remains unchecked. Earlier patch withdrawn from ORDER.txt. |
| 373-7 | blocked | Need historical endpoint pins |
| 373-8 | blocked | Need result tree and judge scores for paired statistics |
| 373-9 | blocked | All 52 listings contain title and description. Appendix K gives variant rules. evaluate.py:257 uses listing text but lacks the validated variant inventory and recall calculation. |

Both released graph builders compile and run to FINISH with synthetic worker and manager responses. LangGraph scheduling and message merging are real. Tool execution and provider wrappers were replaced.

| 373-10 | fixed | Obsolete messages_modifier failed both graph builds in runs/cli.log. Updated to prompt in installed LangGraph. |
| 373-11 | fixed | Evaluation rejected explicit synthetic clients without credentials in runs/cli2.log. A test-client marker now permits them. Both scores 3 in runs/cli3.log are synthetic. |
| 373-12 | fixed | The tokenizers 1.0.0 API failed on encode (runs/local1.log). Moving the adapter also broke its relative asset path (runs/lead-failed2.txt), corrected to unit root. 0.22.2 with CPU ONNX ran the named model, 45 specifications and 540 reviews, two distinct queries and both retrieval tools (runs/local2.log). |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-373. Partial scope. Substitution — four worker chat responses, manager and judge clients. ingest.py and run_experiment.py --n 1 --seed 42, both architectures, actual Chroma index and scoring. No released tests located.

runs/cli3.log and patched/results/experiments record two eval JSONs plus summary JSON and markdown. Ingest uses the local product dataset and reuses its completed index. Earlier harness replaced worker nodes and omitted evaluation. All named model assignments are labels only.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

Initial judge fixtures returned plain text to JSON judges, triggering retries. The corrected client returns the score and qualitative analysis on its first response in runs/final.log. Both real reporting paths finished with zero retries.
The second index uses real local all-MiniLM-L6-v2, replacing the initial constant vectors. See runs/local2.log. Queries use the live local index. Chat actions are still fixed and the direct tool calls are separate from decisions.

## Live-answer run

Flat reached nine steps, hierarchy reached thirteen after repeating writer and critic.

The hierarchical critic identified missing display dimensions, the writer corrected them and the critic approved. The run counted two repeated worker visits. Both architectures produced evaluations. Research and claim verification used the real local MiniLM index through request.py (evidence.log and claims.txt), manually invoked when answering. No model tool selection is inferred. Labelled provider identities, quoted costs, token counts, latency and independent judges in the generated tables are invalid for replay. Codex supplied all roles, including multiple judge prompts and fallback requests. The measured routing difference follows the scripted routing in expected.md. No new parsing failure.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 45. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Correction, 2026-12-18

Scripted manager and worker turns. Nine and thirteen steps reflect supplied responses. No architecture comparison.

Removed from the working tree and order: 373-6. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

The correction replay used synthetic vectors. The MiniLM description above concerns the earlier run only. See ../../fix-2026-12-18/VERIFY.txt.
