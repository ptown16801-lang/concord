# Round 8 fix-and-check, 2026-12-17

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. This stage precedes the later comparison and its review.

Done by Codex (gpt-6.3-astra, effort xhigh), starting at research commit `4be0833`.

## Result

**NOT FINISHED.** I corrected 279 lines across 65 documents and completed the structural and citation checks. I did not finish independently verifying every factual claim against its underlying source.

The remaining limitation matters. The last citation scan found no broken references, but that does not establish that every cited passage supports its claim.

All changes are local and uncommitted. Nothing was staged, committed or pushed. The Concord snapshot, project code, registers, briefs, inputs and earlier check records remain unchanged.

## Passes

I counted factual corrections separately from mechanical citation checks. A single sentence can contain several claims, and one correction can affect several documents.

| Pass | Coverage | Checked | Errors found and fixed |
|---|---|---:|---|
| 1. Changed map references | Seven repaired map rows and their downstream references | 461 passages containing 537 references, including expanded ranges | Corrected the baseline scheduling description, capital-class wording and publication sequence. Examined additional discrepancies in the citing passages. |
| 2. Map, sheets and review | All 103 primary map rows, 23 inventory rows, 50 sheets, 29 reports and the review screened. Targeted source verification | 22,443 original citation groups, 614 map citations, 467 review citations, 2,263 decision-related lines | 171 distinct lines corrected in the first editing pass, including three incorrect archive-member references. |
| 3. Further project-code checks | Additional direct inspection of project code, particularly facets 9–28, record keeping, model calls, control and experimental measurements | Targeted comparisons across the sheets and their reported discrepancies | 86 additional lines corrected. |
| 4. Follow-up checks | Admission-policy citations, remaining identification and interaction claims, memory restoration and related comparisons | 27 further editing locations, including already corrected lines | 22 additional distinct lines corrected. |
| 5. Final mechanical verification | All 81 deliverables, all edited passages, register and snapshot integrity, section coverage and full local diff | 22,515 citation groups, 29,303 ranges, 1,194 source files or archive members, 279 edited lines | Zero unresolved citation targets, invalid ranges or unexpected changes in the permitted files. Semantic verification remains incomplete. |

The editing passes made **445 individual text replacements on 279 distinct lines**. These include supporting citation changes and corrections to historical descriptions of the sheets. They do not represent 445 independent factual errors.

I also verified the following.

- All 50 code holdings match the registered checksums.
- The 427-file Concord snapshot matches its recorded checksum.
- All 50 sheets contain all 28 facet subsections, totaling 1,400.
- All 29 cross-project reports cover the 50 units.
- The review contains all 28 facet sections and 13 ranked recommendations.
- The 640 verdicts reconcile to 21 Adopt, 248 Adapt, 114 Investigate, 116 Reject and 141 Avoid.
- The 1,122 part assignments, 216 needs and 298 bug notes reconcile.
- The full local diff matches the recorded replacements. `git diff --check` passes.

## Changes

- `R` means `rounds/round-8-code-against-concord/`.
- `C` means `Concord (d196596) / `.
- `M` means `R/concord-map/CONCORD-MAP.md`.
- `P-044` means `R/projects/P-GOV-044.md`, and likewise for other project numbers.
- `F-01` means `R/facets/F-01.md`, and likewise for other facets.
- `V` means `R/REVIEW.md`.
- Project evidence paths are relative to that project's registered `code_path`. Printed-code references use the corresponding `GOV-nnn.md` file.

Related corrections are grouped under one ID. The exact old and new text, section, source root and citations for **every changed line** are recorded in change-index.tsv.

### Material

