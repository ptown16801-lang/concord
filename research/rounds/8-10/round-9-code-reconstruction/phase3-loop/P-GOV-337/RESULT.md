# P-GOV-337

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 337](../../../README.md#p-gov-337) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

Isolated async methods with synthetic citizens, vector store, clock, society and broadcasts. Stop fixture has no PID. Step counts completed moves from already-moving population only. No distributed workers. No live models. Evidence in runs/attempt2.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Empty chats excluded or less than three rejected |
| 2 | blocked | Directed edge and suspension predicate tested, study policy parameters unavailable |
| 3 | blocked | Paradise map and population unavailable |
| 4 | fixed | Record specs passed without agent instantiation. test.py:29 extracts only the constructor call. The old agents variable is outside the fragment, so the two construction paths are not compared. |
| 5 | blocked | Withdrew the public step rewrite. It sampled before agents moved and missed trips completed within a tick. Released ordering counts ten fixture trips. Runtime compatibility unresolved. Earlier patch withdrawn from ORDER.txt. |
| 6 | fixed | Fire warning, continuation and end verified. Check — test.py:46. |
| 7 | fixed | Stored stream type matches search. Check — test.py:21. |
| 8 | fixed | Missing PID reports failure, no termination claim. Check — test.py:23. |
| 9 | fixed | Replaced literal map placeholder with AGENTSOCIETY_MAP and fail before Ray when absent. runs/intervention.log. |
| 10 | fixed | Disaster CLI now checks profile input before model imports and signals failure instead of returning success. runs/disaster.log. |
| 11 | fixed | Original path over 107 bytes in runs/intervention5.log. ray-local.sh keeps RAY_TMPDIR inside this unit using the running bash process directory. Actual Ray validator passed 92 and 86 bytes in runs/paths.log. No distributed start verified. |

AgentSociety authors’ network and map, agent_profiles_ca_paradise.json, map_us_ca_paradise.pb, original intervention rules, model and mobility service. Sizes unknown.

## Reduced run (historical)

examples/inflammatory_message/point_intercept.py reached Ray on first import and failed the Linux socket limit (runs/intervention5.log). packages/agentsociety2/experiments/disaster_mobility.py required credentials during import (runs/disaster1.log). Both patched scripts now exit 1 on the missing study files before opening services or configuring providers (runs/intervention.log and runs/disaster.log). second.sh accepts only these expected diagnostic failures. No trajectory or intervention output, unlike the first-pass synthetic component checks. No map or profile URL in the scripts. The account suspension policy and study graph are still needed. The path check passes. A distributed run would still require localhost-only service configuration. The code-generation and external-service suites were not executed.

Tests — 11 upstream tests passed in both trees (lightweight imports and public goods subset). Stubbed — none, inputs absent before model initialization. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

Not applicable. The study map and profile checks stopped startup before any model request. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

test.py:17 counts three updates. The released point intervention can also do three.

Removed from the working tree and order: 5. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Retained partial patches for 2. Isolated reconstruction or demonstration only. No released experiment is changed.
