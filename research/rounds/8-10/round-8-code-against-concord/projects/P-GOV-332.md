# P-GOV-332: Modelling Political Coalition Negotiations Using LLM-based Agents against Concord

> [Study index](../../README.md) · [332 sources](../../README.md#p-gov-332) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-332. Code: [code record](../../README.md#p-gov-332) (historical locator `printed listing `). Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.
Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

The 139-line Markdown extract contains one pseudocode algorithm and five English prompt templates. It sketches two party representatives negotiating manifesto statements. An outer loop picks a statement, and an inner loop picks actions and can stop early. Prompts elicit support, opposition, revised wording, or a conditional exchange of support. There is no executable programming language, framework, provider call, or test in the extract. The paper reports GPT-3.5-turbo and LLaMa 7B/13B chat experiments (report A1.22). No licence file found. The listing cannot be copied for reuse. Only its ideas can be reused. [`GOV-332.md:1–139`]

## 2. What I read / did not read

- Read the complete assigned [code record](../../README.md#p-gov-332) (historical locator `printed listing GOV-332.md`) (139 lines), `rounds/code-review-round-7/run/repos/R-GOV-332.md` (90 lines, cited as **report**), and `rounds/reading-round-2/notes/GOV-332.md` (61 lines). Code citations below are relative to the assigned code folder. That folder has no `.git` entry or licence file.
- Read `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` first and in full (429 numbered lines, 428 newline characters), then all of `rounds/round-8-code-against-concord/inputs/FACETS.md` (23 lines). Read relevant rows in map sections `A.md` (214 lines), `B.md` (203), `C.md` (229), and `D.md` (235), and the research `README.md` (58).
- Located the paper through `REGISTER-FILES.csv:182`. Read targeted passages in [source record](../../README.md#p-gov-332) (historical locator `ARXIV-2402.11712.html`) (1,767 lines, cited as **paper HTML**) for the title, rights notice, annotation, policy design, experimental settings, results, and limitations. The registered hashes matched the local HTML and code extract. Skipped the PDF, unrelated HTML sections, and other projects’ code and sheets.
- Checked cited line ranges in `Concord (d196596) / `. Snapshot file lengths were `DECISIONS.md` (1,312), `package.json` (30), `pyproject.toml` (6), `src/concord/population/registry.py` (379), `src/concord/governance/impeachment_store.py` (309), `src/governance/eligibility.js` (238), `src/governance/bootstrap-impeachment.js` (296), `src/governance/impeachment-service.js` (252), `src/governance/agt-adapter.js` (145), `src/governance/policy-worker.js` (35), `src/governance/sandbox/runtime.js` (318), and `test/scheduler/harness.js` (104).
- Also checked snapshot excerpts in `docs/AGREEMENT_LIFECYCLE.md` (187), `docs/ECONOMY_MARKETPLACE_CONTRACT.md` (269), `docs/IDENTITY_PERSISTENCE_CONTRACT.md` (303), `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md` (287), `docs/SECURITY_DOMAIN_CONTRACT.md` (456), `docs/GOVERNANCE_SANDBOX.md` (178), `docs/PROJECT_STATUS.md` (50), `docs/GENERATIVE_AGENTS_ANALYSIS.md` (399), `docs/design/POPULATION_VOTING_BOUNDARIES.md` (132), `docs/design/RELATIONAL_OBSERVATORY.md` (23), `docs/proposals/GOVERNMENT_RECORDS.md` (460), and `relational design evidence` (36). Concord paths below are relative to that snapshot.
- Reread Part 12 of the map for §3.28. Checked additional snapshot excerpts in `research/jon127/comparison.mjs` (77 lines), `docs/research/synthetic-queue/simulate.py` (155), `docs/specs/bootstrap-impeachment-approved-v1.md` (279), `impeachment design evidence` (299), `docs/proposals/IMPEACHMENT_APPEALS.md` (220), and `historical design evidence` (92).

## 3. Comparison by facet

### 3.1 Current code (which Concord modules it overlaps)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Sketches a statement-level loop with an early exit and decisions expressed through prompts. No executable module. `GOV-332.md:5–24`, `GOV-332.md:59–82` | The JS scheduler harness runs bounded synthetic rounds, checking proposals and handling failure. P9.9, `test/scheduler/harness.js:28–73`, built research harness. The closest substantive counterpart is the negotiation lifecycle. P8.1, `docs/AGREEMENT_LIFECYCLE.md:4–8,33–51`, specified. | not comparable | (inference) Use independently written research scenarios for the P8.1 implementation gap. There is no source module to integrate into that lifecycle or the scheduler harness. |
| Uses party labels, stance responses, and abstract trajectories. No registration, franchise, or case journal. `GOV-332.md:12–24`, `GOV-332.md:30–53` | Python population creation and capacity, JS franchise transitions, and Python case journaling. P1.3/P1.6, `src/concord/population/registry.py:216–247`, built; P2.3, `src/governance/eligibility.js:29–55`, built; P9.2, `src/concord/governance/impeachment_store.py:174–224`, built. | Concord has it, project does not | No direct overlap with those modules. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Gives the model role, tone, strategy, and allowed-action instructions. The loop has symbolic bounds and an abstract stopping rule. `GOV-332.md:13–18`, `GOV-332.md:30–35`, `GOV-332.md:43–53,64–82` | The canonical decision register records governing authority and scope. The JS admission worker requires default deny and validates exact policy fields. P0.3, `DECISIONS.md:3–17`, decided; P10.6, `src/governance/policy-worker.js:9–25`, built. | not comparable | (inference) Use the action menu as experimental instructions. Independently check the action and its prerequisites before a result enters the specified P8.1 lifecycle, `docs/AGREEMENT_LIFECYCLE.md:49–67`. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The template casts a representative opposite one named counterpart. The listing has no population, creation, or departure routine. `GOV-332.md:12–24`, `GOV-332.md:30–41`, report A1.7 | The owner sets the founding count before launch. The registry enforces a ceiling of 300 living identities. P1.1, `DECISIONS.md:1155–1160`, decided who and when, count open; P1.3, `src/concord/population/registry.py:216–247`, built. | Concord has it, project does not | (inference) The pair is a unit for studying bilateral negotiation. It provides no evidence for the open founding count or capacity needs. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `SUPPORT` and `OPPOSE` express stances on inclusion. The abstract stop test neither identifies ballots nor counts them. `GOV-332.md:15–18`, `GOV-332.md:43–53,125–136` | Formal votes use an authenticated opening roll, first accepted receipts, and exact denominator and threshold rules. P2.1/P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, specified. Unofficial discussion signals carry no ballot authority. P11.2, `relational design evidence:28–36`, decided boundary. | Concord has it, project does not | (inference) A model’s `SUPPORT` response is a useful negative case for P2.2 integration. Its presence should leave the ballot receipt set and tally unchanged. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompt supplies the representative role. Elections, appointments, vacancies, and replacement are not found. `GOV-332.md:12–24`, `GOV-332.md:30–41` | Phase elections, judicial nomination and confirmation, and caretaker continuity. P3.1/P3.3/P3.4, `DECISIONS.md:266,570–578`, specified, with judicial vacancy text incomplete in the map. | Concord has it, project does not | No appointment or replacement mechanism to transfer. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The counterpart can disagree or counter. `Critique` takes a trajectory and reward. Courts, impeachment, and independent review of authority are not found. `GOV-332.md:19–24`, `GOV-332.md:59–82` | The bootstrap planner checks panel maturity. JS stage close requires a panel-bound ballot receipt and, for a passing trial, a proof attestation. P4.3/P4.8, `src/governance/bootstrap-impeachment.js:238–252`, `src/governance/impeachment-service.js:113–141`, built at their stated scopes. | Concord has it, project does not | No case, proof, or review authority to transfer. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `REFINE` requests a rewrite of a negotiable statement. `Critique` updates policy symbols in the pseudocode. Constitutional amendment, jurisdiction, and ratification are not found. `GOV-332.md:19–24`, `GOV-332.md:88–97` | Article 0 and the joint Articles 20–21 package are entrenched. Ordinary self-rule stays within lawful jurisdiction. P5.1/P5.2, `DECISIONS.md:90,105`, decided or specified. | not comparable | (inference) A wording proposal could illustrate draft revision under P8.1. It offers no mechanism for a constitutional change under P5.1. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The follow-up prompt assumes prior disagreement. There is no adjudication, breach or cure determination, sanction, or appeal in the listing. `GOV-332.md:15–24`, `GOV-332.md:59–82` | Defense and appeal are specified. The Supreme Board reviews law independently and defers on facts unless clearly unsupported. Agreement breach and cure have their own notice and referral process. P6.1/P6.2, `DECISIONS.md:330,345–347`, specified; P8.2, `docs/AGREEMENT_LIFECYCLE.md:93–100`, specified. | Concord has it, project does not | (inference) Keep a negotiation deadlock distinct from a breach of a registered obligation when testing the P8.2 boundary. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A prompt assigns a representative and names the party and counterpart. Team membership, qualifications, and office grants are not found. `GOV-332.md:30–41`, `GOV-332.md:59–63` | Staffing rules consider qualifications, workload, continuity, and multiple initiatives. The planner consumes distinct office, identity, and eligibility records. P7.1, `DECISIONS.md:394`, specified; P4.5, `src/governance/bootstrap-impeachment.js:140–154`, built planner input. | Concord has it, project does not | (inference) A future P8.1 negotiation interface could test that a prompted role can draft proposals while assent still requires verified representative authority. P8.1, `docs/AGREEMENT_LIFECYCLE.md:20–24,47–51`. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `REFINE` requests new wording. `COMPROMISE` asks which previously opposed statement to support. The follow-up presents that support as conditional on reciprocal support for the current statement. `GOV-332.md:88–97,103–114,120–136` | Immutable revisions and counteroffers, plus bilateral alternating offers and advisory package matching. P8.1/P8.3, `docs/AGREEMENT_LIFECYCLE.md:33–51`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:74–85`, specified. | same idea, different approach | (inference) Use the two linked terms as one proposed package with exact revision references. The P8.1/P8.4 integration case is whether either term changing invalidates assent to the whole package. P8.4, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:145–155`, specified. |
| A prompt requests support or opposition to the proposed trade. Authenticated assent, capacity checks, settlement, and a registration receipt are not found. `GOV-332.md:120–136`, `GOV-332.md:12–24` | Binding effect requires exact mutual assent, lawful authority and scope, and registration. P8.1, `DECISIONS.md:731`, `docs/AGREEMENT_LIFECYCLE.md:16–24,47–67`, decided and specified. | not comparable | (inference) Treating a requested SUPPORT answer as binding effect would cross this boundary. Use the response as an advisory negotiation event. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The representatives discuss forming a coalition. No chamber, Executive, judiciary, seat allocation, jurisdiction, or governing workflow is shown. `GOV-332.md:12–24`, `GOV-332.md:30–41` | A population-based House, division-based Senate, elected Executive, and tiered judiciary. P3.1/P3.2/P4.1, `DECISIONS.md:251,570–576`, decided structure and specified procedures. | Concord has it, project does not | No evidence about allocating seats, forming an office, or exercising governmental powers. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Party names and statement-importance scores express a side’s interests. Group formation and membership changes are not found. `GOV-332.md:30–49,59–78` | The Form owns group and discussion state. Concord’s observatory design distinguishes formal affiliation from observed behavior on the same proposition. A distinct governmental interest-group sector is not found in the map. P11.1/P11.4, `DECISIONS.md:1108–1114`, `relational design evidence:28–36`, `docs/design/RELATIONAL_OBSERVATORY.md:3–21`, decided boundary and specified analysis. | same idea, different approach | (inference) Use the same proposition and different assigned priorities to evaluate the P11.4 matched-event gap. Keep the assigned affiliation, stated stance, and observed change as separate fields. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| One representative faces a counterpart. Committee membership, delegation, and continuity are not found. `GOV-332.md:30–41,120–136` | Committees control lawful substantive assignments and retain their party position across membership changes. P7.1/P8.2, `DECISIONS.md:394,731`, `docs/AGREEMENT_LIFECYCLE.md:23–29`, specified. | Concord has it, project does not | (inference) A committee could use a bargaining draft, but this listing offers no evidence for committee selection or continuity. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A model is prompted to represent a party, weigh both platforms, and choose actions. The two-level loop does not show how it invokes these prompts. Agent creation, message dispatch, and execution code are not found. `GOV-332.md:12–24,30–53,59–82` | An execution session is temporary and attaches to one enduring, living identity. The status record does not establish a complete integrated runtime. P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–34,64–80`, specified; P0.5, `docs/PROJECT_STATUS.md:9–13`, dated status evidence. | same idea, different approach | (inference) A narrow experimental agent could receive a versioned role brief and an exact proposition from a runner. Record role, prompt, and model separately when investigating behavior under P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279`. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| `$PARTY`, `$OPPOSING-PARTY`, and policy subscript `i` distinguish participants. Issuance, durable identity, and credential verification are not found. `GOV-332.md:19–24,30–41` | The registry stores ID, division, class, creator, route, and authority reference. Identity persists across sessions and credential changes. P1.6, `src/concord/population/registry.py:227–240`, built registry; P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, specified. | Concord has it, project does not | (inference) Two people using the same party label are a useful check that an agreement interface keys drafts and assent by distinct actor and party identifiers. P8.1, `docs/AGREEMENT_LIFECYCLE.md:35–49`, specified. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prompts take reflection, prior explanations, and an earlier opposed-statement list. The pseudocode names trajectories. How the list or reflection is built, retained, and retrieved is not found. `GOV-332.md:19–24,36–41,59–63,103–107` | Raw attributable history and derived private autobiographical memory have separate storage roles. Reconstruction replays verified history and regenerates derived memory when inputs or versions differ. P9.3/P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–59,118–131`, specified. | same idea, different approach | (inference) Investigate a bounded view containing a summary with source references and a structured opposition list keyed to exact statement revisions. Compare those inputs with a transcript-only condition in P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`, proposed. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A template receives both a party label and past context. No demonstrated binding of that context to the same agent after restart, model change, or memory loss is present. `GOV-332.md:30–41,59–63,103–107` | Verified reconstruction checks same-identity storage and current authority. Authorized succession uses a separately issued identity. P9.4/P9.5, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:106–131,159–187`, specified. | Concord has it, project does not | (inference) P9.4 could use a case where the reflection is missing or belongs to a different actor. A shared party label supplies no basis for importing it. The extract offers no recovery implementation. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Chooses which statement to consider next, bounds rounds symbolically, and checks an early exit. No actor dispatch, missed-turn behavior, or timeout recovery is shown. The three-round setting is paper-only. `GOV-332.md:13–24`, report A1.10–A1.12 | Production design separates allocation, priority, checking, and authorization. The synthetic harness checks fallback allocations. Production goals remain unranked. P9.6/P9.9/P9.10, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:34–45,131–142`, `test/scheduler/harness.js:45–73`, `DECISIONS.md:1241`, specified, built harness, and open selection. | not comparable | (inference) Compare fixed, randomly ordered, and model-selected statement agendas inside a negotiation task under P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. This comparison supplies no evidence for selecting a capacity scheduler under P9.10. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Supplies pseudocode and prompts. No server, database, process topology, credentials, or provider adapter is shown. GPT-3.5-turbo and LLaMa are paper experiment details. `GOV-332.md:5–24,27–137`, report A1.22 and reproduction notes | The local JS sandbox and collector use separate SQLite connections. Production Linux design specifies dedicated service identities and isolation. P10.1/P10.7, `src/governance/sandbox/runtime.js:14–24,55–73`, `docs/SECURITY_DOMAIN_CONTRACT.md:87–102`, built local subset and specified production design. | Concord has it, project does not | (inference) A future research runner would need its own model adapter and pinned settings. The extract provides no evidence for provider choice, hosting, or production isolation. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272`, proposed. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Template authors set role and available choices. Symbolic limits and `β(s)` can stop the inner loop. Who may interrupt, what state survives, and how permissions are enforced are not found. `GOV-332.md:13–18,30–35,64–82` | The local sandbox verifies signed requests, scoped grants, versions, and expiry. It preserves admitted work and pauses effects on audit failure. P10.7/P10.8, `src/governance/sandbox/runtime.js:176–194,242–266,279–308`, built local subset. | Concord has it, project does not | (inference) A research runner could enforce per-statement budgets and record agreed, exhausted, and interrupted outcomes explicitly. The stop signal supplies no grant, cancellation, or effect under P10.8. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The opening system sentence tells the model to disregard earlier instructions. Templates contain fields for counterpart statements and explanations and request a choice from prior statements. Escaping, validation, and refusal handling are not found. `GOV-332.md:30–41,59–63,103–114`, report §B7–B9 and §Bugs | Protected domains require express scope and isolated writers. Local admission checks the signed envelope, action, resource, purpose, and version. P10.1/P10.7, `docs/SECURITY_DOMAIN_CONTRACT.md:24–52`, `src/governance/sandbox/runtime.js:176–194,250–251`, specified and built local subset. | Concord has it, project does not | (inference) Under P12.6’s authority-boundary study, assess whether a valid-looking unknown or stale statement reference is rejected without state change, and whether embedded instructions remain quoted data. `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297`. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Shows a lower-level state/action tuple and an upper-level state/`p` sequence. No stored logs, durable checkpoints, replay, or retry protocol appear in the assigned artifact. `GOV-332.md:19–24`, report §B1–B3 and §Logs | The file-backed impeachment journal persists ordered events and version-checked command results. Reconstruction requires a verified history position. P9.2/P9.4, `src/concord/governance/impeachment_store.py:141–159,174–224`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–98,118–131`, built journal and specified reconstruction. | Concord has it, project does not | (inference) A research trace could tie each agenda choice to its subordinate actions, exact revisions, invalid outputs, and stop reason. Preserve observed outputs before generating reflection so replay can reconstruct what the agents actually saw under P9.4. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompts have fields for the counterpart’s action and explanation, the respondent’s party-specific importance score and negotiation context. A specialist prompt solicits wording reflecting both sides’ priorities. `GOV-332.md:36–53,59–82,88–97` | The Form owns attributable threads and discussion. Concord can analyze permitted responses to the same proposition with exposure and disagreement preserved. P11.1/P11.2/P11.4, `DECISIONS.md:1108–1114`, `relational design evidence:28–36`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`, decided ownership and specified analysis. | same idea, different approach | (inference) Compare reason-carrying replies with stance-only replies under matched exposure. Track stance changes and exact wording changes separately for P11.4. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Markdown, mathematical pseudocode, and plain-text templates. No executable language, framework, dependencies, or tests are shown. `GOV-332.md:1–139` | Python 3.12+ package and retained Node ES modules. New application code and tests use Python under the accepted migration decision. P0.1, `pyproject.toml:1–6`, `package.json:1–12`, `DECISIONS.md:1197–1207`, partly built and decided direction. | not comparable | (inference) An independent Python implementation could test the idea. There is no package to port or dependency to adopt. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| English reasons and prompts use `<REASON>` and `<ANSWER>` tags. The answer may be an action label, revised prose, or a selected statement, depending on the prompt. A parser and message envelope are not shown. `GOV-332.md:51–53,74–82,88–97,103–114,125–136` | Formal negotiation revisions and assent have typed fields and exact references. Protected global scheduling rejects free text. P8.1/P9.6, `docs/AGREEMENT_LIFECYCLE.md:33–51`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, specified. | same idea, different approach | (inference) Use a validated action enum and exact referenced revision, with reason text in an advisory field. Narrow each action’s payload so a concession reference cannot be confused with replacement wording. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Models successive bilateral exchanges, including conditional cross-statement bargaining. The listing supplies no group discussion service, direct-message transport, or shared-document workflow. `GOV-332.md:13–18,59–82,103–136` | Alternating offers are a specified market primitive. The Form owns forum and discussion state, including groups and threads. P8.3/P11.1, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:74–85`, `DECISIONS.md:1108–1114`, `relational design evidence:22–32`, specified and decided boundary. | same idea, different approach | (inference) Start with a single bilateral draft exchange. A transport would need addressed, attributable replies and a reference to the precise message or revision being answered. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Names two rewards and two `Critique` updates. The paper evaluates historical inclusion predictions. The labelling, reward implementation, final class mapping, and metric are absent from the extract. `GOV-332.md:19–24,43–53,74–82`, report A1.19–A1.21/A1.25–A1.27 | Proposed studies specify run manifests, provenance, comparisons with controls, and attributable authoritative transitions. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279,293–305`, proposed. | same idea, different approach | (inference) Use separate outcome measures for proposal validity, quality of wording, agreement formation, and registered performance. A historical inclusion score cannot establish those outcomes. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The listing sketches two party agents bargaining over statements. The paper reports tests against historical statement-inclusion labels from six European cases, with policy ablations, a direct classifier, and an open-discussion baseline. The extract lacks the executable experiments and evaluator. See §§3.27 and 6. `GOV-332.md:12–24,30–53,59–82`, report A1.7–A1.8/A1.25–A1.29, paper HTML:476–498,866–888 | Concord’s accepted source-extraction pilot covers a different narrow task. Four agents discuss information and vote between two options, with 400 episodes per model. Its proposed agent studies specify matched controls, run manifests, and invalid-action measurements. P12.7, `historical design evidence:16–42,59–70`, researched, bounded extraction accepted; P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`, proposed. | same idea, different approach | (inference) Use bilateral bargaining as a separate experimental task for P12.6. Hold case, model, and round budget fixed when comparing structured actions, open discussion, and direct prediction. Report invalid references and completions alongside historical inclusion scores. The two tasks’ scores measure different outcomes. |
| The paper frames bargaining as a game in which parties choose strategies. Its evaluation uses two already-selected parties and model-generated historical inclusion labels. Seats and alternative coalition partners are outside its scope. `GOV-332.md:13–24,30–49,103–136`, report A1.7–A1.8/A1.25–A1.27, paper HTML:489–498,503–515,911–914 | Part 12 records the U.S. separation of House accusation and Senate trial as an analogy. The specification gives Concord its own bootstrap rules. A proposed experiment would measure registered agreement completion, breach, and cure. P12.4, `docs/specs/bootstrap-impeachment-approved-v1.md:15–19`, `impeachment design evidence:279–285,297–299`, researched background; P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:299–305`, proposed. | not comparable | (inference) There is nothing here that directly tests constitutional design, coalition formation across potential partners, or government stability. The conditional-concession mechanism in §3.10 could inform a narrow bargaining hypothesis for P12.6. Testing whether agreements perform would require observing obligations after registration. |
| The loops select discussion topics and bargaining actions. Allocation, service capacity, queue recovery, and failure replay are absent from the listing. See §3.18. `GOV-332.md:12–24`, report B3 | Concord has a seven-case paired scheduler comparison and a separate 50-seed-per-variant FIFO queue experiment. P12.1, `research/jon127/comparison.mjs:30–37,59–74`, built research code; P12.3, `docs/research/synthetic-queue/simulate.py:9–36,109–127`, built research code. | not comparable | (inference) The paper gives P12.6 candidate negotiation behaviors. P12.1’s paired-case method offers a way to compare them on identical inputs. The negotiation results offer no calibration for P12.3’s queue or evidence about scheduler performance. |

## 4. Verdicts

These are research verdicts.

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Explicit action choices with advisory reasons | Adapt | The follow-up defines four choices and asks for a reason. A per-action schema would make the output checkable. `GOV-332.md:64–82` | P8.1, `docs/AGREEMENT_LIFECYCLE.md:33–51` | Low to moderate. Parsing a choice is simpler than verifying authority or referenced content. |
| Refinement as a draft revision | Adapt | The prompt elicits revised text informed by both parties. Carry an exact predecessor reference and keep fresh assent attached to the new revision. `GOV-332.md:88–97` | P8.1, `docs/AGREEMENT_LIFECYCLE.md:20,33–51` | Moderate. Wording changes may hide changes in obligations. |
| Reciprocal concession as a single conditional package | Adapt | A previously opposed statement becomes one leg of a two-statement trade. Use one versioned candidate for both legs. `GOV-332.md:103–114,120–136` | P8.1/P8.4, `docs/AGREEMENT_LIFECYCLE.md:35–51`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:145–155` | Moderate to high. Stale terms, partial acceptance, or capacity conflicts could invalidate the package. |
| Bounded statement rounds and explicit stop outcomes | Adapt | The symbolic bounds and early exit are useful design elements. Their runtime semantics are missing. `GOV-332.md:13–18`, report A1.10–A1.12 | P8.1/P12.6, `docs/AGREEMENT_LIFECYCLE.md:55–67`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279` | Low in a research runner. Conflating timeout with assent would compromise results. |
| Structured agenda versus fixed or random agenda | Investigate | The project separates topic choice from action choice. The reported lower-only and base ablations provide comparisons, and the full method did not win every case. `GOV-332.md:13–24`, report A1.28, paper HTML:630–635,673–678 | P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285` | Moderate. Control for ordering, model, case, and inference budget. |
| Reflection and opponent reasons as optional context | Investigate | The prompt exposes these inputs, but their independent effect and construction are undocumented in the extract. `GOV-332.md:36–41,59–63` | P9.4/P11.4/P12.6, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:118–131`, `docs/design/RELATIONAL_OBSERVATORY.md:11–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279` | Moderate. Summaries may propagate errors or reveal information outside its permitted audience. |
| Unverified model selections and instruction-like context | Avoid (a failure to learn from) | The paper reports out-of-list IDs. The compromise prompt shows no membership check. The initial system template also opens with an instruction to disregard prior instructions. `GOV-332.md:30,103–114`, report §Bugs and §Findings outside the questions | P10.1/P12.6, `docs/SECURITY_DOMAIN_CONTRACT.md:33–52`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:293–297` | Low to validate a closed list. Higher risk if generated text or a reference can reach a protected writer. |
| Stance or model-judged agreement as binding authority | Reject | The compromise response is a prompted stance. The paper’s open-negotiation baseline uses a model judge. Neither yields the identity, authority, and exact-revision facts required for a registration receipt. `GOV-332.md:120–136`, report A1.29 | P2.2/P8.1/P11.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`, `docs/AGREEMENT_LIFECYCLE.md:16–24,47–67`, `relational design evidence:28–36` | High integrity risk at either formal boundary. |
| Direct reproduction or governance claims from the listing | Reject | The policy link, rewards, runner, and evaluator are missing or unclear. Historical outcome labels were model-generated. `GOV-332.md:12–24`, report A1.17–A1.27, paper HTML:476–495,914 | P12.6/P0.1, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279,299–305`, `DECISIONS.md:1207` | High reconstruction effort. An independent implementation would embody new choices, and evidence about governance would require separate outcomes. |

## 5. Works well together with

- **Agreements and economy.** (inference) Pair revised wording and reciprocal concessions with a versioned offer builder and the authoritative agreement writer. A changed leg would yield a new candidate. For scarce capacity, the reservation layer would have to cover the complete package before registration. `GOV-332.md:88–97,103–136`. P8.1/P8.4, `docs/AGREEMENT_LIFECYCLE.md:33–67`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:145–155`.
- **Agents, identities, memory, and records.** (inference) A negotiation runner would need attributable turns, actor and execution IDs, an exact statement catalogue, permission-filtered opponent evidence, and a rebuildable reflection view. A restart can then reconstruct which position referred to which text, even when a summary is unavailable. `GOV-332.md:19–24,30–41,59–63,103–107`. P9.3/P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–59,106–131,153–157`.
- **Control, security, and interaction.** (inference) Add a deterministic validator between the model and a message or counteroffer interface. It would check action, statement membership, revision, and stage and preserve typed refusal evidence. A model reply could be retained for permitted analysis while the authorized writer remains the route to an effect. `GOV-332.md:64–82,103–136`, report §Bugs. P8.1/P10.1/P11.2, `docs/AGREEMENT_LIFECYCLE.md:65–67`, `docs/SECURITY_DOMAIN_CONTRACT.md:33–52`, `relational design evidence:28–36`.
- **Deliberation and evaluation.** (inference) Pair the structured interaction with a runner that can vary agenda order, reason exposure, and action constraints on matched propositions. Use independent outcome assessment, preserve invalid responses, and track proposal validity alongside any historical prediction score. `GOV-332.md:13–24,59–82`, report A1.27–A1.29. P11.4/P12.6, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **Out-of-list statement IDs occurred in the reported experiments.** The prompt asks the agent to choose from supplied options, but no runtime membership check, repair, or fallback is shown. The paper proposes improving output accuracy without supplying a deployed workaround. (inference) Preserve the invalid attempt and allow a bounded correction against the same candidate set, with no state change for the rejected answer. `GOV-332.md:103–114`, report §Bugs, paper HTML:878. P8.1/P12.6, `docs/AGREEMENT_LIFECYCLE.md:65–67`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–278`.
- **The next action’s policy is underspecified.** Selection calls `π`, while the two `Critique` results are assigned to `σ`. No step explicitly applies the chosen action or advances the state. The high-level trajectory shown contains state/`p` entries and no explicit lower-level subtrajectory. The listing calls both rewards on trajectories. The report records differences from the paper’s prose on trajectory and reward inputs. (inference) A reproduction must pin exactly which policy version makes each choice and which trace and reward enter each update. `GOV-332.md:14–24`, report A1.17–A1.21. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279`.
- **The authors tried simpler alternatives.** The paper reports random statement choice with the lower policy retained, a local-information variant with both learned policies removed, a direct classifier, and open-ended negotiation followed by a model judge. German SDP’s Table 2 macro F1 was 54.82 with the lower-only GPT variant and 44.66 with the full GPT variant. No abandoned implementation was found in the extract. (inference) Keep the simpler conditions as controls. `GOV-332.md:13–24,64–82`, report A1.28–A1.29 and §Bugs, paper HTML:613–635,673–678,761–768,866–888. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285`.
- **The result labels need care.** The earlier report identifies a Table 3 caption calling the metric accuracy despite matching full-method values in Table 2, whose caption and metric paragraph say macro F1. It also identifies Portugal as 2012 in Table 1 and 2011 in the dataset prose and results. No metric or case mapping is in the extract. `GOV-332.md:12–24`, report A1.26–A1.27 and §Findings outside the questions, paper HTML:308,498,611,761–768,793,813–859.

## 7. Limits of this sheet

- Static review of one paper extract and the stated snapshot. No code, tests, or simulations were run, and no test inputs were built. Nothing was changed. The snapshot has no `.git` entry, so the revision label comes from the map. The initial map output was truncated and reread fully in segments. `rg` was unavailable, so targeted searches used `grep`.
- The paper’s three-round cap, temperature `0.5`, and seed `111` are reported settings. The symbolic loop and prompt extract do not implement those settings or show model invocation, scheduling, parsing, or error recovery. Report A1.10–A1.12/A1.22–A1.24, paper HTML:587–597, `GOV-332.md:12–24,27–137`.
- The paper studies two-party historical statement inclusion with automated annotations and reports no expert human annotation. Seat distributions and alternative political partners were excluded. (inference) This evidence supports investigating bilateral prompt design within its setting. Government viability, multiparty bargaining, and lawful agreement performance remain untested by it. `GOV-332.md:30–53,103–136`, report A1.7–A1.8/A1.25–A1.27, paper HTML:476–498,911–914.
- No licence file found for the assigned code. The local paper HTML displays an arXiv perpetual non-exclusive deposit licence and identifies two upstream datasets as CC0. No reusable code grant was found for the printed listing. Only its ideas can be reused. `GOV-332.md:1–7`, paper HTML:189–194,904–907.