| id | file and section | was | now | evidence (path:line) | severity |
|---|---|---|---|---|---|
| FX-01 | M:80, P4.7 | The commitment bound the snapshot | Seed commitment and snapshot digest are separately recorded | C/src/governance/bootstrap-impeachment.js:31–32, impeachment-service.js:19–111,191–248 | material |
| FX-02 | M:115, P6.3 | Capital-class descriptions omitted elements | Restored intent, House apportionment, particular resolution and protected-information requirements | C/DECISIONS.md:362–364,379,1256–1267 | material |
| FX-03 | M:183, P9.12 | Collector checking and commitment sequence unclear | Intent, prospective receipt compatibility, atomic commitment and later receipt delivery distinguished | C/docs/design/ARCHIVIST_PUBLICATION.md:96–100,158 | material |
| FX-04 | M:185, P9.14. P-333:187, P-357:179, P-376:155 | The three checkpoint views were described as proposed | The views are specified. Detailed navigation mechanics remain proposed | C/DECISIONS.md:866–878, docs/design/CHECKPOINT_NEIGHBORHOOD.md:3–112 | material |
| FX-05 | M:206, P10.6 | Exact rules described as unique | Rule names must be unique. Conditions must have the required exact fields | C/src/governance/policy-worker.js:9–31, agt-adapter.js:12–139 | material |
| FX-06 | M:209, P10.9 | Digest and denial-code restrictions described too generally | Digest depends on successful validation. Logging sanitizes denial codes. Caller receives the original error | C/src/governance/sandbox/runtime.js:77–102,125–220, policy-evidence.js:4–22 | material |
| FX-07 | M:210, P10.10 | Two isolation examples were combined into one behavior | Network probe and presigned-request workflow distinguished | C/examples/agt-local/isolation.js:13–35, isolated-workflow.js:8–40 | material |
| FX-08 | M:243, P12.5 | Polarization and model-judge findings attributed to studies of different subjects | Social identity bias and zero-shot classification findings identified correctly | C/docs/GENERATIVE_AGENTS_ANALYSIS.md:229–239 | material |
| FX-09 | P-044:9, F-29:188, V:427 | 14 experimental conditions | 16 active experimental calls | extracted/NormSim.java:25–54 | material |
| FX-10 | P-044:67, F-08:127, V:431 | Automatic group penalty | Private reputation mark that can affect later behavior | extracted/Agent.java:111–123,236–244,444–463,496–506 | material |
| FX-11 | P-044:127 | Incumbent-first rotation | Eligible incumbents first, followed by least-assigned eligible agents | C/test/scheduler/baseline.js:5–34 | material |
| FX-12 | P-193:37,43,158 | Experimental population configuration treated as a constitutional conflict. Recipient feedback implied an elicited response | Population comparison narrowed. The edge records a calculated sanction score | Data.py:20–48, Agent.py:54–69,108–116, C/DECISIONS.md:176 | material |
| FX-13 | P-196:44,104 | Majority changed the next prompt. Parsed choices were assumed | Counts enter the next prompt regardless of majority. Failed parsing or invalid labels can produce blue | Tutorial_for_GABM_Full_Code.ipynb:53–71,124–173 | material |
| FX-14 | P-200:118,208,224,226, F-29:189, V:428 | Silent fallback and a scripted move always taking the second option | A failed load can initialize fresh state despite visible messages. The move reads a commitment that can be restored | utils.py:54–60,102–164, runner.py:108–156, simulation_module.py:117–125 | material |
| FX-15 | P-202:37,152 | Configured batch and endpoint writers described without their execution blocker | The 50-slot call omits required argument `T` | opinion_dynamics_chatgpt.py:152–166,334–370 | material |
| FX-16 | P-202:43,92,190,205 | Persistent position implied. Splitting and resetting described too simply | Names and stances are rebuilt. The returned measure can be stale. Every subsequent group larger than one resets near balance | opinion_dynamics_chatgpt.py:159–217,387–408 | material |
| FX-17 | P-203:26 | Per-run SQLite snapshots | Separately committed SQLite results | src/utils/persistence.py:28–62,95–155 | material |
| FX-18 | P-203:32,62, F-07:138 | Experiment configuration treated as constitutional disagreement. Repeated settings omitted | Experimental configuration separated from governing authority. All eight entries repeat the same tax and subsidy | config/config_exp2.yaml:74–84, economic_system_exp2.py:82–126, scheduler.py:273–280,374–378, C/DECISIONS.md:90,105,409 | material |
| FX-19 | P-203:68, F-08:129 | Restriction comparison implied stronger enforcement | The relaxed yellow branch reports work permission without the commented negative-test check | citizen_health.py:311–394, C/DECISIONS.md:345–347 | material |
| FX-20 | P-270:86 | Government script solicits and ranks bids | The handler is defined but the inspected adapter never invokes that field | scenarios/contracting/government.py:20–21,40–69, mandrake/adapter.py:109,221–249,325–359 | material |
| FX-21 | P-270:128 | One-second ticks | One-second sleep followed by policy and send work | mandrake/scheduler.py:55–79, treatment_experiment.py:79–105 | material |
| FX-22 | P-324:24,31 | Assignment verification and notice visibility described incorrectly | Analysis derives observed block counts and measures comment visibility following notice assignment | science_analysis_final_paper-08.2018.R:32–47,76–129,164–199 | material |
| FX-23 | P-324:110,122 | Author replacement described as missing-author recovery. Newcomer history called visible history | Matching moderation records overwrite authors even when present. Removed comments can enter the count | R Science Experiment Analysis (Peek Point).ipynb:924–976,1027–1070 | material |
| FX-24 | P-324:134,154 | Working database connection and resume path implied | Session construction precedes an invalid `self.super()` call. An instance attribute masks the resume method | pipeline/v2/civilservant.py:27–59,290–303,331–366, pipeline/v2/__init__.py:23–39,212–241 | material |
| FX-25 | P-325:25,31 | Fixed Schulze selection and substantive prompt compliance implied | Selection is injected. The demo chooses Schulze. Validation checks form and length and can exhaust retries | habermas_machine/machine.py:57–92,214–259, example_aistudio.ipynb:82–95, cot_model.py:83–101,140–196 | material |
| FX-26 | P-325:44, F-04:136 | Predicted preferences always fill all slots | Missing rankings can raise errors. All-mock inputs can lead to random ordering | machine.py:125–156,205–218, social_choice/utils.py:32–46, schulze_method.py:57–75 | material |
| FX-27 | P-325:128,134,146,178 | Waits for submissions, accepts all historical text, returns one draft. Timeout and seed behavior omitted | Count mismatch raises immediately. The wrapper discards timeout and seed. Latest critiques and previous winner are used. Sorted drafts are returned too | machine.py:104–120,169–218,241–259, aistudio_client.py:79–100 | material |
| FX-28 | P-326:32,45, F-04:137 | Score validation and range aggregation described without ordering and length limitations | Score membership is checked, vector length omitted, alternatives sorted in place | gedi.py:24–46,162–173 | material |
| FX-29 | P-326:161,173,179 | Parsed aggregation presented as deliberation or agent messaging. Partial ballots implied | Independent-input comparison. Incomplete ranked ballots are dropped | gedi.py:24–91,126–173 | material |
| FX-30 | P-327:97 | Checkout creates discussion groups | JSON configures an external runner | experiment2-1.json:12–59, README.md:20–58 | material |
| FX-31 | P-329:32,105 | Movement restrictions framed as a governing conflict. Daily plans described uniformly | Narrowed the comparison. Later planning writes a different field and leaves `daily_req` unchanged | plan.py:450–458,471–513,715–744, execute.py:85–119 | material |
| FX-32 | P-330:38, F-03:145 | Concord creation routes described as fully built | Registry validates routes and stores authority references. Actual creation authority is specified | C/src/concord/population/registry.py:216–251, DECISIONS.md:206 | material |
| FX-33 | P-330:56, F-06:116 | Judicial tier claim cited grand-jury text. Nomination exceptions omitted | Correct judicial composition citation. Witch and Innocent exceptions identified | game_master.py:1495–1539,1644–1713, C/DECISIONS.md:251 | material |
| FX-34 | P-330:62, F-07:139 | Policy installation, dry run and restore described too generally | Adoption marker can be recorded without installed orders. Restore suppresses new reflex trade intents | automation.py:203–284, polity.py:192–209, actors.py:936–943 | material |
| FX-35 | P-330:80, V:432 | Treaty activates two ticks after acceptance | Treaty enters active state immediately. Breach checks begin two ticks later | examples/deep_time/world/treaties.py:132–139,223–240,272–287 | material |
| FX-36 | P-330:143,156 | Engine directly checks termination flag. Logs contain all agent and game-master memories | Engine checks the game master's answer. Memory export skips missing components and includes one shared game-master bank | sequential.py:175–189,237–250, generic.py:324–345 | material |
| FX-37 | P-331:43,122 | Scaled allocation described without overwritten duplicate IDs. Fresh voter memory called a governing conflict | Duplicate IDs can overwrite allocations. A fresh experimental actor is distinguished from identity reconstruction | scripts/pb_voting_basic.py:136–162,219–259,323–332, agent/agent.py:5–24 | material |
| FX-38 | P-332:80–81 | Prompt requests described as completed exchanges and binding acceptance | The extract requests wording and SUPPORT/OPPOSE responses. Execution and binding effect remain unestablished | GOV-332.md:88–97,103–136 | material |
| FX-39 | P-333:61, F-07:140 | Treatment switch described without the discrepancy | In-run switching collapses `none_and_no_obs` to `none`. Reset preserves the requested setting | perturbation_env.py:48–79,130–150,184–196 | material |
| FX-40 | P-333:117,156 | Recency direction and explicit restore failure omitted | Earlier surviving insertions receive higher positional scores. Optional loading raises `NotImplementedError` | associative_memory.py:218–277,311–325, retrieve.py:45–65,129–164 | material |
| FX-41 | P-334:103,169 | Reflection questions counted as an agent implementation and communication mechanism | Assessment prompt only. Both comparisons narrowed | GOV-334.md:5–17 | material |
| FX-42 | P-335:64,71,203, F-08:131 | Discussion evidence cited an unrelated proposal. Consequences instruction attributed to voting | Forum-design evidence cited. Feedback and voting prompts distinguished | GOV-335.md:192–250, historical design evidence:28–36 | material |
| FX-43 | P-337:37, F-03:146 | Configurable research roster treated as a constitutional conflict | No directly comparable population-admission mechanism established | agent.py:35–39, control.py:48–56, echo_chamber.py:50–67, society.py:133–188 | material |
| FX-44 | P-337:104 | Every tick described as a model/tool loop | Deterministic idle steps can skip reasoning | simulationengine.py:889–916, agent/runner.py:127–173, agent/person.py:538–577 | material |
| FX-45 | P-337:116 | Bounded searchable stream | The writer omits the `type=stream` tag required by the search filter | memory/memory.py:295–315,343–361,447–466, vectorstore/vectorstore.py:78–105,170–195 | material |
| FX-46 | P-337:140 | Stop sends a signal | The helper can report success without a PID or after a failed signal. Exit is unconfirmed | skills/experiment/runner.py:109–144 | material |
| FX-47 | P-337:183 | Reopening preserves prior progress | A separate extension resets affected stages and logs their previous states | extension/skills/agentsociety-research-pipeline/v1.0.0/scripts/progress.py:445–522 | material |
| FX-48 | P-339:43,86,170 | Threshold wording, synthetic weights and score parsing oversimplified | Inclusive thresholds differ from prompt wording. Weights combine scores. Retries can append extra scores or substitute 4 | task_prompts.py:17–28, get_voting_result.py:6–33, building_tasks.py:29–34, eval_agent.py:83–105,119–143 | material |
| FX-49 | P-340:38,162, F-03:147 | All cohorts used dated membership. Every voter received speeches | Cohort branches use different joins. Speech exposure is conditional and shuffled on object creation | src/main.py:37–123,199–255 | material |
| FX-50 | P-342:31,170,176 | Voting described without random fallback. Broadcast implied delivery | Exhausted parsing retries substitute a random proposal. The controller passes the proposal dictionary individually | nomiclaw_simulation.ipynb:114–138,147–195 | material |
| FX-51 | P-343:39, F-03:148 | Persona batch described without its cardinality mismatch | Prompt generation and repeated label counts differ. Pairing can discard surplus labels (inference) | src/main.py:187–197, src/model/model_utils.py:11–45 | material |
| FX-52 | P-343:178,190 | One treatment and scores by round | Four routing conditions. Accuracy is per round. Summary scores accumulate, and the best-score variable is unchanged | src/main.py:72–134,183–248,298–315, src/evaluator.py:98–115 | material |
| FX-53 | P-344:34,40, F-03:149 | Upload schema, policy match and requested population described inaccurately | Open policy-content dictionary, first violation per policy and omitted CLI population count identified | gaas_project.zip, schemas.py:86–94, violation_checker.py:31–90, run_simulation.py:125–142,208–246, simulation.py:170–187,283–293,387–414 | material |
| FX-54 | P-344:58, F-06:117 | Proof made a prerequisite for any review-state change | Discrepancy review receipt distinguished from proof after a passing trial tally | C/src/governance/impeachment-service.js:113–170 | material |
| FX-55 | P-344:64, F-07:141 | Failed policy installation should leave active evaluation unchanged | Failed installation seals new evaluation. Previously admitted scope and historical evidence are preserved separately | C/src/governance/agt-adapter.js:83–108, sandbox/runtime.js:125–143,254–265 | material |
| FX-56 | P-344:70,82, F-08:132 | Escalation history and trading cap described too broadly | History includes ALLOW decisions. The trading flag counts prior trades for that ticker on the last recorded trade date | enforcer.py:32–45,115–164, TradingSimulation/governance/rules.py:29–48 | material |
| FX-57 | P-344:188 | Concord paired scheduler comparison labeled only as researched | Executable synthetic comparison code identified | C/research/jon127/comparison.mjs:59–76 | material |
| FX-58 | P-346:175, F-26:156 | Social-signal exclusion described as implemented generally | Synthetic fixture defines the exclusion. The validator is built | C/qa/jon58/fixtures/replay.json:28–38, qa/jon58/README.md:38–54 | material |
| FX-59 | P-348:66,132,175, F-07:142 | Leader revision presented as implemented. Flat rounds called fixed | Prompt requests distinguished from execution. Consensus can stop the flat loop. Algorithm-level messages identified | GOV-348.md:12–22,32–44,88–103 | material |
| FX-60 | P-349:69, F-08:133 | Pollution payment applied in a separate simulator phase | Payment applied within the same legal phase | pollution_legal_system.py:45–89, simulation_pollution.py:788–831 | material |
| FX-61 | P-349:82 | Welfare weights of 15% safety and 85% other components | Executable default is 20% safety and 80% divided equally among wage, inverted hours and cash | legal_simulation/agents/laborer.py:344–369 | material |
| FX-62 | P-349:89 | Court-off comparison implied an isolated intervention | The flag changes case processing and monthly legislation together | legal_simulation/simulation.py:789–795,832–836 | material |
| FX-63 | P-349:95, F-12:122 | Inter-group agreement evidence cited P8.2 | Corrected to P8.1 | C/docs/AGREEMENT_LIFECYCLE.md:16–29, M:P8.1–P8.2 | material |
| FX-64 | P-350:157,169 | Summary production described as executed. Time prefix called optional | Prompt requirements identified. Time-aware and time-unaware conditions distinguished | GOV-350.md:41–66,169–185 | material |
| FX-65 | P-352:53,59 | Evidence treated as comparable adjudication and direct evidence of study screening | Comparison narrowed. Screening explicitly attributed to the reading note | GOV-352.md:58–74,145–169, rounds/reading-round-2/notes/GOV-352.md:19 | material |
| FX-66 | P-353:54, P-365:55,68, F-06:119 | Overseer functions described as implemented | Pseudocode calls and prompt instructions distinguished from implementation | GOV-353.md:226–236, GOV-365.md:113–125,178–188,247–259,287–290 | material |
| FX-67 | P-354:109,152 | One missing author ID and unqualified duplicate observations | 2,151 blank author fields. The join uses post authors. All 2,856 distinct comment IDs occur twice. Normalized shares are unchanged by uniform duplication (inference) | posts.csv:1–537310, comments.csv:1–14511, analysis_openclaw.py:74–80,125–129,145–150 | material |
| FX-68 | P-356:174, F-23:157 | Extraction prompt treated as an interaction mechanism. Facet report incorrectly accused the sheet of calling the whole observatory decided | Prompt-only scope and actual register boundary restored | GOV-356.md:8–24, C/DECISIONS.md:849–861, docs/design/RELATIONAL_OBSERVATORY.md:3–21 | material |
| FX-69 | P-357:58,64, F-07:145, F-08:134 | Earlier mandate wording presumed preserved. Positive impact presumed sufficient for debit | Replacement overwrites mandate metadata. Debit also requires a positive coefficient, which defaults to zero | roles.py:399–498, rewards.py:51–88,99–112, config/models.py:645–648 | material |
| FX-70 | P-357:94,136 | Role succession omitted. Remote kill presented as accomplished | Assignments and successors are separately retained. A kill request can report success without queued removal | roles.py:236–312,619–639, experiment/runner.py:2028–2038 | material |
| FX-71 | P-358:29,53 | Prompt and judge listing described as substantive rules and executed labeling | Prompt format, schema and example invocation identified at their actual scope | GOV-358.md:5–30,46–53 | material |
| FX-72 | P-361:24–26, F-01:144 | AgentCity contracts and events described as operative code | Explicitly identified as pseudocode and listed audit checks | GOV-361.md:10–189,1861–1875,1960–2087 | material |
| FX-73 | P-361:33,39 | State-root binding and enrollment relationship overstated or understated | Signature covers the specification hash. Other fields accompany it. Enrollment routes conflict with Concord's restrictions if imported | GOV-361.md:55–81,1118–1162, C/DECISIONS.md:194–206 | material |
| FX-74 | P-361:45,59, F-04:140 | Collective verification omitted. Override and stop-clearance requirements conflated | Hash agreement threshold, non-conflicted initiation and minimum co-signers distinguished | GOV-361.md:589–623,1134–1140,2016–2024,2073–2077 | material |
| FX-75 | P-361:65,71, F-08:135 | Deferred execution implied and revocation procedure omitted | No pending queue shown. Separate revocation threshold and consequences added | GOV-361.md:1861–1875,1918–1954,2016–2066 | material |
| FX-76 | P-361:159 | Reconciliation described as an enforced release prerequisite | Listed reconciliation protocol distinguished from release functions that omit a required PASS | GOV-361.md:669–695,1800–1846 | material |
| FX-77 | P-361:166,184 | Broadcasts described as runtime behavior. Bids called private | Message schemas specify directed bids and broadcast approved and rejected bid records | GOV-361.md:1022–1054,1069–1077,1352–1358 | material |
| FX-78 | P-362:36,167 | Editable style and single-conversation summarization implied | CLI writes a fixed style. Hybrid retrieval summarizes memory chunks and can save its answer | soul_cli.py:24–37, rlm_memory.py:18–65, hybrid_agent.py:352–370 | material |
| FX-79 | P-363:24,37,51,75,81,88,106,136,180,192–193, F-05:102, V:427 | Configured GovSimElect phases described as functioning end-to-end | Intended behavior distinguished from missing required `base_path`, automatic singleton election and stubbed planning methods | simulation/run.py:119–147, persona/persona.py:53–59, phases/election.py:42–113, cognition/plan.py:18–36 | material |
| FX-80 | P-363:57 | Court-tier comparison cited the grand-jury passage | Correct judicial composition and bootstrap planner sources | C/DECISIONS.md:251, src/governance/bootstrap-impeachment.js:236–252 | material |
| FX-81 | P-363:69, F-08:136 | Confidence and classification failures compressed into one behavior | Missing JSON maps to a valid class. Exceptions have a separate failure label. Confidence is cast without range enforcement | llm_judge/judge.py:28–100 | material |
| FX-82 | P-363:82,112,118 | Quota memory written to everyone. Voting and memory ordering underspecified | Quota goes to targeted personas. Voter ID and candidate names are distinct. Positional decay favors older entries | converse.py:170–197, election.py:42–91, associative_memory.py:334–342, retrieve.py:44–56,101–142 | material |
| FX-83 | P-363:186,192 | Harvest metrics and consecutive wins described as reliable measurements | Individual harvest and inequality use requested amounts. Winner-name lookups in cycle-keyed dictionaries can count false repeats (inference) | harvesting.py:109–117, run.py:327–328, analysis/social.py:179–236,363–385,598–614 | material |
| FX-84 | P-365:81 | Forced contribution | Required choice permits zero | GOV-365.md:99–115,225–241,375–380 | material |
| FX-85 | P-366:25,31 | Court planner and constitutional comparison described incorrectly | Bootstrap impeachment planner identified. Removable articles and implicit proposer vote distinguished from Concord's governing boundaries | constitution.md:3–52, C/DECISIONS.md:90,221, bootstrap-impeachment.js:236–252 | material |
| FX-86 | P-366:44, F-06:80, V:419 | Three-of-three could be understood as a verified electorate | Three affirmative votes against a target of three. Final live count unverified | grok.zip!/grok/ew_s2_grok_world.json:15279–15294,560027–560052 | material |
| FX-87 | P-366:175, F-25:139 | Message linkage and discussion acceptance implied | No shared message ID confirms linkage. Discussion integration described as proposed | agentworld-gemini-db.json:2148–2159,2633–2644, historical design evidence:22–36 | material |
| FX-88 | P-367:68, F-08:137, V:431 | Both prefix failures recorded no objection | Defendant records no objection. Plaintiff records no reply | civil_court.py:209–236,270–275 | material |
| FX-89 | P-371:50,137, F-04:142 | Simultaneous choices described as completed counterparty selection | Prompts request responses to existing offers. Contention can change the target | GOV-371.md:13–18 | material |
| FX-90 | P-372:52, F-05:103 | Failed cabinet formation treated as a contingent election | Generic no-holder example only | republican.py:128–153, parliamentary.py:140–167, semi_presidential.py:157–232 | material |
| FX-91 | P-372:102 | Five-member committee and rejection behavior insufficiently qualified | Target can shrink, committees are restaffed and low support can still lead to approval | agents/committee.py:64–102,118–168, institutions/parliamentary.py:107–119,165–167,226–237 | material |
| FX-92 | P-372:150,180 | Universal opposition vote and group model call implied | Probabilistic whip with personal fallback. Individual choices are counted and the tally reused for override | parliamentary.py:198–224, republican.py:198–244 | material |
| FX-93 | P-373:24,79 | Model assignments always paired. All dollar amounts described as model costs | Pairing qualified to fresh runs. Catalogue prices distinguished from model costs | run_experiment.py:147–178,383–399,433–461,481–499, config.py:83–88, ingest.py:23–27 | material |
| FX-94 | P-375:23,29,35 | Fiscal branch called dormant, validator completeness implied, mutable population cap treated as incomparable | Fiscal trigger and excerpt limits specified. Unlimited capacity option conflicts with Concord's ceiling if imported | GOV-375.md:12–49,101–127, C/DECISIONS.md:176, src/governance/sandbox/runtime.js:176–188,223–265 | material |
| FX-95 | P-375:53,145, F-06:122 | Named removal described as executed. Different experiments combined | Ballot prompt distinguished from enforcement. Control ballot and counterfactual prompts separated | GOV-375.md:132–178,218–273,457 | material |
| FX-96 | P-375:157,163 | Analytical design called signed off. Direct Python writes treated as a general language comparison | Accepted analytical baseline and dedicated protected writers identified. Governing conflict limited to direct-effect authority | C/DECISIONS.md:641,851–861,1108–1118, contracts/ADMISSION_KERNEL.md:3–9, GOV-375.md:132–155 | material |
| FX-97 | P-376:57, F-05:104 | Unspecified decision returned to group | Pending removal vote returns to group | RoundEndController.Flow.cs:277–339,431–472,498–530 | material |
| FX-98 | P-379:31,37,51, F-03:153, F-05:105 | Failed-majority fallback, apportionment and constituency assignment incompletely described | Highest-yes draft fallback, seat allocation and round-robin constituency assignment identified | deliberate.py:786–821,1429–1462, pipeline.py:59–82,340–349, voting.py:91–135 | material |
| FX-99 | P-379:93,154 | No adjacent coalition mechanism. Drafts and votes generally absent | Coalition and opposition groups support drafting. Party proposals and voter ballots are saved, legislative history is omitted | deliberate.py:661–731,839–881,1380–1427, policy_ranking.py:757–789 | material |
| FX-100 | P-381:81,119,137 | Ambiguous writes uniformly prompt rereading. Private tools and tenant storage isolation overstated | Timeout exception, pre-initialization behavior and per-home SQLite storage explained | _favorloop.py:188–231, village-memory/__init__.py:1731–1759,1819–1839, dashboard-auth-edgecity/__init__.py:275–335 | material |
| FX-101 | P-381:144,170 | Receipt treated as readiness proof. Installer described as installing Hermes | Routing receipt distinguished from stronger verification. Submission is rechecked. Existing Hermes installation required by default | install_approval.ts:1397–1422,1465–1508, install.ts:119–136,315–380, zzz_autonomy_runner.py:1689–1717 | material |
| FX-102 | P-381:188,195 | Local evaluation treated as checking grounded answers and all scoring criteria | Rubric distinguished from deterministic reference-presence and retrieval checks | edge-india-village-20.yaml:1–31, scripts/eval-india-retrieval.ts:3–14,33–49 | material |
| FX-103 | P-381:202, F-29:190 | Receipt-driven ballot display | Backend response and optional card update distinguished from a durable ballot receipt | plugins/av-vote/__init__.py:253–258,367–384 | material |
| FX-104 | F-01:64,135 | Three incorrect MegaBike archive paths | Restored the actual archive directory prefix in all three citations | MegaBike-2D-Release_V1.zip!/CBerger1997-MegaBike-2D-13b0bf0/Assets/Scripts/Deliberation/RoundEndController.Turns.cs:21–52, RoundEndController.Flow.cs:277–339 | material |
| FX-105 | F-01:106, V:418 | Licence list ambiguous because project ordering changed | AgentVillage and Mandrake identified as MIT, TerraLingua as Apache-2.0 | P-270 LICENSE:1–13, P-357 LICENSE:1–5, P-381 LICENSE | material |
| FX-106 | V:318 | Appeal windows described generally as specified | C4 windows distinguished from proposed direct-impeachment appeal windows | C/DECISIONS.md:330,379, docs/proposals/IMPEACHMENT_APPEALS.md:17–27 | material |
| FX-107 | V:356 | Dismissal test cited for predrawn workload | Actual seeded workload and bill-generation source cited | P-372 experiments/hung_parliament.py:69–76 | material |
| FX-108 | V:421 | Server report still described as missing a project | Existing 40-row table and ten-unit absence list correctly described | F-19:43, GOV-353.md:178–184,217–224 | material |

