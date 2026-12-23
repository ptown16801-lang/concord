# P-GOV-335: Project Sid against Concord

> [Study index](../../README.md) · [335 sources](../../README.md#p-gov-335) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-335. Code: [code record](../../README.md#p-gov-335) (historical locator `in-paper-code`). Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

Project Sid’s printed code is one 356-line Markdown file with 13 listings. It contains seven JSON agent configurations, two YAML template sets, two community-goal strings, role examples, and a Python fragment that constructs an intent-summary prompt and system message. Minecraft is the setting. The listings supply no simulation framework or runner. The constitution templates name OpenAI’s `gpt-4o` for four stages and `gpt-4o-mini` for the stage labeled `tally`. No provider calls or tests are included. No separate licence file accompanies the extract. The paper that supplies the embedded listings is marked CC BY 4.0, which permits reuse of covered material with attribution. `GOV-335.md:1–9`, `GOV-335.md:189–275`, `GOV-335.md:335–354`, archived paper `ARXIV-2411.00114.html:223–225`

## 2. What I read / did not read

- Read `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` in full first (429 numbered lines) and `rounds/round-8-code-against-concord/inputs/FACETS.md` in full (23). Consulted relevant rows in the map’s `A.md` (214), `B.md` (203), `C.md` (229), and `D.md` (235).
- Read all 13 listings in [code record](../../README.md#p-gov-335) (historical locator `printed listing GOV-335.md`) (356 lines), the earlier `rounds/code-review-round-7/run/repos/R-GOV-335.md` (105), and `rounds/reading-round-2/notes/GOV-335.md` (60). Project-code citations below are relative to the printed-code folder. The folder has no `.git` entry or separate licence file.
- Used the GOV-335 rows in `REGISTER-FILES.csv` (650 lines) to locate [source record](../../README.md#p-gov-335) (historical locator `ARXIV-2411.00114.html`) (2,739). Read selected specialization, collective-rules, and cultural-transmission passages to check the paper context. Skipped the PDF and the rest of the paper because the code comparison uses the complete printed extract and the relevant methods were available in the HTML.
- Checked cited excerpts in the Concord snapshot. File lengths in lines: `DECISIONS.md` (1,312), `pyproject.toml` (6), `package.json` (30), `src/concord/population/registry.py` (379), `src/concord/governance/impeachment_store.py` (309), `src/governance/impeachment-service.js` (252), `src/governance/policy-worker.js` (35), `src/governance/sandbox/runtime.js` (318), `test/scheduler/harness.js` (104), and `qa/jon58/fixtures/replay.json` (40).
- Checked snapshot design and research excerpts in `docs/design/POPULATION_VOTING_BOUNDARIES.md` (132), `docs/design/RELATIONAL_OBSERVATORY.md` (23), `docs/IDENTITY_PERSISTENCE_CONTRACT.md` (303), `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md` (287), `docs/GOVERNANCE_SANDBOX.md` (178), `docs/AGREEMENT_LIFECYCLE.md` (187), `docs/proposals/GOVERNMENT_RECORDS.md` (460), `docs/specs/bootstrap-impeachment.md` (297), `docs/GENERATIVE_AGENTS_ANALYSIS.md` (399), `docs/research/INSTITUTION_MAP_2026-11-12.md` (235), and `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md` (281). For §3.28, also checked excerpts in `research/jon127/REPORT.md` (35), `docs/research/SIMULATION_AND_RESILIENCE.md` (170), `docs/specs/bootstrap-impeachment-approved-v1.md` (279), `impeachment design evidence` (299), and `docs/JON-98_SOURCE_VERIFICATION.md` (61).
- Skipped other projects and sheets, nonessential snapshot files, and execution. All findings are from local static reading.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The ballot prompt requests ordered choices. The `tally` prompt takes already-decided outcomes and requests the full text of passing amendments. `GOV-335.md:233–261` | P2.7, ballot replay fixtures, `qa/jon58/fixtures/replay.json:3–38`, `qa/jon58/README.md:49`, built fixture data, adapter pending. P4.8, case ballot and proof receipt validation, `src/governance/impeachment-service.js:113–141`, built JS. | same idea, different approach | (inference) Offers failure cases for the pending ballot adapter: malformed model output, a reordered proposal list, and a displayed result with no authoritative receipt. P2.2, P2.7. |
| The configurations seed agent data and the Python fragment builds two strings. Registry, case journal, admission and scheduler implementations are not found. `GOV-335.md:12–32`, `GOV-335.md:50–58`, `GOV-335.md:338–353` | P1.6, population registry, `src/population/registry.js:88–103`, `src/concord/population/registry.py:227–247`, built in both languages. P9.2, case journal, `src/governance/impeachment-store.js:42–63`, `src/concord/governance/impeachment_store.py:206–227`, built in both. P10.6–P10.8 and P9.9, JS worker, sandbox and scheduler harness, `src/governance/policy-worker.js:9–25`, `src/governance/sandbox/runtime.js:55–77`, `test/scheduler/harness.js:28–72`, built at local or synthetic scope. | Concord has it, project does not | No implementation overlap for these modules. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The current constitution enters feedback and voting as readable text. The feedback prompt asks agents how the rules affect them, drawing on experience and conversations. `GOV-335.md:216–246` | P0.3 and P5.2, governing register and delegated procedure, `DECISIONS.md:5–17`, `DECISIONS.md:105`, decided. | same idea, different approach | (inference) Evaluate whether a human-readable view of a pinned rule improves rule-aware feedback. Record the version each participant actually saw. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`, proposed. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prints individual spawn configurations and examples of six remembered towns. The paper reports 30 agents for specialization, 29 for taxation, and one analyzed 500-agent cultural run. Whole-run rosters, admission, and population limits are not found in the listings. `GOV-335.md:12–32`, `GOV-335.md:280–332`; report A1.19, A1.27, A1.35, `R-GOV-335.md:33`, `:41`, `:49` | P1.1, owner sets launch count, `DECISIONS.md:1160`, decided, exact count open. P1.3, 300 living-identity ceiling, `src/concord/population/registry.py:216–247`, built. P1.4, sealed census and reservations, `DECISIONS.md:176`, specified. | not comparable | (inference) Specify behavioral-study cohort size independently of runtime concurrency and the founding count. A reported cohort is one studied condition. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285`, proposed. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prompts for one `yes`, `no`, or `abstain` per amendment, in proposal order. `GOV-335.md:241–250` | P2.2, the same three valid choices in constitutional ballot admission, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`, specified. | same idea, same approach | (inference) The shared choice set gives an interface comparison. Preserve the proposal and election identifiers when translating a choice into a submission. P2.2. |
| The prompt assumes a voter and supplies a positional list example. Authentication, frozen eligibility, immutable receipts, abstention accounting, and the pass calculation are not found. `tally` receives pass/fail flags. `GOV-335.md:233–261` | P2.1–P2.2 and P2.5, independent receipt and accounting authorities, first valid receipt, exact `D = count(B) + count(U)`, and certified close, `DECISIONS.md:236`, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, decided and specified, integration open. | Concord has it, project does not | (inference) An adapter should refuse ambiguous input without consuming the voter’s first valid receipt. For result display, resolve passing proposal IDs to the original versioned text. P2.2, P2.5. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `Election_Manager` is supplied in a configuration. Voting concerns amendments. Office elections, appointments, vacancy and succession procedures are not found. `GOV-335.md:147–162`, `GOV-335.md:241–248` | P3.1–P3.4, phase elections, Electoral College or contingent election, bounded caretaker, and judicial nomination and confirmation, `DECISIONS.md:251`, `DECISIONS.md:266`, `DECISIONS.md:570–577`, decided or specified, procedures incomplete in places. | Concord has it, project does not | None for seat allocation, elector selection, or judicial vacancies. P3.1–P3.4. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Manager and legislator prompts draft proposals, identify passing text and rewrite the constitution. Courts, an independent reviewing body and impeachment are not found. `GOV-335.md:192–214`, `GOV-335.md:252–274` | P4.1–P4.2 and P4.8, differentiated judiciary and charging powers, with a case-bound ballot/proof gate and verdict handoff, `DECISIONS.md:251`, `DECISIONS.md:595–601`, `src/governance/impeachment-service.js:113–141`, specified, bounded JS gate built. | Concord has it, project does not | (inference) The sequence illustrates why drafting, rendering a result and exercising legal effect need distinct authority checks when production adapters are bound. P4.8, `docs/specs/bootstrap-impeachment.md:113–146`. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Gives a model current constitutional text and collected feedback, then asks for enumerated additions, deletions, or modifications. `GOV-335.md:192–214` | P5.2 and P11.2, competent institutions set ordinary procedure within jurisdiction, and discussion can supply unofficial inputs, `DECISIONS.md:105`, `relational design evidence:28–36`, decided boundary, records interface proposed. | same idea, different approach | (inference) A drafting study could measure whether proposals preserve conflicting views and can be traced to permitted submissions. The output would remain a draft. P11.2, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. |
| The rewrite prompt asks for a complete changed constitution using the passed text. An exact patch, entrenchment check and authorized commit are not found. `GOV-335.md:263–274` | P5.1, Article 0 and the jointly effective Articles 20–21 are entrenched, with constraints checked before commit, `DECISIONS.md:90`, decided. | differs from a decided point | (inference) As an enactment mechanism this could let incidental edits take effect. Use the failure mode to check that a generated document cannot change clauses outside the authorized amendment. P5.1. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The feedback prompt asks agents to consider possible consequences. Voting instructions are separate. Complaint intake, evidence, sanctions, independent judging and appeal are not found. The paper says dedicated law-enforcement agents were omitted. `GOV-335.md:216–250`; report, `R-GOV-335.md:60` | P6.1–P6.2, self-representation, defense access and appellate review independent on law and generally deferential on facts, `DECISIONS.md:330`, `DECISIONS.md:345–347`, specified. P4.8, conviction handoff, `src/governance/impeachment-service.js:130–141`, built JS. | Concord has it, project does not | (inference) A prompt-only compliance condition could help distinguish voluntary behavior from the effect of enforcement in E4. It offers no evidence for restriction clocks or sanctions. P6.6–P6.8, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297`. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Provides three persistent occupation examples and one Farmer-to-Gatherer transition, each with five goal entries. Other agents’ activity summaries inform subgoal choice. `GOV-335.md:50–58`, `GOV-335.md:64–92` | P7.1–P7.2, lawful staffing, committee work and express grants, `DECISIONS.md:394`, `DECISIONS.md:618–624`, specified. | same idea, different approach | (inference) Compare inferred specialization over five observations with recorded assignments and completed work. Check whether shorter or longer windows misclassify a temporary assignment as a role change. P7.1, P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Seeds inventories and describes buying materials from a merchant. Anti-tax traits cite 20% and advocate 5–10%. Pro-tax traits advocate at least 25%. Trade, payment and agreement logic are not found. `GOV-335.md:98–144`, `GOV-335.md:167–186` | P8.1–P8.2, exact mutual assent, authorized registration and obligation lifecycle, `DECISIONS.md:731`, `docs/AGREEMENT_LIFECYCLE.md:14–23`, specified. P8.8 and P8.11, measurement design and pending study, `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:96–112`, `:242–260`, researched or specified. | not comparable | (inference) Borrow the distinction between expressed preference and observed behavior. Measure whether a stated preference predicts uptake, refusal, or non-use under a known opportunity. The printed tax rates supply no economic parameters for Concord. P8.8, P8.11. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Supplies a manager and constituents, with templates for legislation and amendment voting. No chambers, executive or judiciary are represented as bodies. `GOV-335.md:147–186`, `GOV-335.md:192–214`, `GOV-335.md:233–274` | P3.1–P3.4 and P4.1, House, Senate, elected Executive and judiciary, `DECISIONS.md:251`, `DECISIONS.md:573–577`, decided or specified. | Concord has it, project does not | None for institutional design. A manager’s prompt supplies no evidence about the open office selection or institutional ID questions. P3.4, P4.1, `docs/research/INSTITUTION_MAP_2026-11-12.md:114–122`. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Tax influencers carry authored stances and instructions to persuade. The Pastafarian seed has an authored affiliation and recruitment goal. Group creation, membership and formal powers are not found. `GOV-335.md:98–144`, `GOV-335.md:313–327` | P8.1, inter-group agreement scope, `DECISIONS.md:731`, specified. P11.1 and P11.4, forum ownership and separate analytical treatment of affiliation, alignment and trajectory, `DECISIONS.md:1108–1114`, `docs/design/RELATIONAL_OBSERVATORY.md:5–17`, decided boundary and specified design. | same idea, different approach | (inference) For diffusion research, track seeded affiliation, exposure, expressed agreement and behavioral uptake independently. The seed can provide known initial conditions for the observatory’s missing matched-event validation. P11.4, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Committee membership, selection, delegated jurisdiction and committee decisions are not found in the occupational or governance listings. `GOV-335.md:64–92`, `GOV-335.md:147–214` | P7.1 and P8.2, committee assignments and stable agreement position through member turnover, `DECISIONS.md:394`, `docs/AGREEMENT_LIFECYCLE.md:108–114`, specified. Selection remains open, `docs/research/INSTITUTION_MAP_2026-11-12.md:101`. | Concord has it, project does not | None for committee selection, continuity, or authority. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Configurations seed name, traits, location, inventory and sometimes a community goal. A prompt asks for a single goal-aligned subgoal and favors retaining it until completion. The PIANO controller and action loop are absent from the listings. `GOV-335.md:12–58`; report A1.14, `R-GOV-335.md:28` | P9.3, enduring identity and temporary execution sessions, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, specified. P12.6, controlled agent experiments, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`, proposed. | same idea, different approach | (inference) Vary the shared goal and availability of others’ summaries independently of persona, world and inventory. Measure task completion and role persistence. P12.6. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Agents have human-readable names. Feedback asks them to start with their name, and analysis receives an `agent_name`. Immutable IDs, authentication and collision handling are not found. `GOV-335.md:12–17`, `GOV-335.md:225–229`, `GOV-335.md:338–350` | P1.6 and P9.3, immutable registry identity with separate sessions and credentials, `src/concord/population/registry.py:227–240`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, registry built and contract specified. | same idea, different approach | (inference) Test attribution across renamed displays and identical display names. Analyst labels and self-reported names should leave the underlying identity association unchanged. P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:137–157`. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Seeds `location_memories`. Feedback and voting take recent notes and working memory as distinct inputs. Python constructs a chronological summary prompt over one named agent’s supplied intents. Retrieval, persistence and recovery logic are not found. `GOV-335.md:18–24`, `GOV-335.md:216–245`, `GOV-335.md:338–353` | P9.3–P9.4, separate raw history, private derived memory, checkpoints and authority, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:26–31`, `:82–102`, `:116–131`, specified. P12.6, generated-versus-verified summaries proposed, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`. | same idea, different approach | (inference) Use time-bounded intent summaries as a derived view. Measure factual precision against source events and retain model, source ranges and unsupported claims. P9.4, P12.6. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Combines a name, persona, location memories and current state in agent inputs. Restart under the same identity, memory loss, model swaps and succession are not shown. `GOV-335.md:12–32`, `GOV-335.md:216–241`, `GOV-335.md:280–332` | P9.3–P9.5, living reconstruction under current grants, Total Recall preserving the population slot, terminal exclusion and successor transfer to a distinct identity, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–40`, `:106–131`, `:159–187`, specified. | Concord has it, project does not | (inference) Vary derived memory or model while holding registry ID fixed. Measure behavioral drift separately from preserved identity, access, and replay. P9.4, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:287–291`. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Stage inputs imply order. The paper reports 5–10-second goal refreshes and a 1,200-second governance run with feedback at 300, proposals at 360, votes at 420, tally and implementation by 480, and distribution at 600. No timer, allocator or missed-turn handler is printed. `GOV-335.md:50–58`, `GOV-335.md:192–274`; report A1.22 and A1.33, `R-GOV-335.md:36`, `:47` | P9.6–P9.10, opaque allocation, independent legality checks and same-domain standby, `DECISIONS.md:394`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–184`, decided or specified. Synthetic rounds and hold traces are built in `test/scheduler/harness.js:28–92`. Production selection open, `DECISIONS.md:1241`. | not comparable | (inference) A fixed sequence can benchmark delayed or missed model responses under different execution orders. Record completion, delay and excluded outputs. The paper’s seconds supply no basis for production cadence. P9.10, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Names two OpenAI models. The paper describes a Minecraft server and S3 feedback storage. No model dispatch, deployment configuration, database connector or S3 calls are printed. `GOV-335.md:214`, `:231`, `:250`, `:261`, `:274`; report A1.32 and missing reproduction dependencies, `R-GOV-335.md:46`, `:65–67` | P9.1–P9.2, local SQLite stores, `src/concord/population/registry.py:216–220`, `src/concord/governance/impeachment_store.py:147–159`, built. P10.7, one-domain local sandbox, `docs/GOVERNANCE_SANDBOX.md:20–29`, `:162–169`, built locally, production services open. | not comparable | (inference) Record provider/model revision, active sessions, world-server responsiveness and provider latency separately. This would help diagnose whether a missing action came from the environment or inference service. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–278`. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The social prompt forbids a builder subgoal. The manager profile instructs it to take no actions, while dedicated templates task the manager with legislative work. The action gate and the relationship among these contexts are not shown. `GOV-335.md:50–58`, `GOV-335.md:150–161`, `GOV-335.md:192–214`, `GOV-335.md:252–274` | P7.2, express grants, `DECISIONS.md:618–624`, decided. P10.6–P10.8, default-deny policy and versioned admission, `src/governance/policy-worker.js:9–25`, `src/governance/sandbox/runtime.js:242–261`, built locally. | same idea, different approach | (inference) A context with permission to draft text and zero world-action privileges is a useful boundary check. Test the runtime capability independently of whether the prompt is followed. P10.7–P10.8, `docs/GOVERNANCE_SANDBOX.md:162–169`. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Seeds persuasion and inserts collected public feedback into the amendment prompt. The printed interface shows no independent provenance check for feedback or permission filter for the notes supplied to agents. `GOV-335.md:98–144`, `GOV-335.md:192–229` | P10.8, checked admission, `src/governance/sandbox/runtime.js:242–261`, built locally. P10.4, audience- and purpose-bound derivatives, `docs/proposals/GOVERNMENT_RECORDS.md:251–263`, proposed. P12.6, manipulation and data-boundary evaluation, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297`, proposed. | same idea, different approach | (inference) Measure influence on draft content separately from authority escalation or disclosure. Keep submitted feedback attributable, and evaluate whether exclusion of private context changes the draft’s coverage. P10.4, P12.6. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Provides example goal histories, an ordered ballot example and timestamped summary shapes. There are no durable event IDs, run logs, retry rules, or restart procedure in the extract. `GOV-335.md:64–92`, `GOV-335.md:241–274`, `GOV-335.md:338–353` | P9.2, atomic command result and digest-bound retry, `src/concord/governance/impeachment_store.py:182–186,211–227,242–253`, built. P9.11, independent publication with attributable corrections, `DECISIONS.md:671`, specified. P2.7, restart and duplicate scenarios, `qa/jon58/fixtures/replay.json:3–26`, `qa/jon58/README.md:49`, built fixture data, adapter pending. | Concord has it, project does not | (inference) Record model completion, any durable acceptance, the certified outcome, and its participant delivery as separate events. That exposes a missing notification or duplicate delivery without reconstructing facts from a summary. P2.7, P9.11. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Asks influencers to converse and asks respondents for concise named feedback grounded in their experience. The ballot prompt asks voters to omit reasons. Conversation delivery is not printed. `GOV-335.md:99–107`, `GOV-335.md:126–133`, `GOV-335.md:216–250` | P11.1–P11.2, The Form owns discussion, Concord owns governmental records, and forum activity has no ballot authority, `DECISIONS.md:1108–1118`, `qa/jon58/fixtures/replay.json:28–38`, decided boundary and built fixture. The records proposal lists ordinary ballot visibility as a historical design question, `docs/proposals/GOVERNMENT_RECORDS.md:416–425`. | same idea, different approach | (inference) Preserve feedback and proposal links for permitted analysis while the ballot path carries choices under its own rules. The distinction between named feedback and a reason-free ballot leaves ballot secrecy open. P11.2, P2.5. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses JSON and YAML for data and prompts, plus a Python f-string and system-message assignment. No implementation framework or dependency list is printed. `GOV-335.md:11–33`, `GOV-335.md:191–275`, `GOV-335.md:337–354` | P0.1, Python 3.12+ application and tests, existing JS ES modules, and retained JS repository tooling, `pyproject.toml:1–6`, `package.json:1–24`, `DECISIONS.md:1207`, decided migration, built in part. | same idea, same approach | Shared formats make the ideas easy to express locally. No importable application module or porting shortcut was found. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses English persuasion and one-sentence goals. The governance handoffs request named text with a terminator, `***` headings, and ordered choice lists. A message transport or schema validator is not found. `GOV-335.md:50–58`, `GOV-335.md:99–107`, `GOV-335.md:192–250` | P11.1–P11.2, discussion and typed governmental receipts, `DECISIONS.md:1111–1114`, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`, decided boundary and specified ballot contract. P9.6, global protected scheduling rejects free text, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, specified. | same idea, different approach | (inference) Let language models supply readable statements. At formal boundaries, require typed fields and explicit references, and report format rejection independently of the content’s merits. P2.2, P11.2. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Represents ambient activity summaries and direct persuasion, then an organized feedback, proposal, vote and constitution-update cycle. The listings do not implement chat delivery or a shared-document service. `GOV-335.md:50–58`, `GOV-335.md:99–107`, `GOV-335.md:192–274` | P11.1–P11.2, forum discussion owned by The Form with governmental custody on the Concord side, `DECISIONS.md:1108–1114`, `docs/proposals/GOVERNMENT_RECORDS.md:79–89`, decided boundary, interface proposed. P3.3, formal notice in turns, `DECISIONS.md:266`, specified. | same idea, different approach | (inference) Compare outcomes under direct conversations and group-visible discussion with matched exposure opportunities. Track proposal visibility and receipt independently from the schedule. P11.2, P11.4, P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The Python fragment asks for timestamped intent trajectories with themes, other agent names and key decisions. The paper also reports keyword-based categories for religious speech. The extract provides no cross-agent aggregation, exposure graph or keyword classifier. `GOV-335.md:335–354`; report A1.38–A1.40, `R-GOV-335.md:52–54` | P11.4, matched-event trajectories with exposure, uncertainty and separate affiliation, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`, specified. P12.6, diffusion and persistence tests, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–291`, proposed. | same idea, different approach | (inference) Compare extracted topics against source intents and compare speech against exposure records. Test the false-positive rate for quoted, incidental and skeptical mentions before using keyword counts as a behavioral measure. P11.4, P12.6. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| (inference) The strongest comparable simulation is a 29-agent study of seeded tax advocacy, amendment voting and inventory deposits. The paper reports amendable, frozen and joint module-ablation conditions, with four repeats per stance per condition. The printed code supplies the personas and prompts. See §§3.4, 3.7, 3.10 and 6. `GOV-335.md:98–144`, `GOV-335.md:192–274`; report A1.27 and A1.34, `R-GOV-335.md:41`, `R-GOV-335.md:48`, `ARXIV-2411.00114.html:656–662` | P12.6, proposed studies of seeding, manipulation and governance with auditable effects, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–303`. P12.9, Project Sid already catalogued as an agent-society analogue with personal issuance and settlement unverified, `docs/JON-98_SOURCE_VERIFICATION.md:40`, researched. | same idea, different approach | (inference) Separately vary advocacy, whether the rule can change, and which modules are enabled. Measure feedback, accepted votes, enacted rule and inventory behavior at each step. This would address P12.6’s open question of how much observed change comes from seeding, orchestration or the institutional rule. |
| The seeded cultural configuration and intent-summary prompt accompany one analyzed 500-agent run. Religious speech categories use keyword mentions. See §§3.12, 3.27 and 6. `GOV-335.md:313–353`; report A1.35, A1.40 and failure notes, `R-GOV-335.md:49`, `R-GOV-335.md:54`, `R-GOV-335.md:60` | P12.5, Smallville’s single 25-agent run supports descriptive observations about awareness and coordination, `docs/GENERATIVE_AGENTS_ANALYSIS.md:141–156`, researched. P12.6, matched controls for diffusion, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, proposed. | same idea, different approach | (inference) Compare time to first exposure, first mention and independently verified uptake across repeated seeded and unseeded runs. A larger within-run population still leaves the independent replication gap open. P12.6. |
| The study uses a timed governance sequence, and the paper reports intermittently unresponsive agents above 1,000 due to server limits. The printed prompts contain no workload model, allocator or outage handling. See §§3.18–3.19 and 6. `GOV-335.md:192–274`; report A1.33 and failure notes, `R-GOV-335.md:47`, `R-GOV-335.md:60`, `ARXIV-2411.00114.html:576` | P12.1–P12.2, the synthetic scheduler comparison measures wait, handoffs and checker outcomes, with further candidate evaluations open, `research/jon127/REPORT.md:17–33`, built research comparison. P12.3, the separate FIFO study models recovery under invented arrival, service and rework assumptions, `docs/research/SIMULATION_AND_RESILIENCE.md:38–51`, `docs/research/SIMULATION_AND_RESILIENCE.md:151–157`, built research model, uncalibrated. | not comparable | (inference) The reported responsiveness failure gives a reason to measure missed actions and recovery under load. It supplies no numerical input for P12.3’s calibration or evidence for P12.2’s candidate selection. |
| The templates model feedback, amendment voting and constitutional rewriting. Separate bodies, impeachment, judicial review and an enforcement arm are not found in the printed workflow. See §§3.6–3.8. `GOV-335.md:147–186`, `GOV-335.md:192–274`; report, `R-GOV-335.md:60` | P12.4, U.S. House accusation and Senate trial supply a historical analogy for separated functions. The six-person bootstrap floor and Supreme Board appeal are Concord-specific rules. `docs/specs/bootstrap-impeachment-approved-v1.md:19`, `impeachment design evidence:297–299`, researched background. | not comparable | (inference) The tax experiment can motivate a hypothesis about how amendment opportunities affect compliance in a supplied agent society. It supplies no test of the human-government analogy, impeachment thresholds or the sizing of trial bodies. P12.4. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Shared goal and awareness as independent study variables | Adapt | A common goal has alternative strings, and the prompt accepts summaries of others. `GOV-335.md:25–58` | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285` | (inference) Medium. Hold personas, resources and capabilities fixed to isolate the variables. |
| Five-observation role trajectories | Adapt | Three persistent examples and one transition make window sensitivity measurable. `GOV-335.md:64–92` | P7.1, `DECISIONS.md:394`. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` | (inference) Low to medium. Role labels can be ambiguous and carry no grant. |
| Opposed influence conditions, frozen rule and behavioral outcome | Investigate | The stances are authored. The earlier report records frozen and ablated arms, four repeats per stance per condition, and inventory deposits as the outcome. `GOV-335.md:98–144`; report A1.27 and A1.34, `R-GOV-335.md:41`, `:48` | P8.8, `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:96–112`. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–297` | (inference) Medium to high. Whole-run replication and independent module interventions are needed for attribution. |
| Feedback-to-draft transformation | Adapt | The prompt asks for multiple amendments reflecting all supplied views. `GOV-335.md:192–214` | P11.2, `relational design evidence:28–36` | (inference) Medium. Score evidence links, omitted minority views and unsupported changes. |
| Positional ballots and model-restated passing text | Avoid | The sample has a missing quote, and prompt-to-prompt association depends on order. `GOV-335.md:243–261` | P2.2, P2.5, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–89` | (inference) Low to test. High integrity risk if positions drift or rendering changes the adopted text. |
| Full-text model rewrite as enactment | Reject | The model is asked to emit the changed constitution without an exact-change boundary. `GOV-335.md:263–274` | P5.1, `DECISIONS.md:90` | (inference) High legal risk. As an enactment path, it differs from a decided point. |
| Prompt-only capability restrictions | Reject | The specialization restriction and no-action manager instruction are text. Neither listing supplies mechanical enforcement. `GOV-335.md:50–58`, `GOV-335.md:150–161` | P7.2, `DECISIONS.md:618–624`. P10.8, `src/governance/sandbox/runtime.js:242–261` | (inference) High risk where protected effects are possible. Low effort to express the distinction in a qualification check. |
| Timed per-agent intent summaries | Adapt | The snippet requests timing, behavioral patterns and named interactions over a supplied intent list. `GOV-335.md:338–353` | P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–98`. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–21` | (inference) Medium. Derived summaries can omit evidence, confuse actors and expose private context. |
| Keyword classification as proof of membership or belief | Reject | Seed traits establish an authored condition. The reported observed categories use keyword mentions and upward-only “conversion.” `GOV-335.md:313–327`; report A1.40, `R-GOV-335.md:54`; archived paper Fig. 12 caption | P11.4, `DECISIONS.md:861` | (inference) High risk of labeling quotes or past mentions as current affiliation. |
| Cohort and timing numbers as deployment defaults | Reject | Full schedules and populations are missing from the code, and the paper reports larger-run unresponsiveness. Report A1.19, A1.33, A1.35 and failure notes, `R-GOV-335.md:33`, `:47`, `:49`, `:60` | P1.1, `DECISIONS.md:1160`. P9.10, `DECISIONS.md:1241` | (inference) High risk of transferring an environment-specific limit to unrelated capacity and policy choices. |

## 5. Works well together with

- **Voting, constitutions and control.** (inference) Pair feedback-to-draft assistance with a reader that supplies authorized source references, a versioned proposal store, an authenticated ballot writer, deterministic accounting and an authorized exact-change commit. The published prompts provide draft and rendering shapes. The missing components supply provenance and legal effect. `GOV-335.md:192–274`; P2.2, P2.5, P5.1, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, `DECISIONS.md:90`.
- **Agent teams, scheduler and economy.** (inference) Pair the shared-goal and role examples with an experiment runner that pins prompts, environments, rosters and model revisions. A separate checked allocator can measure workload or delay, and an outcome recorder can distinguish reported intent from work or exchange completed. `GOV-335.md:25–92`, `GOV-335.md:167–186`; P9.9, P12.6, P8.8, `test/scheduler/harness.js:62–92`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`, `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:96–112`.
- **Deliberation, interest groups, memory and identity.** (inference) The intent-summary prompt would need an authorized event reader, stable identity references, exposure and delivery records, and independent verification of topic labels. Those components would let a study distinguish who belonged to a seeded group, who heard a claim, who repeated it and who changed behavior. `GOV-335.md:313–353`; P9.4, P11.1, P11.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:137–157`, `DECISIONS.md:1111–1114`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **Malformed example and fragile handoff.** The last `'no]` in the ballot example has an unclosed quote inside the double-quoted template. The `***` amendment delimiters and positional votes assume the consumer can recover exact boundaries and ordering. Parser and recovery behavior are absent. (inference) Treat malformed output as a rejected attempt and verify that no accepted receipt or certified choice is created from it. `GOV-335.md:199–210`, `GOV-335.md:241–261`; P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:66–76`.
- **Apparent control conflicts.** The specialization prompt prohibits choosing to build despite the broad action freedom reported for that experiment. The manager profile directs inactivity while specialized prompts direct legislative tasks. An Appendix D constituent is explicitly a builder in a different configuration. (inference) Separate calling contexts could explain the manager split. The listings do not establish that separation or enforce the builder restriction. `GOV-335.md:50–58`, `GOV-335.md:150–174`, `GOV-335.md:192–214`; report A1.21 and failure notes, `R-GOV-335.md:35`, `:59`; P10.8, `src/governance/sandbox/runtime.js:242–261`.
- **Controls and omissions were outside the printed code.** The paper reports a frozen constitution and an ablation that removed social, goal and grounding modules together. It deliberately omitted dedicated law-enforcement agents. (inference) The joint intervention cannot identify which removed module caused any difference. The study offers no evidence on how an enforcement or appeals process would perform. Report A1.27 and failure notes, `R-GOV-335.md:41`, `:60`; archived paper `ARXIV-2411.00114.html:656–662`; P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–297`.
- **Scale and measurement.** The authors report intermittent unresponsiveness above 1,000 agents and base their cultural analysis on a single 500-agent run. The overview reports 200 town and 300 rural residents, while Methods specifies 198 and 302. Methods describes a 9,000-second run and a two-hour combined-goal analysis. (inference) The live roster, actual analysis window and missing observations should travel with each result. Report A1.35 and failure notes, `R-GOV-335.md:49`, `:60`, `:94`; archived paper `ARXIV-2411.00114.html:576`, `:579`, `:669`, `:675`; P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.

## 7. Limits of this sheet

The unit is the printed extract. “Not found” is scoped to that extract unless the row identifies a wider source. The paper and report supply methods context for components missing from the listings. I did not independently replicate the earlier transcription audit, rerun the research, or verify effects against run data. `GOV-335.md:1–7`; report coverage and missing reproduction items, `R-GOV-335.md:63–72`, `:96–105`.

Concord comparisons use the named snapshot and distinguish bounded code from accepted or proposed designs. The verdicts are research judgments. The strongest candidates are controlled studies of seeded influence and role trajectories, attributable feedback drafting, and derived summaries with source evidence. Their application remains an inference. `GOV-335.md:50–92`, `GOV-335.md:98–144`, `GOV-335.md:192–231`, `GOV-335.md:338–353`; P11.4 and P12.6, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–305`.
