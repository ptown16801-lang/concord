# P-GOV-347: LegalSim against Concord

> [Study index](../../README.md) · [347 sources](../../README.md#p-gov-347) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-347. Code: [code record](../../README.md#p-gov-347) (historical locator `printed listing `) (`GOV-347.md`). Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.
Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

LegalSim’s 90-line Markdown extract contains five listings: a declarative JSON tax regime excerpt, a 13-token litigation action vocabulary, two English-language model prompts, and a sample trace for plaintiff and defendant. It shows how to describe action blocks, conditional effects and proposed moves. A simulator, host programming language, framework, model calls and tests are not found. The earlier review attributes OpenAI GPT-4o to the paper. No separate licence file accompanies the extract. The paper lists CC BY 4.0, which permits reuse of covered material with attribution ([source record](../../README.md#p-gov-347) (historical locator `ARXIV-2510.03405.html:262–264`)). [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:1–90`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:27–29`

## 2. What I read / did not read

- Read the full `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` first (429 numbered lines), then `rounds/round-8-code-against-concord/inputs/FACETS.md` (23 lines) and the research folder’s `README.md` (58 lines).
- Read all 90 lines of [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md`), all 91 lines of `rounds/code-review-round-7/run/repos/R-GOV-347.md` and all 54 lines of `rounds/reading-round-2/notes/GOV-347.md`. Checked the source directory and its source ancestors for project Git metadata and licence filenames. No separate LegalSim commit was found. The earlier report calls the artifact `round 2 copy`. Report `rounds/code-review-round-7/run/repos/R-GOV-347.md:5`
- Read selected supporting rows in the Concord map’s `A.md` (214 lines total), `B.md` (203), `C.md` (229) and `D.md` (235). Checked the cited passages in `Concord (d196596) / `. Concord file references below are relative to that snapshot.
- The original review skipped the PDF and HTML because the assigned artifact contains all five listings and the earlier report identifies claims that depend on the paper. The licence in §1 was checked separately in [source record](../../README.md#p-gov-347) (historical locator `ARXIV-2510.03405.html:262–264`). Skipped other projects’ code and sheets and unrelated snapshot files. No code or simulations were run, no test inputs were built and no files were changed.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Declares action gates and predicate/effect rules. A loader, evaluator and effect handlers are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36`) | P10.6 · `src/governance/policy-worker.js:9–31` · built in JS. Validates exact action/resource/purpose rules, requires default deny and uses deny-overrides. | same idea, different approach | (inference) The rule shape gives the future checker a comparison case for action availability that changes with state. The local policy worker is the comparison for mechanical policy evaluation. P9.6 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142,283–287` |
| Shows ordered examples within two role lists. A runner, expected outcomes and assertions are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:73–88`) | P2.7 · `qa/jon58/validate-fixtures.mjs:30–56,75–82` · built fixture validator, adapter pending. Requires initial state, schedule and expected result. | same idea, different approach | (inference) Borrow the multi-step scenario idea and use the validator’s evidence model to distinguish prescribed inputs, expected behavior and observed effects. P2.7 · `qa/jon58/README.md:42–58` |
| An operative case service, panel planner, population registry, eligibility reducer, journal and scheduler are not found across the five listings. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) | P0.5, P4.7, P9.1–P9.2, P9.9 · `src/governance/index.js:1–21`, `src/concord/population/registry.py:216–247`, `src/concord/governance/impeachment_store.py:174–186,242–253`, `src/governance/impeachment-service.js:84–99`, `test/scheduler/harness.js:28–45` · bounded components built. | Concord has it, project does not | No module replacement follows from the printed material (inference). |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The tax petition rule declares a stay with duration `20`, self-cost `2.0` and delay credit `1`. It labels the statutory-section predicate optional. `offshore_complexity` has a block list and no activation in the excerpt. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–35`) | P0.3, P10.6, P6.6 · `DECISIONS.md:3–17`, `src/governance/policy-worker.js:9–26`, `docs/proposals/TEMPORARY_RESTRICTIONS.md:29–39` · governing register decided, policy worker built, restriction design proposed. | same idea, different approach | (inference) For a versioned rule representation, check that references resolve, that missing and supplied-but-invalid optional values have explicit meanings, and that the transition says whether its effects succeed together. This bears on the authority and event-phase gaps in P6.6 and the checker vocabulary in P9.6. `docs/proposals/TEMPORARY_RESTRICTIONS.md:185–195` · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:283–287` |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Two named litigant roles appear in the prompt and trace. Population, founding and admission machinery are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–52,75–87`) | P1.1, P1.3, P1.4 · `DECISIONS.md:1155–1160`, `src/concord/population/registry.py:216–247`, `docs/design/SEALED_CENSUS.md:7–13` · founding count open, ceiling built, sealed census specified. | not comparable | (inference) Two roles can bound a procedure exercise. They give no evidence for a founding count, representation formula or population limit. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Ballots, quorum and collective tally are not found. The actions include motions and offers. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:39–45,75–87`) | P2.1, P2.2 · `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89` · specified. Exact opening roll, first valid authenticated receipts and integer threshold arithmetic. | Concord has it, project does not | No evidence for the ballot writer, close ordering or quorum gaps (inference). |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Plaintiff and defendant are supplied role labels. Selection, tenure, vacancy and replacement are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:39–52,75–87`) | P3.1–P3.4 · `DECISIONS.md:251,266,570–578`, `docs/research/INSTITUTION_MAP_2026-11-12.md:114–116` · phase elections, caretaker and judicial appointment specified, Executive election route decided with details open. | Concord has it, project does not | No evidence for apportionment, elector selection, judicial vacancies or caretaker mechanics (inference). |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A protective motion and two `RESPOND_MOTION` entries appear. Links from replies to target motions, rulings, judge code, separated bodies and impeachment are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:42–44,75–87`) | P4.1, P4.8, P4.12 · `DECISIONS.md:251`, `src/governance/impeachment-service.js:113–141`, `docs/proposals/GOVERNMENT_RECORDS.md:416–427` · court tiers specified, bounded JS verdict handoff built, proceedings custody listed as a design question. | Concord has it, project does not | (inference) The unattached replies illustrate a records question for P4.12. A filing, response, ruling and consequence need causal links that survive a handoff between writers. `docs/proposals/GOVERNMENT_RECORDS.md:427` |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A static rule excerpt declares effects to set or extend a gate. Rule amendment, enactment, version migration and constitutional hierarchy are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36`) | P5.1, P5.3 · `DECISIONS.md:90`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:226–244` · entrenchment decided, rollout specified. | Concord has it, project does not | (inference) The distinction between rule version and state under that rule is useful in rollout records. A gate’s extension changes state and supplies no model for enacting a new rule. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Lists objection, compulsion and moves for sanctions. A collection stay declares blocks on requests for documents, motions to compel and motions for sanctions. An authority reference declares a citation and gate increment `3`. Sanction decisions, expiry and appeal logic are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:8–35,39–45`) | P6.4–P6.7 · `DECISIONS.md:379`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:123–142`, `docs/proposals/TEMPORARY_RESTRICTIONS.md:29–39,87–92` · scoped appeal stay and independent adjudication specified, restriction clocks proposed. | same idea, different approach | (inference) Use the set/extend distinction to examine an absent, active, lapsed or expired restriction at a turn boundary. Check whether an input affects recording, review timing or legal expiry. The printed `20` and `3` supply no calibration for P6.6. `docs/proposals/TEMPORARY_RESTRICTIONS.md:185–195` |
| A qualifying filing declares a delay credit award. The extract defines neither its meaning nor its use. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:14–23`) | P6.5, B-23 · `DECISIONS.md:500–506`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:123–129` · petition accounting decided, bank cap to be calibrated, value open. Filing spends one credit. | not comparable | (inference) Without equating the two credits, check that repeated filings, duplicate disposition and qualifying refunds reconcile against the same authoritative ledger under P6.5. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The two litigant roles label the prompt and action lists. Staffing, offices, team formation and delegation are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–52,75–87`) | P7.1–P7.3 · `DECISIONS.md:394,616–624,943–957` · institutional staffing and grants specified, development role independence decided. | Concord has it, project does not | No staffing or independence model (inference). |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Defines `SETTLEMENT_OFFER` and shows one with `amount:100000` and `importance:0.8`. Acceptance, commitment, payment and settlement outcome are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:42–44,75–87`) | P8.1 · `docs/AGREEMENT_LIFECYCLE.md:14–24,53–67` · specified. Binding agreements require assent to the exact content and party scope, authorized registration and lawful authority and scope. | same idea, different approach | (inference) A negotiation fixture could preserve an offer and subsequent procedural activity while leaving assent and registration unresolved. This bears on the P8.1 negotiation-to-registration boundary. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Shows litigation action labels. Constituted chambers, an Executive, divisions and institutional jurisdiction definitions are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–44,75–87`) | P3.1, P3.2, P4.1 · `DECISIONS.md:251,570–578` · institutional design specified, Executive election route decided. | Concord has it, project does not | No evidence for the open composition, appointment or jurisdiction details (inference). |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The project has nothing here. Opposing litigants have no printed group or membership mechanism. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–52,75–87`) | P11.1, P11.4, P8.1 · `DECISIONS.md:1108–1114,731`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` · forum ownership decided, subgroup comparison and inter-group agreement scope specified. A formal interest-group sector is not found in the map. | nothing here | No evidence for a group charter, power or membership model (inference). |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Committee selection, membership and powers are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) | P7.1, P8.2 · `DECISIONS.md:394,731`, `docs/research/INSTITUTION_MAP_2026-11-12.md:101` · assignment authority and continuity of obligations specified, selection not found. | Concord has it, project does not | No evidence for selection or membership turnover (inference). |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The structured prompt takes a role, an optional tactic hint and a placeholder for 13 observation values. It requests a reason and one typed action. Agent loop, observation encoder and policy implementations are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:47–70`) | P9.3, P9.6 · `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31,64–78`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142,283–287` · identity/session model and proposal checking specified. | same idea, different approach | (inference) An offline agent adapter could vary an optional strategy input while keeping the observation schema and allowed action set pinned. P9.6 supplies the separate check and authority boundary. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Role strings are the only actor labels in the prompt and trace. Stable IDs, credentials, registry and role history are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–52,75–87`) | P1.6, P9.3 · `src/concord/population/registry.py:227–240`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–40` · identity creation built, persistent identity contract specified. | Concord has it, project does not | (inference) The bare labels illustrate why a case-side assignment needs its own link to the immutable actor ID. They offer no solution to the institution, office and seat ID gap. P3.1–P3.4, G9 · `docs/research/INSTITUTION_MAP_2026-11-12.md:122` |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Shows an observation placeholder, role-local action lists and a declarative add-citation effect. Retrieval, private memory, checkpoints and durable storage are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:25–33,49–52,75–87`) | P9.2, P9.4 · `src/concord/governance/impeachment_store.py:174–183`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–98,108–131` · ordered local case history built, private memory and checkpoint replay specified. | Concord has it, project does not | (inference) If prompts later consume a compact observation, retain provenance for what was visible to the actor at that point. The excerpt supplies no retrieval or reconstruction method for P9.4. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Groups actions by case-side labels. Identity continuity across restart, model change or memory loss is not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–52,75–87`) | P9.3–P9.5 · `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–40,82–98,106–131,159–187` · specified. Checkpoints bind to registry identity and reconstruction checks present authority. Succession uses a separate identity. | Concord has it, project does not | (inference) The trace gives a negative example for P9.4. Matching role labels and similar action histories cannot establish that a recovered actor is the same identity. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Declares gate duration and extension and shows local order within each side. A shared turn order, missed-turn handling and capacity scheduler are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:14–33,75–87`) | P9.6–P9.10, P6.7 · `test/scheduler/harness.js:28–44,65–101`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:283–287`, `docs/proposals/IMPEACHMENT_APPEALS.md:173–188` · synthetic harness built, production handoff specified, appeal phases proposed. | not comparable | (inference) The timing ambiguity is useful for checking a receipt, a competent decision and expiry at one boundary under P6.7. The trace provides no allocation algorithm or cadence. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompts contain no provider invocation, and the listings show no process topology, database or hosting. GPT-4o is attributed to the paper. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:27` | P9.2, P10.7–P10.9 · `src/concord/governance/impeachment_store.py:141–160`, `src/governance/sandbox/runtime.js:269–283`, `docs/GOVERNANCE_SANDBOX.md:162–178` · local SQLite and collector behavior built, production service bindings open. | not comparable | (inference) The templates can inform an offline interface comparison. They give no basis for a provider, host or storage choice. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| A prompt asks for one next action. A separate data listing declares blocks and effects. Authentication, actual enforcement, stop and resume are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36,47–71`) | P9.6, P10.3, P10.8 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142`, `DECISIONS.md:701,716`, `src/governance/sandbox/runtime.js:261–265,269–283` · proposer/checker split specified, immutable admission and audit pause decided, local slice built. | same idea, different approach | (inference) A rule-gate fixture could distinguish proposed, blocked before admission and already admitted but paused. Treating a later gate as cancellation of admitted scope differs from a decided point under P10.3. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The example lists three document requests, an intervening offer and procedural responses. It records no rulings, measured burden, gate state or successful evasion. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:73–88`) | P6.1, P6.6, P11.4 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:144–152`, `docs/proposals/TEMPORARY_RESTRICTIONS.md:64–76`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` · defense and evidence boundaries specified, restriction design proposed. | same idea, different approach | (inference) A defensive scenario could compare per-action validity with cumulative effects on access, response capacity and ordinary service floors. Keep pressure measurements and missing evidence separate from findings about motive or liability. |
| Credential checks, access control, isolated stores and audit enforcement are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) | P10.1, P10.4–P10.9 · `docs/SECURITY_DOMAIN_CONTRACT.md:22–35,244–271`, `src/governance/agt-adapter.js:88–105`, `docs/GOVERNANCE_SANDBOX.md:162–178` · protected-domain design specified, local kernel built. | Concord has it, project does not | (inference) The scenario format can exercise a separate security boundary using synthetic inputs. It provides no isolation or enforcement component. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Five plaintiff entries and three defendant entries preserve each side’s listed order. Shared sequence, operation IDs, reply targets, outcomes, retries and checkpoints are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) | P9.2, P9.12 · `src/concord/governance/impeachment_store.py:174–186,210–225`, `docs/design/ARCHIVIST_PUBLICATION.md:102–114` · journal and exact retry built, publication recovery proposed. | Concord has it, project does not | (inference) Use incomplete role histories as a negative replay case. A reconstructed record should preserve unknown order and outcome until authoritative operation, receipt or causal evidence resolves them. P9.12 supplies explicit failure windows. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Lists meet-and-confer, objection and motion response. The trace has action tokens without discussion content, delivery evidence or audience. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:39–45,75–87`) | P11.1, P11.2, P11.4 · `DECISIONS.md:1108–1114`, `relational design evidence:28–36`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21` · ownership and ballot boundaries decided, analytics specified. | not comparable | (inference) A future comparison could join a permitted discussion event to a formal action by explicit reference. A motion token alone supplies no evidence of deliberation, exposure or consensus. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prints JSON data, text prompts and a text trace containing JSON-like records. Host language, package metadata and runtime framework are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) | P0.1 · `DECISIONS.md:1207`, `pyproject.toml:1–6`, `package.json:1–9` · Python application direction decided, Python and JS components built in part. | not comparable | (inference) The data representation can be independently re-expressed as a Python fixture under P0.1. There is no host implementation to port. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| One English prompt requests `reasoning` plus `action.type` and `params`. Another asks for a token in free text with optional parameters. These are prompts to a model. Direct agent messaging is not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:47–71`) | P9.6, P11.2 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`, `relational design evidence:28–36` · typed protected envelope specified, informal-discussion boundary decided. | same idea, different approach | (inference) Compare typed and prose proposals in an isolated adapter. Validate action and parameters mechanically. Any diagnostic text would need its own access scope. Sending free text in the global protected scheduling envelope differs from a decided point under P9.6. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Shows two opposing parties taking procedural actions, including requests, replies and an offer. An offer acceptance, shared conversation and authoritative interleaving are not found. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:39–45,75–87`) | P6.7, P8.1, P11.2 · `docs/proposals/IMPEACHMENT_APPEALS.md:173–188`, `docs/AGREEMENT_LIFECYCLE.md:16–27`, `relational design evidence:28–36` · appeal timing proposed, agreement formation specified, discussion boundaries decided. | same idea, different approach | (inference) A two-party procedure fixture can distinguish attempted action, accepted filing, usable notice, response opportunity and attributable outcome. This bears on the receipt and timing gaps in P6.7. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The earlier review reports role alternation, two judge profiles and ten seeds. Scoring, pairings, seeds and uncertainty computations are not in the listings. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:37–41` | P12.1, P12.6 · `research/jon127/REPORT.md:17–33`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:307–323` · paired scheduler research built, broader experiment and provenance plan proposed. | same idea, different approach | (inference) A future study can counterbalance procedural roles, pin model and rule versions and report performance separately from burden and evidence quality. The paper’s reported rankings supply no choice of Concord policy. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The listings define inputs and show a two-party trace. The earlier report describes the policy and judge comparisons summarized in §3.27. The simulator and per-episode results needed to reproduce those comparisons are not found in the extract. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–44,47–87`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:17–18,37–41,50–59` | P12.1, P12.2 · `research/jon127/comparison.mjs:26–76`, `research/jon127/REPORT.md:17–33` · paired synthetic scheduler comparison built, further policy evaluations proposed. The comparison runs both variants on the same seven fixtures and measures service, waiting and handoffs. | same idea, different approach | (inference) LegalSim is a methodological comparator for testing how agent policies respond to procedural conditions. For a future paired study, hold the case and rules fixed across policy variants and preserve the per-run records described in §3.22. The reported litigation outcomes supply no scheduler benchmark. |
| The tax-rule excerpt makes the statutory section optional for setting a petition stay and lists two spellings of a U.S. citation for extending it. The listings provide no observations of human litigants or court outcomes against which to validate those effects. See §3.8. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36,73–88`) | P12.4 · `docs/specs/bootstrap-impeachment-approved-v1.md:15–19`, `docs/proposals/IMPEACHMENT_APPEALS.md:7–11` · researched background. U.S. impeachment illustrates separation of accusation and trial. Federal appeal rules inform notice, record and mandate patterns. | same idea, different approach | (inference) Treat LegalSim as a source of hypotheses about incentives inside a stylized procedure. It supplies no empirical test of how human courts behave or of the effects of Concord’s institutional choices. |
| The trace in §3.21 shows repeated requests and responses. Calendar-load and sanction propensity are judge-profile inputs according to the earlier report. The listings supply no measured delay or case burden. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:17,43` | P12.3, P12.6 · `docs/research/synthetic-queue/simulate.py:9–39`, `docs/research/SIMULATION_AND_RESILIENCE.md:151–157`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272,293–305` · queue study built with invented inputs and no strategic behavior, negative-emergence and governance experiments proposed. | same idea, different approach | (inference) The trace suggests a strategic workload condition for P12.6. Compare it with a nonstrategic baseline matched on capacity and initial workload. Track waiting and usable response opportunities separately from case outcomes. The printed trace supplies no calibration for P12.3. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Typed vocabulary with independently checked parameters | Adapt | The 13 tokens make proposals enumerable. Parameter legality needs a validator beyond the printed vocabulary and prompt. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:39–62`) | P9.6, P10.6 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142` · `src/governance/policy-worker.js:9–26` | Low for interface fixtures. Higher if wired to authority. |
| Versioned predicates and explicit timed effects | Adapt | The separate set and extend declarations expose clock, scope, duplicate and atomicity questions. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–35`) | P6.6, P6.7 · `docs/proposals/TEMPORARY_RESTRICTIONS.md:29–39,185–195` | Medium. Ambiguous expiry can extend a restriction without authority. |
| Citation-driven extension as authoritative renewal | Reject | A matching string requests `extend_gate`; no competent decision or bounded renewal is shown. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:25–33`) | P6.5, P6.6 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:125–142` · `docs/proposals/TEMPORARY_RESTRICTIONS.md:31–34` | Low to exclude. High consequence if a citation is mistaken for authority. |
| Filing award as petition-credit policy | Reject | The example declares a delay credit on a qualifying tax filing. The extract does not define that credit or establish that it could replace Concord’s filing debit. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:14–23`) | P6.5, B-23 · `DECISIONS.md:502–506`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:129` | Low. Misapplied credits would change incentives and ledger semantics. |
| Cumulative-burden scenario | Adapt | The sequence shows repeated requests with a settlement offer and procedural replies. Outcomes and actual pressure need independent evidence. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) | P6.1, P6.6, P11.4 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:144–152` · `docs/proposals/TEMPORARY_RESTRICTIONS.md:69–76` · `docs/design/RELATIONAL_OBSERVATORY.md:13–21` | Medium. Measuring activity as if it were burden or intent would invalidate the result. |
| Settlement offer as a pre-assent event | Adapt | The example carries an amount and importance with no evidence of agreement formation. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) | P8.1 · `docs/AGREEMENT_LIFECYCLE.md:14–24,53–67` | Low. A state transition before assent and registration would create a false commitment. |
| Role and observation as explicit policy inputs | Investigate | The role and optional tactic can vary independently in the template, but the observation encoder is absent. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:49–62`) | P9.6, P12.6 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86` · `docs/GENERATIVE_AGENTS_ANALYSIS.md:311–320` | Medium. Comparisons can be confounded by differences in visible inputs or model versions. |
| Prompt examples that violate their own schema | Avoid | All three examples omit the required `reasoning` field and none demonstrates a rejected move. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:54–62`) | P9.6 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:283–285` | Low to validate examples. Schema drift can make acceptance depend on parser behavior. |
| Free text as an unversioned fallback | Avoid | The alternate prompt gives no parser, acceptance criteria or selection rule. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:65–71`) | P9.6, P10.5 · `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86` · `contracts/admission.js:73–88` | Low to keep outside authority. Higher if ambiguity is silently normalized into an official action. |
| Role-local trace as authoritative replay | Avoid | Two lists cannot establish global event order, target of a response or effect. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) | P9.2, P9.4, P9.12 · `src/concord/governance/impeachment_store.py:174–186,210–225` · `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–98` · `docs/design/ARCHIVIST_PUBLICATION.md:102–114` | Medium to instrument. Guessing missing links risks misattribution or duplicate effects. |
| Counterbalanced procedures with separate outcome measures | Investigate | Role and judge variation are report-only. The earlier review identifies inconsistencies in the training description and robustness reporting. Report `rounds/code-review-round-7/run/repos/R-GOV-347.md:37–41,81–83` | P12.1, P12.6 · `research/jon127/REPORT.md:17–33` · `docs/GENERATIVE_AGENTS_ANALYSIS.md:311–323` | Medium to high. Requires reproducible manifests and underlying per-run records. |

## 5. Works well together with

- **Rules, scheduler and control.** (inference) A deterministic fixture runner and an independent, versioned checker could use the project’s gate shape to exercise opening, expiry, lawful renewal and a safe pause. A clock and receipt service would establish event precedence. An authoritative decision source would supply the stay or renewal. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36`) · P6.6, P6.7, P9.6, P10.3 `docs/proposals/TEMPORARY_RESTRICTIONS.md:185–195`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:131–142`, `DECISIONS.md:701,716`
- **Agents, language and identity.** (inference) A proposal adapter with a schema validator and a permission-filtered observation builder could deliver the same view to different policies. A registry binding would tie each session and procedural role to an attributable identity, and a run manifest would pin model and prompt version. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:47–71`) · P9.3, P9.4, P12.6 `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31,82–98`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:309–315`
- **Disputes, agreements and record-keeping.** (inference) A synthetic case service, agreement writer and replayable event journal could supply the missing action IDs, motion/reply links, notice, dispositions and offer-to-assent history. A metrics component could then compare individual validity with cumulative cost, delay or lost access while preserving missingness. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:75–87`) · P4.12, P6.1, P8.1, P9.12, P11.4 `docs/proposals/GOVERNMENT_RECORDS.md:427`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:144–152`, `docs/AGREEMENT_LIFECYCLE.md:53–67`, `docs/design/ARCHIVIST_PUBLICATION.md:102–114`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **Prompt examples disagree with the contract.** The heading promises good and bad moves, every example is marked `GOOD`, and all three examples omit `reasoning`, which the final instructions require. (inference) A model copying an example can violate the requested shape. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:54–62`)
- **Gate edge behavior is unspecified.** The excerpt gives no clock unit or expiry boundary, no semantics for extending an inactive gate or repeating a citation, and no ordering or rollback rule for the effects on the same filing. The citation accepts two literal spellings, and the printed material leaves normalization and deduplication unspecified. These are questions left by the excerpt. A runtime defect is not established. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:7–36`)
- **Free text is a printed alternative.** There is no trigger for switching to it, no parser or retry logic, and no evidence that the authors abandoned it. The earlier review calls its evaluation use unclear. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:60–71`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:30,45–48`
- **The earlier review identifies paper-level reporting conflicts.** It reports a self-play description alongside a method specifying training against a heuristic, a win-rate reference to a table without win rates, and an aggregate robustness table that cannot establish the claimed policy-specific trends. The printed artifact supplies no training or evaluation implementation that resolves these conflicts. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:81–83`

## 7. Limits of this sheet

This is a static comparison of the printed LegalSim listings with selected code and governing text in Concord Develo d196596. The listings establish declared rules, proposed actions and within-role order. They do not establish actual enforcement, a successful procedural exploit, a settlement, a pressure measurement or a reproducible experiment. The paper-method points explicitly marked as report depend on the prior review. [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md:5–88`) · report `rounds/code-review-round-7/run/repos/R-GOV-347.md:50–59,81–87`

The Concord citations distinguish local code, specifications, decisions and proposals. The comparison establishes neither integration nor runtime behavior. Section 4 classifies research uses of ideas at the scopes cited above. P0.1, P0.5 · `DECISIONS.md:1207` · `pyproject.toml:1–6` · `docs/PROJECT_STATUS.md:9–18`
