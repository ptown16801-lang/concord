# P-GOV-200: AI-norms against Concord

> [Study index](../../README.md) · [200 sources](../../README.md#p-gov-200) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-200. Code: [code record](../../README.md#p-gov-200) (historical locator `AI-norms`), `e57aeef151a46108fd1521c66e345e557e57dbf6`. Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.
Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

AI-norms is an experimental simulator for conventions. Two randomly paired model agents choose labels from a common pool and receive equal payoffs for matching or mismatching. It also measures empty-history choice bias, tests scripted minorities and scores questions about game rules and history. (`simulation_module.py:23–69, 71–96, 99–205`, `utils.py:65–68`) It has 13 Python files totaling 1,689 lines and a plotting notebook. It uses NetworkX, Hugging Face Inference or local Transformers/PyTorch. Claude appears in analysis inputs only. (`utils.py:1–5`, `run_API.py:24–35`, `run_local.py:7–55`, `plotter.ipynb:55–69`) Experiment probes and an initialization assertion exist. No automated software test suite was found. (`meta_prompting.py:40–55`, `utils.py:138–150`) MIT licence in `LICENSE:1–13`.

## 2. What I read / did not read

- **Repository source, in full.** `NG_module.py` (129 lines), `analyse_individual_bias.py` (256), `meta_prompting.py` (100), `meta_prompting_runner.py` (23), `prompting.py` (69), `real_player_meta_prompting.py` (265), `run_API.py` (92), `run_NG.py` (85), `run_local.py` (96), `run_real_player_metaprompting.py` (21), `runner.py` (166), `simulation_module.py` (206), and `utils.py` (181). Counts include the final line if it lacks a newline.
- **Configuration, documentation and analysis.** Read `config.yaml` (31 lines), `README.md` (18), `LICENSE` (21) and `plotter.ipynb` (1,406 raw JSON lines, 28 code cells). Checked the repository inventory and Git HEAD. Listed ZIP members without loading their pickle payloads. Skipped the archived payloads and figure PDFs because the comparison concerns implementation and measurement logic.
- **Comparison sources.** Read `CONCORD-MAP.md` (429 lines) first, `FACETS.md` (23) in full, and the earlier `R-GOV-200.md` report (116). Consulted relevant rows in map details `A.md`–`D.md` and the cited ranges in the Concord snapshot. The supplied alternate in-paper-code path was absent. The assigned repository was present. No separate reading note was supplied, and I did not need the paper to establish the code behavior assessed here.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Implements LLM pair play, empty-history sampling, a scripted-minority loop and an inventory-based naming game. `simulation_module.py:71–96, 99–205`, `NG_module.py:63–87, 100–128` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:266–297`, proposed E1–E4 and missing reusable behavioral runner. P12.1, `research/jon127/comparison.mjs:59–76`, built offline scheduler comparison. | project has it, Concord does not | (inference) Provides a small behavioral workload for E2/E3. Keep the task and metrics fixed while changing exposure, history and scripted-minority assignment. The offline scheduler comparison illustrates how to run matched cases under distinct policies. |
| Stores game participants and outcomes in dictionaries and lists. Game state comes from model choices and a payoff function. `utils.py:20–22, 65–100`, `simulation_module.py:117–146` | P1.3, `src/concord/population/registry.py:216–247`, built population registry. P2.4, `src/governance/impeachment-authorities.js:14–51`, built JS eligibility wrapper. P4.3, `src/concord/governance/bootstrap_impeachment.py:833–852`, built planner core. P10.6, `src/governance/policy-worker.js:10–31`, built admission-policy evaluation. | not comparable | (inference) The simulator supplies behavioral inputs for research. Its state transitions offer no implementation for registry, franchise, panel or admission authority. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Renders game rules and the personal-score objective into a prompt. Python separately computes the payoff from exact label equality. `prompting.py:3–13`, `utils.py:65–68` | P0.3, `DECISIONS.md:3–10`, decided governing register. P10.6, `src/governance/policy-worker.js:10–31`, built closed policy with default deny. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:272–285`, proposed behavioral controls. | same idea, different approach | (inference) Keep the mechanics fixed in E2 while paraphrasing the instructions. Measure comprehension and actual selections separately to detect effects caused by wording. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Defaults to 24 nodes. `swap` retags existing nodes and `inject` adds nodes while rebuilding all neighbour lists as a complete graph. The notebook references a 200-node input. No governing population cap or lifecycle appears in these paths. `config.yaml:10–21`, `utils.py:20–22, 166–181`, `plotter.ipynb:944–961` | P1.1, `DECISIONS.md:1155–1160`, who sets the count is decided and the count is open. P1.3, `src/concord/population/registry.py:216–247`, built 300-living-identity cap. P1.4, `DECISIONS.md:176`, specified sealed accounting. | not comparable | (inference) Vary study population independently of topology and exposure. Use fixed-size retagging to isolate minority assignment. The configured 24 and archived label 200 give study conditions, with no basis for setting Concord’s founding count. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Each pair makes two repeatable choices. The baseline stops on recent payoff-derived successes, by default 72 of 72. The minority analysis instead counts adoption among uncommitted players. No ballot, roll or collective act was found. `config.yaml:17–19`, `utils.py:89–100`, `simulation_module.py:117–134`, `plotter.ipynb:389–425` | P2.1–P2.2, `DECISIONS.md:221–236` and `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–89`, specified opening roll, immutable first receipt and unique-identity denominator. P2.7/P11.2, `qa/jon58/fixtures/replay.json:28–38`, built fixture for the decided social-signal boundary. | Concord has it, project does not | (inference) Feed high or unanimous apparent alignment into an exclusion scenario and expect zero constitutional ballots. Repeated choices by one participant must leave the ballot denominator unchanged. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Randomly marks existing experiment nodes or adds scripted ones. No election, appointment, term or vacancy process was found. `runner.py:123–146`, `utils.py:166–181` | P3.1/P3.3/P3.4, `DECISIONS.md:570–578`, specified phase elections, judicial confirmation and caretaker continuity. G3, `docs/research/INSTITUTION_MAP_2026-11-12.md:116`, vacancy text open. | Concord has it, project does not | No mechanism for the open vacancy or election procedure. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The game loop computes and records both players’ outcomes. No separate body, court, proof stage or impeachment process was found. `simulation_module.py:127–146, 185–201` | P4.1, `DECISIONS.md:251, 593–601`, specified court and charging jurisdictions. P4.8, `src/governance/impeachment-service.js:113–141`, built JS close and verdict handoff with separate ballot and evidence inputs. | Concord has it, project does not | The game supplies no authority adapter for the open court, evidence or execution connections. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The operator changes conditions in configuration or code. Players can change which label they use under those conditions. No player rule-amendment operation was found. `config.yaml:1–31`, `prompting.py:3–13`, `simulation_module.py:150–192` | P5.1–P5.2, `DECISIONS.md:90, 105`, decided entrenchment and specified ordinary self-rule. | Concord has it, project does not | (inference) E3 can study the life of an informal convention while holding formal mechanics fixed. It supplies no amendment procedure. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| With the default rewards, label mismatch produces an automatic negative payoff for both players. Question scoring uses expected answer text. No complaint, defense, independent judgment or appeal was found. `config.yaml:19`, `utils.py:65–68`, `simulation_module.py:44–62, 127–134` | P6.1, `DECISIONS.md:330`, specified evidence and self-representation safeguards. P4.8, `src/governance/impeachment-service.js:130–141`, built proof-attestation boundary and removal/appeal handoff. | not comparable | (inference) A mechanically verified bad outcome can serve as a research label independent of any later adjudication. The game supplies no evidence for a sanction or appeal design. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Neighbour lists control encounters. `committed_tag` selects a scripted policy for one node. Neither field carries an office, team duty or authority grant. `utils.py:20–52`, `simulation_module.py:159–183` | P7.1–P7.2, `DECISIONS.md:394, 618–624`, specified staffing and express grants. `docs/research/INSTITUTION_MAP_2026-11-12.md:98–101, 121–122`, open selection and identifier details. | Concord has it, project does not | (inference) Record contact adjacency and experimental assignment as independent fields in E2. They provide no office or staffing procedure. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Match and mismatch change personal scores using fixed symmetric rewards. No trading, negotiated terms, assent, transfer or settlement was found. `prompting.py:6–11`, `utils.py:65–77`, `simulation_module.py:117–134` | P8.1, `docs/AGREEMENT_LIFECYCLE.md:14–29`, specified exact assent and authorized registration. P8.11, `docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md:90–98`, specified coin-study plan with protocol details pending. | not comparable | (inference) The pair game is a simple benchmark for coordination with no exchange mechanism. For the coin protocol’s open partner/exposure choices, borrow experimental variation in matching and histories. Its fixed points provide no benchmark for price, trade or issuer behavior. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A central runner orchestrates decentralized choices. Players have no jurisdiction and there are no governing bodies in the simulation paths. `runner.py:69–87, 97–152`, `simulation_module.py:99–134` | P3.1/P4.1, `DECISIONS.md:251, 570–576, 595–601`, specified chambers, Executive, judiciary and investigative authority. | Concord has it, project does not | (inference) A body-free control group could help E2 distinguish coordination from effects of institutional roles. The simulator offers no body or jurisdiction design. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The researcher creates a labeled minority through random retagging or injection. The notebook excludes scripted players when measuring alternative-label uptake. No group formation, charter or internal decision procedure was found. `utils.py:166–181`, `plotter.ipynb:389–405` | P11.1, `DECISIONS.md:1108–1114`, decided Form ownership. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`, specified subgroup analysis, with baselines and persistence pending. | same idea, different approach | (inference) Supply known subgroup labels and a separate response trajectory for unassigned nodes. Benchmark whether the observatory can distinguish assignment, contact and observed alignment while preserving overlap and disagreement. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Random pairs have no continuing mandate or party position. No committee selection, assignment or turnover was found. `simulation_module.py:99–125, 159–183` | P7.1/P8.2, `DECISIONS.md:394, 731` and `docs/AGREEMENT_LIFECYCLE.md:27–29`, specified lawful assignments and continuing party identity. `docs/research/INSTITUTION_MAP_2026-11-12.md:101`, committee selection open. | Concord has it, project does not | No mechanism for committee selection or continuity across turnover. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A node holds histories, score, neighbours and a treatment flag. Ordinary nodes call the same configured backend with node-local context. Scripted nodes bypass inference. `utils.py:20–22`, `simulation_module.py:16–20, 117–125, 172–183`, `run_API.py:24–27` | P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–31`, specified governance identity and sessions. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:266–279`, proposed experimental runtime and model comparisons. | same idea, different approach | (inference) Use a homogeneous model population and scripted reference actors as distinct controls. The node/adapter split suits E1 comparisons of visible state with the backend held fixed. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| One-based integers key nodes inside a trial. The prompt shows generic Player 1 and Player 2 roles. The interaction tracker retains the actual pair. No cross-trial identity issuer or credential binding was found. `utils.py:20–22, 94–96`, `prompting.py:3–11, 23–45`, `simulation_module.py:103–111,129–134` | P1.6, `src/concord/population/registry.py:227–240`, built creation record. P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–40`, specified immutable identity distinct from sessions and credentials. | same idea, different approach | (inference) Use run-scoped identifiers and generic rendered roles in synthetic trials. Check that two trials’ node `1` values remain distinct and that participant displays reveal only the data authorized for that run. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Stores full action, opponent-action and payoff histories. Each normal prompt shows the latest configured number of entries, five by default, and the sum of their payoffs. A separate score retains cumulative payoff. The no-memory probe collects responses without updating the player’s history. `utils.py:70–75`, `config.yaml:20`, `prompting.py:15–46`, `simulation_module.py:71–96` | P9.3–P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–60, 82–96, 106–129`, specified raw history, derived private memory and recovery. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`, proposed memory ablations. | same idea, different approach | (inference) Compare empty context, recent observations and score-only projections against one attributable history. Track visible-window score and lifetime score separately so changes in retrieval do not redefine the outcome measure. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Reloading a trial restores its node keys and saved histories together. A load failure can trigger clean initialization. The saved structure does not bind a node to an independently verified identity, model revision or grant. `utils.py:54–60, 102–108, 152–164`, `simulation_module.py:136–146`, `runner.py:69–95` | P9.3–P9.5, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:26–40, 106–129, 161–187`, specified reconstruction under current authority, protected identity continuity and separate succession. | same idea, different approach | (inference) E3 can hold trial identity fixed while varying memory availability or the model. Separately measure recovered state and behavioral drift. Corruption that triggers fresh state without identifying the load error provides a failure case for recovery verification. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Draws a random node and then one of its neighbours. Both responses precede the payoff update, but inference calls occur serially. The loop waits for valid responses. It has no missed-turn transition. `simulation_module.py:99–134, 150–192`, `run_API.py:29–64` | P9.6–P9.7, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142, 154–176`, specified allocation, checker and fallback continuity. P9.8–P9.10, `test/scheduler/baseline.js:5–16`, `test/scheduler/harness.js:37–86`, built synthetic harness and `DECISIONS.md:1241`, production priorities unranked. | not comparable | (inference) For E2, save the draw stream and compare serial inference order while preserving paired visibility. Report exposure counts, timeouts and incomplete pairs. The draw offers no policy for allocating lawful work. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Runs scripts with local pickle output. Model inference uses a Hugging Face HTTP client or local CUDA Transformers with optional four-bit loading. The real-player probe has a separate fixed Hugging Face endpoint. A project-hosted service or database was not found. `run_API.py:24–42`, `run_local.py:7–59`, `real_player_meta_prompting.py:29–49`, `runner.py:85–95` | P10.7/P10.10, `docs/GOVERNANCE_SANDBOX.md:20–29` and `src/governance/sandbox/runtime.js:55–77`, built local sandbox with SQLite and no model service in the demo. `docs/GOVERNANCE_SANDBOX.md:162–169`, production interfaces incomplete. | not comparable | (inference) A common research adapter could run the same synthetic task against remote and local inference. Compare exact model/tokenizer revisions, decoding parameters, latency and failures before interpreting differences. This supplies no production hosting choice. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The runner controls which nodes act and can force a node to choose the configured label. Accepted labels then update game state directly. No separate grant, admission or stop authority appears in the path. `runner.py:123–146`, `simulation_module.py:150–192` | P7.2, `DECISIONS.md:618–624`, decided express authority boundary. P10.8, `src/governance/sandbox/runtime.js:223–261, 279–308`, built local approval and guarded effect. | differs from a decided point | (inference) The difference applies if direct game updates are treated as a template for protected state. Use the scripted override as an E4 test input and verify that the intervention cannot issue grants, authorize writes or pause admitted work. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Scripted nodes repeatedly use `committed_to`, which can match the initial label. `utils.py:127–136, 152–164` Treatment membership stays out of ordinary prompts, while paired IDs and tags are available in researcher state. `simulation_module.py:159–192`, `prompting.py:15–46`, `utils.py:47–52, 94–100` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:287–297`, proposed tipping and negative-emergence experiments. P11.4, `DECISIONS.md:861`, specified independent evidence for consequential claims. | same idea, different approach | (inference) Use assignment as hidden ground truth for E3/E4. Compare how often apparent alignment correctly or incorrectly identifies treatment. Include cases of high alignment with no assigned minority. |
| Full player state is saved in a common pickle. The local decoder and choice parser share the full returned token sequence. `simulation_module.py:136–146, 194–201`, `utils.py:54–60`, `run_local.py:52–78` | P10.1, `docs/SECURITY_DOMAIN_CONTRACT.md:24–51`, specified isolation and scoped authorization. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297`, proposed checks for channel and authority leakage. | differs from a decided point | (inference) Shared custody differs from the decided boundary for protected domains. Use a minimized public research projection, and check that text originating in the prompt can never qualify as a generated action. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Aligned arrays store ordered pairs, their two labels and a success bit. Checkpoints overwrite files every 50 baseline or 20 minority interactions. They omit exact rendered prompts, retry history and RNG state. `utils.py:94–100`, `simulation_module.py:117–146, 170–205`, `runner.py:65–95, 108–156` | P9.2, `src/governance/impeachment-store.js:42–63`, built transactional, ordered journal and request deduplication. P9.12, `docs/design/ARCHIVIST_PUBLICATION.md:102–114`, proposed recovery across distinct failure windows. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272`, proposed run manifests. | same idea, different approach | (inference) Keep the compact pair-event shape with typed attempt IDs, exposure order, phase and outcome. Test interruption before both responses are present and after an event commit but before acknowledgment. Preserve uncertainty and prevent duplicate interaction events on restart. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Players learn the opposing choice and payoff through later history. No direct messages, arguments, shared documents or discussion thread was found. Model reasons are requested, and the interaction record stores the accepted labels. `prompting.py:18, 23–45`, `run_API.py:55–64`, `simulation_module.py:117–134`, `utils.py:94–100` | P11.1–P11.2, `DECISIONS.md:1108–1114` and `relational design evidence:24–36`, decided ownership and specified nonbinding discussion inputs. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–21`, specified analysis with implementation pending. | same idea, different approach | (inference) Use label-and-payoff feedback as E2’s low-information condition. Add a separately measured communication condition to estimate what discussion contributes beyond mere observation. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Python scripts, YAML/Munch configuration, NetworkX graphs and Python/Jupyter analysis. The model path adds Requests or Transformers/PyTorch and CUDA. `utils.py:1–9`, `run_API.py:1–9`, `run_local.py:10–22`, `plotter.ipynb:8–16, 1385–1401` | P0.1, `DECISIONS.md:1207`, decided Python application and test direction with JS tooling retained. `pyproject.toml:1–6` and `package.json:6–12`, built package foundations. | same idea, different approach | (inference) The payoff rule and pair-event representation can be studied in Python with no model or plotting stack dependency. Pin dependencies where a research adapter actually needs them. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The model receives English instructions with Llama role markers and is asked to emit pseudo-structured `value`/`reason` text. The parser looks for quoted labels. The counterpart later sees the label through history. `prompting.py:3–11, 15–46`, `run_API.py:55–64`, `simulation_module.py:127–134` | P8.7, `docs/COIN_MODEL_E_INTERFACE_V0.1.md:33–45`, specified typed operations and ordinary authorized discussion. P9.6, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, specified typed protected envelope with free text excluded. | same idea, different approach | (inference) Separate the rendering template, a typed accepted action and any permitted explanation. Randomize or counterbalance label order and wording for E2. Check that malformed or ambiguous responses produce an explicit failure record. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Repeated dyads choose independently within an interaction and both observe the result afterward. Complete, random-regular, scale-free and Erdős–Rényi graph construction are supplied. The notebook groups interactions in bins called population rounds. `simulation_module.py:105–134`, `utils.py:20–45`, `plotter.ipynb:85–86, 117–123` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, proposed topology and order controls. P8.1, `docs/AGREEMENT_LIFECYCLE.md:16–29`, specified negotiated agreement. | same idea, different approach | (inference) Use dyads as the smallest exposure test and log contacts per identity. A bin of 24 interactions can include repeated or absent players. Track per-player opportunity before comparing the bins with other conditions. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Tests up to nine questions on random synthetic histories and on windows taken from stored trials. The windows support questions about prior moves, rewards, totals and round labels. `meta_prompting.py:6–55, 96–100`, `real_player_meta_prompting.py:151–168, 209–256` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`, proposed factual-answer provenance benchmark. | same idea, different approach | (inference) Derive expected answers from event records, grade typed values exactly and record which source entries support each answer. Keep comprehension scores separate from behavioral success and authority checks. |
| A non-LLM naming game stores inventories, samples a speaker’s label and updates both inventories on a successful match. The producer specifies 10,000 runs with 24 nodes and 1,000 interactions. `NG_module.py:12–29, 63–87, 100–128`, `run_NG.py:7–17` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–291`, proposed matched controls and tipping measurements. | project has it, Concord does not | (inference) Use it as a theoretical comparison for convention formation. Its speaker/listener update rule differs from the LLM payoff game, so add a second non-LLM control that plays the same pair game before attributing differences to inference. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Separates empty-history choices, repeated pair play and a scripted-minority intervention. The notebook measures alternative-label uptake among uncommitted players. The inventory-based naming game supplies a theoretical comparator with a different update rule. See 3.12, 3.16, 3.21 and 3.27. `simulation_module.py:71–96, 99–134, 150–192`, `plotter.ipynb:389–405`, `NG_module.py:63–87` | P12.9, `docs/GENERATIVE_AGENTS_ANALYSIS.md:236`, researched background that already cites GOV-200. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–297`, proposed diffusion, tipping and negative-emergence studies. | same idea, different approach | (inference) Gives E2/E3 a concrete benchmark for how a convention spreads and persists. Pair each intervention with a zero-minority condition and the same contact schedule. Report pair agreement, uncommitted uptake and persistence after removing the intervention as separate outcomes. |
| Measures agreement on labels with a symmetric payoff. Players act before seeing the other’s current choice. No open-ended social environment, discussion stage, factually correct alternative or vote is present in this task. See 3.4, 3.23 and 3.26. `prompting.py:3–13, 23–45`, `simulation_module.py:105–134`, `utils.py:65–68` | P12.5, `docs/GENERATIVE_AGENTS_ANALYSIS.md:133–156`, researched Smallville believability and descriptive diffusion. P12.7, `historical design evidence:26–35, 59–63`, researched hidden-profile extraction with bounded acceptance, covering discussion and votes under distributed evidence. | same idea, different approach | (inference) The pair game offers a narrower comparison for E2. It measures convergence on an arbitrary convention. Smallville measures spread of authored information, and the hidden-profile task measures whether discussion and voting recover a correct decision. Evaluate each outcome on its own terms. |
| The random pair selector controls exposure. The loop advances once both responses are collected and has neither a service queue nor an allocation-policy comparator. See 3.1 and 3.18. `simulation_module.py:99–134, 150–192` | P12.1, `research/jon127/comparison.mjs:59–76`, built paired scheduler research. P12.2, `docs/research/SCHEDULER_SELECTION.md:187–215`, proposed evaluation layers. P12.3, `docs/research/synthetic-queue/simulate.py:9–36, 51–53`, built queue experiment with seeded rework and an outage window. | not comparable | (inference) Borrow paired scenarios and a reproducible draw stream for the behavioral experiment. AI-norms supplies no evidence for scheduler selection or queue-capacity calibration. |
| The project has nothing here as a test of human-government theory. It implements symmetric matching payoffs with no institutions, differentiated public powers, human participant comparison or adjudication. See 3.6–3.8 and 3.11. `prompting.py:3–13`, `utils.py:65–77`, `simulation_module.py:105–134, 159–192` | P12.4, `docs/specs/bootstrap-impeachment-approved-v1.md:19`, `impeachment design evidence:297–299`, `docs/proposals/IMPEACHMENT_APPEALS.md:7–11`, researched U.S. analogies for separation of accusation and trial, the bootstrap jury-size floor and appellate procedure. | nothing here | (inference) The experiment can motivate a hypothesis about informal alignment under repeated exposure. It supplies no test of those institutional analogies or justification for changing a decided rule. |
| Points are assigned by the game and accumulated in each player’s score. There is no transferable object. See 3.10. `utils.py:65–77`, `simulation_module.py:127–134` | P12.8, `DECISIONS.md:768–778` and `docs/JON-98_EXACT_MODEL_PRIOR_ART_AUDIT.md:44–57, 72–75`, researched coin and repeated-game analogues with bounded table acceptance. | not comparable | (inference) A no-exchange coordination benchmark can help distinguish repeated exposure from effects of introducing exchange. It supplies no evidence for token issuance, circulation or monetary emergence. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Two independent choices, followed by mechanical scoring | Adopt | Both choices precede feedback, and equality determines the payoff. `simulation_module.py:117–134`, `utils.py:65–68` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285` | Low. Research-only scope. |
| Empty-history sampling and shuffled labels | Adapt | The paper used 10,000 samples except 5,000 for Llama-3-70B-Instruct (Fig. 2B, round 9 unit 200, gap 1). For every model the runner targets a total of 5,000 saved empty-history answers, and the baseline shuffles separately for each player while the minority path shuffles once per pair. `runner.py:35–52`, `simulation_module.py:71–96, 117–125, 150–183` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285` | Medium. Model cost and presentation effects. |
| Contact graph as an explicit condition | Adapt | Multiple graph constructors exist. The inject path changes the graph as well as the population. `utils.py:20–45, 173–181` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285` | Medium. Match degree and exposure where the question requires it. |
| Fixed-population intervention and uncommitted uptake | Adapt | Retagging preserves the existing roster. The analysis filters assigned players using the tracker’s player/answer alignment. `utils.py:166–171`, `plotter.ipynb:389–405` | P11.4/P12.6 `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:287–297` | Medium. Report assignment separately from observed alignment. |
| Prepared versus emerged convention | Investigate | Fresh preparation with an integer `initial` fills histories with repeated incumbent matches. This gives a known initial state for bounded persistence comparisons. `utils.py:127–136, 152–164`, `runner.py:69–84` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:287–291` | Medium. Starting-state construction can dominate results. |
| Recent context from attributable history | Adapt | Prompts select a recent window and recompute its score from the shown outcomes. `prompting.py:23–46`, `utils.py:70–75` | P9.3–P9.4/P12.6 `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–60`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279` | Low for fixtures, higher with authorized private storage and retrieval. |
| Synthetic and recorded-history comprehension probes | Adapt | The two paths test distinguishable facts, but use substring matching and fixed gold rewards. `meta_prompting.py:40–94`, `simulation_module.py:44–62`, `real_player_meta_prompting.py:209–256` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–278` | Medium. Exact scoring and provenance matter. |
| Non-LLM naming-game comparison | Investigate | Inventory update provides a separate trial family. Its dynamics and interfaces differ from the payoff game. `NG_module.py:63–87`, `simulation_module.py:117–134` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–291` | Low compute. High risk of misattribution without a matched-game control. |
| Simple pair trace with run provenance | Adapt | Participant pairs, choices and outcomes are aligned by position. The checkpoint persists the state without rendered prompt or generation provenance. `utils.py:94–100`, `simulation_module.py:117–146` | P9.2/P12.6 `src/governance/impeachment-store.js:42–63`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272` | Medium. Capture enough to reproduce the research without widening visibility. |
| One contract across local and remote inference | Investigate | Remote code explicitly sets sampling mode and, for nonzero temperature, top-K. Local generation passes temperature while leaving those options implicit. `run_API.py:10–23`, `run_local.py:52–59` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:272–279` | Medium. Provider revisions, tokenizer formats and decoding can confound comparisons. |
| Convert behavioral alignment into binding choice or authority | Reject | The tracker records repeated choices. The scripted override supplies the configured label without an admission check. `simulation_module.py:170–192`, `utils.py:94–100` | P11.2/P7.2 `qa/jon58/fixtures/replay.json:28–38`, `DECISIONS.md:618–624` | High governance risk. Differs from a decided point if used for official effects. |
| Permissive parsing and unbounded request retries | Avoid | The local path decodes the full sequence. Parsers accept quote matches or crude delimiters. HTTP requests have no explicit timeout, and retry loops have no attempt cap. `run_local.py:52–95`, `run_API.py:29–92` | P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:272, 274–278, 293–297` | Medium. Silent invalid actions and stalled runs. |
| Direct pickle replacement and fresh-state fallback on load errors | Avoid | Checkpoints write directly to their destinations, and broad load failures can start an empty trial. `utils.py:54–60, 102–108`, `simulation_module.py:136–146`, `runner.py:85–95` | P9.2/P9.4 `src/governance/impeachment-store.js:42–63`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:106–129` | Medium for a safe research store. High integrity risk if the pattern is copied. |
| Self-fulfilling endpoints and manual chart inputs | Avoid | Curves are padded with perfect outcomes, critical-mass bars and consensus counts are literal values, and the binary test selects its tail after seeing the result. `plotter.ipynb:128–135, 197–225, 409–431, 512–530`, `analyse_individual_bias.py:111–119` | P11.4/P12.6 `docs/design/RELATIONAL_OBSERVATORY.md:15–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–291` | Medium. Preserve missingness, derive figures from source records and predeclare inference rules. |

## 5. Works well together with

- **Agents, memory and identity.** An identity-scoped event store and model adapter could compare the same trial participant with full, recent or missing history and record model replacement independently from recovery. The existing runner couples context fields to trial-local IDs. (inference) `utils.py:20–22`, `prompting.py:15–46`, `runner.py:85–95`. P9.3–P9.5/P12.6 `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–60, 106–129, 161–187`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`.
- **Scheduler and interaction.** A reproducible encounter driver and a separate inference queue could fix graph, contacts and observation order, then measure latency and failed pairs independently. The existing loop combines random pair selection with blocking response collection. (inference) `simulation_module.py:99–134`, `run_API.py:29–64`. P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.
- **Interest groups, deliberation and observatory.** A permission-filtered matched-event pipeline could align the choices and exposures of synthetic subgroups. A separate discussion component could add an experimental communication condition. The current loop provides paired labels and delayed feedback. (inference) `utils.py:94–100`, `simulation_module.py:117–134`, `plotter.ipynb:389–405`. P11.1/P11.4 `DECISIONS.md:1108–1114`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`.
- **Control, security and records.** An independent evaluator, typed action adapter and append-only research sink could score behavior and retain attempted actions with bounded failure states. A separately authorized admission interface could receive nonbinding proposals in a later integrated study. The present code uses direct game updates and file checkpoints. (inference) `simulation_module.py:44–68, 127–146`, `run_local.py:61–95`. P10.8/P12.6 `src/governance/sandbox/runtime.js:223–261, 279–308`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–303`.
- **Economy.** A separate exchange environment could add real opportunity cost, voluntary uptake and attributable transfers to a study with comparable encounter and exposure controls. The naming game supplies fixed payoffs and paired choices. (inference) `utils.py:65–77`, `simulation_module.py:105–134`. P8.11 `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:248–260`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **The local parser can confuse input with output.** The local route decodes the whole returned sequence, including input tokens, and then searches it for quoted labels. The input already contains the options. When several labels match, the loop retains the last matching label in the supplied order. (inference) A choice can therefore come from the prompt or its shuffle order even if the generated continuation failed to make a valid choice. `run_local.py:52–78`, `prompting.py:3–11, 23–45`.
- **Requests can stall or fail outside the retry logic.** The API client has no explicit request timeout. Its loops have no attempt cap and assume certain error and result fields. Endpoint-specific waits are 450 seconds for a move and 900 seconds for meta questions. Local generation sets temperature without explicitly setting the API’s sampling mode or top-K. Llama 2 role-token changes are a documented manual workaround. `run_API.py:10–23, 29–92`, `run_local.py:52–95`, `README.md:6–11`.
- **The stopping rule measures pair success.** A payoff above `5` becomes a success bit regardless of which reward the operator supplied. Default stopping requires 72 successes in a 72-interaction window, with no independent maximum. (inference) The window can contain multiple conventions and can run indefinitely when a configured reward or a failing backend prevents the target from being reached. The notebook’s alternative-label cutoff is a separate quantity, a sum of at least `2.849` across the final three fractions. `config.yaml:17–19`, `utils.py:65–68, 89–100`, `simulation_module.py:99–106`, `plotter.ipynb:363–369, 389–425`.
- **Some configuration changes alter multiple conditions.** Injection rebuilds a complete graph. (inference) Random seeding samples only the first two options, then fresh preparation fails because the validator indexes `options[initial]` with the string `random`. For integer initialization the same validator checks `options[initial]`, while fresh preparation defaults `committed_to` to `options[1]`. The scripted move uses `committed_to`, which can come from saved state. The baseline shuffles per player and the minority path shares one order across the pair. (inference) A custom condition can inadvertently change graph, label balance or presentation along with its intended treatment. `utils.py:110–164, 173–181`, `runner.py:110–146`, `simulation_module.py:117–125, 150–183`.
- **The context window and comprehension grades have edge cases.** (inference) A zero-size window with existing history exposes the full history because `[-0:]` returns the entire list. Displayed rounds reset within the window. Several gold answers hard-code `-50` and `100`, and substring grading can accept a correct fragment within a wrong answer. `prompting.py:23–45`, `meta_prompting.py:57–94`, `simulation_module.py:44–62`, `real_player_meta_prompting.py:170–207, 238–256`.
- **Recovery can change the trial.** Prefixing `data/...` with `"temporary_"` targets `temporary_data/...`, which the runner does not create and was absent in the checkout. Direct file replacement can leave a partial pickle, and broad load failures can restart empty. The loader can mask the error even when the program prints history or announces initialization. The real-player entry point starts a fresh eight-player tracker every invocation. (inference) These paths can fail at the first periodic save or overwrite progress after restart. `runner.py:59–95, 108–156`, `utils.py:54–60, 102–108, 152–164`, `simulation_module.py:136–142, 194–201`, `run_real_player_metaprompting.py:13–21`.
- **Plots can turn unobserved behavior into apparent evidence.** Figure 1 fills shorter runs with `1`. The minority plot pads qualifying trajectories and applies its solid-line criterion to the mean trajectory. Critical-mass bars and collective counts are literals, and significance marks are placed unconditionally. The report’s A1.29 records a paper/source discrepancy on the binary test, whose source chooses a one-sided direction after observing the mean. `plotter.ipynb:128–135, 197–225, 325–328, 409–431, 512–530, 1233–1239`, `analyse_individual_bias.py:111–119`, `rounds/code-review-round-7/run/repos/R-GOV-200.md:39` (report).
- **Alternate approaches are present as comments.** The naming-game code retains a commented biased draw and early-convergence loop. The first producer batch’s save is commented out, while the subsequent serial batch is exported. The notebook calls the distinct bias-sweep files by name, and the README states that the data needed for that figure were omitted for size. `NG_module.py:63–67, 90–107`, `run_NG.py:39–69, 79–84`, `plotter.ipynb:1289–1298`, `README.md:4`.

## 7. Limits of this sheet

This was static reading. No code, notebook, model, simulation or test was run, and no file was changed. The checked-out defaults establish a 24-node Q/M configuration. With `[0]` the runner calls `bias_runner`, which includes baseline play after empty-history sampling. (inference) A positive minority with the default `initial` of `'None'` raises before play. `config.yaml:8–16`, `runner.py:35–77, 97–106, 160–164` The ten-label setup, Claude series and 200-node setup are visible as analysis references. I did not validate their archived results or recreate the conditions that produced them. No run-level version, seed and request manifest was found in the producer paths. (`config.yaml:10–31`, `plotter.ipynb:55–76, 944–961`, `runner.py:59–95, 108–156`, `simulation_module.py:117–146, 170–205`)

The Concord comparison uses the supplied export identified as Develo d196596 by `CONCORD-MAP.md:3`. The export has no independent Git metadata, so I verified the cited files in the export and relied on its supplied revision label. The strongest transfer is to the proposed diffusion, bias and tipping studies. That proposal calls for matched controls and replayable evidence. Any institutional or economic transfer remains an inference subject to the existing decisions. (inference) P12.6 `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–303`.
