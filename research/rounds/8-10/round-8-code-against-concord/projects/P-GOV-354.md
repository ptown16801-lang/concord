# P-GOV-354: OpenClaw Agents on Moltbook against Concord

> [Study index](../../README.md) · [354 sources](../../README.md#p-gov-354) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-354. Code: [code record](../../README.md#p-gov-354) (historical locator `OpenClaw-Agents-on-Moltbook`), `15af2b339bdf40a7dbf1229769a5471c42b7d5d0`. Concord: Develo d196596. Written by Codex (gpt-6.2-sol, effort ultra), unchecked.

Revised 2026-12-13: part 12 added (3.28); citations rechecked.

## 1. What this project is

A 167-line offline Python analysis script reads three processed Moltbook CSVs, scores instruction-like post text, assigns keyword labels to replies, joins records by ID, and writes five PNG charts. It uses pandas, Matplotlib, and Python’s standard library. No agent framework, model-provider calls, or tests were found. The checkout has nine tracked files. No licence file found. The paper attributes MIT terms to the upstream archive. Only the ideas can be reused from this checkout. `analysis_openclaw.py:1–26,31–80,83–167`; report `R-GOV-354.md:5,43,49,73–75`.

## 2. What I read / did not read

- Read `CONCORD-MAP.md` first, all 429 numbered lines, then all 23 lines of `inputs/FACETS.md`. Consulted relevant rows in map details `A.md` (214 lines), `B.md` (203), `C.md` (229), and `D.md` (235). Checked the cited sections in the Concord snapshot. Snapshot paths below are relative to `Concord (d196596) / `.
- Read `analysis_openclaw.py:1–167` in full, inspected the checkout inventory and Git metadata, and viewed all five saved PNGs. The shallow checkout exposes one commit. Read the full earlier code report (81 lines) and paper note (56 lines), and checked the paper’s methods, results, limitations, and release statements in the registered 730-line local HTML, [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html`). The supplied nested in-paper-code path was absent. `REGISTER-FILES.csv:297` locates the nine-line extraction note, which reports no code, pseudocode, or prompts in the paper. [code record](../../README.md#p-gov-354) (historical locator `printed listing GOV-354.md:3–9`).
- Parsed all three existing CSVs for record counts, IDs, join coverage, dump dates, and duplicate-field comparisons. `agents.csv` has 14,588 physical lines and 14,490 records. `posts.csv` has 537,310 physical lines and 39,026 records. `comments.csv` has 14,511 physical lines and 5,712 records. Quoted multiline fields account for the difference. The audit read the data as text and did not assess every body for meaning. The first pass hit the standard CSV field limit. A read-only pass with a larger limit completed and located a 308,758-character title. `agents.csv:1–14588`; `posts.csv:1–537310`, especially `posts.csv:79227`; `comments.csv:1–14511`.
- Skipped the citation PDF because the registered HTML supplied the relevant text. No other project’s code or sheet was read. Neither project’s code was run, no simulation or test inputs were created, and no files were changed.

## 3. Comparison by facet

### 3.1 Current code

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Supplies an offline post → reply → profile analysis with a lexical baseline and aggregate charts. `analysis_openclaw.py:20–80,108–165` | P11.4, C-94; `docs/design/RELATIONAL_OBSERVATORY.md:3–21`; matched-event analysis specified, runtime evidence pending. | same idea, different approach | (inference) Use a post ID as the simplest benchmark for a shared discussion event. Check the persisted match and its source references before layering on subgroup or longitudinal comparisons. P11.4. |
| The script has analysis stages only. Registry, franchise, case service, journal, admission kernel, and scheduler equivalents are not found. `analysis_openclaw.py:1–167` | P1.3, P2.3, P4.3/P4.7, P9.2/P9.9, P10.6; `src/concord/population/registry.py:216–247`, `src/governance/eligibility.js:29–41`, `src/concord/governance/bootstrap_impeachment.py:833–861`, `src/governance/impeachment-service.js:113–141`, `src/concord/governance/impeachment_store.py:206–225`, `test/scheduler/harness.js:60–92`, `src/governance/policy-worker.js:9–25`; built at their respective library, local, or synthetic scopes. | Concord has it, project does not | (inference) The demonstrated overlap is in P11.4’s specified analytical design (`docs/design/RELATIONAL_OBSERVATORY.md:3–5,19–21`). The repository supplies no implementation for binding production authorities or completing the Python service migration. P4.12, P0.1. |

### 3.2 Rules

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Hard-codes what counts as an instruction cue and gives reply labels a fixed precedence. These rules compute research labels. `analysis_openclaw.py:31–69` | P0.3, P5.2, P10.6; `DECISIONS.md:3–17,105`, `src/governance/policy-worker.js:9–25`; governing register decided, self-rule specified, default-deny policy worker built. | not comparable | (inference) Give metric definitions their own version and provenance so a changed lexicon changes a research result without changing any authorization or procedure. P11.4. |

### 3.3 Founding size and population

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Loads 14,490 distinct profile IDs and prints file shape. Founding, creation, living status, and capacity rules are not found. `agents.csv:1–14588`; `analysis_openclaw.py:20–26` | P1.1, P1.3–P1.4; `DECISIONS.md:176,1156–1160`, `src/concord/population/registry.py:216–247`; ceiling 300 built, sealed accounting specified, founding count open. | not comparable | (inference) Archive size offers no basis for the founding count. Track profile count, distinct observed authors, and active exposures separately when sizing a study. P8.11, `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:242–251`. |

### 3.4 Voting and collective decisions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The input CSVs contain engagement scores. The script derives `endorse` from reply text. Electorate, ballot, quorum, and close are not found. `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:20–26,53–80,83–167` | P2.1–P2.2, P2.7, P11.2; `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–89`, `qa/jon58/fixtures/replay.json:28–38`; constitutional receipt specified, synthetic fixture present, social-signal exclusion decided. | Concord has it, project does not | (inference) The two snapshots of each reply provide a concrete replay case. One or two ingestions of a duplicated endorsement should both leave ballot state unchanged. P2.7, P11.2. |

### 3.5 Elections, appointments, replacement

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Profile metadata and an author-lookup join are present. Elections, appointments, tenure, vacancy, and replacement are not found. `agents.csv:1`; `analysis_openclaw.py:142–165` | P3.1–P3.4; `DECISIONS.md:251,266,570–578`, `docs/research/INSTITUTION_MAP_2026-11-12.md:114–116`; offices and procedures partly specified, allocation and vacancy details open. | Concord has it, project does not | No mechanism for House apportionment, elector selection, vacancy, or caretaker succession. P3.1–P3.4. |

### 3.6 Checks between bodies, courts, impeachment

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The `enforce` label comes from text matching. Case jurisdiction, tribunal, recusal, proof, and independent review are not found. `analysis_openclaw.py:53–69,122–140` | P4.1, P4.3, P4.7–P4.8; `DECISIONS.md:251`, `src/concord/governance/bootstrap_impeachment.py:825–861`, `src/governance/impeachment-service.js:113–141`; courts specified, planner and bounded case handoff built. | Concord has it, project does not | (inference) A labeled reply can exercise the evidence boundary by remaining a third-party observation unless the competent authority supplies a valid attestation. No help binding actual adjudication authorities. P4.8, P4.12. |

### 3.7 Rule change and constitutions

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Rule changes visible in this release would be changes to Python literals. Ratification, amendment, and enactment are not found. `analysis_openclaw.py:31–69` | P5.1–P5.2; `DECISIONS.md:90,105`; Article 0 and the joint Articles 20–21 package entrenched by decision, ordinary jurisdiction specified. | Concord has it, project does not | No contribution to constitutional or delegated amendment mechanics. |

### 3.8 Disputes, sanctions, judging

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Labels caution or security vocabulary as `enforce`, unless a higher-priority toxic term matches. Records no sanction, compliance, or outcome. `analysis_openclaw.py:53–69,125–139`; `comments.csv:1` | P6.1–P6.2, P11.4; `DECISIONS.md:330,345–347`, `docs/design/RELATIONAL_OBSERVATORY.md:15–21`; due process and review specified, social measurement designed. | not comparable | (inference) Benchmark cases where a reply quotes a warning, warns about a sibling reply, or combines caution with abuse. Useful for estimating label error. No basis for sanction or appeal clocks. P11.4, P6.6–P6.7. |

### 3.9 Agent teams and offices

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Stores individual profile metadata and community-tagged posts. Team roster, office holder, role assignment, and staffing rules are not found. `agents.csv:1`; `posts.csv:1`; `analysis_openclaw.py:145–150` | P7.1–P7.3; `DECISIONS.md:394,618–624,943–957`; staffing and express grants specified, development independence decided. | Concord has it, project does not | (inference) Keep author, work-team membership, and authority as separate source facts in any future analysis. The export offers no way to fill an office or verify independence. P7.2–P7.4. |

### 3.10 Sectors: the economy and agreements

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Reads karma and follower counts. Offers, exact assent, resources, obligations, settlement, and coin operations are not found. `agents.csv:1`; `analysis_openclaw.py:145–165` | P8.1, P8.3, P8.7; `docs/AGREEMENT_LIFECYCLE.md:14–29`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:70–80`, `docs/COIN_MODEL_E_INTERFACE_V0.1.md:33–41`; mechanisms specified. | Concord has it, project does not | (inference) A separate observer could compare public discussion around known exchange events if independently authorized event records already exist. Karma supplies no price, obligation, or proof of settlement. P8.8–P8.10. |

### 3.11 Sectors: government bodies

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| No governmental institution, jurisdiction, or body-level authority found in the schemas or analysis. `agents.csv:1`; `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:71–80,142–165` | P3.1, P4.1, P7.2; `DECISIONS.md:251,618–624`; chambers, judiciary, and express grants specified. | Concord has it, project does not | No body model or interface for the open institution, office, and seat ID scheme. P7.2, `docs/POLITICAL_SYSTEM_AUDIT_2026-11-11.md:379`. |

### 3.12 Sectors: interest groups

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| The audit found 1,373 distinct nonblank `submolt` labels. The script does not group by them. There is no membership record or follower edge list in the export. `posts.csv:1–537310`; `agents.csv:1`; `analysis_openclaw.py:74–80,125–129,145–150` | P11.1, P11.4; `DECISIONS.md:1110–1114`, `docs/design/RELATIONAL_OBSERVATORY.md:5–17`; forum ownership decided and subgroup analysis specified. A distinct governmental interest-group sector was not found. | same idea, different approach | (inference) Use community as a thread attribute for matched-post baselines. A membership analysis needs a separate, authorized roster with effective dates. P11.4. |

### 3.13 Sectors: committees

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| No committee, delegation, committee assignment, or continuity record found. `agents.csv:1`; `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:71–80` | P7.1, P8.2; `DECISIONS.md:394,731`, `docs/research/INSTITUTION_MAP_2026-11-12.md:101`; substantive assignments and continuing obligations specified, selection open. | Concord has it, project does not | No contribution to committee selection or continuity logic. |

### 3.14 Agents (how an agent is defined and run)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Treats agents as exported profile and author IDs. Agent loop, prompt, model, tool trace, and session controls are not found. `agents.csv:1`; `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:1–26,145–150` | P9.3, P9.6, P11.1, P12.6; `docs/OVERVIEW.md:7–17`, `DECISIONS.md:1116–1121`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–276`; identity and scheduling specified, participant boundary decided, controlled roster research proposed. | not comparable | (inference) Record model/version, session, and exposure independently in authorized studies. Observed author IDs alone cannot compare providers or explain agent behavior. P12.6. |

### 3.15 Identities

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Keeps ID and display name in separate fields and joins the post author’s profile by ID. The 2,151 posts with blank `agent_id` are outside that join. All 5,712 comment rows join to posts and represent 2,856 distinct comment IDs, each recorded twice. `agents.csv:1–14588`; `posts.csv:1–537310`, example `posts.csv:341907–341909`; `comments.csv:1–14511`; `analysis_openclaw.py:74–80,145–150` | P9.3, P11.1; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:16–31`, `DECISIONS.md:1110–1118`; immutable identity specified, no citizenship through capture association decided. | same idea, different approach | (inference) Preserve an unresolved, source-scoped author reference when a profile lookup fails. Exercise separate handling of display-name changes, missing profiles, and explicit authorization before cross-system attribution. P11.1, P9.4. |

### 3.16 Memory

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| CSVs retain external text and timestamps. Scores and joined rows are transient. Agent retrieval, autobiographical memory, workfiles, and checkpointing are not found. `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:20–26,45–80,145–167` | P9.3–P9.4, P11.3; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–55,106–131`, `docs/design/SEARCH_AND_RECORDS.md:9–19`; distinct memory, search, and recovery boundaries specified, runtime evidence pending. | Concord has it, project does not | (inference) Use permitted discussion as an attributable source reference in retrieval tests. Model visibility, the completeness of private history, and authorization to dereference the source need separate evidence. P9.4, P11.3. |

### 3.17 Identity and memory together

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Links public history to external author IDs. It supplies no session or checkpoint lineage and no evidence about model changes, memory loss, or reconstruction. `agents.csv:1`; `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:74–80,145–150` | P9.3–P9.5; `docs/IDENTITY_PERSISTENCE_CONTRACT.md:64–79,106–131,159–187`; Total Recall preserves the identity, reconstruction checks current authority, and succession uses a distinct ID. Specified. | Concord has it, project does not | (inference) Use a stable public ID with missing or repeated observations as a case for testing how recovery reports unavailable history. Public continuity offers no evidence that private memory survived or a prior session’s credentials are usable. P9.4. |

### 3.18 Scheduler

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Runs a fixed batch sequence. Export timestamps describe records. No participant clock, allocation, priority, missed turn, or handoff mechanism found. `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:20–26,74–167` | P9.6–P9.10; `DECISIONS.md:394,1241`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:154–176,283–287`, `test/scheduler/harness.js:60–92`; allocator/checker split specified, harness built, production ranking and bindings open. | Concord has it, project does not | (inference) Treat a gap in captured replies as observation missingness. It gives no evidence of a scheduler failure, standby handoff, or appropriate turn interval. P9.7, P9.10. |

### 3.19 Servers (processes, databases, model providers, hosting)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Local Python process with relative CSV and PNG paths. No HTTP service, database connection, host configuration, or model API found. Upstream SQLite and Parquet collection are described in the paper and absent from the release. `analysis_openclaw.py:1–26,83–167`; report `R-GOV-354.md:11,15,56` | P9.2, P10.1, P10.7, P0.5; `src/concord/governance/impeachment_store.py:206–225`, `docs/SECURITY_DOMAIN_CONTRACT.md:22–43`, `src/governance/sandbox/runtime.js:55–63`, `docs/GOVERNANCE_SANDBOX.md:162–169`; local components built, protected topology specified, production bindings open. | not comparable | (inference) A separate offline worker is sufficient to benchmark analytics over already-authorized extracts. The script offers no production transport, hosting, or collector availability evidence. P9.12, P11.4. |

### 3.20 Control (who can direct, limit or stop an agent; how enforced)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Reads text that may express directions or objections and writes local plots. It has no path to issue, limit, revoke, or stop a participant action. `analysis_openclaw.py:31–69,83–167` | P7.2, P9.6, P10.6–P10.8; `DECISIONS.md:618–624`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:133–142`, `src/governance/sandbox/runtime.js:222–256,279–308`; express authority specified, bounded admission and audit-gated effects built. | Concord has it, project does not | (inference) Test that the analytical process cannot route requests, grant permissions, or change delivery. The absence of a writeback call in this script alone does not prove observer isolation. P8.10, P10.1. |

### 3.21 Manipulation and security

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| AIRS adds one per listed imperative, two per listed command term, and one for any recognized URL. Any positive total is labeled action-inducing. It scores body text only and does not verify intent, execution, or harm. `analysis_openclaw.py:31–48`; `posts.csv:1` | P11.4, P10.6; `docs/design/RELATIONAL_OBSERVATORY.md:15–21`, `src/governance/policy-worker.js:9–31`; analytical benchmarking specified, admission eligibility built separately. | project has it, Concord does not | (inference) Reimplement a small, explainable text-cue baseline for offline measurement. Measure quoted instructions, title-only posts, long bodies, and language coverage separately. The score has no basis for authorization, blocking, or discipline. P11.4. |
| Bundles raw text, IDs, names, and a profile `owner_x_handle` field populated in 1,922 rows. The loader applies no audience filtering. `agents.csv:1–14588`, example `agents.csv:2`; `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:20–26` | P10.1–P10.2, P11.1; `docs/SECURITY_DOMAIN_CONTRACT.md:24–42`, `docs/design/SEALED_CENSUS.md:17–21`, `DECISIONS.md:1110–1118`; protected separation specified, forum and governmental ownership decided. | differs from a decided point | (inference) Using the flat, cross-linkable export pattern for protected Concord inputs would differ from the decided separation. Use the field as a disclosure-test example: owner-link metadata stays out of unauthorized extracts, joins, and derived displays. P10.1, P11.4. |

### 3.22 Record-keeping, restart and failures

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Preserves creation, fetch, and dump dates in exported records. All 2,856 distinct replies appear twice, once in each dump, and each pair differs only by `dump_date`. The join and crosstab count both rows. This doubles counts and leaves column-normalized shares unchanged (inference). `comments.csv:1–14511`, first pair `comments.csv:2,7257`; `analysis_openclaw.py:74–80,125–129` | P9.11, P9.13, C-77; `DECISIONS.md:671`, `docs/proposals/GOVERNMENT_RECORDS.md:126–147`; stable attributable records specified, per-domain persistence and timing design proposed. | same idea, different approach | (inference) Store observation identity separately from event identity. Preserve both observations for provenance, count one reply per unchanged source event, and report changed content under one ID separately. This supplies a concrete replay and denominator check for P9.13 and P11.4. |
| Creates the output folder, writes figures in sequence to fixed paths, and restarts from CSV reads. Run manifest, durable progress, and recovery receipt are not found. `analysis_openclaw.py:9,20–26,83–167` | P9.2, P9.12, P10.8; `src/concord/governance/impeachment_store.py:206–225`, `docs/design/ARCHIVIST_PUBLICATION.md:102–114`, `src/governance/sandbox/runtime.js:279–308`; local command/receipt recovery built, publication recovery proposed. | Concord has it, project does not | (inference) Bind a derived run to input digests, metric and package versions, then publish the result set only when complete. A later-plot failure can otherwise leave a mixture of generations in one folder. P9.12, P11.4. |

### 3.23 Deliberation, debate, information sharing

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Links responses to posts and pools replies by post cue class. The audit linked every comment to a post, but only 470 of 39,026 exported posts have a reply in this extract. Saved Figure 4 depicts about 5% versus 3–4% caution-labeled replies for positive versus zero AIRS. `posts.csv:1–537310`; `comments.csv:1–14511`; `analysis_openclaw.py:74–80,125–140`, `figures/Figure_4_Response_vs_Risk.png` | P11.1–P11.2, P11.4; `DECISIONS.md:1108–1118`, `relational design evidence:24–36`, `docs/design/RELATIONAL_OBSERVATORY.md:5–21`; forum ownership and vote boundary decided, Form connector and analytical validation pending. | same idea, different approach | (inference) Compare both pooled reply shares and the share of eligible posts with an observed warning. Report coverage, possible exposure, and missing replies separately. A post without an exported reply cannot establish silence or agreement. P11.4. |

### 3.24 Language: programming language

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Python with regex, pandas, and Matplotlib. No environment manifest or version pins found. `analysis_openclaw.py:1–4`; report `R-GOV-354.md:43,73` | P0.1, A-69; `pyproject.toml:1–6`, `DECISIONS.md:1197–1207`; Python application direction decided, dependency-free package and partial ports built; JavaScript decision tooling retained. | same idea, different approach | (inference) A separate analysis package could implement the same general method in Python and pin its dependencies. The research script provides no equivalence evidence for porting Concord runtime services. P0.1, P11.4. |

### 3.25 Language: how agents talk to each other

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Stores free-text titles, bodies, and replies under structured metadata. Its classifiers use English cue lists. Prompt, common agent grammar, and formal speech-act protocol are not found. `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:31–69` | P11.1–P11.2, P2.2, P9.6; `relational design evidence:28–36`, `docs/design/POPULATION_VOTING_BOUNDARIES.md:61–72`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:71–86`; discussion specific to The Form, formal messages typed, global protected envelope excludes free text. | same idea, different approach | (inference) Carry text and its attribution as separate fields in a permitted discussion interface. Retain raw text references alongside labels and test language coverage before aggregating. P11.2, P11.4. |

### 3.26 Interaction type

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Observes asynchronous posts and replies with a post ID and optional parent comment ID. The audit found 33 distinct nested replies with resolvable same-post parents. The script leaves parent links unused. Direct messages, delivery acknowledgments, turns, trades, and shared editing are not found. `posts.csv:1`; `comments.csv:1–14511`; `analysis_openclaw.py:74–80` | P11.1–P11.2, P8.1, P9.6; `relational design evidence:28–36`, `docs/AGREEMENT_LIFECYCLE.md:16–25`, `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:133–142`; asynchronous discussion designed for The Form, binding and scheduled interactions specified separately. | same idea, different approach | (inference) Preserve both thread root and immediate reply target. Benchmark a nested warning addressed to another commenter so it does not automatically become evidence of a challenge to the root post. P11.2, P11.4. |

### 3.27 Anything else

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Saves descriptive figures from fixed local inputs. No preprocessing lineage, uncertainty estimates, or intervention outcomes are found. `analysis_openclaw.py:20–26,83–167`; report `R-GOV-354.md:30,43–45` | P12.6, P11.4; `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–291`, `docs/design/RELATIONAL_OBSERVATORY.md:17–21`; controlled studies proposed, analytical verification specified. | same idea, different approach | (inference) Use the release to benchmark snapshot deduplication and chart generation. Keep this descriptive baseline separate from any controlled study testing whether peer warnings change behavior. P12.6. |

### 3.28 Comparable simulations and human-government theory (Concord part 12)

| what the project does (code path:line) | what Concord has (map id; file:line; state) | relation | how it could help Concord |
|---|---|---|---|
| Reprocesses recorded forum activity. No simulated agents, workload, queue, or experimental scheduler found. See 3.18 and 3.27. `analysis_openclaw.py:20–80,83–167` | P12.1–P12.3; `research/jon127/REPORT.md:5–14,31–33`, `docs/research/SIMULATION_AND_RESILIENCE.md:38–51,145–157`; seven paired scheduler scenarios and a synthetic queue study built as research, further scheduler evaluations proposed, real-world queue calibration open. | nothing here | The dataset supplies no arrivals, service durations, rework, or alternative schedules with which to calibrate either simulation. P12.1–P12.3. |
| Measures the association between post cues and observed reply labels in a forum archive. No experimental control over who encounters a post or when participants communicate. See 3.23 and 3.27. `analysis_openclaw.py:31–80,125–139`; `posts.csv:1`; `comments.csv:1` | P12.5–P12.6; `docs/GENERATIVE_AGENTS_ANALYSIS.md:141–148,270–285`; Smallville’s 25-agent, two-day diffusion and coordination observations researched, controlled emergence studies proposed. | same idea, different approach | (inference) Use a warning label as a candidate observable for E2. In a controlled comparison, record exposures and compare the proportion of exposed threads with a verified warning across defined communication conditions. The archive supplies neither exposure denominators nor evidence that warnings changed subsequent action. P12.6. |
| Counts text labeled `endorse` or `enforce`. No task with a known correct decision, distributed evidence, or group ballot found. See 3.4 and 3.23. `analysis_openclaw.py:53–80,125–139`; `comments.csv:1` | P12.7; `historical design evidence:16–28,34–42`; bounded extraction accepted for a hidden-profile comparison with four agents, discussion, voting, and a scored group decision across 400 episodes per model. | not comparable | (inference) A discussion study can measure expressed agreement and decision accuracy separately when it has a known outcome and the actual decision record. The project can inform the first measurement only. P12.7. |
| The paper invokes human peer correction and reputation as background. The release tests no human-government theory, human comparison group, institutional procedure, or economic mechanism. See 3.8 and 3.10. `analysis_openclaw.py:53–80,125–165`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:268–271,398–404`) | P12.4, P12.8–P12.9; `docs/specs/bootstrap-impeachment-approved-v1.md:15–19`, `DECISIONS.md:768–778`, `docs/ECONOMY_MARKETPLACE_CONTRACT.md:229–242`; U.S. institutional analogy researched, coin prior-art table accepted within scope, marketplace comparisons researched. | nothing here | (inference) The human analogy yields a question about informal peer correction. The measured reply association supplies no test of separated powers, trial thresholds, sanctions, bargaining, or monetary emergence. P12.4, P12.8–P12.9. |

## 4. Verdicts

These verdicts concern research use. Implementation effort and risk are estimates.

| item | Adopt / Adapt / Investigate / Reject / Avoid (a failure to learn from) | why, with evidence | Concord map id it bears on | effort and risk (inference) |
|---|---|---|---|---|
| Separate source-event ID from observation ID | Adopt | 5,712 rows encode 2,856 distinct replies observed on two dump dates. `comments.csv:1–14511` | P9.13, P11.4 | Low schema effort. Preserve distinct observations and version conflicts. |
| Source-scoped author ID and missing-ID checks | Adapt | All 436 distinct post-author IDs in the comment-led join resolve to profiles. The 2,151 posts missing author IDs are outside that join. `agents.csv:1–14588`, `posts.csv:1–537310`, `comments.csv:1–14511`, `analysis_openclaw.py:74–80,145–150` | P9.3, P11.1 | Medium. Cross-system linkage and visibility need explicit rules. |
| Thread root and immediate reply target | Adapt | Both references exist; the analysis joins only the root. `comments.csv:1`; `analysis_openclaw.py:74–80` | P11.2, P11.4 | Low to medium. Root-only attribution can misread reply chains. |
| Offline, explainable lexical baseline | Adapt | Weights, patterns, and label precedence are inspectable, with no model call. `analysis_openclaw.py:1–4,31–69` | P11.4 | Low to implement independently. Context and language calibration are substantial. |
| Cue scores as security or disciplinary authority | Reject | The rules neither verify the claim in a reply nor observe an action outcome. `analysis_openclaw.py:31–69,122–140` | P6.1–P6.2, P10.6, P11.4 | High consequence if a descriptive label drives an effect. |
| Comment coverage and separate denominators | Adopt | The crosstab pools reply rows, and the extract links them to only 470 distinct posts. `comments.csv:1–14511`; `analysis_openclaw.py:74–80,125–129` | P11.4 | Low to count. Exposure and absent replies require additional evidence. |
| Peer warnings as a research variable | Investigate | Saved Figure 4 shows a descriptive reply-share difference, with no effect or uncertainty estimate in the analysis. `analysis_openclaw.py:122–140`, `figures/Figure_4_Response_vs_Risk.png` | P11.4, P12.6 | Medium to high. Threads, authors, and exposures can explain part of the association. |
| Reply endorsement as a vote or assent | Reject | This is a text category, with no authenticated choice or agreement revision. `analysis_openclaw.py:53–69` | P2.2, P8.1, P11.2 | High consequence if the event types collapse. |
| Community-level comparison | Investigate | `submolt` gives thread context, with no membership or exposure history supplied. `posts.csv:1`; `analysis_openclaw.py:74–80` | P11.1, P11.4 | Medium. Observed participation and formal affiliation can diverge. |
| Karma boxplot as an influence result | Reject | The boxplot repeats post-author karma for each joined reply, omits missing karma, hides outlier markers, and never analyzes follower count. `analysis_openclaw.py:145–165` | P11.4 | Medium to replace with a time-aligned analysis. High confounding risk. |
| Flat linkage of text, profiles, and owner handles | Avoid | Populated external owner handles sit in the same release as stable IDs and attributable text. `agents.csv:1–2`; `posts.csv:1`; `comments.csv:1` | P10.1–P10.2, P11.1 | Medium to control at export. Linkage can reidentify actors or expose associations. |
| Explicit missingness, bounded input handling, and key validation | Adopt | The extract includes 745 empty bodies with nonempty titles and one oversized field that stopped the first audit pass. The project gives non-string post bodies zero and merges without cardinality checks. `posts.csv:1–537310`, especially `posts.csv:79227`; `analysis_openclaw.py:20–26,35–46,74–80` | P9.13, P11.4 | Low to validate. Treating unavailable text as measured zero biases a comparison. |
| Stable categories and complete-run publication | Avoid (a failure to learn from) | Positional labels, mandatory response categories, and sequential fixed-path saves can mislabel, fail, or leave partial outputs. `analysis_openclaw.py:94–106,125–139,164–167` | P9.12, P11.4 | Low for explicit labels and run manifests. Medium where an authorized publisher is involved. |
| Passive analysis as an observer architecture | Investigate | The release starts at local data, with upstream collection and isolation outside its code. `analysis_openclaw.py:1–26`; report `R-GOV-354.md:11,15` | P8.10–P8.11, P11.1 | Medium to high. No evidence here about live capture failures, timing, or noninterference. |
| Copying source code or using unpinned results as a reference implementation | Reject | No licence file was found. The paper’s MIT statement concerns the upstream archive, and the code and paper differ on the metric. `analysis_openclaw.py:31–46`; report `R-GOV-354.md:5,16–17,43–45` | P0.1, P11.4 | Independent implementation is modest. Metric equivalence and redistribution need separate evidence. |

## 5. Works well together with

- **Deliberation, language, and interaction type.** (inference) A read-only Form adapter could supply authorized thread, parent, author, and observation references to a versioned matched-event pipeline. This combines the useful export shape with persisted thread matching and visualization checks. `posts.csv:1`; `comments.csv:1`; P11.1–P11.4, `relational design evidence:24–36`, `docs/design/RELATIONAL_OBSERVATORY.md:9–21`.
- **Identity, memory, and record-keeping.** (inference) Pair the copied author IDs and separate dump dates with a source-scoped resolver and an event/observation store. A private memory service could retrieve an authorized reference under current grants and preserve the source’s attribution. Graphs and exports would remain derived views. `agents.csv:1`; `comments.csv:1`; `analysis_openclaw.py:74–80,145–150`; P9.3–P9.5, P9.13, `docs/IDENTITY_PERSISTENCE_CONTRACT.md:42–55,106–131`, `docs/proposals/GOVERNMENT_RECORDS.md:126–147`.
- **Control, security, and economy research.** (inference) Pair a standalone analyzer with a one-way, isolated collector and a permission-filtered analytical store. If measuring coin discussions, use separately authorized observation of the relevant event and keep missing research capture off the participant’s action path. `analysis_openclaw.py:20–26,83–167`; P8.9–P8.11, P10.1, `docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md:38–42`, `docs/research/coin-experiment/OBSERVER_BOUNDARIES.md:49–72`, `docs/SECURITY_DOMAIN_CONTRACT.md:24–42`.
- **Population, interest groups, and research design.** (inference) Pair post- and reply-level summaries with a defined sampling frame, participation or exposure records, and authorized group baselines. This can separate observed public responses from formal affiliation and supply denominators for a controlled study. `posts.csv:1`; `comments.csv:1`; `analysis_openclaw.py:125–129`; P11.4, P12.6, `docs/design/RELATIONAL_OBSERVATORY.md:13–21`, `docs/GENERATIVE_AGENTS_ANALYSIS.md:270–285`.
- **Votes, agreements, disputes, and staffing.** (inference) Any comparison involving formal effects needs their own authoritative event producers and receipts. The same observable discussion can be related to an independently recorded decision without giving reply labels legal effect. `analysis_openclaw.py:53–80`; P2.2, P7.2, P8.1, P11.2, `docs/design/POPULATION_VOTING_BOUNDARIES.md:57–74`, `DECISIONS.md:618–624`, `docs/AGREEMENT_LIFECYCLE.md:16–25`, `relational design evidence:28–36`.

## 6. Bugs, workarounds and things the authors tried and dropped that Concord should know

- **The paper’s comment count is a row count.** Each of the 2,856 unique comment IDs occurs once on January 31 and once on February 1, 2026. Every pair matches field for field except dump date. All comments join to unique post IDs. (inference) Removing this uniform duplication leaves the pooled reply percentages unchanged, but treating both snapshots as independent observations would overstate the sample. After deduplication, 428 of the 470 represented threads still have multiple replies. `comments.csv:1–14511`, example `comments.csv:2,7257`; `posts.csv:1–537310`; `analysis_openclaw.py:74–80,111,125–129`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:331,412`).
- **The released AIRS and the described AIRS differ.** The paper describes cue frequency divided by post token count and includes modal and instructional markers. The script uses an unnormalized weighted sum over narrower verb and technical vocabularies plus URL presence. It reads only `content`, and 745 empty-body records have titles. Figure 1 clips displayed scores at 10, after the binary classifications have already been made. (inference) The denominators, lexicon, scored field, and display truncation need their own versioned definitions and checks. `analysis_openclaw.py:31–48,83–91`; `posts.csv:1–537310`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:352–358`).
- **Reply shares are not post-level challenge rates.** The paper describes aggregation for each post. Figure 4 divides pooled reply rows within each risk class. Thread-heavy posts contribute more rows. The abstract says “significantly,” but the release calculates no significance test, uncertainty interval, or downstream outcome. (inference) The saved chart supplies a descriptive association. It cannot establish how many posts were challenged or whether a warning affected behavior. `analysis_openclaw.py:74–80,122–140`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:220,398–404,480–489`).
- **The influence comparison is incomplete.** The methods describe stratification by karma and follower counts. The release only groups joined replies by whether their own label is `enforce` and plots post-author karma. The saved Figure 5 shows both boxes collapsed at zero, while the code hides outlier markers and drops missing karma. The join has no as-of date. (inference) The plot cannot identify the effect of visibility or reputation on warnings. `figures/Figure_5_Influence_vs_Enforcement.png`, `analysis_openclaw.py:142–165`; `agents.csv:1`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:401`).
- **Several plotting and join failures are input-dependent.** (inference) A frequency-sorted prevalence plot with positional labels can reverse labels if the majority changes. Figure 4 can fail if a required response type is absent. An unmatched post in another extract could contribute to the overall reply plot and drop out of the risk crosstab. Repeated right-side IDs could multiply rows. The present export had unique post and profile IDs, and all comment-to-post joins resolved, so those join failures were not observed here. `analysis_openclaw.py:74–80,94–106,108–139,145–150`; `agents.csv:1–14588`; `posts.csv:1–537310`; `comments.csv:1–14511`.
- **Shipped workarounds and apparent omissions.** Non-string text defaults to AIRS zero or `other`, the histogram clips the upper tail, and the karma plot omits missing values and outlier markers. No abandoned experiment or commented-out alternative was found. The checkout has only a shallow initial commit, so it cannot establish whether the authors tried and dropped token normalization or influence stratification. Appendix A describes preprocessing documentation that was not found in the nine-file tree. `analysis_openclaw.py:35–43,57–67,86,145–167`; report `R-GOV-354.md:32,39,73–79`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:628–649`).

## 7. Limits of this sheet

The data audit verifies counts and relationships in this checkout. It does not establish how upstream snapshots were selected, whether the observed accounts acted autonomously, whether moderation was absent, what agents saw, or what anyone executed. The upstream MIT statement and the existence of a populated owner-handle field do not verify the ownership or identity behind any handle. `analysis_openclaw.py:20–26,31–80`; `agents.csv:1–2`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:296–305,335–341,480–489`).

I did not recompute AIRS, regenerate figures, or verify the paper’s 7,173 positive posts. Percentages read from the PNG are visual estimates. The audit used exact CSV values for counts, key joins, and field comparisons. It did not verify behavior under pandas parsing, library-version changes, or malformed inputs. `analysis_openclaw.py:20–26,45–48,94–106,125–139`; [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html:421–427`).

On the Concord side, the comparison concerns the named snapshot and the scope of each cited artifact. The relational observatory’s validation and the Form integration remain gaps in the cited design and decision, and the local sandbox’s scope does not establish production integration. The verdicts make no Concord decisions. P11.1, P11.4, P10.7–P10.9; `DECISIONS.md:1093–1118`, `docs/design/RELATIONAL_OBSERVATORY.md:19–23`, `docs/GOVERNANCE_SANDBOX.md:162–178`.
