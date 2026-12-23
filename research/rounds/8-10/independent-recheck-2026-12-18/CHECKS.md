# Independent evidence tables · 18 December 2026

> [Study index](../README.md) · [Corrections and limits](REPORT.md) · Sanitized historical research. Claims reflect this stage only.

All decisions below are my judgments (inference). A HOLDS refers to the particular claim in its row. Locations are physical lines unless a table key or a complete file set is given.

| Short reference | Local path or committed state |
|---|---|
| R, F | `rounds/round-9-code-reconstruction/check-2026-12-18/REPORT.md` and `FIX-CHECK.md`. U1–U6 and X are its reviewers. A–C are under its `fix-check/reviewers`. |
| B | `rounds/round-8-code-against-concord/checks/check-2026-12-18/REPORT.md`. V, S and facet reviewers are under its `reviewers`. Sheet means `projects/P-GOV-NNN.md`. Concord paths are in `Concord (d196596) / `. |
| Original, first, second | Round 9 completed baseline 49ff5e4, committed correction e696238, committed follow-up d352a79. First and second reports are in `fix-2026-12-18/REPORT.md` and `REPORT-2.md`. See local history inventory. |
| Unit paths | Under round 9 `phase3-loop/P-GOV-NNN/`. Patch n means `patches/n.patch` or `patches/NNN-n.patch`. R findings use baseline patches, O findings the first fix and closure the second. G means `phase3-loop/GAPS.tsv`. |
| Evidence | Recount, additional checks, review and Git inventory, first file list, second file list. Negative findings are bounded by the files read. |

## Findings rated high, including ones reduced in the summaries

