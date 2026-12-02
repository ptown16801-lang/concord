# Round 5 code review run report

## Tasks

| Task | Role | Attempts | Checker and promotion | Elapsed |
|---|---|---:|---|---|
| R-GOV-193 | repo_reader | 1 | PASS / promoted | 5m 09s |
| R-GOV-196 | repo_reader | 1 | PASS / promoted | 5m 42s |
| R-GOV-203 | repo_reader | 1 | PASS / promoted | 6m 56s |
| R-GOV-270 | repo_reader | 1 | PASS / promoted | 6m 05s |
| V-1 | verify | 1 | PASS / promoted | 4m 10s |
| V-2 | verify | 1 | PASS / promoted | 3m 05s |
| V-3 | verify | 1 | PASS / promoted | 5m 19s |
| V-4 | verify | 1 | PASS / promoted | 5m 09s |
| F-GOV-193 | repo_reader | 1 | PASS / promoted | 1m 16s |
| F-GOV-196 | repo_reader | 1 | PASS / promoted | 0m 43s |
| F-GOV-203 | repo_reader | 1 | PASS / promoted | 2m 23s |
| F-GOV-270 | repo_reader | 1 | PASS / promoted | 1m 44s |
| XV-1 | verify | 1 | PASS / promoted | 1m 01s |
| XV-2 | verify | 1 | PASS / promoted | 0m 45s |
| XV-3 | verify | 1 | PASS / promoted | 1m 46s |
| XV-4 | verify | 1 | PASS / promoted | 2m 18s |

## Verification

### V-1

51 confirmed, 0 wrong, 0 unsupported, 0 overstated, 3 missed.
3 marked material.

- A1.22 · missed (material) · The endpoint and ordering findings hold. Table 2 also assigns both no exposure and low exposure filtering 1.31% highly polarized users. The archived summary gives 1.31% and 2.35%, respectively. This changes the reported tie. `results/table_2.csv:6-7` `combine_results.ipynb:794-796` GOV-193, p. 10, p. 11.
- A1.24 · missed (material) · The tests and effect-size formula are present. Stored low-versus-none output gives H = 4.001361 and p = 0.045464. Table 4 reports H = 4.00 and p < 0.01 for polarity. The saved H values correspond to the paper’s polarity rows although the adjoining source selects homophily (inference). Both p values pass 0.05. `statistical_tests.ipynb:443-463` `statistical_tests.ipynb:476` `statistical_tests.ipynb:487-506` GOV-193, p. 12.
- B7 · missed (material) · The row omits the extra condition digit on the final-state side of the file link. Seed 1, condition 0 has trajectory suffix 10 and final-state suffix 100. The final writer appends the condition to an already combined run string. `Exp1_SE.ipynb:419` `Exp1_SE.ipynb:445-453` `Exp1_SE.ipynb:560` `results/SE/results_10.csv:1` `results/SE/final_data_100.csv:1`

### XV-1

3 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 missed.

R-GOV-193 was corrected. Corrections after V-1: A1.22 adds the published tie and the distinct export values. A1.24 compares the stored p-value and metric selection with Table 4 and changes the verdict to differs. B7 explains the extra condition index in the final-state filename and shows how it pairs with the trajectory filename.

XV-1 confirmed every row it rechecked.

### V-2

72 confirmed, 0 wrong, 0 unsupported, 1 overstated, 0 missed.

- GOV-196-C28 · overstated · Only the baseline ordering is implemented. E9 requires the personal shirt last, and E10 requires office totals first. Neither template is present, and the released files contain no results to check the reported contrasts. The baseline alone gives no implementation support for either treatment. `Tutorial_for_GABM_Full_Code.ipynb:119-128` `Tutorial_for_GABM_100_iterations.ipynb:120-129` `Tutorial_for_GABM_with_multiprocessing.ipynb:120-129` GOV-196, p. 17. GOV-196, p. 29.

### XV-2

1 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 missed.