### Minor

| id | file and section | was | now | evidence (path:line) | severity |
|---|---|---|---|---|---|
| FX-109 | M:26 | Incomplete creation-route citations | Added route constants and registry locations | C/src/population/registry.js:7–11, src/concord/population/registry.py:76,227–240 | minor |
| FX-110 | M:79,173 | Test references did not cover the full fixture evidence | Extended ranges and identified fixture files | C/tests/governance/test_bootstrap_impeachment.py:807–839, test_impeachment_store.py:98–121,398–430 | minor |
| FX-111 | M:156 | Measurement status citation incomplete | Added protocol status line | C/docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:3,32–94 | minor |
| FX-112 | M:184,201,204 | Recovery, contract status and record citations omitted relevant passages | Added the supporting source ranges | C/docs/proposals/GOVERNMENT_RECORDS.md:43–50,134–147, docs/SECURITY_DOMAIN_CONTRACT.md:2–8 | minor |
| FX-113 | M:205,208 | Admission and sandbox references ended too early or skipped relevant code | Extended the cited implementation ranges | C/contracts/admission.js:3–103, src/governance/sandbox/runtime.js:170–309 | minor |
| FX-114 | M:242,246 | Restriction source missing. S17 name ambiguous | Added restriction evidence and identified S17 as a treatment | C/docs/proposals/TEMPORARY_RESTRICTIONS.md:11, docs/JON-98_SOURCE_VERIFICATION.md:31 | minor |
| FX-115 | M:264–265 | Branch check and historical import citations incomplete | Extended workflow reference and added changelog evidence | C/.github/workflows/branch-name.yml:15–56, CHANGELOG.md:17–21 | minor |
| FX-116 | P-044:157, P-324:160, P-325:24, P-358:155, P-361:166, P-372:174 | Specified integration could imply a completed interface | Explicitly refers to interface requirements | historical design evidence:22–36, DECISIONS.md:1108–1114 | minor |
| FX-117 | P-200:106 | Tracker citation pointed to result saving | Cited interaction and tracker updates | simulation_module.py:103–111,129–134, utils.py:94–96 | minor |
| FX-118 | P-331:31 | Parser citation incomplete | Included the applicable processing branch | scripts/pb_voting_basic.py:290–318 | minor |
| FX-119 | P-335:27,52 | Both-language claims lacked JavaScript references. Electoral range incomplete | Added registry and journal evidence and extended electoral reference | C/src/population/registry.js:88–103, impeachment-store.js:42–63, DECISIONS.md:570–577 | minor |
| FX-120 | P-338:121 | Complete save could imply a complete behavioral checkpoint | Clarified that all written files can load while the role cache remains absent | persona/persona.py:15–40,71–77 | minor |
| FX-121 | P-349:70 | Appeal-clock evidence incomplete | Added proposed impeachment appeal clocks | C/docs/proposals/IMPEACHMENT_APPEALS.md:17–23,175 | minor |
| FX-122 | P-376:162 | Movement described as sampled every two seconds | Two seconds is configurable and sampling can be disabled | MovementSampler.cs:16–39 | minor |
| FX-123 | P-270:31, P-330:32, P-340:142, P-343:33, P-353:30, P-354:145, P-355:147, P-356:30, P-357:28, P-358:29, P-361:25, P-365:31, F-20:10 | Policy-evaluation citations stopped at engine construction | Extended through evaluation and the actual allow-result check | C/src/governance/policy-worker.js:9–31 | minor |
| FX-124 | F-02:150, V:414 | Correction sections read as descriptions of current sheet wording | Clarified their historical scope and that some corrections are incorporated | Original and revised sheet passages listed above | minor |
| FX-125 | F-01:144, F-03:145–149,153, F-04:136–137,140,142, F-05:102–105, F-06:116–117,119,122 | Sheet-error descriptions still used present tense after correction | Historical wording retained with original scope identified | Corresponding original passages at research HEAD and revised project evidence in FX-26–FX-98 | minor |
| FX-126 | F-07:138–142,145, F-08:127,129,131–137, F-12:122, F-25:139, F-26:156 | Earlier sheet errors described as current | Historical descriptions aligned with corrected sheets | Corresponding project evidence in FX-10–FX-88 | minor |
| FX-127 | F-29:188–190, V:418–419,427–428,431–432 | Historical disagreements described as outstanding | Original wording distinguished from corrected content. Added missing loader citation | NormSim.java:25–54, utils.py:102–108,152–164, civil_court.py:209–236, treaties.py:132–139,223–240 | minor |