| Claim | Where | Independent result | Judgment |
|---|---|---|---|
| F1 aggregates unlike work | R37–44, G rows 2–455, round 8 inputs/PROJECTS.csv | 15 printed-code units account for 34 fixed rows. 348 patch 1 lines 4–12 writes both function and example. | HOLDS |
| F1 new defects include self-created ones | R40, baseline REPORT-3.md:82–94, G441,447,450,454 | 22 third-run rows. Four concern the reconstruction. The table has five entries and a sixth case in prose. | PARTLY |
| F1 diagnostics count as repairs | R42, 354 patches 2:8–13 and 5:8–13 | They print alternate counts and scores after the analysis. Original analysis_openclaw.py:35–43 sums weights without division. | HOLDS |
| F1 changes released tests | R43, 344 patch 18:7–8, 333 patch 8:7–8 | Eight units by patch headers including 325. Trust assertion changes from greater than .8 to equality with .4+.2+.2. Vicuna call replaced. | HOLDS |
| F1 unused metric | R41, 340 patched/src/main.py:44 | Definition present. No second score invocation in the top-level Python files in src. A separate probe can still call it. | HOLDS |
| F2 voucher timing | R47, U1:260, 203 PDF with -layout:426,483 | Policy months 4–6 in 0–11. Old patch 203-3:9–11 starts at 3. Revised lines 8–10 start at 4. | HOLDS |
| F2 third good response discarded | R48, U3:133, 200 patch 4:17–19,37–39 | Fourth entry raised before testing success. Both checks now test success first, e.g. patched/run_API.py:41–43. | HOLDS |
| F2 edited example proves nothing | R49, 352 patch 6:7–12,22–27 | Self-comparison on line 27 is circular. Lines 23–26 also check unchanged source and arithmetic. 30×0+20×5 = 100 versus 900+550 = 1,450. | PARTLY |
| F2 overwritten study condition | R50, U1:188, units/P-GOV-333.md:16 | Old patch 1:7–15 overwrote both settings. New file in patch 1:2–19 preserves original arm. | HOLDS |
| F2 study templates replaced | R51, 327 patch 1:7–26 | Two samples and fixture paths replace placeholders. The released template never held the actual study counts. | PARTLY |
| F2 majority wording | R52, 339 PDF:411,2150,2157, patch 7:7–11 | More than 50% became at least 50%. Tie semantics differ. Withdrawn. | HOLDS |
| F2 toy graph broken | R53, 193 patch 193-1:24–30 and original/Data.py:99–113 | Removed n and tested the large graph on the karate path. Revised test.py:8–13 checks 34/78 separately from 4039/88234. | HOLDS |
| F2 five seeds substituted for prompt changes | R54, U1:261, 203 PDF -layout:768–770 | Five configurations reorder four modules. Patch 203-10:10–15 sets seeds. Now blocked. | HOLDS |
| F3 Pathfinder first blocker | R57, X:244, 333,363,379 original/pathfinder/tests/conftest.py:40–42 and pathfinder/chat.py:8–9 | All three pass two arguments to a self-only constructor. 333 baseline-original.log:34–36 records the error. New weights alone cannot fix that call. | HOLDS |
| F3 fallback history absent | R58, U5:410, original G205 | Exact marker occurs 253 times in heterogeneous and 198 in homogeneous JSON trees. Intended votes remain unknown. | HOLDS |
| F3 metric discrepancy | R59, 366 paper HTML:1170, check.py:22–24 | Eleven in paper, assertion requires nine headings. A partial scorecard is still a coverage gap. | HOLDS |
| F3 all historical settings recoverable | R60, 363 original/simulation/persona/cognition/leaders.py:83–91 | Eight enum choices. This alone cannot identify every historical run combination. | PARTLY |
| F4 rider bonus lost, U2 HIGH to summary MEDIUM | U2:405, R63–65, 376 PDF:338–339 | Old prefab patch:7–8 lowers 2 to 1. GameController.Setup.cs:198,206 and CollectibleBox.cs:102 share the award. New patch only edits the pot. | HOLDS |
| F4 guilty verdict blocked, U1 HIGH to MEDIUM | U1:387, R66, 349 patch 2:7–15 | Numeric amounts required even for prose laws. legal_simulation/config.py:50 starts empty. Patch withdrawn. | HOLDS |
| F5 weak weighting check, U6 HIGH to MEDIUM reviewer-only | U6:183, R72, 356 patches 1:8–10, 3:7–16 | All 16 words appear in all synthetic posts. Equal scores cannot distinguish weighting rules. The justice assertion still constrains selection. | HOLDS |
| F5 update count weak | U6:40, R72, 337 test.py:16–17 | Original point_intercept.py:45–55 samples three and updates each. The count can pass without the change. | HOLDS |
| O1 removed true records | F41, C:11–14, first EVIDENCE.md:110,118,122 and dependency notes:297–304 | Gap prose displaced package lists. Model and simulation limits disappeared. The 367 unit file still had the constant-vector sentence at line 3. It was lost from the summary. Second pass restores inventories and disclosures. | HOLDS |

## Medium findings and consequences

