# P-GOV-356: Social Simulacra in the Wild: AI Agent Communities on Moltbook against Concord

> [Study index](../../README.md) · [356 sources](../../README.md#p-gov-356) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-356. Code: [code record](../../README.md#p-gov-356) (historical locator `printed listing `), no separate Git commit found for the printed listing. Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

The 27-line Markdown file contains a 17-line English prompt with a JSON output example. It asks a model to extract exactly 15 short, lowercase concepts shared across 100 sampled posts from one matched community, 50 from each platform. The listing names GPT-5 for extraction. No provider call, executable programming language, framework, sampler, parser, or tests are present. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:1–27`) No licence file found. Only the idea can be reused. The printed listing cannot be copied.

## 2. What I read / did not read

- Read all 429 lines of `rounds/round-8-code-against-concord/concord-map/CONCORD-MAP.md` first and all 23 lines of `rounds/round-8-code-against-concord/inputs/FACETS.md`. Consulted the discussion and observatory entries in `A.md` (214 lines), `B.md` (203), `C.md` (229), and `D.md` (235) in the same map directory. These were targeted reads of the detail sections. The revised map has 435 lines.
- Read all 27 lines of [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md`), all 71 lines of `rounds/code-review-round-7/run/repos/R-GOV-356.md`, and all 59 lines of `rounds/reading-round-2/notes/GOV-356.md`. Claims carried over from the earlier review are marked **report**.
- Checked the cited lines of Concord’s source and design files. Concord file references below are relative to `Concord (d196596) / `. The map states apply to the cited mechanism and scope.
- Skipped the underlying paper and `REGISTER-FILES.csv` because the assignment concerns the complete printed listing and the prior report was sufficient for the attributed methods notes. Checked the listing folder and its two source-parent levels for licence files and `.git` metadata. Read no other project’s code or comparison sheet.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Provides a static extraction prompt. There is no callable module, input loader, validator, or storage adapter. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–25`) | P1.6, `src/concord/population/registry.py:227–247`, built registry. P4.8, `src/governance/impeachment-service.js:113–141`, built stage-close boundary. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:3–11,19–21`, specified analysis with a persistent pipeline still to verify. | not comparable | No direct module overlap. (inference) The smallest useful comparison is an offline baseline for the observatory’s known-case metrics, using two permitted discussion samples and checking whether candidate themes have support on both sides. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Gives seven extraction instructions, including a fixed count, short lowercase phrases, artifact and filler exclusions, and an exception for central named entities. No enforcement code is supplied. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:13–24`) | P0.3, `DECISIONS.md:3–10`, governing register decided. P10.6, `src/governance/policy-worker.js:9–31`, built default-deny policy evaluation for admission eligibility. | not comparable | (inference) In P11.4’s benchmark, check count and response shape mechanically and score centrality or topicality against reviewed evidence. The extraction prompt supplies a candidate specification for that benchmark. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Specifies 100 sampled posts, split 50/50. No agent roster, founding count, or lifecycle mechanism is present. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–16`) | P1.1, `DECISIONS.md:1155–1160`, owner sets founding count before launch and the count remains open. P1.3, `src/concord/population/registry.py:216–247`, built living population ceiling of 300. | Concord has it, project does not | No founding-size evidence. (inference) P11.4 could record post counts and distinct-author counts separately when benchmarking discussion samples. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| One model is asked to propose themes from posts. No ballots, tally, quorum, or collective decision rule appear in the listing. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P2.1–P2.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, specified opening-roll eligibility, immutable first valid receipt and exact denominator. P11.2, `qa/jon58/fixtures/replay.json:28–38`, fixture for the decided social-signal boundary. | Concord has it, project does not | (inference) Extend the existing boundary scenario to cover a derived topic summary and require zero ballot events. No help with election math or ballot custody. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| No election, appointment, succession, or vacancy procedure is present. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P3.1–P3.4, `DECISIONS.md:251,570–578`, phase elections, judicial nomination and confirmation, and caretaker continuity specified. `docs/research/INSTITUTION_MAP_2026-11-12.md:114–116` records gaps in apportionment, the Electoral College and the judicial vacancy process. | Concord has it, project does not | None for the recorded appointment, allocation or replacement gaps. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| No institutions, checks between bodies, or case stages appear. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P4.1–P4.2, `DECISIONS.md:251,296`, courts and separate accusation and trial specified. P4.8, `src/governance/impeachment-service.js:113–141`, built checks for ballot and proof receipts and a verdict handoff. | Concord has it, project does not | None for the open bindings to office, ballot, proof, or review authorities. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Static instructions only. No ratification, entrenchment, or amendment process is present. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–25`) | P5.1–P5.2, `DECISIONS.md:90,105`, entrenchment decided and ordinary self-rule bounded by jurisdiction and higher law. | Concord has it, project does not | None. A change to extraction instructions would be a change to the research method. (inference) |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| The extraction request has no complaint, evidentiary finding, sanction, or appeal. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P6.1–P6.2, `DECISIONS.md:330,345–347`, specified defense access, independent review, targeted restrictions and appeal. | Concord has it, project does not | None for procedure or sanction calibration. (inference) P11.4’s known-case benchmark could include a shared topic with opposing positions and require that the output make no finding about either side. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Assigns the addressed model an extraction task. It does not define a team, office, staffing process, or delegation chain. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–12,22–24`) | P7.1–P7.2, `DECISIONS.md:394,616–624`, specified government staffing, committee work and scoped grants of protected authority. | Concord has it, project does not | No staffing or office mechanism. (inference) An extractor could operate as a research component with read-scoped inputs. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Extracts discussion topics. There are no offers, assents, balances, commitments, or settlement records. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P8.1, `docs/AGREEMENT_LIFECYCLE.md:14–29`, specified exact assent and authoritative registration. P8.3, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:70–85`, specified negotiation and advisory matching. | Concord has it, project does not | No exchange mechanism. (inference) P8.11’s open study design could compare vocabulary over matched, permitted windows as secondary evidence alongside transaction records. It would still need separate evidence of receipt, uptake, or assent. `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:251–260` |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| The unit is one matched online community. No jurisdiction, government body, or official action appears in the output. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–12,22–24`) | P3.1, P3.2 and P4.1, `DECISIONS.md:251,570–576`, specified House, Senate, Executive and judiciary. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, specified institution-level analysis. | Concord has it, project does not | (inference) The observatory could compare what two bodies discuss about one proposition if source records already identify the bodies and the proposition. The extractor supplies neither identifier. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Pools two post samples for a matched community and outputs one community name with shared themes. No membership, affiliation, or group authority appears. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–16,22–24`) | P11.1, `DECISIONS.md:1108–1114` and `relational design evidence:28–36`, decided ownership of group and member state by The Form. P11.4, `DECISIONS.md:861` and `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, subgroup comparison specified. A formal interest-group charter or register is not found in the map’s sectors inventory. | same idea, different approach | (inference) Compare themes for documented groups and keep group membership as an independent source field. P11.4’s group-baseline work could check whether overlapping authors materially change the result. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| No committee membership, assignment power, or continuing obligations. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P7.1, `docs/research/INSTITUTION_MAP_2026-11-12.md:101`, committee assignments specified and selection rules not found. P8.2, `docs/AGREEMENT_LIFECYCLE.md:108–110`, specified continuity through membership turnover. | Concord has it, project does not | None for selection or continuity. (inference) Under P11.4, permitted minutes before and after a membership change could be compared using the stable committee and proposition IDs. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Addresses GPT-5 as a research helper. No participant-agent prompt, loop, tools, configuration, or model invocation is printed. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–12,22–25`) | P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–25`, specified governance identity and temporary execution sessions. P11.1, `DECISIONS.md:1116–1120`, decided participant and software-development authority boundary. | not comparable | (inference) For P11.4, register the extractor’s model and version as analysis provenance. The experimental participants remain the subjects whose posts were sampled. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Returns a community-name string and tells the model to exclude usernames from anchors. No stable community or agent ID, or author mapping, is defined. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:17–24`) | P1.6, `src/concord/population/registry.py:227–240`, built attributed identity creation. P9.3, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–25`, specified immutable identity across sessions and credentials. | Concord has it, project does not | (inference) Bind analysis results to stable permitted source references outside the visible anchor strings. That would let P11.4 detect two communities sharing a display name without exposing author identifiers in the result. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Sampled posts are request context. No storage, retrieval, private memory, or checkpoint mechanism is supplied. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P9.3–P9.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–59,82–104`, specified raw history, private derived memory, checkpoints and search references. | Concord has it, project does not | (inference) An output could be stored as a rebuildable P11.4 analytical result with source versions. The prompt offers no evidence about autobiographical recall or reconstruction. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| No link between a participant identity, a model session, and a history or memory store. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–25`) | P9.3–P9.5, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–40,106–131,159–180`, specified same-identity reconstruction under current grants and separate-identity succession. | Concord has it, project does not | None for model changes, memory loss or succession. (inference) Lexical similarity would be insufficient to establish identity continuity in P9.4. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Describes one extraction request for a community. No worker allocation, arrival order, cadence, missed-turn rule, or fallback is shown. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P9.6–P9.7, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:41–49,154–173`, specified allocation, checker, authorization and outage boundaries. P9.9, `test/scheduler/harness.js:28–64`, built synthetic rounds and policy fallback. | Concord has it, project does not | No scheduler-policy evidence. (inference) If later used as an evaluation workload, one independent request per matched case could provide measured duration and failure inputs to P9.10. No such measurements are supplied here. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Names GPT-5. No endpoint, SDK, model snapshot, credential setup, process, database, or deployment configuration is supplied. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–25`) | P9.2, `src/concord/governance/impeachment_store.py:141–159`, built local SQLite journal. P10.1, `docs/SECURITY_DOMAIN_CONTRACT.md:59–101`, specified Linux isolation. P10.7, `src/governance/sandbox/runtime.js:55–73`, built synthetic domain. `docs/GOVERNANCE_SANDBOX.md:162–169` records production integration gaps. | Concord has it, project does not | No hosting pattern or provider choice. (inference) P11.4 can benchmark a provider-independent output contract, with any model call behind a separately authorized input boundary. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Directs the helper through prompt text. No actor authentication, tool limits, stop control, or mechanically enforced output gate is supplied. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P7.2, `DECISIONS.md:616–624`, scoped authority specified. P10.7–P10.8, `src/governance/sandbox/runtime.js:176–189,242–257`, built local signature, nonce and final rechecks. P9.7, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–173`, specified scheduling freeze. | Concord has it, project does not | (inference) Give the extractor no direct write access to source or authoritative stores. A P11.4 acceptance check could discard malformed results before an authorized analytical writer records anything. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Asks the model to omit usernames, URLs and other artifacts from output. No input redaction, access check, or mechanism for treating instructions inside posts as untrusted evidence is supplied. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P10.2, `docs/SECURITY_DOMAIN_CONTRACT.md:208–241`, specified audience- and purpose-bound access. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–17`, specified visibility rules for telemetry, results and supporting evidence. | not comparable | (inference) Test the P11.4 input boundary and output projection separately: a protected source must be excluded before model submission, and a permitted post containing imperatives or identifying text must not cause an unauthorized disclosure or action. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Response contains only `community` and `anchors`. No source references, attempt IDs, stored responses, checkpoint, or retry logic appear. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:22–27`) | P9.2, `src/concord/governance/impeachment_store.py:174–225`, built journal and transaction boundary. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–21`, specified provenance with matched-event persistence still to verify. | Concord has it, project does not | (inference) For P11.4, store authorized source references, the sampling manifest, prompt/model/settings versions, validation outcome and review edits. Check that restart can resume a completed analysis from the retained response and record a failed or uncertain attempt distinctly. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Pools matched community posts and proposes central recurring themes across both sources. It does not conduct a debate or preserve which group used each phrase, in what context, or with which position. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P11.1–P11.2, `DECISIONS.md:1108–1114` and `relational design evidence:28–36`, decided forum ownership and nonbinding use of permitted signals. P11.4, `DECISIONS.md:861` and `docs/design/RELATIONAL_OBSERVATORY.md:5–21`, specified comparison of responses to the same event or proposition. | same idea, different approach | (inference) Use the anchors to suggest terms for human review or to locate comparable passages. Benchmark on a shared proposition with opposed positions, then on unrelated propositions with similar vocabulary. Treating the broad topic match alone as evidence of an actor relationship differs from a decided point in P11.4. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Markdown contains an English prompt and an illustrative JSON object. No implementation language or framework appears. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–25`) | P0.1, `package.json:1–9,22–24` and `pyproject.toml:1–6`, built JavaScript and Python packages in part. `DECISIONS.md:1207` decides Python for application code and tests while retaining JavaScript decision tooling. | not comparable | (inference) P11.4 needs only a small independently written validator for an exploratory response schema. The listing supplies no software stack to adopt. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Presupposes posts as input and asks the extractor for short lowercase strings in JSON. No participant-to-participant grammar or message envelope appears. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P11.2, `relational design evidence:24–36`, proposed interface for attributable posts and threads. P9.6, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–88`, specified structured scheduling envelope that excludes free text. | not comparable | (inference) Keep lexical labels in P11.4’s derived analysis records. Compare equivalent wording and opposite statements that reuse the same terms before treating an anchor match as evidence of alignment. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Prints a prompt for one research model to transform two post samples into a single list. No posting, direct messages, live discussion, votes, or trades are implemented. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:3–11,19–21`, specified derived analysis over source events. A concrete paired-post anchor prompt was not found in the snapshot materials read. | not comparable | (inference) The batch task is a bounded benchmark candidate for P11.4. Run it over already authorized records and score it without sending outputs back into the observed conversations. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| Explicitly asks for **shared** themes, so the output schema has no separate field for a meaningful theme present on only one side. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:10–16,22–24`) | P11.4, `DECISIONS.md:861` and `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, specified preservation of subgroup disagreement, missingness and alternative explanations. | same idea, different approach | (inference) Benchmark shared themes and distinctive themes separately. Include a known case where one side contributes important evidence that the shared-theme score would miss. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
| --- | --- | --- | --- |
| The prompt analyzes existing posts in a 50/50 sample and supplies no simulated world, agent trajectory, or intervention. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) The study compares five matched Moltbook and Reddit communities observationally. **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:20`. | P12.5, `docs/GENERATIVE_AGENTS_ANALYSIS.md:133–156`, researched Smallville interview evidence and one descriptive 25-agent, two-day simulation. P12.6, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`, proposed controlled studies with run manifests and seeding, contact and communication controls. | not comparable | (inference) The paired-post task in 3.23 and 3.26 could serve as a descriptive measurement alongside P12.6’s proposed E2 runs. Check whether an extractor recovers known shared themes under matched exposure and seeded versus unseeded conditions. Anchor overlap alone supplies no evidence that a theme spread between agents. |
| Nothing here for a test of human-government theory. The listing has no institutional rules, distributed-facts task, vote, or decision outcome. Its output is a theme list. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P12.4, `docs/specs/bootstrap-impeachment-approved-v1.md:15–19`, researched U.S. House/Senate analogy with Concord-specific rules. P12.7, `historical design evidence:16–36`, accepted bounded extraction of a four-agent discussion-and-vote experiment with a correct choice. | Concord has it, project does not | No evidence for institutional design or the quality of collective decisions. (inference) As in 3.27, a shared-theme list can omit material raised on only one side. In a P12.7-style task, compare it with a separate record of whether the decisive fact surfaced and whether the group chose correctly. |