The rankings and aggregate verdict counts remain unchanged. No Concord decision was made or changed.

### 2. Concord decisions

The audit screened 2,263 decision-related lines in the original deliverables. My independent parser found 1,721 original lines containing 2,864 explicit decision-register ranges. The revised documents contain 1,723 such lines and 2,881 ranges.

These counts describe the scope screened. Complete semantic verification of all those statements remains unfinished.

| id | where | what is written | what the owner said or the register shows (path:line) | fixed here, or left for the owner |
|---|---|---|---|---|
| AU-06 | 83 briefs and templates, including TEMPLATE-project.md:25, TEMPLATE-facet.md:26, BRIEF-facet-F-29.md:26, BRIEF-review.md:21 | “Decided” and “built” are grouped as Concord's decided points | C/DECISIONS.md:3–10 separates acceptance, implementation, verification and permission. C/test/scheduler/harness.js:28–55 implements a research baseline while C/DECISIONS.md:1233–1241 leaves the goals unranked | Briefs left for owner. Incorrect applications corrected where confirmed |
| AU-07 | P-330:38 | Creation authority presented as built | C/DECISIONS.md:206 and registry.py:216–251 distinguish the governing authority from recording and validating a route | FX-32 |
| AU-08 | P-330:56, P-363:57, P-366:25 | Judicial claims use grand-jury evidence or conflate an impeachment planner with a court planner | C/DECISIONS.md:251,595–601 and bootstrap-impeachment.js:236–252 | FX-33, FX-80, FX-85 |
| AU-09 | M:115 | Missing elements in descriptions of capital offenses | C/DECISIONS.md:362–364,379 | FX-02 |
| AU-10 | M:183 and downstream P9.12 references | Publication engineering and the emergency-suppression decision can be conflated | C/docs/design/ARCHIVIST_PUBLICATION.md:11,96–100,158. C/DECISIONS.md:659–686 establishes publication requirements. A separate suppression register entry was not found | FX-03. The existing qualified suppression status retained |
| AU-11 | M:185, P-333:187, P-357:179, P-376:155 | All checkpoint navigation described as proposed | C/DECISIONS.md:876–878 specifies the views and durable relationships. Detailed implementation remains proposed | FX-04 |
| AU-12 | P-044:157, P-324:160, P-325:24, P-358:155, P-361:166, P-372:174 | Discussion and integration described as specified without identifying the design-only scope | C/DECISIONS.md:1108–1114 establishes ownership. historical design evidence:22–36 identifies the design-only work | FX-116 |
| AU-13 | P-335:52,64,203, P-349:70,95 | Electoral, discussion, appeal and agreement references were incomplete or attached to the wrong provision | C/DECISIONS.md:251,266,570–577, historical design evidence:28–36, IMPEACHMENT_APPEALS.md:17–23, AGREEMENT_LIFECYCLE.md:16–29 | FX-42, FX-63, FX-119, FX-121 |
| AU-14 | P-346:175 | A synthetic social-signal exclusion was described as built without its scope | C/qa/jon58/fixtures/replay.json:28–38, qa/jon58/README.md:38–54 | FX-58 |
| AU-15 | F-23:157 | The report accused P-356 of treating the entire observatory as decided | P-356:156 distinguishes the specification from the governing boundary. C/DECISIONS.md:861 supports that boundary | FX-68 |
| AU-16 | P-375:157,163 | Sign-off and implementation implications too broad | C/DECISIONS.md:641,851–861,1108–1118 and contracts/ADMISSION_KERNEL.md:3–9 | FX-96 |
| AU-17 | V:318 | Appeal procedures treated uniformly as specified | C/DECISIONS.md:379 specifies the C4 procedure. C/docs/proposals/IMPEACHMENT_APPEALS.md:17–27 remains a proposal | FX-106 |

