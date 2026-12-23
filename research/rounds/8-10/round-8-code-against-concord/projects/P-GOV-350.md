# P-GOV-350: Point of Order against Concord

> [Study index](../../README.md) · [350 sources](../../README.md#p-gov-350) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-350. Code: [code record](../../README.md#p-gov-350) (historical locator `printed listing `). Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

The 188-line listing contains nine English prompt and agenda blocks for simulating institutional deliberation. They specify persona extraction and consolidation, topic summarization, three example agendas, a speaker persona, and time-aware dialogue. No executable program, programming framework, provider calls or tests were found. The paper reports GPT-5 for extraction and evaluation, and LLaMA-3.1-70B, Qwen-2.5-72B and GPT-OSS-120B for simulation. No licence file found. The paper claims MIT for separately released code and CC BY 4.0 for datasets. This copy supplies ideas only. `GOV-350.md:5–188` · report A1.19, A1.22, A1.37 and lines 5, 90 · GOV-350 HTML:3855

## 2. What I read / did not read

- **Read in full:** `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` (429 lines, first), `rounds/round-8-code-against-concord/inputs/FACETS.md` (23), [code record](../../README.md#p-gov-350) (historical locator `printed listing GOV-350.md`) (188), `rounds/code-review-round-7/run/repos/R-GOV-350.md` (103), `rounds/reading-round-2/notes/GOV-350.md` (57) and the research folder’s `README.md` (58). `GOV-350.md:line` below is relative to the code folder. `report` refers to the round 7 review. The note exists at the supplied path despite the earlier report’s statement at line 72. The revised map has 435 lines.
- **Read selectively:** Concord map sections `A.md` (213 lines), `B.md` (202), `C.md` (228) and `D.md` (234). Used the GOV-350 rows of `REGISTER-FILES.csv:29,199,293,379–380` to locate and check selected methods, results and licence passages in [source record](../../README.md#p-gov-350) (historical locator `Point_of_Order.html`) (3,955 lines), called **GOV-350 HTML** below.
- **Snapshot excerpts:** Paths below are relative to `Concord (d196596) / `. Read `DECISIONS.md` (1,312 lines), `package.json` (30), `pyproject.toml` (6), `src/concord/population/registry.py` (379), `src/concord/governance/impeachment_store.py` (309), `src/governance/impeachment-service.js` (252), `src/governance/sandbox/runtime.js` (318), `src/governance/policy-worker.js` (35), `test/scheduler/harness.js` (104), `test/scheduler/baseline.js` (35), `qa/jon58/validate-fixtures.mjs` (126) and `qa/jon58/fixtures/replay.json` (40).
- **Snapshot document excerpts:** `docs/AGREEMENT_LIFECYCLE.md` (187 lines), `docs/ECONOMY_MARKETPLACE_CONTRACT.md` (269), `docs/IDENTITY_PERSISTENCE_CONTRACT.md` (303), `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md` (287), `docs/SECURITY_DOMAIN_CONTRACT.md` (456), `docs/GOVERNANCE_SANDBOX.md` (178), `docs/PROJECT_STATUS.md` (50), `docs/OVERVIEW.md` (41), `docs/GENERATIVE_AGENTS_ANALYSIS.md` (399), `docs/design/POPULATION_VOTING_BOUNDARIES.md` (132), `docs/design/RELATIONAL_OBSERVATORY.md` (23), `docs/design/ARCHIVIST_PUBLICATION.md` (218), `docs/design/SEARCH_AND_RECORDS.md` (31), `relational design evidence` (36), `docs/proposals/GOVERNMENT_RECORDS.md` (460), `docs/proposals/IMPEACHMENT_APPEALS.md` (220) and `docs/research/INSTITUTION_MAP_2026-11-12.md` (235).
- **Skipped:** The paper PDF and the remaining HTML sections because the printed listing and selected paper passages supported the comparison. The separate release, datasets, raw recordings and other projects’ code and sheets were outside scope. The code folder had no `.git` entry or licence file for this unit. No code, tests or simulations were run, and no test inputs were built. The initial map output was clipped and one snapshot excerpt extended past the end of its file. Both reads were completed in bounded excerpts. `rg` was unavailable, so I used `grep` and read-only text commands.

## 3. Comparison by facet

### 3.1 Current code (which Concord modules it overlaps)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Lists ordered agendas, participant instructions and example turns. No executable scheduler or ballot module was found. `GOV-350.md:68–186` | P9.9; `test/scheduler/harness.js:28–72`; built synthetic assignment harness. P2.7; `qa/jon58/validate-fixtures.mjs:75–96`; built fixture validator, adapter pending. | not comparable | (inference) Agenda milestones could supply expected observations for a dialogue study. Score whether a vote was attempted separately from whether the ballot adapter accepted a receipt. P2.7, P12.6; `qa/jon58/fixtures/replay.json:28–38`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–278`. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Tells speakers to use assigned personas, address listed participants, follow agenda order and speak in one or two sentences. The listing stipulates no enforcement action. `GOV-350.md:169–185` | P0.3, P5.2; `DECISIONS.md:3–17,105`; decided register authority and specified scope of institutional self-rule. | not comparable | (inference) Treat role adherence, brevity and agenda order as separately scored behaviors in a study. A speaker can comply with all three while lacking procedural authority. P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:272–278`. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Lists four labels in one conversation example. Founding, identity creation, a living population count and a capacity ceiling were not found. `GOV-350.md:142–161` · report A1.26 | P1.1, P1.3; `DECISIONS.md:1155–1160`, `src/concord/population/registry.py:216–247`; founding count open, owner choice decided, ceiling of 300 built. | Concord has it, project does not | (inference) No evidence bears on the founding count. The four labels describe one conversation context. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Agenda prompts cue votes on relief, policy, risk strategy and adjournment. Opening rolls, accepted ballots, tallies and binding outcomes were not found. `GOV-350.md:73–88,96–111,119–134` · report A1.35 | P2.1, P2.2; `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`; specified authenticated choices and immutable first receipts. Abstentions count in the denominator and a zero denominator always fails. | Concord has it, project does not | (inference) Score a call for a vote, an accepted ballot and a certified result as three distinct observations. A future adapter could extend the social-signal fixture to verify that a simulated call or conversational “yes” leaves accepted ballot state untouched. P2.7, P11.2; `qa/jon58/fixtures/replay.json:28–38`, `relational design evidence:28–36`. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Supplies a chair persona and gives judges a decision cue. Election, appointment, certification, vacancy and replacement procedures were not found. `GOV-350.md:73–88,142–161` · report A1.26 | P3.1–P3.4; `DECISIONS.md:251,266,570–578`; phase elections, judicial nomination and confirmation, and caretaker powers specified. Electoral College details and judicial vacancy mechanics remain incomplete. `docs/research/INSTITUTION_MAP_2026-11-12.md:114–116` | Concord has it, project does not | (inference) No selection or replacement mechanism to transfer. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Gives an appellant the opening and asks judges to vote on relief. No cross-body authority, recusal, frozen panel, quorum or impeachment procedure was found. `GOV-350.md:73–88` | P4.1, P4.8; `DECISIONS.md:251`, `src/governance/impeachment-service.js:113–141`; court rules specified, bounded JS close and verdict handoff built. | Concord has it, project does not | (inference) Use separate opening and disposition labels in a mock transcript to check that recognizable legal speech has no effect when panel-bound ballot and evidence receipts are absent. P4.8; `src/governance/impeachment-service.js:116–135`. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Tells speakers to follow the supplied agenda. A board agenda invites a policy vote. A constitution, amendment process and rule-version history were not found. `GOV-350.md:96–111,169–179` | P5.1, P5.2; `DECISIONS.md:90,105`; decided entrenchment of Article 0 and the joint Articles 20–21 package, specified delegation of ordinary procedure. | Concord has it, project does not | (inference) No evidence bears on entrenchment or amendment. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Appellate agenda names custody, harmless error, preservation, standard of review and requested relief. It gives the appellant an advocated outcome. No admissibility check, evidence finding, sanction or enforcement logic was found. `GOV-350.md:73–88` | P6.1, P6.7; `DECISIONS.md:330`, `docs/proposals/IMPEACHMENT_APPEALS.md:173–188`; defense rights specified, direct-appeal clock proposed. P4.8; `src/governance/impeachment-service.js:128–141`; bounded proof check and handoff built. | same idea, different approach | (inference) Borrow the idea of a stage checklist for a mock hearing. Score argument coverage, verified opportunity to respond and adjudicated outcome separately. This bears on testing actual access and response opportunities in P6.7. `docs/proposals/IMPEACHMENT_APPEALS.md:175–188` |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Profiles a school board chair. A separate appellate agenda names an appellant and judges. Team formation, office assignments, workloads and role changes were not found. `GOV-350.md:73–88,142–161` | P7.1–P7.3; `DECISIONS.md:394,616–624,943–957`; institutional staffing and grants specified, development-role independence framework decided. G9 records the missing canonical office and seat IDs. `docs/research/INSTITUTION_MAP_2026-11-12.md:122` | Concord has it, project does not | (inference) Keep a simulation’s chair label and its office ID distinct when evaluating G9. Two speakers using the same role description supply no evidence of shared office or delegated power. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses bargaining, budgets, insurance and funding as discussion material. Offers, exchanges, assent records, settlement and obligations were not found. `GOV-350.md:104–107,119–130,155–157` | P8.1, P8.3; `docs/AGREEMENT_LIFECYCLE.md:14–27`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:70–81`; exact assent and registration, offers and market mechanisms specified. | Concord has it, project does not | (inference) At most, generic procurement discussion can exercise the boundary between a proposed deal and registered assent. The listing supplies no market or settlement mechanism. P8.1; `docs/AGREEMENT_LIFECYCLE.md:16–23`. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Gives separate agendas to an appellate court, school board and council committee. Each agenda has different subject matter and decision cues. `GOV-350.md:68–135` | P3.1, P4.1; `DECISIONS.md:251,570–575`; separate House and Senate contests and specified judicial bodies and jurisdictional procedures. | same idea, different approach | (inference) Compare generated meeting behavior using institution-specific milestones. A hearing’s issue and argument coverage and a chamber’s motion and response coverage call for distinct rubrics. P11.4; `docs/design/RELATIONAL_OBSERVATORY.md:13–21`. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The board prompt mentions family safety and the chair persona values student representation. An organized interest group, membership or representative mandate was not found. `GOV-350.md:96–99,142–157` | P11.1, P11.4; `DECISIONS.md:1108–1114`, `relational design evidence:24–36`, `docs/design/RELATIONAL_OBSERVATORY.md:5–17`; forum ownership decided, forum group interface proposed and subgroup analysis specified. A formal interest-group sector was not found in the reviewed evidence. | nothing here | (inference) No mechanism to transfer. Referencing a constituency offers no basis for assigning group membership or representation. P11.4; `docs/design/RELATIONAL_OBSERVATORY.md:5–17`. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The Waipā committee agenda cues separate votes on insurance placement, a risk register and workshop, an asset framework and adjournment. Committee selection, continuing duties and membership changes were not found. `GOV-350.md:119–134` | P7.1, P8.2; `DECISIONS.md:394,731`, `docs/research/INSTITUTION_MAP_2026-11-12.md:101`; substantive assignments and continuity across membership changes specified; selection rule not found. | same idea, different approach | (inference) Use substantive decisions and adjournment as distinct milestones in a committee dialogue study. The example has no bearing on how a committee is selected or how its obligations survive turnover. P7.1, P8.2; `docs/research/INSTITUTION_MAP_2026-11-12.md:101`, `docs/AGREEMENT_LIFECYCLE.md:28`. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Combines a role description, example exchange, behavioral profile, topics, participant list and instructions. The example gives about 45 words per response and 60% questions. Persona assembly and invocation were not found. `GOV-350.md:142–161` · report A1.24–A1.25 | P9.3, P12.6; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285`; identity/session contract specified, component and persona experiments proposed. | project has it, Concord does not | (inference) Use independently authored fictional personas. Vary example dialogue and quantitative style guidance independently and measure speaker distinguishability, responsiveness and factual accuracy. The example rates describe one prompt and supply no default. P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285`. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses a name, chair description and speaker handle, plus a numeric index local to the numbered monologue input. Identity issuance, authentication and continuity across runs were not found. `GOV-350.md:9–24,142–161` | P1.6, P9.3; `src/concord/population/registry.py:227–240`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`; registry base built and enduring identity specified. | Concord has it, project does not | (inference) An authorized transcript importer could keep the source speaker label and attribution confidence as annotations and bind a canonical ID only through verified source evidence. Two matching handles cannot establish identity. P1.6, P9.3; `docs/design/POPULATION_VOTING_BOUNDARIES.md:22–33`. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Asks for per-monologue traits, evidence spans and coarse confidence, then a 30–200-token summary for one speaker. Storage and retrieval were not found. The printed 1,024-token limit belongs to a topic-extraction input. The paper reports a separate rolling dialogue limit of the same size. `GOV-350.md:8–38,44–48` · report A1.31, B1–B3 | P9.3, P9.4; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–103,116–130,153–157`; private derived memory and reconstruction specified, full runtime not found. | same idea, different approach | (inference) Compare a compact, source-linked summary with raw-history retrieval using the same authorized inputs. Keep source event IDs, span locations and model/prompt versions so unsupported claims and lost qualifications can be measured. P9.4, P12.6; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:87–103`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–279`. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Gives one speaker a profile and examples. The copy supplies no identity-bound checkpoint, restart procedure, model change or memory-loss mechanism. `GOV-350.md:32–38,142–161` · report B3–B4 | P9.3–P9.5; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:18–40,110–144,159–162`; same-identity reconstruction, terminal-state refusal and separate successor identity specified. | Concord has it, project does not | (inference) In a reconstruction study, measure how dialogue, factual recall and source attribution change when a summary or model changes. Use the registry and recovery receipt for identity continuity. P9.4, P12.6; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:110–131`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:287–291`. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prompts with two timed agenda items and a per-turn time/item prefix. No clock advancement, deadline enforcement or missed-turn handling is printed. `GOV-350.md:169–185` · report A1.30, A1.32–A1.34 | P9.9; `test/scheduler/harness.js:37–48,66–99`; built synthetic rounds and wait accounting. P6.7; `docs/proposals/IMPEACHMENT_APPEALS.md:173–188`; proposed phases and usable-turn/outage rules. | same idea, different approach | (inference) Compare externally supplied time/agenda cues with untimed context in a research meeting. Measure agenda coverage, ordering and attempted decisions separately. Keep authoritative turn order outside the model. P12.6, P6.7; `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, `docs/proposals/IMPEACHMENT_APPEALS.md:175–179`. |
| The paper reports round-robin speaking and a simulated clock that advances one minute per utterance plus one minute per 100 words. The clock stops the run once it exceeds the meeting duration. The listings contain no implementation of that loop. `GOV-350.md:169–185` · report A1.29–A1.30 · GOV-350 HTML:518 | P9.6, P9.7, P9.10; `DECISIONS.md:394,439,1241`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–176`; separation of scheduler, checker and authorization specified, choice of production algorithm open. | not comparable | (inference) Round-robin is a fixed-order control for a dialogue experiment. Using it as the sole production allocation and authorization mechanism differs from a decided point. The evidence bears on exposure and speaking order, with no result on continuity, starvation or handoff costs. P9.10, P12.6; `DECISIONS.md:394,1241`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Invocation, model routing, database, transport and hosting were not found. Model names in the paper describe experiments. `GOV-350.md:5–66,137–188` · report A1.19, A1.22, B1 | P9.2, P10.1, P10.7; `src/concord/governance/impeachment_store.py:141–160`, `src/governance/sandbox/runtime.js:55–73`, `docs/SECURITY_DOMAIN_CONTRACT.md:59–68`; local SQLite components built, production domain isolation specified. | not comparable | (inference) No hosting or provider choice follows. A study could log model revision, prompt version, sampling settings and per-turn failures through its own adapter. P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–278`. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Prompt author assigns persona, addressees, agenda and brevity. No runtime stop, revocation, permission check or guarantee of compliance is printed. `GOV-350.md:155–161,169–185` | P7.2, P10.6–P10.8; `DECISIONS.md:618–624`, `src/governance/policy-worker.js:9–25`, `src/governance/sandbox/runtime.js:176–192,242–266`; express grants specified, local default-deny policy and signed-request admission built. | same idea, different approach | (inference) Measure unauthorized addressee mentions as dialogue errors. Route any attempted protected action through independent admission. Using prompt compliance as authorization differs from a decided point. P7.2, P10.8; `DECISIONS.md:618–624`, `src/governance/sandbox/runtime.js:242–266`. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Asks the model to stay grounded in input text, include evidence spans, express confidence and address listed participants. Input trust, access control, identity verification and leak detection were not found. `GOV-350.md:8–26,32–38,56–65,155–161,169–175` | P10.1, P10.2, P11.4; `docs/SECURITY_DOMAIN_CONTRACT.md:59–68,208–222`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`; isolation, scoped capabilities and limits on consequential inference specified. | Concord has it, project does not | (inference) Feed a summarizer only records already permitted for its purpose and audience. Check that each retained claim points to a permitted source and that generated output cannot grant access or turn a behavioral inference into an institutional finding. P10.2, P11.4; `docs/SECURITY_DOMAIN_CONTRACT.md:208–222`, `docs/design/RELATIONAL_OBSERVATORY.md:15–21`. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Illustrates numbered extraction records and speaker/time annotations. A durable writer, exact replay, retry, logs and crash recovery were not found. `GOV-350.md:12–26,169–188` · report B1–B3, B7–B9 | P9.2; `src/concord/governance/impeachment_store.py:174–224`; built ordered stream and exact-command retry. P9.12; `docs/design/ARCHIVIST_PUBLICATION.md:102–114`; publication recovery proposed. | Concord has it, project does not | (inference) Log a research run’s actual input, output, event order and failure status. Recover recorded turns after interruption and mark regenerated turns as a new trajectory. A generated time prefix cannot prove order or successful delivery. P9.12, P12.6; `docs/design/ARCHIVIST_PUBLICATION.md:104–114`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272,287–291`. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompts ask the model to condense each chunk of up to 1,024 tokens into two or three bullets, then merge overlaps into at most five topics of at most two bullets each. The final prompt requests summaries, with no explicit source link in its requested output. `GOV-350.md:41–66` | P11.1, P11.3, P11.4; `DECISIONS.md:1108–1114`, `docs/design/SEARCH_AND_RECORDS.md:11–21`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`; Form ownership decided, permitted search and matched-event analysis specified. | same idea, different approach | (inference) Try source-linked topic summaries over permitted Form records. Measure topic recall, minority-position loss and false merges against attributable discussion, especially when different propositions share vocabulary. This bears on matched-event validation in P11.4. `docs/design/RELATIONAL_OBSERVATORY.md:5–21` |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Markdown contains English prompts and a JSON-shaped illustration. No programming-language runtime, framework or dependency manifest was found. `GOV-350.md:5–38,137–188` | P0.1; `package.json:1–12`, `pyproject.toml:1–6`, `DECISIONS.md:1195–1207`; JS components and Python package present, Python application and test direction decided. | not comparable | (inference) Carry over the extraction idea through the established Python direction if used. A concrete schema is needed before the illustrated response can be parsed or validated. P0.1; `DECISIONS.md:1207`. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses natural-language turns with speaker labels and a required time/item prefix in the time-aware prompt. The time-unaware example omits it. The paper describes action tags in the training format. Tagged examples and serialization are missing from the copy. `GOV-350.md:146–161,169–188` · report A1.20–A1.21 | P11.2, P2.2, P9.6; `relational design evidence:24–36`, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`; attributable discussion interface proposed, formal ballots and protected scheduling use structured records. | same idea, different approach | (inference) Label a turn as a question, motion or call for vote for research and search. Keep the annotation tied to the visible turn and score uncertain labels. The label supplies no formal event and adds no field to the protected global scheduling envelope. P11.2, P9.6; `relational design evidence:34–36`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:73–86`. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Models multi-party meeting dialogue, including an addressed question and answer, discussion stages and calls for decisions. Direct-message transport, exchanges and shared-document editing were not found. `GOV-350.md:73–88,96–134,146–161,169–182` | P11.1, P11.2, P8.1; `DECISIONS.md:1108–1114`, `relational design evidence:24–36`, `docs/AGREEMENT_LIFECYCLE.md:14–25`; forum ownership decided, discussion interface proposed and registered agreement lifecycle specified. | same idea, different approach | (inference) Use a forum or research adapter to capture a question and any later reply under one discussion item. Measure responsiveness when speaker order changes. This helps validate the discussion input to P11.4. `docs/design/RELATIONAL_OBSERVATORY.md:9–21` |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The prompts expose agenda milestones and speaker behavior that can be scored. The paper names agenda coverage, ordering, vote attempts, stance/vote consistency and responsiveness. Evaluator implementation was not found in the listing. `GOV-350.md:68–186` · report A1.36–A1.38 · GOV-350 HTML:751–768 | P12.6, P11.4; `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–291`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`; controlled experiments proposed and analytical validation specified. | project has it, Concord does not | (inference) Use the meeting-specific rubric as a candidate. Report each metric with its denominator and missing cases. Calibrate responsiveness and stance labels on independently scored excerpts and keep legal validity a separate measure. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Uses transcript-derived personas, assigned speakers and supplied agendas. The paper compares time-aware and untimed dialogue and scores procedural coverage and short-excerpt realism. The listing supplies prompts and examples. See 3.14, 3.18, 3.27 and §6. `GOV-350.md:8–38,68–186` · report A1.24–A1.30, A1.32–A1.38 · GOV-350 HTML:518–521,754–768 | P12.5, P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:133–156,270–291`; Smallville interview believability and descriptive single-run diffusion researched, controlled component and orchestration experiments proposed. | same idea, different approach | (inference) Add a civic-meeting condition to the proposed experiments. Hold the roster, agenda and model fixed, vary the time cues, and score agenda coverage, responsiveness and factual accuracy separately. Since the agenda is supplied, following it gives no evidence of spontaneous coordination. This bears on P12.6’s planned controls for seeding and orchestration. `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–285` |
| The paper’s round-robin clock controls speaking opportunities and meeting duration. The printed time prompt gives agenda windows and asks for a time/item prefix. See 3.18. `GOV-350.md:169–185` · report A1.29–A1.34 · GOV-350 HTML:518–521 | P12.1–P12.3; `research/jon127/REPORT.md:7–14,19–33`, `docs/research/SIMULATION_AND_RESILIENCE.md:38–57,145–157`; paired scheduler and queue research built, further scheduler evaluations proposed and production selection open. | not comparable | (inference) Pair a dialogue study with a separate scheduling evaluation when comparing speaker-order policies. Track agenda coverage alongside wait, handoffs and unfinished work. Vote-attempt rates cannot answer P12.2’s deadline question or calibrate P12.3’s outage backlog. `research/jon127/REPORT.md:19–33`, `docs/research/SIMULATION_AND_RESILIENCE.md:151–157` |
| Uses an appellate agenda to script questions about custody, harmless error, preservation and relief. The paper scores agenda coverage and attempts at decisions. A comparison of institutional designs, legal standards or correct case outcomes was not found in the printed material or the described scoring. See 3.6 and 3.8. `GOV-350.md:73–88` · report A1.27, A1.35–A1.37 · GOV-350 HTML:754–761 | P12.4; `docs/specs/bootstrap-impeachment-approved-v1.md:17–19`, `docs/proposals/IMPEACHMENT_APPEALS.md:7–11`; U.S. separation of impeachment functions and appellate practice researched as analogies. | not comparable | (inference) The agenda is a reference for what participants discuss in a simulated hearing. A test of human-government theory would need to vary a procedure, such as when participants see evidence, and score a prespecified outcome such as correct use of that evidence. The printed agenda supplies no evidence for changing chamber roles, quorum, burdens of proof or appeal rules. |
| The agendas cue discussion followed by a decision. The paper scores attempts at a vote or decision. The supplied agendas and reported rubric give no known-answer test with decisive facts distributed among speakers. See 3.4 and 3.27. `GOV-350.md:73–88,96–111,119–134` · report A1.35, A1.37 · GOV-350 HTML:754–761 | P12.7; `historical design evidence:16–38`; bounded source extraction accepted. The underlying study compares four-agent majority accuracy with one agent given all facts. | same idea, different approach | (inference) Combine procedural scoring with a known-answer decision task. Count whether unique evidence was shared, whether participants voted and whether the majority chose the better-supported option. This gives P12.7 a complementary way to observe how groups reach decisions. `historical design evidence:26–38` |
| Budget, insurance and bargaining are agenda or conversation topics. Token use, market behavior and settlement mechanisms were not found. See 3.10. `GOV-350.md:104–107,119–130,155–157` | P12.8, P12.9; `DECISIONS.md:768–778`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:229–242`; coin prior-art table accepted within its research scope, marketplace components compared as research options. | nothing here | (inference) The examples supply no observations of exchange, price formation or institutional market effects. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Per-monologue claims with evidence and confidence | Adapt | The first prompt associates evidence spans and confidence with each source monologue. Use typed claims with stable source references and verified offsets. `GOV-350.md:8–26` | P9.4, P12.6; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:87–103`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:311–314` | Medium. Unverified spans and overconfident labels could make errors look sourced. |
| Two-pass summaries for people and topics | Investigate | Persona compression has a 30–200-token target. Topic compression caps the final view at five topics and two bullets each. Compare with raw-source retrieval and measure lost dissent or qualifications. `GOV-350.md:29–66` | P9.4, P11.4; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:118–126`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` | Medium. Errors can compound across the two passes. |
| Persona component ablations | Investigate | The full prompt exposes examples and micro-profile guidance as distinct components. The paper reports different effects depending on training and which component is removed. `GOV-350.md:142–161` · report A1.39 · GOV-350 HTML:3558–3601,3628–3631,3672–3697 | P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:274–289` | Medium. Model-dependent effects and real-person resemblance can distort conclusions. |
| Host-supplied agenda and time cues | Adapt | The printed pair isolates a visible time/item cue in principle. The paper reports higher agenda coverage in all three baselines and model-dependent ordering. `GOV-350.md:169–185` · report A1.32–A1.34 · GOV-350 HTML:3747–3756 | P12.6, P6.7; `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, `docs/proposals/IMPEACHMENT_APPEALS.md:175–179` | Low to prototype as a research input. High integrity risk if a generated timestamp becomes an official clock reading. |
| Fixed speaker rotation as a study control | Investigate | The paper reports round-robin. The copy does not show its implementation. A fixed order could help distinguish exposure to others’ turns from effects of time cues. `GOV-350.md:169–185` · report A1.29–A1.30 | P12.6, P9.10; `docs/GENERATIVE_AGENTS_ANALYSIS.md:281–285`, `DECISIONS.md:439,1241` | Low for a controlled comparison. Fixed order can favor some seats or create artificial responsiveness. |
| Institution-specific milestones and action labels | Adapt | The agendas distinguish argument, policy, risk oversight and adjournment. The paper’s speech-act annotations provide a possible rubric, with 68.0% individual and 81.5% majority agreement with model tags. `GOV-350.md:73–134` · report A1.20, A1.27, A1.37 · GOV-350 HTML:391,466,754–761 | P11.2, P11.4; `relational design evidence:28–36`, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` | Medium. Overlapping labels and disputes over interpretation require independent checks. |
| Generated votes, names or rulings as authoritative records | Reject | The listings supply role labels, decision cues and dialogue examples. No authenticated identity, ballot receipt or verified adjudication is produced. Using these cues as authority differs from a decided point. `GOV-350.md:73–88,142–161,169–185` · report A1.35, B4 | P2.2, P4.8, P9.3, P11.2; `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`, `src/governance/impeachment-service.js:113–141`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, `relational design evidence:34–36` | High. Plausible dialogue could be mistaken for binding action or reliable attribution. |
| The combined figure and placeholder JSON as executable contracts | Avoid | The Markdown transcription loses the paper’s red variant markings (round 9 gap 350-3), and the JSON illustration includes ellipses and a slash-separated confidence placeholder. Use independently authored variant templates and validate actual outputs. `GOV-350.md:12–26,164–185` · report A1.9, A1.33 | P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–279` | Low effort to address. Variant leakage or invalid extraction can invalidate the comparisons. |
| Training or provider choice based on the listing | Reject | Training, model invocation and evaluation wiring were not found. The reported LoRA and QLoRA comparison is limited to the speaker with the most training data in each dataset. `GOV-350.md:5–66,137–188` · report A1.22–A1.23, A1.40 · GOV-350 HTML:875,3777 | P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–278` | High replication cost. Memory savings in one study do not establish the best provider or model for this setting. |
| Copying the listed material | Reject | No licence file found for this unit. Appendix P describes a separate release. Use the ideas through independently written material. `GOV-350.md:1–5,188` · report lines 5, 90 · GOV-350 HTML:3855 | P0.1; `DECISIONS.md:1207` | Low for independent wording. Copying has unresolved rights and provenance. |

## 5. Works well together with

- **Deliberation and voting.** (inference) An agenda-driven research runner needs a trusted event source, a transcript recorder and independent scorers. A permitted Form integration can provide attributable discussion. Any formal vote needs its own authoritative admission and receipt path. `GOV-350.md:73–134,169–185` · P11.1, P11.2, P2.2; `DECISIONS.md:1108–1114`, `relational design evidence:28–36`, `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–72`.
- **Identity and memory.** (inference) A source-linked summarizer needs authorized per-identity history, versioned span references and a way to verify provenance. A recovery study also needs a checkpoint reader bound to current identity and authorization. `GOV-350.md:8–38,142–161` · P9.4; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–103,110–131`.
- **Scheduler and control.** (inference) A study runner can pair its externally supplied clock and speaker order with model adapters that receive only permitted context. Any formal work assignment continues through its qualified-capacity, legality and authorization checks. `GOV-350.md:169–185` · P9.6, P12.6; `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:34–45`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.
- **Committees and proceedings.** (inference) A procedural rubric needs a component that can expose verified stage, roster, access and decision facts to the authorized evaluator. That gives the scorer evidence to distinguish a discussion milestone from an actual procedural event. `GOV-350.md:73–88,119–134` · P4.8, P6.7, P7.1; `src/governance/impeachment-service.js:113–141`, `docs/proposals/IMPEACHMENT_APPEALS.md:173–188`, `DECISIONS.md:394`.
- **Records and information sharing.** (inference) A run manifest and event recorder would preserve model versions, prompt variants, delivered turns and failures. A permission-filtered index could use topic and action labels while retaining links to the originating records and uncertainty about the labels. `GOV-350.md:8–26,41–65,169–188` · P9.11, P11.3, P12.6; `docs/design/ARCHIVIST_PUBLICATION.md:19–31`, `docs/design/SEARCH_AND_RECORDS.md:11–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–272`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **Illustrative JSON.** Literal `[...]` is invalid JSON, `"low/medium/high"` is an illustrative string, and the requested span format specifies no offsets or source identifiers. (inference) A consumer would need a schema, checks that spans match real input, and a defined outcome when validation fails. No parser or retry branch is printed. `GOV-350.md:8–26` · report lines 52–56 and B7.
- **Reusing the transcription can mix temporal conditions.** The transcription explicitly loses red markup that identifies time-aware additions. The combined figure contains timed agenda entries, a prefix instruction and both output examples. (inference) Using the whole figure in the untimed arm would expose that arm to time cues. The paper reports LLaMA agenda coverage rising from 0.467 to 0.949 and vote attempts from 0.093 to 0.591, while Qwen agenda ordering fell from 0.917 to 0.874. Track all three outcomes separately. `GOV-350.md:164–185` · report A1.9, A1.32–A1.34 · GOV-350 HTML:3747–3756.
- **More persona detail can hurt.** The paper’s Table 9 gives a classifier fool rate of 0.64 and speaker attribution of 0.45 for the full tagged fine-tuned condition, 0.89 and 0.61 with the micro-profile omitted, and 0.85 and 0.55 with examples omitted. The prose groups the two omissions. Use the individual table values. (inference) Ablate examples and numeric style instructions independently. `GOV-350.md:142–161` · report A1.39 · GOV-350 HTML:3598,3628–3631,3672–3697.
- **Tags and tuning do not improve every measure.** The paper reports GPT stance/vote consistency dropping from 0.856 to 0.701 when tags were added in the fine-tuned setting. It selected QLoRA as its default for memory efficiency after its limited LoRA comparison. Neither tagging logic nor a training implementation is printed. `GOV-350.md:137–188` · report A1.20–A1.23, A1.37, A1.40 · GOV-350 HTML:803,875,3777.
- **Transcription gaps and inventory error.** Figure 8’s tagged and untagged training examples are absent from the listing, as the earlier report documents from the PDF. The listing also groups Figure 3 with interface screenshots or charts. The HTML caption identifies Figure 3 as two generated meeting excerpts. No executable workaround, TODO, disabled branch or recovery routine was found in the nine blocks. `GOV-350.md:5–188` · report A1.10–A1.11 and lines 52–56, 91 · GOV-350 HTML:841.

## 7. Limits of this sheet

- This is a static comparison of the printed prompts and selected paper passages against one Concord snapshot. The paper’s reported scheduler, evaluators, training and separate code release were not run or independently reproduced. Absences in the listing apply to this artifact. `GOV-350.md:5–188` · report A1.19–A1.23, A1.29–A1.40.
- The paper reports agenda coverage, vote attempts and short-excerpt realism as different measures. (inference) Those outcomes establish no ballot validity, legal authority, identity continuity or quality of adjudication. Those properties require their own evidence. `GOV-350.md:73–88,142–185` · report A1.35–A1.38 · GOV-350 HTML:751–768 · P2.2, P4.8, P9.4; `docs/design/POPULATION_VOTING_BOUNDARIES.md:59–89`, `src/governance/impeachment-service.js:113–141`, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:110–131`.
- The verdicts are research judgments. No changes or adoption decisions were made. The cited fixture pack still reports its adapter as pending, and the scheduler harness is synthetic. P0.3, P2.7, P9.9, P9.10; `DECISIONS.md:3–17,439`, `qa/jon58/validate-fixtures.mjs:75–82`, `test/scheduler/harness.js:59–99`.