R-GOV-196 was corrected. Corrections after V-2: GOV-196-C28 now records both prompt treatments and their saved results as absent from the checkout and changes the verdict from partly to not in code.

XV-2 confirmed every row it rechecked.

### V-3

64 confirmed, 1 wrong, 0 unsupported, 5 overstated, 2 missed.
3 marked material.

- A1.8 · overstated · Page 6 describes emotion inference from historical environmental perceptions as well as internal cognition. The code retains the last perception separately and writes action summaries and rationales to retrievable memory. The emotion call reads retrieved text and previous reasoning. (inference) An earlier observation reaches this call only indirectly if recorded in that text. GOV-203, p. 6, GOV-203, p. 20. `src/agents/agent.py:37-50` `src/agents/agent.py:71-95` `src/agents/agent.py:129-137` `src/agents/memory.py:65-82`
- A1.20 · overstated · All four released profiles give ranges for age and personal income. Each conversion to an integer or float falls through to Unknown. (inference) Those two analyses pool every bundled agent into one group, so they cannot reproduce Figure 4’s age or income comparisons. GOV-203, p. 10, GOV-203, p. 11. `data/cgsc2018_profiles.json:3-32` `data/cgsc2018_profiles.json:39-68` `data/cgsc2018_profiles.json:75-104` `data/cgsc2018_profiles.json:111-140` `src/subsystems/exp1/economic_system_exp1.py:167-198` `src/subsystems/exp1/economic_system_exp1.py:199-248`
- A1.25 · missed (material) · The main carbon handler processes social actions only inside a string-type check followed by JSON decoding. A native action list in the requested subsystem object is silently skipped. The intent and stance handlers do consume their respective fields. GOV-203, p. 12. `config/config_exp2.yaml:94-99` `src/subsystems/exp2/opinion_system_exp2.py:229-265` `src/subsystems/exp2/opinion_system_exp2.py:316-345`
- A1.42 · overstated · The run selector and history view exist. The CGSS inputs use title-case categories while the profile, demographics and chat views read underscored keys. The dashboard also selects the first available YAML independently of the run. (inference) These views cannot reliably show the two headline cases as claimed. GOV-203, p. 18. `data/cgsc2018_profiles.json:1-35` `src/web/utils/database_manager.py:202-231` `src/web/pages/agent_viewer.py:228-263` `src/web/pages/agent_viewer.py:481-499` `src/web/app.py:158-180`
- GOV-203-C03 · missed (material) · The note’s technique requires memories of perceptions and actions. The behavioral prompt receives current perception separately. Long-term writes contain decisions, reasoning and reflections. (inference) The emotion model can access an earlier perception only insofar as such a record recounts it. `src/agents/agent.py:37-60` `src/agents/agent.py:71-95` `src/agents/agent.py:129-137` `src/agents/memory.py:65-82`
- GOV-203-C14 · overstated · History and analysis screens exist. Static profile rendering, the demographic reader and the chat persona expect underscored categories that the case-study CGSS records do not provide. The app also shows configuration from a fixed path search. (inference) The implemented coverage varies by scenario. `data/cgsc2018_profiles.json:1-35` `src/web/pages/agent_viewer.py:228-263` `src/web/pages/agent_viewer.py:481-499` `src/web/utils/database_manager.py:202-231` `src/web/app.py:158-180`
- GOV-203-C16 · wrong (material) · The claim includes a checkable diffusion mechanism and a published clustering outcome. The graph and neighbor feed implement the first component. The reported stance clustering has no archived run or matching stance statistic. A single verdict of not checkable overlooks the verified mechanism. GOV-203, p. 13, GOV-203, p. 14. `src/subsystems/exp2/opinion_system_exp2.py:160-177` `src/subsystems/exp2/opinion_system_exp2.py:445-474` `src/subsystems/exp2/opinion_system_exp2.py:529-574`
- B8 · overstated · The saved perception is the subsystem’s candidate feed. The carbon configuration asks for eight and the decision prompt shows at most five. (inference) Treating every stored recommendation as an exposure in that decision prompt overcounts whenever more than five are supplied. `config/config_exp2.yaml:101-102` `src/subsystems/exp2/opinion_system_exp2.py:445-474` `src/agents/prompts/agent_prompt_template.py:26-39` `src/simulation/scheduler.py:336-351`