### 3. Direction, coverage and checking

The audit covered all 50 units, 1,400 sheet subsections, 29 cross-project reports, 28 review facets and 13 ranked entries. It also reviewed the recorded model identities across 153 original run logs, seven repair logs, nine independent-check logs and three recheck logs.

| id | where | what is written | what the owner said or the register shows (path:line) | fixed here, or left for the owner |
|---|---|---|---|---|
| AU-18 | All 81 deliverable headers | Original author and “unchecked” status | The headers record drafting status. Later checking and correction took place, including the checks described at R/checks/independent-check-2026-12-17/CHECK-REPORT.md:3–8,29–33 and R/repair-check/README.md:3–7 | Historical headers retained. Status explained here |
| AU-19 | Review authorship | The report attributed work to three helpers. | The number could not be independently established. | Unverified |
| AU-20 | Correction record | Initial comparison followed by multi-author corrections | Later repairs included F-24 and a missing F-20 ending after a failed run. | Preserve both stages |
| AU-21 | R/checks/FACET-CONTENT-CHECK-2026-12-13.json:2 onward | Facet content was checked | 149 recorded items were checked, with 139 holding and ten partly holding. This is selected-item coverage | Left for owner |
| AU-22 | R/checks/independent-check-2026-12-17/CHECK-REPORT.md:8,29–33 | Independent check found 31 material and 50 minor problems | Its own limits identify sampling. Claude confirmed 26 material findings at that severity, downgraded three and did not reverify two. The minor findings were not all independently reconfirmed | Left for owner |
| AU-23 | R/repair-check/README.md:3–7 | The repair recheck passed, subject to two minor corrections | The repair explicitly excluded other claims and downstream references. That result establishes the repair's bounded scope | Left for owner |
| AU-24 | R/facets/input/ and project sheets | Frozen excerpts are used as evidence of what the comparison reviewed | Before this job, 29 of 1,550 excerpt blocks differed from 16 sheets. Following these corrections, 217 differ from 49 sheets. The excerpts remain historical inputs | Inputs protected. V:414 clarified |
| AU-25 | Facet correction sections and V:414–437 | Identified errors can be mistaken for errors already corrected in every sheet | The original correction sections contain 275 lines mentioning project sheets. These include qualifications and repeated references. Direct inspection confirmed many discrepancies were still present | Confirmed errors corrected as listed. Complete reconciliation unfinished |
| AU-26 | V:421 | Server comparison reported missing coverage | F-19:43 already contains the missing unit. Its evidence supports configuration-only scope | FX-108 |
| AU-27 | Round 8 completion | Complete comparison and prior check could be read as clearance | The completion criterion supplied with this job requires owner clearance. R/checks/independent-check-2026-12-17/CHECK-REPORT.md:31–33 expressly excludes implied clearance. No later clearance was established | Left for owner |

