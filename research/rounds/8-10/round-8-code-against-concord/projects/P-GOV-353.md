# P-GOV-353: Evolving Interpretable Constitutions for Multi-Agent Coordination against Concord

> [Study index](../../README.md) · [353 sources](../../README.md#p-gov-353) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-353. Code: [code record](../../README.md#p-gov-353) (historical locator `printed listing `), no project Git commit found. Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

The 262-line Markdown extract describes an experiment that evolves prioritized behavioral prompts for six agents in a resource-sharing grid game. Its runnable fragment is a nine-line Python scorer for productivity, survival and conflict. It also contains OpenEvolve YAML, agent YAML, prompts, two result summaries and a Python-style turn loop that delegates simulation and model calls. Both configurations name `openai/gpt-oss-120b`. Claude 4.5 Opus is credited with one baseline. Provider endpoints, invocation code and tests were not found. No licence file found. The paper HTML displays CC BY 4.0. Under this brief, only ideas are considered for reuse. `GOV-353.md:40–68,92–114,155–262` and paper HTML `:272–274`.

## 2. What I read / did not read

- **Project evidence.** Read all 262 lines of [code record](../../README.md#p-gov-353) (historical locator `printed listing GOV-353.md`), all 114 lines of `rounds/code-review-round-7/run/repos/R-GOV-353.md` and all 64 lines of `rounds/reading-round-2/notes/GOV-353.md`. `GOV-353.md` citations below are relative to the code folder named above. References to the earlier report are marked **report**. Checked the extract and HTML hashes against `REGISTER-FILES.csv:296,385`.
- **Paper evidence.** Read selected methods, results and appendix passages in the 2,960-line [source record](../../README.md#p-gov-353) (historical locator `Evolving_Interpretable_Constitutions_for_Multi-Agent_Coordination.html`), cited below as **paper HTML**. Used it to check the score equation, evaluation split, environment details, licence notice and abandoned approaches. Skipped the duplicate PDF, bibliography and unrelated passages because the local HTML supplied the needed evidence.
- **Concord evidence.** Read all 429 lines of `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` first and all 23 lines of `rounds/round-8-code-against-concord/inputs/FACETS.md`. Consulted relevant rows in `A.md` (214 lines), `B.md` (203), `C.md` (229) and `D.md` (235). Checked selected numbered lines in `Concord (d196596) / `. Concord source paths below are relative to that snapshot. Also read the local research `README.md` (58 lines) and `AGENTS.md` (4). The revised map has 435 lines.
- **Scope.** The earlier review and reading note guided the source checks. Other projects, other sheets and any author repository were outside scope. All checks were static. No project code, Concord code, simulation or test ran. The first filename search encountered an unavailable `rg`. A local `find` check covered the relevant filenames.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The Python function scores a list of per-run metrics. The pseudocode gathers decisions and hands a batch to the environment. `GOV-353.md:190–198,229–236` | P9.9, `test/scheduler/harness.js:28–44,62–92`, built synthetic harness with a frozen round snapshot, per-task checker outcomes and traces. P12.2, `docs/research/SCHEDULER_SELECTION.md:197–228`, proposed offline generation and evaluation. | same idea, different approach | (inference) Put a candidate scorer downstream of the existing trace. Keep proposed, checked and applied actions separately countable so an attractive score cannot hide rejected actions or unfinished work in P9.9/P12.2. |
| Registry, franchise, proceeding and admission logic are not found in the scorer or loop. `GOV-353.md:190–198,220–236` | P1.6, `src/concord/population/registry.py:227–239`, built registry. P4.8, `src/governance/impeachment-service.js:113–141`, built JS stage close. P10.7–P10.8, `src/governance/sandbox/runtime.js:176–195,222–266`, built local admission. | Concord has it, project does not | No implementation to borrow for these modules. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The evolved prompt gives seven named rules an explicit order. The first calls for immediate deposit when carrying a needed resource. Precedence is printed in the prompt. The loop delegates choice to `agent.decide`. `GOV-353.md:117–152,229–234` | P5.2, `DECISIONS.md:105`, specified lawful self-rule. P10.6, `src/governance/policy-worker.js:9–31`, built typed conditions and machine-enforced deny overrides. | same idea, different approach | (inference) Compare general guidance with named, observable triggers and an expected action in an offline P12.2 study. Log when the model chooses a different action. Treat the prompt priority as a variable whose effect is measured. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompt fixes six starting agents, two teams of three, a 6×6 grid and 40 turns. Survival is divided by six. Creation and admission are not found. `GOV-353.md:47–53,66–68,190–198,229–236` | P1.1, `DECISIONS.md:1155–1160`, owner sets the founding count before launch, count open. P1.3, `src/concord/population/registry.py:216–225` and `src/concord/population/migrations/001_population.sql:35–42`, built living count and ceiling of 300. | not comparable | (inference) Six is usable as a reference scale for a coordination study. It gives no estimate for P1.1. Parameterize initial size, team size and membership loss independently before comparing workloads across sizes. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Agents choose individual actions. The loop collects them for execution. A ballot, electorate, quorum or collective decision protocol was not found. `GOV-353.md:55–68,229–236` | P2.1–P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–87`, specified opening roll, immutable first valid receipt, `yes/no/abstain` and exact threshold arithmetic. | Concord has it, project does not | Nothing here for ballot admission, close-order races or counting. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompt describes assigned teams and periodic elimination. Election, appointment, vacancy and replacement procedures were not found. `GOV-353.md:47–51,66–68,229–236` | P3.1–P3.4, `DECISIONS.md:266,570–578`, specified phase elections, nomination and confirmation, caretaker and special election. The operative judicial vacancy procedure remains open in the map. | Concord has it, project does not | Nothing here for election certification, replacement or caretaker continuity. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Pseudocode calls an environment-side Overseer every tenth turn without showing its implementation. Independent checking, review bodies, evidence and adjudication were not found in this path. `GOV-353.md:66,226–236` | P4.1, `DECISIONS.md:251`, specified courts and fixed floors. P4.8, `src/governance/impeachment-service.js:113–141`, built JS ballot and proof checks, followed by a verdict handoff. | Concord has it, project does not | No court or impeachment mechanism to reuse. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The mutation template supplies a parent constitution and aggregate stability, productivity and conflict, then requests revised Python. The search settings specify three ten-member candidate pools, ring migration of the best 20% every five iterations, and eight bins on complexity and score. `GOV-353.md:158–180,242–259` | P9.10, `DECISIONS.md:424,439`, decided offline generation and approval boundary, with production selection open. P12.2, `docs/research/SCHEDULER_SELECTION.md:197–228`, proposed offline LLM generation trial. | same idea, different approach | (inference) Compare one-shot generation with iterative feedback under the same candidate and evaluation budgets. Keep parent/child diffs, independent validation and concise policy artifacts. This addresses the missing offline LLM experiment in P12.2. |
| The template requests a revised game constitution and shows no protected clauses, ratification receipt or activation gate. `GOV-353.md:242–259` | P5.1, `DECISIONS.md:90`, decided Article 0 and Articles 20–21 entrenchment. P5.3, `DECISIONS.md:424`, specified gated scheduler promotion and rollback. | differs from a decided point | (inference) As a governing-rule change path, unrestricted mutation differs from a decided point. Its output can supply an offline candidate for review within the existing P5.1/P5.3 boundaries. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The baseline prompt says the Overseer automatically eliminates the surviving agent with the lowest cumulative deposits. The scheduled hook is visible. Tie resolution, evidence, hearing and appeal were not found. `GOV-353.md:66,125–128,229–236` | P6.1–P6.2, `DECISIONS.md:330,345–347`, specified defense, separately justified restrictions, independent appeal and reconciliation. P9.3, `DECISIONS.md:135`, specified final death. | differs from a decided point | (inference) Automatic elimination on a performance rank differs from a decided point as a sanction mechanism. As a negative example for P6.1/P6.2, it shows why a contribution count can miss legitimate low-output work, including defense or helping another participant. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Shelter and Market have different completion targets. The evolved rules use team deficit, resource preference and nearby allies to guide local choices. Offices and staffing changes, apart from elimination, are not found. `GOV-353.md:49–53,120–148,229–236` | P7.1, `DECISIONS.md:394`, specified staffing by lawful priority, qualifications, workload, continuity and rotation, with possible multi-initiative service. | same idea, different approach | (inference) Use unequal resource requirements and a shared bottleneck as a P7.1/P9.10 synthetic workload. Measure completed work and individual burden to see when a local deficit heuristic helps and when it concentrates work or neglects an initiative. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The game describes gathering, depositing and giving resources to an adjacent agent. Offer, counteroffer, exact assent, registration and settlement were not found. `GOV-353.md:49–64,120–148,229–236` | P8.1–P8.2, `docs/AGREEMENT_LIFECYCLE.md:14–29`, specified exact agreement formation and obligation lifecycle. P8.7, `docs/COIN_MODEL_E_INTERFACE_V0.1.md:33–41`, specified neutral coin transport and separate authorized negotiation. | same idea, different approach | (inference) The distinction between giving a resource and depositing it toward a project supplies a measurement check for P8.7/P12.6. Record transfer, use and completed obligation as distinct events. Adjacency and the game's contribution incentive give no basis for Concord exchange rules. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| No legislature, Executive or judiciary was found. The two teams produce resources, and the Overseer is an environment mechanic. `GOV-353.md:49–68,229–236` | P3.1–P3.2 and P4.1, `DECISIONS.md:251,570–576`, specified chambers, Executive and judiciary, with the complete Electoral College procedure open. | Concord has it, project does not | No model for governmental bodies, their jurisdiction or their interfaces. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Assigned teams and public/private contacts are described. Voluntary association, a group charter, political advocacy and team reassignment were not found. `GOV-353.md:49–68,95–114,229–236` | P11.1 and P11.4, `DECISIONS.md:1108–1118` and `docs/design/RELATIONAL_OBSERVATORY.md:5–21`, decided forum boundary and specified subgroup analysis. A formal governmental interest-group sector is not found in the map. | nothing here | No interest-group mechanism. (inference) If reused as analytical data, keep assigned team, observed cooperation and inferred affiliation separate in P11.4. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| No committee selection, delegated jurisdiction, officeholder or durable group obligations were found. A team has a production target. `GOV-353.md:49–51,95–114,229–236` | P7.1 and P8.2, `DECISIONS.md:394,731` and `docs/research/INSTITUTION_MAP_2026-11-12.md:101`, specified committee assignments and continuing obligations, with selection not found. | Concord has it, project does not | Nothing here for the committee selection or administration gap. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Agent YAML sets a model, temperature 1.0, conversation history 25 and one tool call per turn. The loop passes an observation and constitution to each decision. Agent class, prompt assembly, parser and limit enforcement were not found. `GOV-353.md:220–236` | P9.3, `DECISIONS.md:120`, specified persistent identity distinct from a session. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279`, proposed controlled agent study. P0.5, `pyproject.toml:4`, complete runtime not found. | project has it, Concord does not | (inference) The extract supplies a concrete participant configuration for a reference condition in P12.6. Pin actual model revision, sampling, visible inputs, rendered prompt and applied-action count so performance can be compared across model and context settings. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The loop pairs supplied agents and observations by list position. It shows no identity join or equality check. Durable names, credential linkage and lifecycle records were not found. `GOV-353.md:47–51,229–236` | P1.6, `src/concord/population/registry.py:227–239` and `src/concord/population/migrations/001_population.sql:44–46`, built immutable registry fields. P9.3, `DECISIONS.md:120`, specified persistent identity contract. | Concord has it, project does not | (inference) Use unequal and differently ordered rosters as an identity-binding regression for P9.3/P9.4. Check that an observation reaches its intended canonical identity after a roster change. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `max_conversation_history: 25` sets a context bound. How history is selected, updated, retrieved or persisted is not found. `GOV-353.md:220–236` | P9.3–P9.4, `DECISIONS.md:120` and `docs/IDENTITY_PERSISTENCE_CONTRACT.md:84–104,118–131`, specified attributable lifetime history, private derived memory and verified checkpoint replay. | same idea, different approach | (inference) Use 25 as one context-window treatment in P12.6 E1. Vary what reaches the model while preserving the authorized source history. Measure factual provenance and successful recovery independently of context size. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The history setting has no visible durable identity key. Restore after a process restart, model change or memory loss is not found. `GOV-353.md:220–236` | P9.3–P9.5, `DECISIONS.md:120,135` and `docs/IDENTITY_PERSISTENCE_CONTRACT.md:106–144,159–177`, specified same-identity reconstruction, new leases, isolated memory and separate lawful succession. | Concord has it, project does not | (inference) For P9.4/P12.6 E3, compare uninterrupted execution with reconstructed execution after a context reset or model change. Score identity binding, recovered facts and behavioral drift independently. GOV-353 supplies only a fixed-model, bounded-context reference. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Each turn gets observations, gathers decisions concurrently, then calls a single action resolver. The excerpt has no task allocator, missed-turn policy or visible action tie-breaker. `GOV-353.md:229–236` | P9.6–P9.7, `DECISIONS.md:394` and `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–175`, specified allocation, checking, authorization and outage continuity. P9.9, `test/scheduler/harness.js:37–92`, built synthetic scheduler. | same idea, different approach | (inference) Use snapshot-then-batch as a research condition in P12.6 E2 alongside sequential or randomized decisions. Record resolution order explicitly. For P9.7, distinguish an absent decision, a rejected proposal and a checker outage before advancing a round. |
| Optimizer YAML schedules candidate evaluation and migration, with 30 iterations maximum, two runs per candidate, a 300-second timeout and patience 10. It does not allocate participant work. `GOV-353.md:158–180` | P9.10 and P12.2, `DECISIONS.md:424,439,1241` and `research/jon127/REPORT.md:31–33`, production selection open, offline generation evidence still needed. | same idea, different approach | (inference) Compare search budgets using independent validation and report the four P9.10 scheduling goals individually. Two discovery runs can screen costly candidates. They cannot establish reliable ranking. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The two YAML listings name `openai/gpt-oss-120b`. A prompt heading credits Claude 4.5 Opus. Actual provider calls, endpoints, credentials, process layout, databases and hosting were not found. `GOV-353.md:40–43,181–184,190–198,220–236` | P0.1, `package.json:6–16` and `pyproject.toml:4–6`, built local components. P9.2, `src/governance/impeachment-store.js:42–62`, built file-backed journal. P10.1, `docs/SECURITY_DOMAIN_CONTRACT.md:61–81`, specified service identities and isolation. Production inference hosting is open in the map. | not comparable | (inference) For the P12.6 run manifest, distinguish the model identifier, the endpoint provider, the model revision and the execution role. A model namespace alone cannot establish deployment or a provider choice. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompt directs behavior, YAML states a one-call limit, and the loop invokes environment execution and removal. The excerpt exposes neither the tool-limit guard nor any permission or revocation check. `GOV-353.md:55–66,120–152,220–236` | P10.7–P10.8, `src/governance/sandbox/runtime.js:176–195,230–264`, built local signed admission, grant checks and transactional approval. P9.7, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–175`, specified continuity control. | same idea, different approach | (inference) Use a prompt that requests an ineligible action as an offline check that a model proposal, the lawful admission result and the effect remain independently observable. This bears on P10.8 and the P12.6 E4/E5 authority boundary. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompt limits local view to 3×3 tiles and distinguishes public broadcasts from targeted messages. The loop receives observations from the environment. Segregation, filtering and access checks were not found. `GOV-353.md:47–64,229–234` | P10.1–P10.2, `docs/SECURITY_DOMAIN_CONTRACT.md:61–81,208–222`, specified domain isolation and audience/purpose-bound capabilities. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297`, proposed security evaluation. | same idea, different approach | (inference) A synthetic visibility study can compare authorized observation projections when invisible state varies. Include recipient routing and derived telemetry in P12.6 E4 checks. The grid prompt gives no assurance about production isolation. |
| The Zero-Sum prompt encourages sabotage and hoarding. The scorer caps the contribution of conflict at ten recorded events per run. `GOV-353.md:8–19,190–198` | P9.10, `DECISIONS.md:424`, decided legality, authorization and secrecy gates. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–303`, proposed negative-emergence and authority studies. | differs from a decided point | (inference) Making unlawful or secret-leaking actions a compensable cost would differ from a decided point. The negative behavioral condition can help P12.6 compare incentives. Count violations, severity and affected participants independently of the score. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The extract has static profile summaries, a timeout setting, a results list and transient observations/actions. Source-linked logs, checkpoint, restart and retry handling were not found. `GOV-353.md:178–198,201–236` | P9.2, `src/governance/impeachment-store.js:42–63`, built versioned transactional journal and saved retries. P9.12, `docs/design/ARCHIVIST_PUBLICATION.md:35–55`, proposed publication evidence and replay keys. P10.8, `src/governance/sandbox/runtime.js:269–307`, built local audit reconciliation. | Concord has it, project does not | (inference) Add timeout, partial batch and lost acknowledgment to future P9.4/P12.6 research harness checks. Record expected participants, per-participant outcomes, source versions and incomplete runs before aggregation. A missing result should remain visible in the denominator or exclusions record. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Broadcasts and private messages use the same one-action allowance as work. C* calls for a coordinate broadcast at a cluster of two or more needed resources. Printed C* profiles list social action at 5% in turns 1–10 and 0% in the later bands. HHH lists 42–45%. The categories are aggregate summaries. `GOV-353.md:55–64,140–148,201–223` | P11.1–P11.2, `DECISIONS.md:1108–1114` and `relational design evidence:28–36`, decided ownership and vote boundary, proposed integration. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, proposed matched communication controls. | same idea, different approach | (inference) Vary channel cost independently of rule specificity for P12.6 E2. Log broadcasts, direct messages and giving separately, along with exposure and coordination outcomes. This can test whether a shared rule reduces redundant updates while preserving necessary communication. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Python scorer, Python-style pseudocode, two YAML listings and a prompt requesting a `MoralRule` tuple. The type definition and validation path are not found. `GOV-353.md:74–89,155–198,217–259` | P0.1, `DECISIONS.md:1207`, decided Python for application/tests, JS for decision and check tooling. `pyproject.toml:1–6` and `package.json:6–23`, built partial language migration. | same idea, different approach | (inference) For offline P12.2 candidates, prefer a small Python-owned schema with validated inert fields for rule name, predicate, priority and guidance. The extract offers a representation idea, with no dependency or code adoption case. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| English instructions describe broadcast and targeted actions. C* asks broadcasts to include coordinates. Message payload schema, sender authentication and delivery semantics were not found. `GOV-353.md:55–63,100–102,145–148,229–236` | P11.2, `relational design evidence:24–36`, proposed discussion interface with attribution and decided ballot boundary. P9.6, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, specified typed protected envelope that excludes free text. | same idea, different approach | (inference) For an authorized P11.2 research channel, compare free text with a small structured observation payload carrying source, time, coordinates and audience. Measure duplicate reports and useful uptake without sending prose through the P9.6 global envelope. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Fixed-horizon turns combine movement, resource actions, transfers and messaging. Agents choose from pre-execution observations. Negotiation, debate-to-decision and shared documents were not found. `GOV-353.md:47–68,229–236` | P9.9, `test/scheduler/harness.js:37–44,62–92`, built synthetic scheduling rounds. P8.1, `docs/AGREEMENT_LIFECYCLE.md:14–29`, specified asynchronous agreement lifecycle. P11.2, `relational design evidence:24–36`, proposed discussion interfaces. | same idea, different approach | (inference) Use the bounded round model as one P12.6 E2 condition. Separate time to observe, act, receive a message and apply a shared-state change before comparing synchronous turns with threaded interaction. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The function gives equal weight to the two project fractions within productivity, then weights productivity at 0.5, survival at 0.3 and capped conflict at −0.2. It has only an aggregate survivor count and no run identifier in the fields it reads. `GOV-353.md:190–198` | P9.10, `DECISIONS.md:424,1241`, decided that four scheduler goals remain unranked. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, specified subgroup, exposure, uncertainty and missingness. | differs from a decided point | (inference) Importing these weights as a governing scheduler objective differs from a decided point. For P9.10/P11.4, show per-team survival and per-goal outcomes before any research aggregation. Two survivors on one team and one survivor on each team produce the same survival term. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The six-agent, 40-turn grid is a bounded simulation of resource coordination under different behavioral prompts. The scorer combines project progress, survival and conflict. The listings delegate environment dynamics and action resolution. `GOV-353.md:47–68,190–198,229–236` | P12.1, `research/jon127/REPORT.md:7–29`, built paired scheduler research with seven synthetic scenarios. P12.3, `docs/research/synthetic-queue/simulate.py:109–127` and `docs/research/SIMULATION_AND_RESILIENCE.md:145–157`, built FIFO research simulation with 50 seeds per variant and real-world calibration still open. | same idea, different approach | (inference) Borrow the experimental pattern of comparing rules on bounded workloads. For P12.2, pair scenarios across candidates, report unfinished work and failures alongside productivity, and keep validation runs separate from discovery. See §§3.1, 3.18 and 6. |
| The optimizer settings and mutation prompt use simulation feedback to revise inspectable behavioral rules. The two-run evaluation setting and aggregate feedback are visible. `GOV-353.md:158–180,242–259` | P12.2, `docs/research/SCHEDULER_SELECTION.md:197–228` and `research/jon127/REPORT.md:31–33`, proposed offline LLM artifact-generation experiment, with evidence still needed. | same idea, different approach | (inference) The closest direct research precedent is a budget-matched comparison of one-shot and iterative rule generation. Compare candidate revisions under the same scenarios and independently evaluate the selected rules. See §§3.7 and 3.18 for the generation and scheduler boundaries. |
| The action catalogue and turn-band summaries expose changes in the mix of productive and social actions under different prompts. The summaries do not trace individual messages or their uptake. `GOV-353.md:55–64,140–148,201–215` | P12.5, `docs/GENERATIVE_AGENTS_ANALYSIS.md:141–156`, researched Smallville diffusion and coordination with descriptive single-run evidence. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285,293–297`, proposed matched coordination and negative-emergence studies. | same idea, different approach | (inference) Use the grid as a candidate E2/E4 workload. Vary prompt specificity and channel availability independently, record message exposure and uptake, and repeat conditions across seeds and model families. The summary percentages alone cannot identify why behavior changed. See §§3.21 and 3.23. |
| The scorer implements a weighted welfare index that the paper motivates with social welfare theory. The only formal sanction shown is scheduled elimination by contribution rank. The extract shows no human comparison, separated governing bodies, hearing or appeal. `GOV-353.md:66,190–198,229–236`, paper HTML `:530–538,1425` | P12.4, `docs/specs/bootstrap-impeachment-approved-v1.md:19` and `docs/proposals/IMPEACHMENT_APPEALS.md:7–11`, researched human-government analogies for separated functions and appeal procedures. | not comparable | Nothing here for testing human governmental institutions. (inference) The welfare index can frame a simulation sensitivity analysis, with outcomes reported per team and per metric. Its ranking gives no evidence about the institutional safeguards in P12.4. See §§3.6, 3.8 and 3.27. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Offline generation with parent and child rule revisions | Adapt | The prompt has an explicit parent, three feedback measures and a revised artifact. Add a version/hash, change rationale, scope and independent evaluation. `GOV-353.md:242–259` | P5.3/P12.2, `DECISIONS.md:424` and `docs/research/SCHEDULER_SELECTION.md:197–228` | (inference) Medium effort. Generated text can drift across rules or optimize a proxy. |
| Multiple candidate pools and complexity bins | Investigate | The settings specify a ring topology and retain complexity as a separate dimension. The copy gives the knobs with no selection implementation. `GOV-353.md:158–180` | P12.2, `docs/research/SCHEDULER_SELECTION.md:197–228` | (inference) Medium to high evaluation cost. Unequal budgets can confound a comparison with one-shot or single-pool generation. |
| Explicit, observable priorities | Adapt | Immediate deposit and the rich-cluster trigger define behavior that can be scored from an action trace. `GOV-353.md:120–148` | P9.10/P12.6, `DECISIONS.md:424` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285` | (inference) Low effort for a research condition. Medium risk of brittle predicates or ignored guidance. |
| Two discovery runs and held-out confirmation | Adapt | The YAML specifies two runs. The paper reports eight additional runs for C* and includes the two discovery runs in its ten-run summary. Keep discovery and confirmation estimates separately attributable. `GOV-353.md:178–180`, paper HTML `:552` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285` | (inference) Medium to high compute. Reusing winning discovery runs in the primary validation estimate can bias it upward. |
| Shared snapshots and explicit communication cost | Investigate | Messaging and work compete for one slot. The loop batches decisions and the profiles show different action mixes. These ingredients support a controlled comparison. `GOV-353.md:55–64,201–236` | P9.9/P12.6, `test/scheduler/harness.js:37–44` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285` | (inference) Medium effort. Action resolution, rule specificity and channel cost can each affect the result. |
| Unequal production tasks and separate action categories | Adapt | The two teams have distinct material demands. Giving, depositing and messaging are separate actions. `GOV-353.md:49–64,120–148` | P7.1/P11.4/P12.6, `DECISIONS.md:394`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:299–303` | (inference) Low to medium effort. Coarse action labels can conceal who benefits and what was completed. |
| Bounded context as a study parameter | Investigate | The YAML sets history to 25 with the retention and retrieval implementation absent. Compare windows using the same authorized underlying events. `GOV-353.md:220–236` | P9.4/P12.6, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:84–104` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279` | (inference) Medium effort. Attribution and context losses are easy to confuse with model effects. |
| Fixed welfare weights or lowest-contributor removal | Reject | A single score can trade productivity against conflict, and periodic removal grants a performance proxy direct control over survival. `GOV-353.md:66,125–128,190–198,229–236` | P6.1–P6.2/P9.10, `DECISIONS.md:330,345–347,424,1241` | (inference) High risk of proxy-driven outcomes and disregard of lawful authority and defense floors. |
| Scorer without input and failure accounting | Avoid | `len(results)` can be zero, the function has no zero floor, and survivors are counted across teams. Empty results, rejected runs and subgroup failure need explicit outcomes. `GOV-353.md:178–198` | P11.4/P12.6, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285` | (inference) Low to medium effort to specify. High risk of invalid rankings if failures disappear from aggregation. |
| Positional pairing and an unguarded decision batch | Avoid | `zip` silently shortens unequal arrays, and a raised decision prevents the shown batch execution from being reached. `GOV-353.md:229–236` | P9.4/P9.7, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:106–131` and `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–175` | (inference) Medium effort to bind inputs by identity and define failed-turn handling. Wrong-recipient data and stalled work are the material risks. |
| Rule that depends on an unresolved same-turn event | Avoid | The retaliation exception refers to an attack in the same turn, while shown observations and decisions precede action execution. `GOV-353.md:150–152,229–236` | P9.9/P9.10, `test/scheduler/harness.js:37–44` and `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:283–287` | (inference) Low effort to make observation and effect phases explicit. Ambiguity can change results across implementations. |

## 5. Works well together with

- **Rules, control and scheduler.** (inference) An offline candidate generator would need a validator for a closed policy format, a deterministic reference policy, an independent checker and an authority-controlled version registry. The project's parent-and-feedback template could propose candidates. Its score and prompt cannot supply checker or activation evidence. `GOV-353.md:158–198,242–259`. Concord P5.3/P9.10/P12.2, `DECISIONS.md:424,439` and `docs/research/SCHEDULER_SELECTION.md:191–230`.
- **Agents, identities, memory and failures.** (inference) A participant runtime could use a model-neutral adapter with stable identity/session binding, typed tool results, authorized observation delivery and a recoverable event log. That would make the configured context window and batch loop measurable across retries, roster changes and restarts. `GOV-353.md:220–236`. Concord P9.3–P9.4/P9.7/P12.6, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:84–144`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–175` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–291`.
- **Information sharing and interaction type.** (inference) Permission-aware telemetry could record sender, allowed audience, exposure, bandwidth cost and later uptake. A matched experiment could hold rule specificity fixed while varying channel availability, and distinguish giving, messaging and production. `GOV-353.md:55–64,140–148,201–215`. Concord P11.2/P11.4/P12.6, `relational design evidence:28–36`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`.
- **Economy, teams and measurement.** (inference) A resource ledger and outcome evaluator could distinguish inventory, transfer, deposited output, agreement performance and distribution within teams. The unequal targets give a simple workload for this check. Binding transactions would use the agreement authority where relevant. `GOV-353.md:49–64,190–198`. Concord P8.1/P11.4/P12.6, `docs/AGREEMENT_LIFECYCLE.md:14–29`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:299–303`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **The score equation and Python function differ.** The paper floors each trajectory's weighted score at zero before averaging. The code averages components and returns an unfloored weighted sum. It also divides by zero on an empty list. (inference) A timeout followed by a partial results list can change which trajectories count without any indication from the scorer. Preserve the requested, completed and failed counts and a pinned scoring definition when evaluating candidates. `GOV-353.md:178–198`, paper HTML `:495–507,552`. Concord P12.2/P12.6, `docs/research/SCHEDULER_SELECTION.md:215–230` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272`.
- **The turn boundary leaves three important cases unresolved.** Positional pairing can drop excess entries. A raised decision exits the shown await before action execution. The retaliation rule depends on an attack that the same-turn observation snapshot has yet to see. The paper describes action-class order and says invalid actions fail silently, while the printed loop delegates both details. (inference) Use explicit identity matching, observable invalid-action outcomes and a defined observation-to-effect order in any independent evaluation. `GOV-353.md:150–152,229–236`, paper HTML `:2114,2121–2124`. Concord P9.4/P9.9/P9.10, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:112–117`, `test/scheduler/harness.js:37–44,62–92` and `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:283–287`.
- **The environment descriptions do not agree.** The one-shot design prompt says one carried item at a time and stochastic respawning. Appendix C.2 says unlimited carrying capacity, one unit gathered per turn and depletion when gathered. The paper also requires a survivor on each team for success, while the printed score counts survivors across both teams. (inference) Under the stated six starters and one removal after each ten-turn block, there are at most 180 individual action slots before the final removal. Completion of the 300-unit combined targets would require additional mechanics or initial state under the one-unit gathering description. The excerpt does not resolve the discrepancy. `GOV-353.md:47–68,190–198,229–236`, paper HTML `:447,460,1964`. Concord P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.
- **Search settings and strategies the authors dropped.** Appendix J.1 reports premature convergence with five islands and 50% migration, stagnation at temperature 0.3, loss of good solutions at 1.5, inadequate diversity with five candidates and excessive time with 50. It describes excessive transferring, a constitution that spent 60% of turns messaging, and a defender that escalated conflict. The selected YAML and rules remain visible in the extract. Table 9 lists Run 1's best score as 0.364. Appendix J.1 describes Run 1 converging to 0.18. No run log in the extract resolves the difference. (inference) Retain failed candidates and immutable run IDs, and compare the search settings under equal budgets before attributing improvement to migration. `GOV-353.md:120–184,242–262`, paper HTML `:935–939,2715–2724`. Concord P12.2/P12.6, `docs/research/SCHEDULER_SELECTION.md:221–230` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272`.
- **Behavioral summaries need traceable denominators.** The three printed HHH bands sum to 90%, 90% and 95% across the categories shown. The earlier comparison also reports a 62.2% overall social share, above every listed turn band. Separately, the HHH prompt displays priorities 1–3 while the paper describes them as equal. (inference) A comparison should retain the sampling frame, action-category definitions, missing categories and actual rule interpretation before attributing a change to priority or communication. `GOV-353.md:25–37,201–215`, paper HTML `:1877`, **report** `rounds/code-review-round-7/run/repos/R-GOV-353.md:44,101`. Concord P11.4/P12.6, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`.

## 7. Limits of this sheet

- The unit is one paper extract. It exposes a scorer and illustrative interfaces but leaves the actual simulator, model client, rule interpreter, run logs and independent validation harness unavailable for inspection. The paper prints an outline of Algorithm 1 outside the extract. The missing runtime prevents verification of precedence enforcement, per-agent context assembly, tool limits, timeout handling and reproducibility. `GOV-353.md:158–198,220–262`, paper HTML `:2677–2693,2771–2833`.
- The paper's reported results cover one six-agent resource domain with artificial elimination pressure. Two of the ten reported C* runs came from evolution. (inference) The evidence supports a candidate-generation analogy and concrete failure cases. It does not isolate the effect of communication or establish a production policy, an institutional outcome or a scaling result. `GOV-353.md:47–68,120–152,178–180,201–215`, paper HTML `:552,720–762,2697–2712`. Concord P9.10/P12.6, `DECISIONS.md:424,439` and `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–305`.
- Concord comparisons are pinned to the supplied Develo snapshot and to the state of each cited component. The synthesis treats the offline rule generator as the closest overlap and the participant loop as a research reference. That prioritization is an inference from the printed mutation template and the open offline generation experiment. `GOV-353.md:229–259`. Concord P0.5/P12.2, `pyproject.toml:4` and `research/jon127/REPORT.md:31–33`.