### XV-3

8 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 missed.

R-GOV-203 was corrected. Corrections after V-3: A1.8 specifies the absence of direct perception records in emotion inference. A1.20 identifies the single Unknown group for bundled age and income ranges. A1.25 documents that nested native lists bypass social-action processing. A1.42 qualifies frontend functionality by profile schema and configuration source. GOV-203-C03 records the lack of dedicated perception memory. GOV-203-C14 qualifies profile, demographics, chat and configuration coverage. GOV-203-C16 verifies the diffusion mechanism and qualifies the stance-clustering outcome. B8 distinguishes persisted candidate feeds from the five posts rendered per feed in the decision prompt.

XV-3 confirmed every row it rechecked.

### V-4

67 confirmed, 1 wrong, 0 unsupported, 10 overstated, 7 missed.
The checker recognized 82 of 85 rows because a blank line split the source table. V-4 independently confirmed A1.33, A1.34, and A1.35 in its summary.
1 marked material.

- A1.6 · overstated · The fresh-output rule on GOV-270, p. 4 requires actually binding each output. Construction permits partial payloads, the output check only tests absence from prior history, and the send path records the supplied payload. (inference) A required non-key output can remain absent at emission. `mandrake/schema.py:9-27` `mandrake/store.py:156-178` `mandrake/store.py:203-234` `mandrake/adapter.py:168-192`
- A1.8 · overstated · Table 1 specifies a two-argument initializer and role-perspective checking. Configuration is a third required argument. Receive selects the local recipient, while send accepts a message or resolves against the protocol and omits a local-sender comparison. The local store and transport architecture are present. GOV-270, p. 10. `mandrake/adapter.py:64-80` `mandrake/adapter.py:95-108` `mandrake/adapter.py:131-174` `mandrake/store.py:203-235`
- A1.16 · overstated · The configured path agrees with GOV-270, p. 18. Distinct Copy instances can enter the active set for one case. A fulfillment’s projected case context returns the first copy found, and the deactivator removes at most that copy. (inference) Additional active copies can keep generating forwards after fulfillment. `scenarios/treatment/treatment_experiment.py:89-105` `scenarios/treatment/treatment_experiment.py:170-179` `mandrake/policies.py:190-230` `mandrake/message.py:79-95` `mandrake/store.py:69-78`
- A1.27 · overstated · The counter increments before the simulated drop. Figure 4 calls the measure packets sent and GOV-270, p. 19 describes simulated loss during transmission. The authors do not specify a socket-level counting point. The code establishes attempts, while a discrepancy with the paper’s simulated sender metric is uncertain. GOV-270, p. 22. `mandrake/emitter.py:60-66` `scenarios/treatment/treatment_experiment.py:109-113`
- A1.30 · overstated · The role processes, procfs lookup and default UDP transport support the implementation description. None identifies the reported VM or laptop as the host of these trials. A single match verdict covers an environment the checkout cannot establish. GOV-270, p. 18. `scenarios/treatment/treatment_experiment.py:205-219` `scenarios/treatment/configuration.py:6-21` `mandrake/emitter.py:20-29` `mandrake/receiver.py:41-54`
- GOV-270-C10 · overstated · The adapter exposes the interfaces and performs checks. Its constructors rebind each shared schema to the latest adapter, and matching reads that adapter’s history. The runner imports all three adapters before starting child processes. (inference) Lookup can consult the wrong role’s Store. The direct-send checks also have the limitations recorded in the report. `mandrake/adapter.py:120-129` `mandrake/schema.py:32-44` `scenarios/treatment/treatment_experiment.py:17-21` `scenarios/treatment/treatment_experiment.py:205-217` `mandrake/store.py:180-234`
- GOV-270-C11 · overstated · Schema dispatch gives each reactor its receiving or emitting adapter and supports explicit message-context lookup. The separate schema matcher reads the adapter last installed on the shared protocol object. (inference) Patient and Doctor cannot rely on that API to match their own recorded bindings in the combined Treatment runner. `mandrake/adapter.py:120-129` `mandrake/adapter.py:221-229` `mandrake/schema.py:32-44` `mandrake/message.py:79-95` `scenarios/treatment/treatment_experiment.py:17-21`
- GOV-270-C16 · missed · The verdict fits the comparison with actor supervision on GOV-270, p. 22 and GOV-270, p. 23. The evidence cell also relies on the tracked Treatment schema and process lifecycle, which warrant a [code] tag. `scenarios/treatment/treatment.bspl:1-19` `scenarios/treatment/treatment_experiment.py:205-233`
- GOV-270-C17 · missed · The control-flow formalisms on GOV-270, p. 24 belong to related work. The row’s statement about Treatment’s keyed BSPL input has executable-schema evidence and omits its [code] tag. `scenarios/treatment/treatment.bspl:1-19`
- GOV-270-C27 · missed · Figure 2 supports the paper-side reading on GOV-270, p. 20. Trial configuration and completion counting are [code] evidence and the absent numeric exports are [none]. The row gives only the paper-side tag for these statements. `scenarios/treatment/treatment_experiment.py:25-45` `scenarios/treatment/treatment_experiment.py:138-145`
- GOV-270-C29 · missed · Figure 5 shows the Doctor-only effect, GOV-270, p. 23. The grid and rate calculation are [code], while the inventory supplies [none] for saved trials. The verdict is supported and these basis tags are missing. `scenarios/treatment/treatment_experiment.py:25-45` `scenarios/treatment/treatment_experiment.py:236-242`
- GOV-270-C31 · overstated · The event loop and periodic scheduler are wired. Under Checkpoint, several keyed copies of one prescription can be active. Fulfillment looks up and deactivates only the first matching Copy. (inference) That stopping condition can leave outstanding forwards for a completed case. `scenarios/treatment/treatment_experiment.py:89-105` `mandrake/policies.py:190-233` `mandrake/message.py:79-95` `mandrake/store.py:69-78`
- GOV-270-C32 · overstated · The grid, repetition count and cutoff agree. The one-second schedule spaces policy passes. It does not enforce the note’s spacing per enactment when distinct Copy instances for a single case are active in the same pass. Reactive reminders also lack an interval check. (inference) A single case can produce several attempts in one pass. `scenarios/treatment/treatment_experiment.py:25-45` `scenarios/treatment/treatment_experiment.py:89-105` `scenarios/treatment/treatment_experiment.py:170-179` `mandrake/policies.py:190-233` `mandrake/scheduler.py:55-79`
- GOV-270-C34 · missed · Figure 3 confirms the panel readings when their different scales are respected, GOV-270, p. 21. The file exporter and absent numeric tables also contribute [code] and [none] evidence, missing from this cell. `scenarios/treatment/treatment_experiment.py:257-270` `scenarios/treatment/treatment_experiment.py:371-399`
- GOV-270-C36 · missed · The no-loss and Doctor-only curves on GOV-270, p. 23 support the paper-side reading. The code citation describes the rate and chart pipeline, and the tracked inventory lacks numerical results. These require [code] and [none] alongside [paper]. `scenarios/treatment/treatment_experiment.py:236-270` `scenarios/treatment/treatment_experiment.py:371-399`
- GOV-270-C39 · overstated · Separate Stores and policy state exist. The note attributes Local State updates to the Checker, and GOV-270, p. 10 reserves modification to the adapter side. Policy code holds the mutable store and itself writes metadata on a stored message. The row acknowledges mutability but its implemented verdict misses the update boundary. `mandrake/adapter.py:148-153` `mandrake/adapter.py:180-192` `mandrake/policies.py:190-196` `mandrake/scheduler.py:69-79`
- GOV-270-C41 · missed · The potential link between acknowledgment and crash survival is a paper argument on GOV-270, p. 25. The Confirm example and fresh in-memory store are also [code] evidence. The evidence cell omits that tag. `scenarios/prescription/prescription-ack.bspl:6-9` `mandrake/store.py:10-23` `mandrake/store.py:112-121`
- GOV-270-C43 · wrong (material) · The pinned claim explicitly labels a reviewer inference about what the paper leaves open. That claim is not checkable against code. The separate implementation question has a concrete answer. Each adapter starts with a fresh Store, and the trial driver has no state reload. The reported verdict treats durability as the claim itself. `mandrake/adapter.py:95-108` `mandrake/store.py:112-121` `scenarios/treatment/treatment_experiment.py:205-233`