### 4. What each part of the research does

Dates below distinguish the main work from later checks. A completed run does not establish independent clearance.

| round folder | what it did | dates | done by | checked / cleared | finished? | overlaps with |
|---|---|---|---|---|---|---|
| `round-1-small-population` | Read nine library papers about government for small populations. Produced a write-up and nine source records. Local folder contains a pointer | Nov 14 | Claude and a reading helper | Fable requested light revision. Owner accepted corrections without recheck, T:27 | Yes, as recorded | Founding-size synthesis and two code-review-7 projects |
| `reading-round-2` | Read 67 documents. Produced notes, claims, six themes, comparison table, synthesis and bibliography. Follow-up work found and registered code | Nov 14–17 | Codex Luna coordinator, GPT-6.1 Sol readers and verifiers, GPT-6 Astra synthesis | Internal verification. Fable checked setup. No independently checked whole output established, T:28–29 | Reading and follow-up runs finished | Code reviews 3 and 7, later synthesis and round 8 |
| `round3-inputs` | Preserved five Concord documents for the third round, with source paths and checksums | Nov 14 snapshot, used from Nov 17 | Compiler not independently identified | Source manifest at `concord/SOURCES.csv:2–6` | Yes, as an input collection | Code review 3 |
| `code-review-round-3` | Compared 27 published code holdings covering 30 papers with their papers. Examined record keeping against five Concord documents. Produced individual reports and synthesis | Nov 17–21. Later checks Nov 24 and Dec 1 | Codex GPT-6.2 Sol readers, Astra verification and synthesis | Fable sample and Claude Opus 5.5 synthesis check. 554 units checked, nine unconfirmed. Three separately tracked repairs reconfirmed Dec 1 | Run finished. Some synthesis status wording is stale | Round 2, thematic synthesis, 27 round-8 units |
| `round-4-human-vs-agent` | Screened the unread library and web sources for eight questions about applying human decision methods to agents. Produced a tagged reading list and preliminary web findings | Nov 23 | Claude Opus 5.5 and web research helpers | No independent completed content check established | Screening finished. Full answer remains open | Reading rounds 5 and 6 and human-versus-agent synthesis |
| `round-5-library-reading` | Read 87 library works. Produced notes and claims | Nov 26–27 | Codex GPT-6.2 Sol readers and Astra verification | Internal checking and corrections. Three owner questions remain. Independent sample check unconfirmed | Reading run finished. Combined theme synthesis remains open | Code review 5, reading round 6 and later synthesis |
| `code-review-round-5` | Compared four published codebases with their papers and selected reading claims. Produced four reports | Nov 27–30 | Codex Sol and Astra | Claude Fable found one material and nine minor errors. The Nov 30 Git record shows all ten applied. Fresh post-fix clearance not established | Run and recorded repairs finished | Four round-5 reading papers and four round-8 units |
| `round-6-library-reading` | Read 154 works. Produced notes, claims, verification and second-pass records | Nov 28–30 | Codex GPT-6.2 Astra readers and verifiers, Sol coordinator. Claude and Daybreak participated in follow-up checking | Pilot and internal checks completed. Remaining flags include GOV-254. Outside after-run sample check unconfirmed | Reading run finished. Flags and combined synthesis remain | Reading round 5, two code-review-7 projects and broader synthesis |
| `code-review-round-7` | Reviewed four repository/archive holdings and 15 printed-code extracts against the papers. Checked selected reading notes. Produced 19 reports | Dec 1 | Codex GPT-6.2 Sol and Astra | 64 tasks passed the internal checker. Fable setup check recorded. Independent report check unconfirmed. Nine possible note errors recorded | Code-review run finished. Follow-up findings remain | Two round-1 papers, two round-6 papers, 15 round-2 extracts and 19 round-8 units |
| `synthesis-all-rounds` | Combined reading and code evidence by topic into evidence, Concord-use and build reports. Completed checks on power and memory | Dec 1–4 | Claude Fable 5.1 driver, Codex Sol drafting, Astra checking | Both topics passed recorded rechecks with small qualifications. Owner selections not established | Two topics finished. Broader synthesis unfinished | Earlier reading and code reports. Subject overlap with round 8 |
| `round-8-code-against-concord` | Compared all 50 selected published-code units with Concord's code and concepts across every requested facet. Produced the map, sheets, comparisons and ranked review | Dec 12–17 | Codex GPT-6.2 Sol drafting, Claude coordination and selected checks, Codex GPT-6.3 Astra independent checks | Original sampled check found 81 errors. Repair recheck passed within scope. This further check found additional errors | Deliverables present. Exhaustive checking and owner clearance unfinished | All three code-review rounds and both completed synthesis topics |