| Claim | Where | Independent result | Judgment |
|---|---|---|---|
| F4 blocked work active | R63–64 | 76 blocked rows had active patches. Also two marked not a defect. | HOLDS |
| F5 removal test | R71–73, reruns/mutation-summary.tsv:118–122,178–192,224–249 | 250 rows in 35 units after excluding 357. For 185 fixed, 113 show a changed exit, 22 no change with usable controls, 14 incomplete, 36 inseparable. See method below. | WRONG |
| F6 invalid election now stops | R76, 363 patch 10:5–10 | A nonempty all-zero tally used to continue. Empty after dropping none already failed at max. | PARTLY |
| F6 errors stop whole runs | R76, 340 patched/src/main.py:501–505 | The vote exception is caught and skipped. The other two examples, 200 and 349, contain real raises. Whole-run impact depends on callers. | PARTLY |
| F7 reduced defaults | R79, 270 patch 270-10:42–45 | 1000 and 30 became 5 and 3. First fix moves the reduction to second.sh:8–12. Loopback remains. | HOLDS |
| F7 ballots manufactured | R80, 325 patch 9:6–14 | Mock-client branch supplies identical rankings. Now in a test. | HOLDS |
| F8 unsupported 5.7 | R86, X:105–108 LOW, U5:123, F34, first report:123 | Baseline 339 runs/live/results/policon_logs/2/development/simple_majority/gpt-fixture.json:10–23,36–41 gives scores 6,5 and weights .7,.3. Sum 5.699999999999999. Pass flags 1 and 0. evals/get_voting_result.py:26–33 computes both. No separate run needed for those flags. | WRONG |
| F8 all highlighted units ran end to end | R87, original STATUS.tsv:9,19,33,39 | 29 yes overall. 324,335,353,361 already partial. R groups scope criticisms under yes without distinguishing them. | PARTLY |
| F8 evaluation not blind | R88, original REPORT-3.md:166–169 | Report explicitly acknowledges overlap. Individual authorship cannot be authenticated from an answer label. | HOLDS |
| F9 substitute test limits | R91, pathfinder-substitute/P-GOV-*/adapted-*.log | Five files show 4 passes and 2 fails, one shows 5 and 1. Total 25 and 11. 333 tests/library/test_gen.py:30–36 lacks content assertion. test_select.py:11 accepts either fruit. | HOLDS |
| F10 stale expectations | R94, phase2-group1/REPORT.md:110,115, 326 expected.md:6–7,13–15 | Two partial-profile outcomes shown without the superseding whole-profile exclusion. | HOLDS |
| F10 supplied seats | R95, phase2-group1/P-GOV-379/patch.diff:15–16 | Frozen branch returns seats from input. The summary already called it a frozen map. | PARTLY |
| Rate never uses patched duration | U2:91,104, omitted from R | 270 patched/lib2/spearmint-master/spearmint/experiment.py:20,85–89 overwrites it. runs/second9.txt:24–27 gives 5/.031840393 = 157.033238 versus 5/.014945474 = 334.549443. test.py:24 checks the intermediate field. units/P-GOV-270.md:18 calls it undocumented and allows exporting elapsed time. | HOLDS |
| Production policy hidden by test label | U2:106, omitted from R, G83 | 270 patch 270-13:98–99,188–189,233–249 changes an assertion, removes send mapping and adds Acknowledge. Classification as a test edit misses production changes. | HOLDS |
| Uninformative author check | U6:184–185, omitted from R | 356 runs/sample.json:50–72 has one identified author, 49 unknown and all 15 supports zero. Patch 4:45 uses substrings. | HOLDS |
| 044 seed check reads its own print | U1:61, G8, C:40 | 044 patch 044-7:8–9 prints seed separately from setting it. check.sh:10 greps the print. Remove just the setter and that test still passes (inference). C links this diagnostic to 044-9 instead. | HOLDS |
| O2 published results used random votes | F42,82, 342 notebook:123–124,161–169, paper HTML:1156 | Release contains random fallback. Paper discusses malformed proposals or justifications. Neither proves how vote failures entered published analysis. New verify.py:34–37 checks the release. Blocked is defensible. | PARTLY |
| O3 every logged violation now prints a timestamp | F43,83, B reviewer:18–22, first 344 patch 3:4–5,15–16 | String became date object. First verify.py:42 checks object equality. Actual CSV formatting was not established. Second patch lines 4–11,18–25 uses copies. runs/fix-3.log:9,13–18 shows exits 1 and 0, trust .66. | PARTLY |
| O4 344-2 reaches no normal caller | F44,84, 344 main.py:83, agents/crew_builder.py:19,67 | Both task calls omit checker. Blocked with retention reason in RESULT.md:8. | HOLDS |
| O4 193-7 test insufficient | F44, 193 patch 193-7:7–8 and test.py:31–33 | Negative request against positive scores and empty eligible frame both return None under either guard. Now unverified. | HOLDS |
| O4 333-1 belongs outside behaviour | F44, 333 patch 1:1–19, test.py:20–26 | New configuration read separately. Changed to harness. | HOLDS |
| O4 discount 363-17 | F44,91, B reviewer:30–31 | Original simulation/utils/models.py:164,259 logs SUCCESS. fault.py:4,14–15 and runs/fault.log final three lines show ERROR ValueError twice. Second review correctly reverses this criticism. | WRONG |
| O4 discount 373-3 | F44,91, 373 patch 373-3:7–23,40–42 | check.py:13,21–24,31–34 tests misleading Critic heading and explicit approval. Original skipped that worker and lacked the flag. | WRONG |
| O4 therefore 127 | F44 | Subtracting all five is unsupported. Two objections fail. Other overclaims exist. No exact corrected behaviour total inferred. | WRONG |
| O5 blocked defaults | F45,85, 203 patches 203-1:7–8,203-2:7–10 | 10 to 500 and four indices to one. PDF -layout:466,590 supports 500. 193-3:7–8 and 325-6:7–19 withdrawn. All 65 remaining IDs have explanations, 64 grouped and 344-2 inline. | HOLDS |
| O6 historical inputs | F46,86,104 | 196 third.py:6–10 inserts space. 339 agent3.py:16–19 restores inclusive wording. 352 live_driver.py:8–14 restores edited example. 357 third.py:4–9 restores lifespan draw. All 20 disclosure locations found in extra.txt. | HOLDS |
| Five reversal failures were missing files | F35, A:35–39 | All 12 logs show 1 then 0. Missing modules for 327 gaps 1,4,5 and missing preset for 333 gap 1. 193 runs/fix-193-1.log:10–16 is a missing NetworkX method. It never reaches the bad graph assertion. | WRONG |