### XV-4

12 confirmed, 0 wrong, 0 unsupported, 1 overstated, 1 missed.

- A1.8 · overstated · The correction resolves the original flag. Table 1 on GOV-270, p. 10 gives two initializer arguments and role-specific checks. The implementation adds configuration and filters by recipient on receive, while send lacks a sender-role comparison. The new statement about each adapter owning its transport components is too broad. The constructor creates a Store and a default receiver per adapter, but takes an already constructed emitter as its default argument. (inference) Adapters constructed with that default in one process share the emitter. `mandrake/adapter.py:64-80` `mandrake/adapter.py:95-108` `mandrake/adapter.py:131-192` `mandrake/store.py:203-236`
- GOV-270-C39 · missed · The correction resolves the substantive flag. The Store keeps the message object and the activation handler adds a timestamp to it. The scheduler also passes history directly to policies. The revised evidence cell attributes the write restriction to GOV-270, p. 10 and omits the [paper] tag for that source. The [code] and [note] tags describe the other evidence correctly. `mandrake/store.py:17-19` `mandrake/adapter.py:148-153` `mandrake/adapter.py:221-229` `mandrake/policies.py:190-199` `mandrake/scheduler.py:69-79`

R-GOV-270 was corrected. Corrections after V-4: A1.6 distinguishes freshness from supplied output bindings, A1.8 records the required configuration and missing sender check, A1.16 records the incomplete stopping condition, A1.27 marks the packet counting point as unclear in the paper, A1.30 marks the trial host as unverified, A1.33, A1.34 and A1.35 rejoin the A table with unchanged content, GOV-270-C10 and GOV-270-C11 qualify enabled matching against shared schema state, GOV-270-C31 qualifies stopping on fulfillment, GOV-270-C32 separates scheduler intervals from per-enactment spacing, GOV-270-C39 identifies policy writes to stored observation metadata, and GOV-270-C43 treats the note's inference about paper coverage as not checkable against code.