#### Evidence for the round map

| Round | Principal local records |
|---|---|
| 1 | `rounds/round-1-small-population/README.md:3–4`, T:27, `process/LINEAR-DRAFTS-2026-11-22.md:42` |
| 2 | T:28–29, historical study record, round-2 manifest and synthesis |
| 3 inputs | T:34–39, `SOURCES.csv:2–6` |
| Code 3 | historical study record, historical study record, `reviews/SYNTHESIS-CHECK-round3-2026-11-24.md:3–12`, `rounds/code-review-round-3/recheck-2026-12-01/XV-RECHECK.md:7–9` |
| 4 | `rounds/round-4-human-vs-agent/PAPERS-FOR-HUMAN-VS-AGENT-QUESTION-2026-11-23.md:3–10,304–326,452–463`, A:32,139 |
| Reading 5 | `rounds/round-5-library-reading/run/RUN-REPORT.md:91–105`, `codex-home-draft/agents/reader.toml:4`, `verify.toml:4` |
| Code 5 | historical study record, `checks/FABLE-RUN-CHECK-2026-11-28.md:4–10,123–130`, `process/DRAFT-round5-code-review-2026-11-26.md:56–59`, local Git history for Nov 30 |
| Reading 6 | historical study record, `rounds/round-6-library-reading/run/PASS2-REPORT-2.md:3,11–13,20–46` |
| Code 7 | historical study record, `run/RUN-REPORT.md:3,323–333,408–410`, historical study record |
| Synthesis | `rounds/synthesis-all-rounds/checks-on-power/RUN-REPORT.md:1–25,53`, `memory/RUN-REPORT.md:1–23`, A:59–74 |
| 8 | The 50 study units, topic list and repair checks in this edition. |