## Round 8

| Claim | Where | Independent result | Judgment |
|---|---|---|---|
| 1 Sandbox already handles lost replies | B23, REVIEW.md:11 | src/governance/sandbox/runtime.js:248,280–309 rejects reuse and returns committed operation. test/agt-sandbox.test.js:110–119 checks version stays 1 after restart. | HOLDS |
| 2 Observer requirement exists | B24, REVIEW.md:13 | docs/research/coin-experiment/OBSERVER_BOUNDARIES.md:65–72 requires outage and paired load tests. A requirement alone does not supply the tests. | HOLDS |
| 3 Turnover already specified | B25, REVIEW.md:18 | docs/AGREEMENT_LIFECYCLE.md:172 explicitly replaces every member while preserving obligations. | HOLDS |
| 4 Capacity qualifier missing | B26, F-03.md:95 | src/population/migrations/001_population.sql:35–42 aborts at 300 living. REVIEW.md:14 already names reservations and recovery as the concern. It omits the existing guard. | PARTLY |
| 5 Recount rule and fixtures exist | B27, REVIEW.md:9 | docs/design/POPULATION_VOTING_BOUNDARIES.md:89 requires reconstruction. qa/jon58/fixtures has eligibility.json and replay.json. Sheet 331:9 describes 24 choices. The proposed display-order case is distinct. | HOLDS |
| 6 VoteSim implements paper fallback | B28, REVIEW.md:429 | 379 PDF:333–334 and original/simulation/deliberate.py:1450–1454 select most yes votes. Docstring:8–9 says None. REVIEW cites the code directly. Its claim about the code description is accurate. | PARTLY |
| 7 Provenance incomplete | B29, REVIEW.md:3,27–33 | Six file revisions through the frozen snapshot. Original credit does not cover five later edits. Git messages attribute work to two models. | HOLDS |
| 8 Coin conflict unranked | B30, REVIEW.md:9–21,423 | docs/COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md:81,153 includes talk. docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:191–196 separates constructs and uses issuance. A talk-only run differs. Priority is judgment. | HOLDS |
| 7 of 13 would repeat existing work | B12, V:10–25 | Seven overlaps are plausible for ranks 1,3,5,6,8,10,11. V gives 10 with changes, 3 holds. Ranks 5 and 10 would implement existing specifications. The rows never claim novelty. | PARTLY |
| 10 Release retrieved | B35, sheet 372:17,232, U5:519 | Compared six files named by U5 in original and venv/assets/institutional-representation-abm-1.0.2. All byte-identical. | HOLDS |
| 11 Sheet omits 6,000 limit | B36, S3:29,65 | Sheet 362:120,210 states it twice. soul.py:31,118–123 and modular_memory.py:33,75–80 agree. Missing comparison is to paper ARXIV-2604.09588.html:683. | WRONG |
| 12 Roll-call counts and missing filter | B37, sheet 340:38,239 | Independent CSV join yields 27,770 distinct decision pairs, 710 members, 47 votes. votes.csv:1 lacks is_featured. runs/roll1.log:11 confirms failure. Latest download at INSTALL-LOG.txt:52,55 cannot prove historical membership. | HOLDS |
| 13 Callback bind | B38, sheet 357 | terralingua/external/request_manager.py:620 binds all interfaces. server/cli.py:78 supplies that default separately. No literal address on sheet. | HOLDS |
| 14 One-sided quotation | B39, sheet 352:204 | ARXIV-2601.11369.html:1136–1144 gives Grok 3.20 to 2.40 and GPT-5 Mini 2.93 to 3.60. | HOLDS |
| 15 Sheet equates credit types | B40, S4:449 | 347 extract:22 adds delay credit. Sheet:68 explicitly calls this an analogy with unknown later use. Line 200 rejects substitution. Opposite directions are real. Equivalence overstates the sheet. | PARTLY |
| 15 Proposal status missing | B40, sheet 325:204 | Cited DECISIONS.md:962–964 says proposed and pending. | HOLDS |
| 16 Specified overstates proposal status | B41, F-16.md:10 | Design files:3 say proposed. Map:9 defines specified as a described rule. F-16:10 cites ARCHIVIST_PUBLICATION, not CHECKPOINT_NEIGHBORHOOD. Clarification useful. | PARTLY |
| Snapshot and coverage | B5,46,57 | 427 files. SHA-256 matches inputs/CONCORD-SNAPSHOT.md:6 in full. 103 map IDs and 628 file citations resolve within file bounds. 50 sheets, 29 facets. | HOLDS |
| 640 verdicts | B46, F-29.md:8 | 21 Adopt, 248 Adapt, 114 Investigate, 116 Reject, 141 Avoid. | HOLDS |
| S3 counted 338 | B60, S3:614 | 227 + 37 + 73 = 337 explicit verdict rows. No explicit wrong row. | WRONG |
| Coverage supports no wrong claim in about 1,500 checked both sides | B11,57–68 | F1 has 214 rows including 17 not checked. F2:629 reports 32 unchecked. S3 includes 73 unopened. No deduplicated two-sided count supplied. | CANNOT TELL |

