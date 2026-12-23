# P-GOV-342 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 342](../../../README.md#p-gov-342) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Six-run preset read. |
| 2 | fixed | Fifth prompt includes all four score records and associated votes. |
| 3 | blocked | Restored released temperature default. Paper specifies common settings without a numeric temperature. Earlier patch withdrawn from ORDER.txt. |
| 4 | blocked | The published result files include random fallback votes. The exact marker occurs 253 times in nomiclaw_heterogeneous and 198 in nomiclaw_homogeneous (451 occurrences). The notebook chooses randomly and scores the vote (original/nomiclaw_simulation.ipynb:123–124,161–169). The data disagree with the exclusion statement (paper HTML:1156). Later analysis filters and intended votes are unknown. Withdrew the patch that dropped whole rounds. |
| 5 | fixed | Both GEE grouping expressions now combine vignette and run. Each expression yields 24 clusters from four vignettes × six runs on synthetic columns. |

## Reduced run (historical)

The complete simulation notebook code cell runs as __main__ with real LangChain conversation memory. All four vignettes × six runs × five rounds saved under runs/results.json. See runs/game.log. Fixed ballots give agent_1 ten points per round. The earlier checks isolated voting. Historical temperature and actual choices remain unknown.

Tests — No released tests. Stubbed — Ollama.invoke. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

8 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. Two agents played two rounds on AI music. Self-votes yielded 5 each, then both backed agent_1, ending 15 to 5. The fixed fixture always voted for agent_1. See runs/live/results.json. History, vote and scoring worked. No repair needed. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

Removed from the working tree and order: 3, 4. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