#### Which rounds reviewed papers' code, and which compared code with Concord?

**Code-review rounds 3, 5 and 7 reviewed the published code against the papers.** Round 3 additionally compared record-keeping approaches with five frozen Concord documents. It did not conduct a complete comparison against Concord's implementation.

The combined synthesis compared evidence with Concord by subject, completing checks on power and memory.

**Round 8 performed the systematic comparison against Concord's actual code and concepts**, using the December snapshot and all requested facets.

#### Where does the work overlap or duplicate?

I compared the registered round-8 code-report paths with the earlier report collections.

| Earlier code review | Reports reused in round 8 |
|---|---:|
| Round 3 | 27 |
| Round 5 | 4 |
| Round 7 | 19 |
| **Total** | **50** |

The sets match exactly. There are no duplicate report paths among the 50 units.

The same underlying code was examined again for a different question. Earlier reviews examined correspondence with the papers, record keeping and selected claims. Round 8 examined possible uses in Concord and cross-project combinations.

The strongest overlap is with the two completed synthesis topics, record keeping, identity and memory, and institutional checks. Some repeated source inspection is necessary to establish what the code actually does (inference). The records do not establish that an entire round was accidentally duplicated.

#### Is anything half-done or contradicting another round?

Yes.

1. **The broader synthesis remains incomplete.** Two topics have finished reports. Ten further planned topics and the owner's selections were not established as completed. See A:59–74 and `proposals/PROPOSAL-combine-research-2026-11-27.md:38–68`.

2. **The combined reading-round-5 and round-6 theme work remains unresolved.** The draft assessment required revision.

3. **The reading and code conclusions have not been comprehensively reconciled.** A:19–22 explains the difference between checking individual claims and comparing entire reading-round conclusions with code findings.

4. **Some earlier checks remain unconfirmed.** The promised outside checks of reading rounds 5 and 6 and code-review round 7 were not established in the available records. See A:63–66.

5. **Earlier reading concerns remain recorded.** These include the three round-5 questions, remaining round-6 flags and nine possible reading-note errors from code-review round 7. See A:65–66 and the run reports above.

6. **Round 3 has stale status statements.** `SYNTHESIS-round3.md:81,96,108` retains unresolved language for items subsequently confirmed at `recheck-2026-12-01/XV-RECHECK.md:7–9`.

7. **The memory synthesis has stale recheck wording.** `memory/A-evidence.md:160` and `memory/B-concord-use.md:252` say rechecking is pending. The later `memory/RUN-REPORT.md:14,18,23` records completed passes with minor qualifications.

8. **The December 8 coverage audit understates round 4.** A:32 calls it a question and title list only. The actual round-4 file contains preliminary web findings beginning around lines 304–314. It remains weaker evidence than full-paper reading.

9. **The December 8 audit's Python-decision gap is historical.** A:77 predates the supplied Concord snapshot. C/DECISIONS.md:1197–1207 now records the Python direction. That does not establish that the port is complete.

**Overall audit answer (inference).** Round 8 follows the owner's request for a thorough comparison of published code with Concord, including individual uses, combinations, all twelve parts and the requested facets. The biggest risk of misleading the owner is treating complete document coverage as proof of factual accuracy, treating research implementations as governing decisions, or assuming the broader literature synthesis is finished because round 8 exists. The records support none of those assumptions. The recommendations remain research proposals.

## Found but not fixed

| Finding | Reason |
|---|---|
| Briefs grouping built implementations with governing decisions | Briefs are outside the permitted edit scope |
| Earlier template, repository-count and owner-attribution problems | Historical briefs and inputs are protected |
| Frozen excerpt differences, now affecting 217 blocks in 49 sheets | `facets/input/` is expressly excluded from edits |
| Historical “unchecked” headers | Retained as original drafting metadata. Replacing them with a general checked status would overstate verification |
| Original review's three-helper claim | Could not independently substantiate or disprove it |
| Outstanding earlier-round work, inconsistent status statements and unresolved research questions | Outside round 8's permitted files |
| Remaining possible sheet discrepancies described in facet correction sections | The independent source-verification pass is incomplete. Those sections contain both real errors and interpretive qualifications, so they cannot safely be applied wholesale |

The one-off scratch directory contains the checking scripts, intermediate diagnostic output and exact change index. Those files were created only under `R/fix-2026-12-17/work/`.

## What I did not check

- I did not finish a complete semantic review of all 12,057 nonblank lines in the 81 deliverables.
- I did not independently establish the meaning of every one of the 537 references to the seven changed map rows. All were located and their map targets checked. The source-backed interpretation review remains incomplete.
- I did not independently validate every one of the 3,715 passages containing both project evidence and a Concord reference or map ID.
- I did not establish every negative claim, such as the absence of a mechanism elsewhere in a large project.
- I did not independently clear every licence interpretation, proposed transfer, experimental conclusion or ranking.
- I did not complete a fresh, error-free semantic pass after the final edits. Consequently, I cannot report CLEAN.
- I did not run project code, Concord code, tests or simulations. I did not extract archives to disk.
- I did not access the network, connected applications, later Concord revisions or external project-management records.
- I did not alter Git history, stage changes or commit anything.

**Final state:** 65 permitted documents changed locally, 279 changed lines, structural and citation checks passing, exhaustive factual verification unfinished, owner clearance pending.