XV-4 left 2 unresolved.

## Unresolved flags after re-verification

- XV-4 · A1.8 · overstated · The correction resolves the original flag. Table 1 on GOV-270, p. 10 gives two initializer arguments and role-specific checks. The implementation adds configuration and filters by recipient on receive, while send lacks a sender-role comparison. The new statement about each adapter owning its transport components is too broad. The constructor creates a Store and a default receiver per adapter, but takes an already constructed emitter as its default argument. (inference) Adapters constructed with that default in one process share the emitter. `mandrake/adapter.py:64-80` `mandrake/adapter.py:95-108` `mandrake/adapter.py:131-192` `mandrake/store.py:203-236`
- XV-4 · GOV-270-C39 · missed · The correction resolves the substantive flag. The Store keeps the message object and the activation handler adds a timestamp to it. The scheduler also passes history directly to policies. The revised evidence cell attributes the write restriction to GOV-270, p. 10 and omits the [paper] tag for that source. The [code] and [note] tags describe the other evidence correctly. `mandrake/store.py:17-19` `mandrake/adapter.py:148-153` `mandrake/adapter.py:221-229` `mandrake/policies.py:190-199` `mandrake/scheduler.py:69-79`

## A2–A4 bullet checks

- V-1 · A2–A4: The bug, reproduction and export bullets are supported as descriptions of the held source and saved outputs. Two qualifications apply. The A2 generator write is a configured destination. In a fresh kernel its preceding call relies on a shuffle function absent from that notebook’s imports and definitions (inference). The A2 checkpoint comparison holds for substantive code. The exploration checkpoint also adds empty code cells. `create_initial_data.ipynb:229-243` `create_initial_data.ipynb:301-307`
- V-2 · A2–A4: All six bug and workaround bullets, four reproduction bullets and two output bullets are supported. The three notebooks contain 16 code cells in total, all with empty stored outputs. The inventory contains no saved run artifacts to sample.
- V-3 · A2–A4: The ten A2 bullets, four A3 bullets and first A4 bullet are supported. The second A4 bullet needs a format qualification. The log interpolates the parsed Python object. Standard output receives the user query text, while the model, messages and sampling parameters are assembled separately for the API call. `src/agents/agent.py:105-113` `src/utils/llm_clients.py:49-69`
- V-4 · A2–A4: All nine bug and workaround bullets, three reproduction bullets and three log and result bullets are supported. The three role adapters are constructed before the experiment starts its child processes, which matters for the schema-rebinding observation in A2. The tracked inventory contains no trial logs, raw numeric results or figure exports. `scenarios/treatment/treatment_experiment.py:17-21` `scenarios/treatment/treatment_experiment.py:205-219`