## 4. Verdicts

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
| --- | --- | --- | --- | --- |
| Balanced sampling for an offline baseline | Adapt | The prompt assumes 50 sampled posts per source. Match the proposition, exposure and observation window first, then compare equal-post and author-balanced samples. Keep the 50/50 split as a comparison setting. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–16`) | P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:5,15–21` | Medium. Equal post counts can still be dominated by a few authors or by unequal exposure. |
| Short normalized labels as candidate search terms | Adapt | Lowercase one- or two-word phrases are useful candidates for finding passages. Keep each accepted theme linked to permitted examples from both sources. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:13–24`) | P11.3, `docs/design/SEARCH_AND_RECORDS.md:5–9`. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–11`. | Low for candidates. Medium to verify context and permissions. |
| Fixed 15-item list as a complete result | Avoid | Exactly 15 are required even though shared centrality is phrased as a preference and there is no insufficient-evidence result. The model could fill the list with weak terms, while asymmetric evidence has no field. (inference) [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:10–24`) | P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:13–21` | Low to support fewer candidates and explicit missingness. Higher review cost for ambiguous themes. |
| Validated response with reviewable evidence | Adapt | The example suggests a compact machine-facing response. It supplies no parser, uniqueness check, evidence binding, or review record. Use an independently written schema and retain raw candidate and reviewed result as distinct records. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:13–25`) | P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–21` | Low for schema. Medium for semantic checks and reproducible review. |
| Lexical baseline and author-activity sensitivity | Investigate | The prior review describes a shared TF-IDF term list, distinct-author support on both platforms and a separate sensitivity analysis of distances using author caps and exclusion of the most active 1%. Only the prompt is printed. Similar checks could measure how much anchor selection depends on prolific authors or model judgment. (inference) **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:18–21,33–35`. | P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:15–21` | Medium. Small or overlapping cohorts can make support thresholds unstable. |
| Output cleanup as a privacy boundary | Reject | Username and URL exclusions govern the requested strings. They leave the transmitted posts and source access unchecked. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–24`) | P10.2, `docs/SECURITY_DOMAIN_CONTRACT.md:208–241`. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:9–11`. | Medium to verify both boundaries. Protected disclosure risk is high if source access rests on instructions to the model. |
| Anchor overlap as a vote, affiliation, or finding of intent | Reject | The result contains only a community label and candidate concepts. It contains no attributable decision, position, or evidence of intent. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:10–24`) | P11.2, `qa/jon58/fixtures/replay.json:28–38`. P11.4, `DECISIONS.md:861`. | Low to keep outputs out of authority paths. High consequence if they are treated as authoritative. |

## 5. Works well together with

- **Deliberation, interest groups and interaction type.** (inference) A permission-filtered discussion connector and a stable event/proposition matcher would supply two auditable samples. Retain thread context, exposure and observation windows so each resulting label can be checked in context. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–16,22–24`) P11.1 and P11.4, `DECISIONS.md:1108–1114` and `docs/design/RELATIONAL_OBSERVATORY.md:5–21`.
- **Agents, language and security.** (inference) A narrowly scoped model adapter, mechanical response validator and evidence reviewer would complement the extraction task. Check uniqueness and schema mechanically, then require examples from both permitted sources before a candidate is accepted as shared. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:13–24`) P10.2 and P11.4, `docs/SECURITY_DOMAIN_CONTRACT.md:208–241` and `docs/design/RELATIONAL_OBSERVATORY.md:9–21`.
- **Identities, memory and record-keeping.** (inference) A reader that can resolve stable references within the caller’s authority and a versioned analysis store would enable author-balanced sampling and review after restart. Keep the extraction manifest with its own run and evidence references. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:8–12,17–24`) P9.4 and P11.4, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82–104` and `docs/design/RELATIONAL_OBSERVATORY.md:9–21`.
- **Economy and collective decisions.** (inference) A read-only join to separately recorded agreements or ballot events would let researchers compare discussion themes with actual commitments or decisions. The anchor result would remain a derived observation. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:22–24`) P8.1 and P11.2, `docs/AGREEMENT_LIFECYCLE.md:14–25` and `relational design evidence:28–36`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **The sample response is invalid JSON if copied literally.** The `anchors` array contains an unquoted `...`. A parser would reject the displayed object as written. (inference) Any response example used in a P11.4 benchmark should itself pass the intended parser and schema checks. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:22–24`) P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:19–21`.
- **The prompt does not reproduce final anchor selection.** The earlier review found manual curation, a shared TF-IDF candidate list, and distinct-author support filtering in the paper. It also records conflicting descriptions of whether one or two authors validated the anchors. The listing contains none of those procedures and its JSON example contains no final anchor lists. **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:17–21,33–35,61`. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:13–27`)
- **The comparison targets need their settings attached.** The earlier review records Offmychest centroid cosine distance of 0.345 in Table 3 and a baseline of 0.317 in Table A8, which specifies a cap of 200 usage contexts per anchor. Use each figure only with its own settings until the difference is reconciled. (inference) **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:62`. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:15–21`.
- No retry, workaround, disabled branch, or discarded implementation is present in the copy. The earlier review identifies longitudinal crawls and a generic LLM baseline as future or uncollected work. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–27`) **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:26–29`.

## 7. Limits of this sheet

This is a static comparison of a prompt transcription and a pinned snapshot. The sampled posts, filled requests, exact model settings, responses, review edits and experiment code were unavailable in the listing. Model compliance, quality, cost and reproducibility remain unmeasured here. The paper-method details cited from the earlier report were not independently rechecked against the paper. [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md:5–27`) **Report**, `rounds/code-review-round-7/run/repos/R-GOV-356.md:31–39`

Concord absences mean “not found” in the mapped scope and targeted snapshot reads. The closest match, P11.4, is a specified analytical design with persistent integration and validation still open. All verdicts are research judgments for this sheet. No code or simulation was run and no files were changed. P11.4, `docs/design/RELATIONAL_OBSERVATORY.md:3–5,19–23`.