## Lower severity and process checks

| Claim | Where | Independent result | Judgment |
|---|---|---|---|
| O7 optional switches | F47,87, REPORT-3.md:28–36 | 355 and 373 live.sh:9, live.py:6–12, 381 check.py:12–13 are conditional. The saved launcher does not clear inherited settings. | HOLDS |
| O8 retry policy changed | F48,88 | 200 patch 4:8,17–28,37–48 and RESULT.md:12 show 15 seconds, three tries, hourly failure instead of waiting 450 or 900 seconds. | HOLDS |
| O9 five units without fixes | F49,89, first phase3-loop/REPORT.md:191 | Five with zero fixed phase-one rows by current status. Three across all origins. The original objection is about the first-run report. | HOLDS |
| O9 stale records and line numbers | F49,91,102–103 | First report:81 cites 226 instead of 235, corrected. Reviewer suggestion of line 40 is wrong for 333. 30 changed headings conflict with audit2.py:16 and printed2.py:42–43. G306,377,380 still say not a defect with withdrawal text. | PARTLY |
| F11 scoring floor omitted | R98, ARXIV-2602.00755.html:501,507 | 353 original/GOV-353.md:189–198 can yield −.2 with zero positive terms and unit conflict. Paper floors at zero. | HOLDS |
| F11 transcription loss | R99, U6:318 | ARXIV-2511.17813.html:3219,3223,3245 marks times and instruction red. G267 now recognizes that. | HOLDS |
| F12 stale reports | R103–107 | Baseline round 9 REPORT.md:11 says 309 versus 345 by unit tables. dependency notes:103,106,287,292,380,383 has six Llama 2 lines including hyphenated names. REPORT-2.md:293 discloses external output. No external directory inspected. | HOLDS |
| Counts agree | R25, F13–21,77,98 | All 454 IDs, origins, initial statuses and order preserved. Compared every status row to its RESULT and per-unit totals. No differences. See tables below. | HOLDS |
| Reviewer totals | R30,121 | 48 verdict tables. 309 HOLDS, 33 PARTLY, 6 WRONG and 6 NOT CHECKED after stripping bold. 354 explicit labels plus 15 other table entries, some grouped. U1:83,218,412, U2:91,140 and U6:318 are the six. Only three explicitly WRONG are self-created. U3:230 describes a fourth in different words. | WRONG |
| Saved answers and duplicate data | R25,30–31 | 487 answer entries carry the stated model and effort. 354 comments.csv gives 5,712 rows, 2,856 IDs. posts.csv has 39,026 rows, 2,151 missing agent IDs and names. | HOLDS |
| Script exits recorded | R26–27, F28,96 | Each set has 50 unique matching unit IDs. All checks 0. Live has 39 zero, 363 at 75, 10 absent. Sixteen empty live logs per set. These are exit records, not independent executions. | HOLDS |
| Reruns deterministic, only timestamps and logs changed | R29,145, reruns/tracked-files-changed-by-rerun.diff:1–3,36,84,147 | 46 changed paths, 16 new logs archived. NormSim.class hash changed. Raw numeric outputs appended too. Binary cause unknown. No committed change to that class in review range. | WRONG |
| rerun.sh runs each unit offline | All three copies:2–17 | Baseline and second paths resolve. Commands request an isolated network, 3 GB and timeout, append TSV, and use working trees in place without checking revision. First fix copy:7 resolves under check-2026-12-18/phase3-loop, absent. It cannot generate the reported rows there as filed. | PARTLY |
| patch_replay.py compares originals and patched | All three copies:1–17,25–48 | Same code. Applies ordered changes to touched files. Scans remaining paths with exclusions. Lists only six sample names per category. Its target comparisons support narrower claims than R16. | PARTLY |
| mutation.sh removes one fix, touches nothing in repository | reruns/mutation.sh:2–29 | Dry run then reversal, runs three scripts once per candidate. Writes TSV in repository and links original and environment. Real reversal exit not enforced. Original live column unusable as R146 acknowledges. | PARTLY |
| mutation-control.sh tests unchanged copy | reruns/mutation-control.sh:2–17 and TSV:21 | Runs same copied layout. All check controls succeed. Unit 270 second exits 2. Shared live dependency missing. | HOLDS |
| mutation-live.sh repairs live controls | reruns/mutation-live.sh:6–20, TSV:25,71–77,89–90 | Links shared files. Does not verify reversal success. 363 control 75. Six reversals also 75 and only patch 20 changes to 1 among these seven. Last recorded mutation is 344 patch 1. | PARTLY |
| All tree contents exactly reproduced | R16,28, F29,97 | All ordered targets reconstruct. Current scan finds 11 shared files changed outside patches, 26 original-only in 349 and 10,747 extra. Second patch-replay.tsv:5–6 has eight more under temporary paths in 200 and 202. Whole-tree identity does not follow. | PARTLY |
| All changes read in full | F5,73, A:111,127, B reviewer:157–161 | Reviewers disclose line truncation, skipped bodies and transient logs. Second-pass prose itself says long rows cut. Cannot certify full inspection. | CANNOT TELL |
| Review briefs neutral | R7, F5, B7 | Same core questions within U, S and facet groups. U briefs:6–11 ask about weakness and evidence. Common:22 accepts no issues. Fix common:7 discloses prior REVISE. Round 8 common:15 delays earlier verdicts, V:5–12 explicitly requests round 9 checks. No instruction to reach a particular verdict found. | HOLDS |
| Handoff matches task scope | rounds/HANDOFF-rounds-8-9-2026-12-18.md:11–20,23–31 | Line 12 is an issue paraphrase. Line 13 gives options. Baseline and counts match. Line 25 and B3 show different status at different times. Offline files cannot authenticate ticket edits, owner approvals or model identities. | CANNOT TELL |

