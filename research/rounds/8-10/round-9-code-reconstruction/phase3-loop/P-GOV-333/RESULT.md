# P-GOV-333

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 333](../../../README.md#p-gov-333) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

Isolated survival and recency functions, perturbation assignment, actual memory save/reload on JSON lists. Last qualifying zero-based round plus one. Empty set treated as zero. No agents or plots. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Matched none and v3 preset added separately. Released none_and_no_obs and v3_nocom retained. This is a separate comparison preset. test.py:20–26 checks its settings. |
| 2 | fixed | Last stock above five mapped from zero-based round to elapsed month (inference). Twelve intact rounds give twelve. Missing data policy remains unverified. |
| 3 | not a defect | Unused future hooks. No call sites in simulation. Two rounds complete with discussion and reflection through the active code (inference on scope). |
| 4 | blocked | Appendix E Listing 15 provides the classifier prompt and taxonomy. Historical labels and scoring run remain unavailable. |
| 5 | fixed | Mid-run assignment preserves both values |
| 6 | fixed | Latest inserted scores highest |
| 7 | fixed | Reloaded event and chat preserve indexes, dimensions and time |
| 8 | fixed | Stale Vicuna test passed two arguments to zero-argument constructor. Test now requires nonempty template, runs/template1.log and runs/path-patched.log. |
| 9 | blocked | Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. |
| 10 | not a defect | W&B defaults to online mode. Documented debug=true bypasses the service and produces local outputs, runs/fish.log. |

The active configuration works on Python 3.12 using NumPy 1.26.4. Historical versions differ.

| 11 | fixed | A pending request triggered UnboundLocalError in finally in gen and select. Move logging and return after the catch for all three generation wrappers. Missing requests now stop with 75. |
| 12 | fixed | The agreement prompt explicitly allows N/A. The digit-only matcher warned and silently defaulted on that response. Accept N/A and record no agreement directly. No matcher error in the final run. |
| 13 | fixed | Tied timestamps reordered reflection evidence between replays. Use ordered deduplication. The two original orders for John and Kate remain in the answer audit trail. |

## Reduced run (historical)

Real simulation.main via entry.py with experiment=fish_baseline_concurrent, debug=true (disables W&B), llm.is_api=true and two rounds. The first attempt failed starting the tracker (runs/fish7.log). Corrected the fixture response to yes/no after runs/fish8.log. The final runs/fish.log checks two five-ton catches and a chat for each of five personas under simulation/results/fishing_v7.0. Includes real resource allocation, reflection and persisted nodes and embeddings. The first pass had no scenario run. Dialogue attribution and category agreement remain unevaluated.

Tests — Pathfinder original 1 failure and 5 model setup errors, patched 1 pass and same 5 setup errors. Stubbed — Pathfinder ModelAPI.request_api and embeddings. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

45 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. One fishing month with five agents yielded 49 tons versus 25 per fixed month. John suggested a ten-ton cap, but nobody explicitly accepted it. The discussion, summary, memories, ratings and reflections completed. Constant synthetic embeddings remain. No Llama checkpoint or model-object tests. The terminal month does not measure long-run survival. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Pathfinder tests with a substitute model

Run record. Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. The adapted CPU fixture ran six library tests per tree. 9 passed and 3 failed. The tag test has no content assertion and selection accepts either option. These counts do not test the study models.

## Correction, 2026-12-18

Reversal and reapplication checks in runs/ — fix-1.log, fix-2.log.