## Possible note errors

- R-GOV-203 · Possible note ambiguity, GOV-203-C15. [note] The word “sentiment” follows the post discussion. [paper] Figure 5's axis uses sentiment, while its caption and narrative describe normalized social emotion scores. The word clouds independently summarize discussion vocabulary. [code] The checkout exposes agent emotion and raw posts separately and supplies no Figure 5 pipeline that settles the scoring provenance. GOV-203, p. 11, GOV-203, p. 12. `src/agents/agent.py:193-201` `src/subsystems/exp1/opinion_system_exp1.py:253-302`

## Failures and limitations

- The preferred search utility was unavailable. Reviewers used find, grep, and targeted file reads.
- V-1 initially had a notebook parser and a trajectory-tail read fail. Both succeeded on retry.
- V-4’s first helper-side check rejected staged PDF page images. The helper removed them and passed its next check before returning.
- F-GOV-203’s first helper-side check rejected a citation over 80 lines. The helper split the citation and passed the next check.
- The R-GOV-270 table break after A1.32 caused the checker to skip A1.33–A1.35 in the original review.
- R-GOV-193 · The preferred search utility rg was unavailable. Read-only grep and file listing were used. No other evidence access failure occurred. Checked-in output provenance and the exact paper-producing execution state remain unclear for the reasons in Missing for reproduction.
- R-GOV-196 · ripgrep was unavailable. File inventory and searches used find, grep and a read-only tracked-file listing instead.
- R-GOV-196 · Exact reproduction could not be checked because the historical experiment configs, run data and service responses are absent from the checkout.
- R-GOV-203 · `rg` was unavailable. Used `find`, `grep` and targeted line reads instead.
- R-GOV-203 · No exported successful or failed run was available. Findings about configuration, failures and emitted records come from static inspection.
- R-GOV-270 · The preferred search tool was unavailable. File inventory and searches used Git's read-only listing, find and grep instead.
- R-GOV-270 · External Protocheck and Spearmint implementations are outside the held clone. The Treatment runner's checked-in schemas, mappings and postprocessor can be read, but exact external parser capabilities and duration instrumentation remain unverified.

## Findings outside the review questions