### Recomputed counts

| Round 9 state | Fixed / not a defect / blocked | Behaviour / unverified / test edit / reconstruction / harness | Ordered patches / unique targets | Blocked with patch |
|---|---|---|---|---|
| Original | 305 / 26 / 123 | No column | 383 / 259 | 76 |
| First | 291 / 28 / 135 | 132 / 73 / 13 / 32 / 41 | 357 / 245 | 66 |
| Second | 289 / 28 / 137 | 121 / 81 / 13 / 32 / 42 | 354 / 244 | 65 |

My removal rule counts a change from a successful control, including 75 for 363. I ignore the broken live column. A failed control or missing live comparison leaves a case incomplete unless another usable script detects the removal. The 14 incomplete cases are 270 patches 8,10,12, 344 patches 11–18, 355 patch 7 and 331 patches 2,8. See mutation-control.tsv:21, mutation.tsv:117–121, mutation-summary.tsv:224–231,241,243,249. Unit 270 patch 10 changes second from 2 to 1. Both fail. An exit change alone cannot establish why.

### Committed corrections

| Claim | Where | Independent result | Judgment |
|---|---|---|---|
| Scope of Claude commits | Local git log --stat 49ff5e4..cc00cdc and per-commit git diff, records.txt | Outside the two passes, one handoff, three check commits and two brief/launcher pairs only. No other result, source, patch or ledger path changed. Continued check through the later round 10 results commit 88c7bd5 also clean for round 9. | HOLDS |
| Reports preserved | First and second logs/codex*.log endings and matching git show reports | Both reports match the logged endings ignoring outer whitespace. Second also updates first report:66,81,132,158, four pointer changes covered by second O9. | HOLDS |
| First changes delivered | First report:39–159, files.tsv | 197 Git changes counting moves once. 18 status changes, 26 byte-identical withdrawals, 12 revised patches and reversal logs. Main patch actions present. See O1 and F8 for records deleted or mischaracterized. | PARTLY |
| First report covers incidental edits | files.tsv, first report:82,218–226 | Missing details include 203 and 333 check.sh:3 interpreter switches, 340 agent3.py:17–24 chunked reads, 355 third.py:67 suppressing synthetic output, 381 check.py:15 selecting root manifest, 357 check.py:19 replacing shuffle probe with text, 327 runs/synthetic-configs/tmpm9jvak3_/ generated outputs. Validation switches disclosed more fully later. | PARTLY |
| Second changes delivered | Second report:28–44 and files-2.tsv | 63 Git changes counting moves once. Two statuses and eleven kinds changed. Three withdrawals match original bytes. No missing promised file change identified. Logs, verification and recount changes consistent with pass. | HOLDS |
| Exact origin of each edit | F58, reviewer A:17 | Reruns overlapped. No separately authenticated pre-commit tree. Git records contents and shared attribution. It cannot establish who typed each line or whether ignored copies changed earlier. | CANNOT TELL |

