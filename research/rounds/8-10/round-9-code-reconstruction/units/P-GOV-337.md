# P-GOV-337: AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society / AgentSociety 2: An Integrated Research Environment for Executable Social Science

> [Study index](../../README.md) · [337 sources](../../README.md#p-gov-337) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-337 [source record](../../README.md#p-gov-337) (historical locator `ARXIV-2502.08691__AgentSociety.pdf`), GOV-370 [source record](../../README.md#p-gov-337) (historical locator `ARXIV-2607.11895__AgentSociety_2.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-337) (historical locator `GOV-337-GOV-370__AgentSociety`) at `a4882a712a579ffb07f85f8d41748061d023460b`. Kind: repository. Code citations are relative to this directory.

Registered HTML used for GOV-370 scenario text: [source record](../../README.md#p-gov-337) (historical locator `ARXIV-2607.11895.html`).

## What the paper says the code does

GOV-337 §7.3 describes seeding inflammatory messages, suspending accounts and removing connections (study source

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Seed can be empty | GOV-337 §7.3 selected seed nodes | examples/inflammatory_message/point_intercept.py:45–55 loops over `chat_history.keys()` for three sampled citizens before run at lines 90–98. | bug | oversight (inference) | Choose valid recipients from the graph, initialize missing conversations, save sampled IDs and assert delivered count. | high |
| 2 | Interventions not explicit | GOV-337 §7.3 account suspension and edge removal | examples/inflammatory_message/point_intercept.py:87–108 and examples/inflammatory_message/edge_intercept.py:87–107 specify `update_chat_histories`, run and gather but no matching intervention policy in workflow. | undocumented step | cannot tell (inference) | Configure an explicit classifier and separate node and edge rules. Record threshold crossings and verify blocked sends. | medium |
| 3 | Map and profiles missing | GOV-337 §7.3 and GOV-370 §7.7 population inputs | examples/inflammatory_message/edge_intercept.py:76 has `<MAP-FILE-PATH>`. packages/agentsociety2/experiments/disaster_mobility.py:56–67,138–142 expects agent_profiles_ca_paradise.json and map_us_ca_paradise.pb, absent here. | missing file or data | cannot tell (inference) | Supply matching authorized map/profile files and check home and work locations against map. | high |
| 4 | Agent construction incompatible | GOV-370 §7.7 PersonAgent | packages/agentsociety2/experiments/disaster_mobility.py:118–124,155 uses `PersonAgent(**args)`. packages/agentsociety2/agentsociety2/agent/person.py:53 inherits packages/agentsociety2/agentsociety2/agent/base/agent.py:312 no-argument constructor. | bug | oversight (inference) | Build society specifications directly from id, profile and config, moving intention flag into supported configuration. | high |
| 5 | Invalid stepping path | GOV-370 §7.7 simulated trajectories | packages/agentsociety2/experiments/disaster_mobility.py:191–195 loops over `society._agents`. packages/agentsociety2/agentsociety2/society/society.py:109,163–165,551–566 uses specifications and batches. | bug | oversight (inference) | Use society-managed steps and collect mobility through the environment. | high |
| 6 | Disaster mismatch | GOV-370 Fig. 30a wildfire | packages/agentsociety2/experiments/disaster_mobility.py:35–37,139,173–189 combines Paradise map and wildfire comments with `寒潮` cold-wave messages. | bug | oversight (inference) | Bind each disaster to its own map, timed announcements and evaluation series. | high |
| 7 | Stream query excludes newly indexed events | GOV-337 Fig. 8 and study source| packages/agentsociety/agentsociety/memory/memory.py:349–359 adds topic/day/time but search at 448–466 requires `"type": "stream"`. packages/agentsociety/agentsociety/vectorstore/vectorstore.py:84–100,171–195 copies tags and requires exact matches. | bug | oversight (inference) | Add type=stream on write, rebuild affected index from verified source records and check one tagged event can be retrieved. | high |
| 8 | Stop reports success without evidence | GOV-370 §7.7 experiment management context, operational issue only | packages/agentsociety2/agentsociety2/skills/experiment/runner.py:111–144 returns `"success": True` even without PID or on signal failure. | bug | oversight (inference) | Distinguish missing PID, failed signal, pending exit and confirmed exit. | high |

## What running it would need

Keep versions separate. packages/agentsociety/pyproject.toml:17–43 specifies Python ≥3.11, openai and Ray. packages/agentsociety2/pyproject.toml:10–105 specifies 3.11–3.13 and options including Ray and openai. Obtain missing packages from PyPI, maps, profiles, reference mobility and configured model endpoint with AGENTSOCIETY_LLM_API_KEY (README.md:140). Activity and classifier usage determine calls.

## What could run offline without model calls

(inference) The isolated invalid-secret test in packages/agentsociety2/tests/test_cache_integrity.py:13–34 uses pytest temporary files and a mocked pickle loader to check rejection before deserialization. Confirm import behavior first.

## Can it be made to work the way the paper describes?

Partly (inference). Each generation needs its own experiment configuration. The supplied v2 disaster driver needs both interface and treatment repairs.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. The GOV-370 PDF emitted syntax errors during text reading, so the corresponding HTML was used for the scenario. Other experiment families, inherited defaults, actual data and historical treatment settings are unverified.

## Earlier project work used

Round 2 notes and claims for GOV-337 and GOV-370, themes/comparison-table.md:39, memory A-evidence.md:37, F-20:132, FX-44–46 and FY-01 refine run planning. The first paper’s scale study (§6) does not specify a universal calls-per-tick rate for the successor. packages/agentsociety2/agentsociety2/agent/person.py:538–592 permits deterministic idle steps. Count reasoning events separately (inference). The earlier blanket Apache description is incorrect. README.md:193–195 and packages/agentsociety/agentsociety/commercial/README.md:3–5 explicitly require separate authorization for commercial-folder features. Whether a particular reproduction needs those features remains open.

Reading notes — `rounds/reading-round-2/notes/GOV-337.md`, `rounds/reading-round-2/notes/GOV-370.md`. [Unit source lines](../work/earlier-sources.md#p-gov-337) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 720–807,2240–2289 · D2 — 9,17,23,99,156 · D7 — 61 · D8 — 11,13,25,29,41,47,49,65 · D9 — 39,43,45 · D10 — 21,48,69,71,73,75,79,81,83,85,93–94,101 · D13 — 13,36,56 · D15 — 37,41,131,146 · D16 — 36,55,120,184,233 · D17 — 7,18,49,55,57,59,81,84 · D48 — 13,17–18,178,199,233,245,279,301,336,362,368,393–394 · D49 — 98–102 · D50 — 39–40,93

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