- R-GOV-193 · [paper] [export] The paper's tolerance prose says the disinterested share peaks at high tolerance, while Table 1 and the corresponding CSV both place the peak at medium. The pinned note already records the discrepancy in GOV-193-C47. `results/table_1.csv:1-4` GOV-193, p. 10.
- R-GOV-193 · [paper] [code] The notebook names reverse the paper's tolerance and exposure numbering. Condition names and parameter arrays identify the experiments independently of their file numbers. `README.md:14-16` `Exp1_SE.ipynb:528-534` `Exp2_TOL.ipynb:501-525` GOV-193, p. 8, p. 10.
- R-GOV-196 · [paper] [note] The unusual thresholds and intercept reported in GOV-196-C39 also appear in the held PDF images. Tables A1 and A2 print a strict p-value threshold of zero, and Table A2 lists 19.60 for E9's majority-blue constant where the other columns list 17.60. (inference) The appendix formula defines the constant from the same baseline subgroup, so the E9 entry appears inconsistent with that specification. GOV-196, p. 29, GOV-196, p. 30.
- R-GOV-196 · [paper] Table A2's majority-green heading prints two opposing inequality signs. The surrounding prose defines a majority-green stratum verbally. GOV-196, p. 30.
- R-GOV-203 · [note] [paper] GOV-203-C04 and GOV-203-C19 reflect the paper's design description. Their differences from the checkout also appear against the paper directly, including the importance bonus and the government account mechanics. GOV-203, p. 6, GOV-203, p. 13. `src/agents/memory.py:100-136` `src/subsystems/exp2/opinion_system_exp2.py:181-212` `src/subsystems/exp2/opinion_system_exp2.py:445-474` `src/subsystems/exp2/opinion_system_exp2.py:476-527`
- R-GOV-203 · [paper] The voucher result has an axis and indexing ambiguity within the paper. The prose and schedule use months 0–11, with a rebound at month 4. Figure 3 shows twelve measurements at 1–12, places the rebound at 5, and labels the y-axis adoption rate. [code] The released voucher evaluator tracks mean willingness and prepends a pre-epoch baseline to its aggregate history. GOV-203-C29. `src/subsystems/exp1/economic_system_exp1.py:58-71` `src/subsystems/exp1/economic_system_exp1.py:95-108`
- R-GOV-203 · [code] (inference) A simulated post is untrusted text carried into another agent's prompt. The template quotes and labels each selected post, and agent code sends the resulting text as a user message. No suspected prompt injection string was found in the reviewed evidence, and no generated run messages are present to inspect. `src/agents/prompts/agent_prompt_template.py:26-39` `src/utils/llm_clients.py:49-69`
- R-GOV-203 · credential-like value present in `config/config_exp1.yaml`.
- R-GOV-270 · [paper] Figure 3 uses different y-axis ranges. Its all-loss panel shows a larger absolute Patient-emission gap at 25% than the Doctor-only panel, consistent with GOV-270-C34. (inference) The paper's prose on GOV-270, p. 19 may be comparing relative savings or describing the Doctor-specific mechanism when it gives Doctor-only its strongest wording. GOV-270, p. 21.
- R-GOV-270 · [paper] The paper's Listing 6 names Doctor in the example while the prose names Patient. The code installs the complaint reactor at Doctor. Listing 11 shows a daily schedule while its accompanying prose also mentions the first of each month. [code] `scenarios/treatment/doctor.py:15-35` GOV-270, p. 11 and GOV-270, p. 14.
- R-GOV-270 · [paper] The paper's prose reports a message count up to 3,000, while the maximum shown in Figure 3 is visibly below 2,500. (inference) The prose may give a rounded range or include trials or quantities that the plotted Patient means do not show. GOV-270, p. 20 and GOV-270, p. 21.
- R-GOV-270 · [code] The snapshot includes a Python AgentSpeak prototype despite the paper describing a more native BDI integration as prospective work. The prototype is separate from the Treatment policies and outbound plan actions do not establish an integrated observation-to-belief path. [paper] `mandrake/jason.py:49-101` `mandrake/jason.py:104-148` `mandrake/adapter.py:341-397` `scenarios/grading/prof.py:1-9` GOV-270, p. 17 and GOV-270, p. 27.

## Owner decisions

The owner can decide whether to clarify GOV-203-C15’s description of Figure 5. The paper labels the axis sentiment and describes the plotted quantity as normalized social emotion scores.

The owner can also decide whether to address the bullet qualifications and any outstanding verification findings documented above.