The file inventories separate deletes and adds, hence 223 and 66 entries. I read change locations and mechanically checked all per-file line counts. I examined substantive hunks and all ledger transitions. I did not manually read every line of the run transcripts.

## Round 10 frozen values

I read the frozen files with git show and checked byte equality against disk. Paper paths are at TARGETS.md:3 in each unit under rounds/round-10-against-papers. PDF lines use default pdftotext, retaining page breaks. HTML lines count physical lines. papers.py performs the extraction and additional screening. The later CHECK-B.md:8–11 lists examples, including 14 numeric values if the compliance figure is included. This does not identify the earlier sample.

| Claim or frozen target | Where | Independent paper reading | Judgment |
|---|---|---|---|
| 620 rows | TARGETS-SUMMARY.md:7–13 | Sequential IDs per file, 204 + 250 + 19 + 41 + 15 + 91. By type 17 exact, 57 deterministic, 443 statistical, 103 qualitative. | HOLDS |
| Claude checked 12 before freezing | Round 10 freeze b227b2e commit message, paragraph 2 | No contemporaneous list of IDs located. Later examples cannot date or identify this check. | CANNOT TELL |
| 044 T1–6 | TARGETS.md:13–18, HTML:204–206 | Blind means and spreads 3863, 121, 1652, 52, 15943, 874. | HOLDS |
| 044 T7–174 | TARGETS.md:19–186, HTML tables 3b–5b and 6–9, lines 207–439 | All remaining 168 six-column positions match. Strategic row 4134, 110, 1880, 50, 5120, 239. Does not resolve total versus average strength. | HOLDS |
| 193 T1–6 | TARGETS.md:13–18, PDF:1018–19,1028–29,1038–39 | Low tolerance 60.12%, 14.49%, 25.39%. Medium 53.95%, 17.30%, 28.75%. Each sums to 100%. | HOLDS |
| 193 T197 | TARGETS.md:209, PDF:614 | Six issues, written as a word. | HOLDS |
| 270 T1–2 | TARGETS.md:13–14, PDF:756–758,764–766 | Patient emits 1,000 without loss. Doctor sends twice as many messages with checkpointing. | HOLDS |
| 270 T3–6 | TARGETS.md:15–18, PDF:880–882 | Messages 1,000–3,000. Packets 1,000–1,080. | HOLDS |
| 324 T1–6 | TARGETS.md:13–18, PDF:194–196,219–220,424–426 | 2,190 discussions, 18,264 newcomer comments, 804 discussions with newcomers, 24 Q&A and 24 exclusions, 29% share. | HOLDS |
| 324 T16–18 | TARGETS.md:28–30, PDF:304–307,451–454 | +8.4 percentage points, +70%, +48%. Last estimate is model-specific. Randomization test p=.121. | HOLDS |
| 354 T1–5 | TARGETS.md:13–17, HTML:331,424–427 | 14,490 agents, 39,026 posts, 5,712 comment rows. 7,173/39,026 rounds to 18.4%. | HOLDS |
| 372 T1–8 | TARGETS.md:13–20, PDF:269–292 | Obstruction .0005, .013, .086, .448. Personal .464, .333, .086, .448. First entries convert to .05% and 46.4%. | HOLDS |
| 372 T43,49–52,54–61,70–74 | PDF:250–253,264–265,327–329,445–447,454–457 | Welch p below 10⁻¹⁰⁰. Three indices about .76–.79, change +.12. Clustered +.35,+.23,+.16,≈0 and −.74, near −.57 twice, flat. Intervals 45.3–47.6 and 43.6–46.0 percent. Ordering at 9/9 levels. | HOLDS |

