# P-GOV-270: Mandrake against Concord

> [Study index](../../README.md) · [270 sources](../../README.md#p-gov-270) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-270. Code: [code record](../../README.md#p-gov-270) (historical locator `mandrake`), `be4f425ae75fd8d87898a60c0e6f15e391ec9271`. Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

Mandrake is a pre-alpha Python 3 framework for asynchronous software agents. It uses Protocheck to load role-based BSPL message schemas, an in-memory store to correlate messages, and reactors and timers to drive agent behavior. The Treatment experiment compares no recovery, retries, and forwarding a saved prescription under simulated UDP loss. No model provider calls were found. The checkout has 83 tracked files, seven of them pytest files, and 5,581 lines counting unterminated final lines. Several tests reference obsolete APIs. Licence file `LICENSE` contains MIT/Expat and requires retaining its notices in copies or substantial portions. `setup.cfg:1–44`, `mandrake/adapter.py:95–108,273–318`, `scenarios/treatment/treatment_experiment.py:25–45,79–105`, `tests/test_policies.py:1–8,49–65`, `LICENSE:1–13`.

## 2. What I read / did not read

- Read the 429-line `CONCORD-MAP.md` first and all 23 lines of `inputs/FACETS.md`. Consulted relevant entries in map details `A.md`–`D.md` and checked the cited Concord lines in the supplied snapshot. Read the research folder’s `README.md` (58 lines) and `AGENTS.md` (4 lines).
- Inventoried all 83 Mandrake paths. Read the handwritten `mandrake/` sources and grammar (12 files, 1,773 lines), the seven test files (465 lines), and Treatment source, schema and launchers (8 files, 719 lines). Checked Treatment’s 7-line `.gitignore` for result exclusions. Read all 45 other scenario files (1,511 lines), including the scenario notes, and the root README, licence, build metadata and Docker recipe.
- Sampled the generated `mandrake/policy_parser.py` (318 lines) and the vendored cron files (648 lines total). The policy analysis uses the handwritten grammar, converter and installation path. Used the nested Git metadata to verify HEAD and checked for local changes. Skipped Git object bodies.
- Read the 151-line `rounds/code-review-round-5/run/repos/R-GOV-270.md` and the 101-line `rounds/round-5-library-reading/run/notes/GOV-270.md`. References to **report** below identify earlier paper comparisons. Skipped the paper itself, external dependency source and other projects. No tracked trial logs or numeric plot inputs were found. `scenarios/treatment/.gitignore:1–7`, `scenarios/treatment/treatment_experiment.py:257–270`.

## 3. Comparison by facet

### 3.1 Current code (which Concord modules it overlaps)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The adapter separates schema lookup, local observations and transport. Its store distinguishes a repeated schema/key/payload from a conflicting reuse of the same key. `mandrake/adapter.py:95–108,131–192`, `mandrake/store.py:238–281`. | P9.2, `src/governance/impeachment-store.js:42–65`, `src/concord/governance/impeachment_store.py:164–225`, built SQLite journal with command replay and digest checks. P10.8, `src/governance/sandbox/runtime.js:242–309`, built local admission and effect recovery. | same idea, different approach | (inference) Use it as a comparison for the remote collector gap. Check identical redelivery, changed payload under the same operation ID, and loss of response after commit against the existing writers. |
| The runtime binds a role to callbacks and recovery timers. `mandrake/adapter.py:194–229,273–292`, `mandrake/scheduler.py:55–79`. | P9.9, `test/scheduler/harness.js:28–98`, built synthetic scheduler. P0.1/P0.5, `pyproject.toml:1–6`, `tests/PORT_MAP.csv:23–38`, partial Python port and complete runtime not found. | project has it, Concord does not | (inference) For a future Python process boundary, exercise event arrival, dispatch, attempted effect and result through the normal entry point. The Mandrake examples show why registering a callback alone is insufficient. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| BSPL declares known inputs (`in`), new bindings (`out`) and bindings that must be absent (`nil`). Schema matching applies all three predicates. The direct send path enforces a weaker set of checks. `scenarios/treatment/treatment.bspl:6–18`, `mandrake/schema.py:32–44`, `mandrake/store.py:171–236`. | P0.3, `DECISIONS.md:3–17`, decided governing register. P10.5/P10.6, `contracts/ADMISSION_KERNEL.md:3–9`, `src/governance/policy-worker.js:9–31`, built default-deny eligibility check. | same idea, different approach | (inference) For Python service parity under P0.1, use the same required-field and prior-state fixtures at both the “can I do this?” interface and the actual execution boundary. Mandrake demonstrates how those checks can diverge. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treatment fixes three roles and starts three processes. The 1,000 configured complaints count interactions. A founding roster, census and population lifecycle were not found. `scenarios/treatment/treatment.bspl:1–6`, `scenarios/treatment/treatment_experiment.py:25–45,205–219`, `scenarios/treatment/patient.py:22–40`. | P1.1, `DECISIONS.md:1160`, founding authority decided and count open. P1.3, `src/concord/population/registry.py:216–247`, built 300-living-identity ceiling. P1.4, `DECISIONS.md:176`, specified sealed counts and reservations. | Concord has it, project does not | None for selecting founders, apportionment or reserving population places. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The Contracting handler sketches one buyer comparing three bid instances and selecting a minimum. An electorate, ballots and collective thresholds were not found. `scenarios/contracting/contracting.bspl:2–9`, `scenarios/contracting/government.py:40–69`. | P2.1/P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, specified exact denominator, first-valid receipt and serialized close. P2.7, `qa/jon58/fixtures/replay.json:3–38`, `qa/jon58/README.md:49`, built fixture data with execution adapter pending. | Concord has it, project does not | (inference) The duplicate-delivery pattern can inform P2.7. The relevant case is repeated delivery of one admitted receipt with one recorded effect, including around close. Mandrake supplies no vote semantics. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treatment configures one endpoint per role. Its continuation policy lets Patient forward a copy to the same Pharmacist. Election, appointment or replacement code was not found in this workflow. `scenarios/treatment/configuration.py:9–33`, `scenarios/treatment/treatment.bspl:12–18`. | P3.1–P3.4, `DECISIONS.md:251,266,570–578`, specified phase elections, limited caretaker and judicial appointments. P3.2/P3.4, `docs/research/INSTITUTION_MAP_2026-11-12.md:114–116`, procedure gaps. | Concord has it, project does not | None for office selection or vacancy. The relay offers a delivery example after a separate lawful handoff has been established. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Three Treatment peers observe different parts of a case. Their adapter checks message consistency against local data. Courts, binding independent review and impeachment were not found. `scenarios/treatment/treatment.bspl:2–18`, `mandrake/adapter.py:131–192`. | P4.1, `DECISIONS.md:251,593–601`, specified courts and separated investigative powers. P4.7–P4.9, `src/governance/impeachment-service.js:113–160`, built JS close, proof and review boundaries. P4.12, `docs/proposals/GOVERNMENT_RECORDS.md:423–428`, custody choice left open in the proposal. | Concord has it, project does not | (inference) If there are separate proceedings stores, the keyed relay can suggest a delivery fixture for the charged-case handoff. Receipt delivery would leave panel selection, proof and competent review to their respective authorities. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The experiment chooses recovery behavior at startup and uses a checked-in expanded schema and handwritten message map. A constitutional amendment or policy enactment workflow was not found. `scenarios/treatment/treatment_experiment.py:25–45,79–105`, `scenarios/treatment/configuration.py:1–4,23–33`. | P5.1/P5.2, `DECISIONS.md:90,105`, decided entrenchment and scoped self-rule. P5.3, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:226–244`, specified policy-version rollout. | Concord has it, project does not | (inference) The explicit schema/map pair suggests a compatibility fixture for P5.3. A pending attempt should resolve to its pinned rule and message version across rollback and a later rollout. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Grading defines a join of answer and rubric on `(sID,qID)` with an AgentSpeak rule assigning 0 or 1 by literal equality. The normal adapter loop does not connect the enabled-message or inbound belief handlers. `scenarios/grading/grading.bspl:6–10`, `scenarios/grading/ta.asl:1–9`, `mandrake/adapter.py:331–381`, `mandrake/jason.py:62–65,135–148`. | P6.1/P6.2/P6.4, `DECISIONS.md:330,345–347,379`, specified defense, review, appeal and timing. P4.8, `src/governance/impeachment-service.js:113–141`, built JS proof and ballot boundary. | not comparable | (inference) Use only the keyed correlation pattern as a test for attaching evidence to the correct case and panel under P4.8. A payload mismatch or expired timer supplies no finding of misconduct. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Logistics assigns stages to Merchant, Wrapper, Labeler and Packer. The schema joins one order-level label to each item-level wrapping. The alternative handwritten packer makes the two arrival paths explicit. `scenarios/logistics/logistics.bspl:2–12`, `scenarios/logistics/traditional-packer.py:37–68`. | P7.1/P7.2, `DECISIONS.md:394,616–624`, specified staffing, assignments and express grants. Standing-office administration not found in the map. | same idea, different approach | (inference) Test a handoff with one shared record and multiple per-item results, arriving in either order. P7.1 staffing remains with the competent institution, while P9.7 handoff accepts only the right work and attempt. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Contracting sketches `Offer → Bid → Accept/Reject` keyed by `(contractID,bidID)`. It generates three invitations to one Contractor endpoint and chooses the lowest bid in a handler disconnected from the active loop. `scenarios/contracting/contracting.bspl:2–9`, `scenarios/contracting/configuration.py:14–23`, `scenarios/contracting/government.py:40–69`, `mandrake/adapter.py:325–359`. | P8.3, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:74–85,130–143`, specified advisory matching, declared tie/deadline rules and sealed-bid option. | same idea, different approach | (inference) Use the three invitations as a procurement fixture for a missing third response, tied amounts, late duplicates and one outcome notice per bid. |
| `Accept` binds `accepted` and `closed`. Want-WillPay declares `payment` but its messages never bind it. `scenarios/contracting/contracting.bspl:6–9`, `scenarios/contracting/government.py:49–66`, `scenarios/want-willpay/want-willpay.bspl:2–10`. | P8.1, `DECISIONS.md:731`, decided exact mutual assent and authoritative registration. P8.4, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:176–185`, specified evidence-based settlement. | differs from a decided point | (inference) Treat a bid award or willingness-to-pay message as a negative fixture for agreement formation and settlement. Neither should create an obligation, consume capacity or release a payment. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `Government` names the buyer endpoint in the Contracting example. The script defines a handler for soliciting and ranking bids. The inspected adapter never calls its `decision_handler` field. Standing governmental bodies were not found. `scenarios/contracting/contracting.bspl:1–10`, `scenarios/contracting/government.py:14–21,40–69`, `mandrake/adapter.py:109,221–249,325–359`. | P3.1/P3.2/P4.1, `DECISIONS.md:251,593–601`, House, Senate, Executive and judiciary specified, with Executive election details open. | Concord has it, project does not | None for jurisdiction, body composition or institutional checks. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Interest-group membership, affiliation tracking and collective advocacy not found. The role definitions allocate message participation. `scenarios/treatment/treatment.bspl:1–18`, `scenarios/contracting/contracting.bspl:1–10`, `mandrake/adapter.py:75–108`. | P11.1/P11.4, `DECISIONS.md:1108–1114`, decided Form boundary, and `docs/design/RELATIONAL_OBSERVATORY.md:3–23`, specified subgroup analysis. A formal interest-group sector is not found in the map. | nothing here | None for interest-group organization, authority or inference from affiliation. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Fixed roles and addresses coordinate work. Committee membership, procedure, lifecycle and continuing obligations were not found. `scenarios/logistics/logistics.bspl:1–13`, `scenarios/logistics/configuration.py:18–31`. | P7.1/P8.2, `DECISIONS.md:394,731`, specified substantive assignments and continuing agreements. `docs/research/INSTITUTION_MAP_2026-11-12.md:101`, selection remains open. | Concord has it, project does not | (inference) A delivery component could keep per-item messages keyed to work across an endpoint change. P8.2 would still supply the stable committee party and its lawful membership transitions. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A role, protocol and endpoint map configure each adapter. An async observation loop awaits schema reactors. The Doctor uses a fixed lookup. Startup tasks and timer policies act without incoming messages. `mandrake/adapter.py:64–108,221–229,273–318,331–359`, `scenarios/treatment/doctor.py:15–35`, `mandrake/scheduler.py:55–79`. | P9.3/P9.6, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–40`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:45–86`, specified enduring identities and controlled sessions. P0.5, `pyproject.toml:1–6`, complete runnable application not found. | project has it, Concord does not | (inference) Use a deterministic role process to exercise receipt delivery, restart and stop before adding model inference. Place authorization and protected writes outside the callback. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Role names and endpoints configure routing. Case keys and attempt UUIDs identify interactions. Grading gives two Student processes different ports and assigns separate `sID` values in the professor’s program. A durable identity registry was not found. `scenarios/treatment/configuration.py:9–33`, `mandrake/policies.py:24–37`, `scenarios/grading/prof.asl:11–20`, `scenarios/grading/lancelot.py:6–9`, `scenarios/grading/galahad.py:6–10`. | P1.6/P9.3, `src/concord/population/registry.py:227–247`, built registry creation, and `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–38`, specified separation of identity, sessions and credentials. | Concord has it, project does not | (inference) Use two holders of a role and a reused endpoint as fixtures for attribution. Delivery must preserve the registry identity, the particular session, and the case key independently. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Local context indexes messages by key hierarchy and retains one message per schema per context. Child contexts can inherit bindings. Policies keep active sets and can modify message metadata in the store. `mandrake/store.py:10–33,112–154,238–281`, `mandrake/policies.py:106–122,190–199`, `mandrake/scheduler.py:69–79`. | P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–132`, specified attributable raw history, derived memory, verified checkpoints and replay. P11.3, `docs/design/SEARCH_AND_RECORDS.md:3–9`, specified permission-filtered derived index. | same idea, different approach | (inference) Build a disposable per-case lookup over immutable authorized history for the P9.4 runtime gap. Test parent binding lookup, missing keys, sibling isolation and whether a policy can mutate retained evidence. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A new adapter allocates a fresh store. Starting the same role again supplies its configured address and code. Treatment’s copy preserves a case binding at another participant during an interaction. Identity reconstruction after restart or a model change was not found. `mandrake/adapter.py:95–108,310–323`, `scenarios/treatment/treatment.bspl:12–18`, `scenarios/treatment/treatment_experiment.py:205–233`. | P9.3–P9.5, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–40,106–131,159–187`, specified same-identity reconstruction and separate succession. Registry base built. | Concord has it, project does not | (inference) Separate a process restarting with the same address from verified restoration of the same identity. Exercise lost derived memory, a stale checkpoint, and changed grants before the fresh lease. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Local cron or interval ticks run a set of policies. Treatment uses a one-second sleep between policy passes and an activation-age threshold, with up to 500 messages proposed for sending per timed policy pass. The loop does not allocate agents, service floors or turns. `mandrake/scheduler.py:22–79`, `mandrake/policies.py:190–233`, `mandrake/adapter.py:168–192`, `scenarios/treatment/treatment_experiment.py:79–105`. | P9.6/P9.7, `DECISIONS.md:394,409`, specified allocator, independent checker and standby. P9.9, `test/scheduler/harness.js:28–98`, built synthetic harness. P9.10, `DECISIONS.md:439,1241`, production selection open and goals unranked. | not comparable | (inference) Test a separate delivery queue at 500 and above, including repeated eligibility, slow receivers and overdue items. Measure per-item age and forward progress. A per-pass cap and unordered active set offer no fairness guarantee. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treatment starts three local processes and selects service names or ports 8000–8002. UDP listeners bind all interfaces. Alternate TCP transport classes and example Docker manifests exist. No database or inference-provider call was found in the runtime reviewed. `scenarios/treatment/configuration.py:6–21`, `scenarios/treatment/treatment_experiment.py:205–219`, `mandrake/receiver.py:41–62,70–100`, `mandrake/emitter.py:175–217`, `mandrake/adapter.py:95–108`, `scenarios/logistics/docker-compose.yml:3–15`. | P9.1/P9.2, `src/concord/population/registry.py:186–205`, `src/governance/impeachment-store.js:7–21`, built embedded SQLite. P10.1, `docs/SECURITY_DOMAIN_CONTRACT.md:59–103`, specified Linux service separation. P10.8, `docs/GOVERNANCE_SANDBOX.md:109–115`, local collector built and remote binding open. | same idea, different approach | (inference) The three-process topology can inform a local producer, receiver and observer fixture. Establish readiness explicitly and use authorized endpoints before introducing independent process or network failures. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Python code installs handlers and timers. The adapter checks payloads against history and can stop transport. Timer shutdown is a TODO. The trial parent terminates Doctor and Pharmacist after Patient exits. `mandrake/adapter.py:168–192,273–323`, `scenarios/treatment/treatment_experiment.py:205–233`. | P5.1/P7.1, `DECISIONS.md:90,394`, decided and specified authority. P10.3/P10.8, `DECISIONS.md:701,716`, `src/governance/sandbox/runtime.js:242–309`, decided admission and audit rules with a built local implementation. | same idea, different approach | (inference) For the production stop gap, test stopping new work, pending timer callbacks, and an already admitted operation separately. Killing a worker should leave approved scope and outstanding recovery evidence intact. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| UDP receive discards the source address and hands decoded payloads to recipient-schema lookup. Send does not bind the schema sender to the executing role. BSPL `private` fields still cross the wire if the schema includes them and may appear in debug logs. `mandrake/receiver.py:17–29,56–62`, `mandrake/adapter.py:131–192`, `mandrake/emitter.py:11–14,60–66`, `scenarios/treatment/treatment.bspl:3–18`. | P10.1/P10.2, `DECISIONS.md:631–641`, `docs/SECURITY_DOMAIN_CONTRACT.md:59–103,208–242`, decided isolation and specified bounded capabilities. P10.7/P10.8, `src/governance/sandbox/runtime.js:178–196,242–267`, built local signed requests and authority rechecks. | differs from a decided point | (inference) Exercise plausible but unauthenticated traffic, wrong-role requests, malformed envelopes and disallowed logging in the future transport binding. Schema validity is one check before any protected effect or disclosure. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Retry follows the original route. Checkpoint sends Patient a copy of the existing prescription, which Patient can forward directly to Pharmacist while waiting for fulfillment. These are live observations in volatile stores. `scenarios/treatment/treatment_experiment.py:79–105,161–202`, `scenarios/treatment/treatment.bspl:6–18`, `mandrake/store.py:112–121`. | P9.7, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–185,198–214`, specified continuity and checked handoff. P9.12, `docs/design/ARCHIVIST_PUBLICATION.md:102–114`, proposed crash windows and receipt recovery. P10.8, `src/governance/sandbox/runtime.js:269–309`, built local resume. | same idea, different approach | (inference) Compare direct receipt redelivery with a permitted intermediary holding the exact signed receipt or opaque reference. Exercise lost first delivery, lost reply after commit and expired access, with one authoritative effect and explicit delivery uncertainty. |
| The adapter records an outbound observation before transport. The experiment separately counts unique cases with observed fulfillment. No persistent history reload or trial resume was found. `mandrake/adapter.py:174–192,310–323`, `scenarios/treatment/treatment_experiment.py:107–154,205–233`. | P9.2/P9.11/P9.13, `src/governance/impeachment-store.js:42–65`, `DECISIONS.md:671–686`, `docs/GOVERNANCE_SANDBOX.md:109–115`, built local journaling, specified records and remote collector open. | same idea, different approach | (inference) Keep attempt, delivery, observation, authorized commit and downstream application as separate states. Test a recipient that never observed a message and a writer that committed before the reply was lost. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Directed copies and forwards distribute typed facts. Grading question and answer strings are payloads in a scripted exchange. Debate, group deliberation and shared editing were not found. `scenarios/treatment/treatment.bspl:12–18`, `scenarios/grading/grading.bspl:6–10`, `scenarios/grading/prof.asl:1–23`. | P11.1/P11.2, `DECISIONS.md:1108–1114`, `relational design evidence:22–36`, decided forum/official-record boundary with a proposed handoff. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:3–23`, specified analysis. | same idea, different approach | (inference) Carry a stable source reference and attribution when relaying a permitted discussion event. Test that a forward, duplicate or reaction carries no governmental effect. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Python 3 with `asyncio`, UVLoop/AioRun, an external BSPL parser, TatSu policy grammar and an AgentSpeak bridge. The Git dependencies for Protocheck and Spearmint have no revision pins in the manifest. `setup.cfg:11–28`, `mandrake/adapter.py:1–25,310–318`, `mandrake/jason.py:3–20`. | P0.1, `DECISIONS.md:1207`, decided Python for application and tests with JavaScript checks retained. `pyproject.toml:1–6`, `package.json:1–28`, `tests/PORT_MAP.csv:23–38`, partial implementation and Python dependency list empty. | same idea, different approach | (inference) The policy and transport separation can be evaluated with ordinary Python interfaces. Any third-party parser would need an exact pin and parity evidence for the contract it reads. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| BSPL describes sender, recipient, keys and binding constraints. The default wire representation is JSON payloads in arrays. AgentSpeak terms are a local programming representation. `scenarios/treatment/treatment.bspl:1–18`, `mandrake/emitter.py:11–14,31–58`, `mandrake/message.py:97–110`. | P8.7, `docs/COIN_MODEL_E_INTERFACE_V0.1.md:33–47`, specified typed mechanics and ordinary text channels. P9.6, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, specified opaque protected envelope. P10.5/P10.7, `contracts/admission.js:3–88`, `src/governance/sandbox/runtime.js:178–196`, built canonical signed admission profile. | same idea, different approach | (inference) Specify each service handoff by its required inputs, newly recorded outputs and conditions that disable it. Use Concord’s canonical envelope and scope rules for the actual exchange. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Asynchronous, directed messages can interleave across cases. Treatment uses request, fulfillment and relay. Logistics adds two prerequisites that can arrive independently. `scenarios/treatment/treatment.bspl:6–18`, `scenarios/treatment/patient.py:22–40`, `scenarios/logistics/logistics.bspl:6–12`, `scenarios/logistics/traditional-packer.py:53–68`. | P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–76`, specified durable ordering for authoritative races. P6.7, `docs/proposals/IMPEACHMENT_APPEALS.md:173–188`, proposed ordered turn boundaries. P8.1, `docs/AGREEMENT_LIFECYCLE.md:33–65`, specified append-only offers and assent. | same idea, different approach | (inference) Vary asynchronous arrival order in delivery tests while preserving the authoritative order for admission, close or settlement. For a two-input join, test both arrival orders and duplicate delivery of each input. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treatment configures 1,000 cases, five iteration indices, a 30-second timeout checked by polling, six loss-role sets and loss settings of 1%, 5% and 25%. Loss is sampled per UDP datagram after destination batching. The emitter counts packet attempts before the drop gate. `scenarios/treatment/treatment_experiment.py:25–45,107–115,147–158,236–254`, `mandrake/emitter.py:31–66`. | P12.1/P12.3, `research/jon127/REPORT.md:17–33`, `docs/research/SIMULATION_AND_RESILIENCE.md:145–157`, built synthetic comparisons and queue study with evidence limits. P10.8, `docs/GOVERNANCE_SANDBOX.md:109–115`, remote collector failure model open. | same idea, different approach | (inference) Borrow the comparison between no recovery, retry and relay under different failed links. Pin the random draws and report attempts, actual sends, observations and committed outcomes for every role. Include correlated loss from batching and sustained outage as distinct conditions. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treatment is a synthetic workload on three software processes. It compares no recovery, retry and checkpoint relay under injected message loss and counts distinct cases with observed fulfillment. See §§3.22 and 3.27 for the recovery routes and loss settings, and §6 for the baseline cutoff discrepancy. `scenarios/treatment/treatment_experiment.py:25–45,117–154,205–219`, `mandrake/emitter.py:60–66`. | P12.1, `research/jon127/REPORT.md:7–14,17–33`, built synthetic scheduler comparison with a checker stub. P12.3, `docs/research/SIMULATION_AND_RESILIENCE.md:38–66,145–157`, built queue study of outage backlog and recovery capacity with real-world calibration open. | same idea, different approach | (inference) Use the same workload and a recorded fault schedule across recovery variants. Record completions, age of unfinished work at a common cutoff, and duplicate effects. This adds a transport failure case to P12.3 and preserves the paired-comparison design of P12.1. |
| The Doctor’s response is a fixed lookup and the Pharmacist sets `done=True` from a matching message. There is no variation of model, reflection, planning or social behavior in the experiment grid. See §3.14. `scenarios/treatment/doctor.py:15–35`, `scenarios/treatment/pharmacist.py:14–20`, `scenarios/treatment/treatment_experiment.py:25–45`. | P12.5, `docs/GENERATIVE_AGENTS_ANALYSIS.md:133–156`, researched evidence on interview believability and information diffusion. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–305`, proposed controls and measures for behavior, emergence and governance. | not comparable | (inference) A scripted trace with a known fulfillment outcome could check whether the P12.6 instrumentation distinguishes an attempted message, an observed message and actual task completion before it measures model behavior. |
| Treatment models a prescription workflow. Contracting sketches a single buyer-side bid decision, as described in §§3.4 and 3.11. A test of a human governing institution, legal procedure or collective decision rule was not found. `scenarios/treatment/treatment.bspl:1–19`, `scenarios/contracting/government.py:40–69`. | P12.4, `docs/specs/bootstrap-impeachment-approved-v1.md:17–19`, `docs/proposals/IMPEACHMENT_APPEALS.md:7–11`, researched U.S. analogies for separated impeachment functions, notice, records and mandate. | nothing here | Nothing here for evaluating the human-government analogies. The experimental treatment is transport loss and recovery, and the outcome is observed fulfillment. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Stable operation key with fresh attempt ID | Adapt | Treatment retains `sID` across reminder schemas while the mapper creates a new UUID. Store separately distinguishes identical payload from conflicting reuse. `scenarios/treatment/treatment.bspl:6–18`, `mandrake/policies.py:24–37`, `mandrake/store.py:266–281`. | P2.7, P9.2, P10.8 | Low for fixtures. Medium for linking gateways and writers. Treating each retry as a new operation risks duplicate effects. |
| Application progress distinct from delivery | Adopt | Patient completes a case only on observing `FilledRx` or `RetryFilledRx`, once per `sID`. `scenarios/treatment/treatment_experiment.py:107–115,138–145`. Concord’s local commit and outcome delivery are already distinct. `docs/GOVERNANCE_SANDBOX.md:109–115`. | P9.12, P10.8 | Low for explicit metrics and assertions. Higher where human or external work needs independent evidence. |
| Authorized checkpoint relay | Investigate | Doctor sends a separate copy that supports an onward route after a lost original. `scenarios/treatment/treatment.bspl:12–18`, `scenarios/treatment/treatment_experiment.py:89–105,170–200`. | P9.7, P9.12, P10.3 | Medium to high. Requires current access, pinned scope, integrity checks and a writer that can reconcile outcomes. Adds a disclosure and custody surface. |
| Keyed join for multiple prerequisites | Adapt | Logistics correlates an order label with several item wrappings. The handwritten alternative explicitly handles either arrival order. `scenarios/logistics/logistics.bspl:6–12`, `scenarios/logistics/traditional-packer.py:37–68`. | P4.8, P7.1, P8.4 | Low for fixtures, medium for runtime correlation. An incomplete join must leave the result pending. |
| Typed enablement and actual send parity | Adapt | `match()` checks all input and nil bindings, while direct send has early return and batch-only nil checks. `mandrake/schema.py:32–44`, `mandrake/store.py:180–234`. | P0.1, P10.5, P10.6 | Medium. Reuse the intended invariants and run identical checks at the final guarded boundary. |
| Advisory procurement example | Adapt | Contracting sketches invitations, price selection and notices but its active adapter never calls the decision handler. The award path has no explicit stable tie-break. `scenarios/contracting/government.py:40–69`, `mandrake/adapter.py:325–359`. | P8.1, P8.3 | Low as a test design. High as an agreement mechanism because it lacks the authoritative formation steps. |
| In-memory bindings as a disposable projection | Adapt | Hierarchical contexts offer useful locality but retain mutable message objects and one current schema entry per context. `mandrake/store.py:10–33,112–154`, `mandrake/policies.py:190–199`. | P9.4, P9.13, P11.3 | Medium. Enforce read authorization and rebuildability. A policy must never be able to alter the underlying record. |
| Recovery policy lifecycle keyed to the case | Adapt | A fulfillment can leave additional active copies scheduled because removal resolves one message. The cap runs over an unordered set. `mandrake/policies.py:190–233`, `mandrake/store.py:69–78`. | P9.7, P9.10, P10.8 | Medium. Track terminal progress and next eligible retry by case, while retaining per-attempt evidence. |
| Batch-level measurement and loss injection | Investigate | Greedy destination batching changes the relation between messages and datagrams, and attempts are counted before drops. `mandrake/emitter.py:31–66`. | P10.8, P12.3 | Medium. Useful as fault injection after defining a workload. Risk of misreading correlated loss or treating Patient-only results as system-wide. |
| Payload shape as proof of authority | Reject | The active receive path discards sender address and performs schema and local-history checks. `mandrake/receiver.py:17–24,56–62`, `mandrake/adapter.py:131–153`. | P10.1, P10.2, P10.7 | High impact if reused at a protected boundary. Preserve authenticated actors, grants and signed exact scope. |
| Shared adapter globals and mutable evidence | Avoid (a failure to learn from) | Constructor default emitter and schema injection can share state across otherwise distinct adapters. The scheduler hands policies the mutable store. `mandrake/adapter.py:64–72,95–129`, `mandrake/scheduler.py:69–79`. | P9.4, P10.1 | Low to catch in a two-adapter isolation fixture, high impact if state or authority crosses identity boundaries. |
| Unwired handlers and obsolete tests counted as implementation | Avoid (a failure to learn from) | Secondary examples register enabled/decision handlers, but the active loop calls reactors. Tests reference absent `mandrake.history` and `prepare_send`. `mandrake/adapter.py:231–271,325–381`, `scenarios/logistics/packer.py:14–17`, `scenarios/contracting/government.py:40–69`, `tests/test_policies.py:8,61–65`. | P0.1, P0.5, P9.9 | Low to moderate. Require actual observation, dispatch and recorded result through the normal entry point. |

## 5. Works well together with

- **Rules, language and control.** (inference) BSPL-style prerequisites would complement a closed, versioned message contract, signed grants and a dedicated writer. The protocol can explain why a message is eligible and the writer can check whether the corresponding effect is authorized. `mandrake/schema.py:32–44`, `mandrake/store.py:203–236`. P10.5–P10.8, `contracts/ADMISSION_KERNEL.md:3–9`, `src/governance/sandbox/runtime.js:242–309`.
- **Memory, identity and failures.** (inference) An authorized relay needs a durable outbox, a consumer checkpoint, a current-access check and a way to reconcile a lost response. A relay can deliver an existing result under its original attribution while the receiving writer determines its current effect. `scenarios/treatment/treatment.bspl:12–18`, `mandrake/adapter.py:174–192`. P9.4/P9.12/P10.8, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:108–131`, `docs/design/ARCHIVIST_PUBLICATION.md:102–114`, `src/governance/sandbox/runtime.js:279–309`.
- **Teams, economy and disputes.** (inference) The keyed joins would complement a registry of terms, requirements, signers and milestone evidence. Evaluate each required input against its own authoritative source before recording completion. The bid, label or rubric can arrive independently of that decision. `scenarios/contracting/contracting.bspl:6–9`, `scenarios/logistics/logistics.bspl:6–12`, `scenarios/grading/grading.bspl:6–10`. P4.8/P8.1/P8.4, `src/governance/impeachment-service.js:113–141`, `DECISIONS.md:731`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:176–185`.
- **Scheduler and servers.** (inference) A local retry timer needs bounded queues, explicit receiver readiness, a controlled clock and per-case retry state. An independent fault injector could then vary transport loss or collector availability while the approved scheduler and checker retain control of allocations. `mandrake/policies.py:215–233`, `mandrake/scheduler.py:55–79`, `scenarios/treatment/treatment_experiment.py:205–233`. P9.6/P9.9/P10.8, `DECISIONS.md:394`, `test/scheduler/harness.js:28–98`, `docs/GOVERNANCE_SANDBOX.md:109–115`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **Direct validation is weaker than matching.** The dependency loop returns on the first successful input and can exit on a miss. The output check tests freshness but does not require all output values to be supplied. The direct nil check takes bindings from earlier emissions in the batch, while the matcher tests stored bindings. The Treatment schemas define Reassurance and Prescription as alternatives, but the experiment’s Doctor attempts only Prescription. `mandrake/store.py:171–236`, `mandrake/schema.py:9–44`, `scenarios/treatment/treatment.bspl:8–13`, `scenarios/treatment/doctor.py:27–35`.
- **Context lookup and isolation have failure paths.** The matcher accesses `c.bindings[p]` before checking whether the binding exists. Schema injection changes the external Message class constructor and reattaches shared schema objects to an adapter. The default emitter is instantiated in the constructor signature. (inference) Same-process adapters can share a transport or match against the wrong local store. `mandrake/store.py:123–154`, `mandrake/adapter.py:64–72,95–129`, `mandrake/schema.py:32–44`.
- **Checkpoint completion can leave work active.** Doctor can generate multiple copies with distinct attempt keys. Fulfillment deactivation looks up one matching message and removes at most that instance for the schema. (inference) Other copies can continue forwarding after completion. The one-second age threshold is measured from activation, and the 500-instance cap is per pass. The optional backoff checks `last-retry`, which the Treatment policy path does not populate. `scenarios/treatment/treatment_experiment.py:89–105,170–200`, `mandrake/policies.py:24–37,190–233`, `mandrake/store.py:69–78`, `mandrake/scheduler.py:14–19,47–79`.
- **Transport success and shutdown have weak evidence.** Malformed JSON has no local decode recovery in the UDP processing loop. The connection-lost callback refers to an unqualified `adapter`. The single-message and final bulk flush paths lack a final MTU check. The adapter’s stop method leaves timer cancellation unspecified. `mandrake/receiver.py:13–29,56–67`, `mandrake/emitter.py:31–58`, `mandrake/adapter.py:273–284,320–323`.
- **Baseline timing and missing trials can distort results.** The report’s A1.24 says the paper describes stopping the baseline after more than a second without completion. The code stops on equal counts at consecutive polls about 0.1 seconds apart. The result callback removes counters without defaults, and the parent catches queue errors broadly and does not drain after Patient exits. (inference) A zero-reception trial or a late result can be lost from aggregation. `scenarios/treatment/treatment_experiment.py:109–123,147–154,221–233`, `mandrake/adapter.py:142–153`. **Report** `R-GOV-270.md:34`.
- **Several alternate paths remain in the tree.** The handwritten Logistics packer is commented out in the launcher. Prescription keeps separate ACK and forward schemas and commented ACK wiring. The installed Treatment path uses fluent Python policies and explicit schema maps. The text converter references undefined `Acknowledge`, and the normal YAML loader does not call it. The notes describe limits of observation reactors and enabled handlers. The retained code establishes alternate designs and incomplete wiring. A decision to abandon those approaches was not found. `scenarios/logistics/start.sh:4–6`, `scenarios/prescription/doctor.py:40–47`, `scenarios/prescription/prescription-ack.bspl:6–14`, `scenarios/prescription/prescription-forward.bspl:6–13`, `scenarios/scenarios.org:9–37`, `mandrake/policies.py:44–95`, `mandrake/adapter.py:286–308`.

## 7. Limits of this sheet

This is a static comparison. No files changed, and no project code, tests, simulations or network operations were run. Assertions about failure paths come from source inspection. The experiment configuration is visible, but original runs, exact dependency revisions and the external duration instrumentation were unavailable. The earlier report describes near-complete runs with both recovery policies and says Checkpoint throughput was less sensitive to Doctor-only loss. Those are paper findings reported by the earlier review. The checkout establishes the configured workload and metrics. `setup.cfg:17–28`, `scenarios/treatment/treatment_experiment.py:25–45,138–145,236–254`. **Report** `R-GOV-270.md:100–101,106,148`.

Mandrake’s commit was verified from its own `.git`. The supplied Concord copy has 427 files and no `.git` of its own. Develo d196596 is the revision label supplied in the brief and map. It could not be independently resolved from the copy. `CONCORD-MAP.md:3`, `A.md:3–9`.

The verdicts are research judgments for comparison. Any reuse of code remains subject to its licence and Concord’s case-by-case owner approval. `LICENSE:1–13`. P0.1, `DECISIONS.md:1207`.