Additional text screen for numeric rows with line references found 215 literal normalized matches in 193, 6 in 270, 36 in 324, 5 in 354, 59 in 372. The nonliteral cases are covered above. A substring match is weaker than confirming the row label, units and interpretation. Only the table entries above are credited as paper checks.

## Reproduction notes and limits

- From the repository root run the four Python files here separately with Python 3. They use the standard library, local Git reads and local pdftotext. No project modules imported. records.py writes only the two path inventories here. audit.py applies unified differences in memory. Context was shortened by two unchanged lines on each side at 196 patch 196-7:3 and 337 patch 6:12 after withdrawals. All 244 final target bytes matched. Earlier ignored trees are unavailable as historical snapshots.
- The file scan excludes dependency/cache directories, Git metadata and compiled Python cache files. Shared symlinks were excluded from byte comparison. I did not examine the contents of every output-only file. I did not open historical secrets, inspect external folders, authenticate task or model records, run unit or Concord code, or repeat model calls or studies.
- Initial checks hit an unavailable search tool, a CSV field limit, missing-final-newline markers, two patch context changes, paths that differed from my initial guesses, a parser splitting on embedded log text and a missing import. I corrected the tools and reran. The 372 PDF emitted font warnings. The text and table values remained legible. No independent exit-code execution is claimed.
