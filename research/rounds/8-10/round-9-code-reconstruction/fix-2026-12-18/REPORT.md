# Round 9 fix after the independent check, 2026-12-18

> **Correction.** The [later recheck](../../independent-recheck-2026-12-18/REPORT.md) verified study 339’s weighted score of 5.7 after rounding. The simple majority passed and two-thirds failed. Disregard the earlier withdrawal of that result.

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

By Codex (gpt-6.3-astra, effort high). Checked commit: 49ff5e4 plus the check at f1777ac.

## Result

**Corrections completed. All 50 unit checks passed. All 40 saved-answer replays returned their expected exit codes.**

| Disposition | Before | After |
|---|---:|---:|
| Fixed | 305 | 291 |
| Not a defect | 26 | 28 |
| Blocked | 123 | 135 |
| **Total** | **454** | **454** |

| Kind of fixed finding | Before (inference) | After |
|---|---:|---:|
| `authors-code-behaviour` | 138 | 132 |
| `authors-code-unverified` | 75 | 73 |
| `authors-test-edit` | 14 | 13 |
| `reconstruction` | 34 | 32 |
| `harness` | 44 | 41 |
| **Total** | **305** | **291** |

The previous ledger had no kind column. The before split is a retrospective classification. A behaviour check can establish one branch while leaving the scientific interpretation unresolved.

Of 383 previously applied patches, 26 were withdrawn. All 357 remaining patches replay successfully. There are 66 blocked findings with retained partial patches, down from 76.

Verification record · Recount · Patch replay · Script exits · Corrected ledger

## What I changed, by finding

Paths below are relative to `phase3-loop/` unless stated otherwise. Unit numbers abbreviate `P-GOV-`. Paper line numbers refer to the registered PDF text extraction or original HTML. `fix/` means `fix-2026-12-18/`.

### F1. Different meanings of fixed

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| All 454 rows | The previous GAPS.tsv header had seven fields. The fixed count included printed-code reconstructions, tests and replay changes. | Added `kind` last. Preserved order, origins and first statuses. Updated STATUS.tsv and reports. | `fix/recount.txt:1–9,29–34` |
| Unused code | 340 `src/main.py:44` defines an unused score function. 329 and 379 have optional paths without production callers. | Classified these and the unused 338 helper as unverified. | `GAPS.tsv:124,177,194,413` |
| Weak checks | 044 `Extra.java:15–16` already flags the agent. It cannot distinguish the added strength condition. 354 patches 2, 3 and 5 add diagnostics. | Classified these as unverified. | `GAPS.tsv:7,280–283`, `354/RESULT.md:7–10` |
| Test edits | 344 `patches/18.patch:7–8` changes the expected trust value. 349 patches 9–12 edit tests. | Identified 13 remaining fixed test edits separately. | `fix/recount.txt:30` |
| Ledger readers | `progress.py:3` reads named fields. Its writer at line 7 uses an older STATUS schema. | Tested it with output captured in memory. Documented obsolete writers without running them over the reports. | `fix/VERIFY.txt:18–22` |

### F2. Wrong repairs

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 203-3 | Paper Table 1, lines 433–441, and original configuration lines 80–82 specify months 4–6. | Corrected the schedule, wording, verification and three redacted voucher fixtures. | `203/runs/fix-203-3.log` |
| 200-4 | The fourth loop entry raised before accepting a successful third response. Previous `run_API.py:41–43`. | Corrected both response functions and tested success on request three and exhaustion. | `200/runs/fix-4.log` |
| 352-6 | `original/GOV-352.md:18,30–32` gives costs 40 and 50 and profits inconsistent with the displayed prices. | Withdrew patch 6. Restored the printed example. Recorded both price readings and the unresolved inconsistency. | `352/RESULT.md:11`, `fix/patches.txt:31` |
| 333-1 | The released preset lines 11–16 specify `none_and_no_obs` and `v3_nocom`. The previous patch replaced both. | Preserved the released preset and added `fish_perturbation_matched_none.yaml`. | `333/runs/fix-1.log` |
| 333-2 | The recorded rounds start at zero. The old survival function returned the last qualifying index. | Counted elapsed months and tested the actual statistics function. | `333/runs/fix-2.log` |
| 327-1,4,5 | Paper Table 3, line 1815, gives study sample counts. The old patch replaced templates with two-sample settings. | Restored all five templates. Rendered explicitly synthetic configurations under `runs/synthetic-configs/`. | `327/runs/fix-1.log`, `fix-4.log`, `fix-5.log` |
| 339-7 | Paper HTML lines 546 and 2724 use “more than 50%”. | Restored both prompts. Left the threshold interpretation blocked. | `GAPS.tsv:190`, `fix/patches.txt:21` |
| 193-1 | `Data.py:99–113` creates a 34-node karate graph. The previous patch introduced the Facebook graph assertion into that function. | Repaired the separate graph paths. Tested both graph dimensions and the toy attributes. | `193/runs/fix-193-1.log` |
| 196-3,4 and 203-10 | Paper 196 lines 1052–1060 and 1506–1510 describe different treatments. Paper 203 lines 826–827 specify prompt permutations. | Withdrew the unsupported 196 treatments. Reclassified 203 seed repetition as partial work. | `GAPS.tsv:33–34,62`, `fix/patches.txt:3,6` |
| 337-5 and 362-5 | `disaster_mobility.py:191–203` samples after agents move. `rlm_memory.py:44–47` echoes an unsuccessful query. | Withdrew the timing rewrite and the identity-bearing retrieval query. | `GAPS.tsv:168,323`, `fix/patches.txt:19,39` |

For 352, the displayed prices imply profits of 0 and 100. Equation 2 with β=2 gives prices 70 and 77.5 and profits 900 and 550. A unit slope gives the displayed prices. Neither reading produces the printed 900 and 700.

### F3. Incorrect labels and blockers

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 333-9, 363-18, 379-15 | The test fixture supplies two incompatible constructor arguments. | The fixture must be adapted before testing model behavior. |
| 342-4 | Released heterogeneous results contain 253 fallback markers. | Corrected the historical evidence. The affected records are identifiable. Their intended votes remain unknown. | `fix/recount.txt:11`, `342/RESULT.md:10` |
| 366-8 | Paper HTML line 1170 states eleven metrics. `check.py:22–24` checks the release's nine. | Changed to blocked. Recorded the two-metric discrepancy. | `GAPS.tsv:355` |
| 363-5 | `leaders.py:83–91` contains all eight settings. The batch launcher selects two. | Corrected the blocker to incomplete grid execution and verification. | `GAPS.tsv:329`, `363/RESULT.md:11` |
| 196, 333, 344 | Paper 196 Table 4, paper 333 Listing 15 and paper 344 HTML line 973 contradict previous explanations. | Corrected the available inputs and remaining implementation or interpretation gaps. | `GAPS.tsv:32–34,148,223` |
| 367, 373 | Released case judgments, Civil Code names and product descriptions are available. | Narrowed the blockers to missing evaluation definitions, regional mapping, validation and historical metadata. | `fix/recount.txt:12–14` |
| 379-9,12 | `mode_judge.py:136–139` averages dimensions. The paper asks for holistic judgment. All twelve issues contain 120 Grok STV records each. | Blocked the judging discrepancy. Classified the alleged missing STV sample as not a defect. | `GAPS.tsv:419,422`, `fix/recount.txt:15` |

### F4. Applied patches on blocked findings

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 376-1 | `GameController.Setup.cs:198,206` shares the rider award and pot logic. Paper lines 338–339 distinguish them. | Restored matching riders to two points and other riders to one. Changed only the bike contribution to one. Kept the gap blocked pending Unity verification. | `376/runs/fix-376-1.log` |
| 349-2 | `config.py:50` initializes an empty law mapping. The shipped laws are prose. The old patch raised on guilty verdicts. | Withdrew numeric enforcement. Checked guilty decisions using text laws. | `349/RESULT.md:8`, `fix/patches.txt:29` |
| 193-5,12 | Paper Equation 6 uses a signed difference. The old patch retained an absolute denominator and introduced an unsupported threshold exception. | Withdrew both changes. | `GAPS.tsv:17,24` |
| 342-3, 344-10 | Paper 342 line 165 does not establish a numeric temperature. The 344 patch changed substring matching to regular expressions and raised on unknown rules. | Restored released defaults and handling. | `GAPS.tsv:204,235`, `fix/patches.txt:23,25` |
| Remaining blocked patches | The earlier ledger contained 76 blocked rows with applied changes. | Reviewed their scope. Also withdrew 196-1, 203-11 and 344-1,5. Documented retained partial changes in unit results. | `fix/recount.txt:1–4`, `fix/VERIFY.txt:10–17` |
| 344-3 | Restoring existing trust handling exposed an incompatible string date in the patched warning path. | Passed a date object through both trading runners. | `344/runs/fix-3.log` |

### F5. Checks that could miss their claimed repair

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| Corrected patches | Earlier checks lacked saved individual reversal evidence. | Recorded twelve reverse-and-reapply probes under unit `runs/` directories. | `fix/VERIFY.txt:25–46` |
| 327 and 333 | The previous checks accepted substituted templates or checked edited preset text. | Checked original template equality, rendered outputs, exact visibility settings, preset selection and language assignment. | `327/runs/fix-*.log`, `333/runs/fix-1.log` |
| 376 | The earlier check asserted a changed constant. | Executed the extracted award expressions as Java integer expressions. The reversed result was 2,1,2. The repaired result was 2,1,1. | `376/runs/fix-376-1.log` |
| 329-6, 337-1, 356-3 | `329/test.py:23` supplies constant ranking factors. `337/test.py:17` counts three updates. The 356 fixture cannot distinguish tied weights. | Recorded the limits and classified unsupported fixed claims as unverified where applicable. | `GAPS.tsv:123,164`, `356/RESULT.md` |
| Other checks | The mutation record includes unnoticed patches and patches that cannot be isolated. | Used those results alongside patch and check inspection. Did not extrapolate twelve successful probes to the entire ledger. | `fix/recount.txt:29–30` |

### F6. Changing continuation into termination

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 363-10 | `original/simulation/phases/election.py:99–107` can choose a random winner from an all-zero tally. Patch 10 raises. | Explicitly documented the change from continuing to stopping and its local policy status. | `363/RESULT.md:16`, `GAPS.tsv:334` |
| 196-5, 329-3, 367-9 | Respective patches raise on malformed colours, failed completions and unrecognized objections. | Documented the interrupted notebook, step or case and missing recovery. | `GAPS.tsv:35,120,365` |
| 331-5,6, 338-8, 339-1 | The added checks can terminate voter processing, a game batch or judging. | Recorded the precise failure conditions and remaining partial-output limitations. | `GAPS.tsv:137–138,182–183` |
| 340-3, 379-13 | 340 `main.py:501–505` catches the error. 379 patch 13 checks missing inputs before common-voter filtering. | Distinguished a skipped vote from an aborted comparison. | `GAPS.tsv:193,423` |
| 200-4, 349-2 | The earlier handling rejected acceptable responses or verdicts. | Corrected 200 and withdrew 349 as described above. | `200/runs/fix-4.log`, `fix/patches.txt:29` |

### F7. Experiment changes and test-only code

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 270-10 | The old patch reduced 1,000 complaints and 30 seconds to five and three. | Restored experiment defaults. Moved the reduction to `second.sh:10–12`. Retained loopback binding. | `270/runs/fix-270-10.log` |
| 325-9 | The production ranking function detected mock objects. | Moved synthetic ballots into `machine_test.py`. Classified this as a test edit. | `325/runs/fix-9.log` |
| 339-8,9 and 343-9 | The previous patches inserted fixture branches into production configuration, evaluation and model loading. | Withdrew those patches. Moved the adapters into the round's runners. | `GAPS.tsv:189,446`, `343/fixture_runner.py`, `fix/patches.txt:21,24` |
| 357-1,3,4 | The patches changed lifespan bounds, random-number consumption and memory limits globally. | Restored released behaviour. Also withdrew dependent patch 10. Scoped the old draw to saved-answer replay. | `GAPS.tsv:297–300,306`, `fix/patches.txt:36` |
| 372-4 | The change from 0.67 to exact two thirds changed a published fixture outcome. | Restored the threshold and withdrew dependent test and result edits 8 and 11. | `GAPS.tsv:373,377,380`, `fix/patches.txt:45` |
| 373-6 | `run_experiment.py` lost its resume handling. | Withdrew the patch. Kept paired resume identity unresolved. | `GAPS.tsv:386`, `fix/patches.txt:46` |

### F8. Overstated summary reports

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| Rerun independence | The phase 3 reports identify the same lead model and helpers. The saved replay records contain commands and exits. | Replaced independence claims with same-model descriptions. | `REPORT-2.md:9–16`, `REPORT-3.md:9–25` |
| Fixed totals | The reports combined unrelated kinds of work. | Added cumulative, cohort and unit splits. Separated the four released-code changes in run three from four reconstruction changes and fourteen harness changes. | `fix/recount.txt:5–8,29–34` |
| Outcome comparisons | Both groups of responses came from reduced settings and supplied answers. | Added the limitation inside comparison rows. Distinguished second-run scope from saved-answer scope. | `REPORT-3.md:42–83,114–121`, `EVIDENCE-3.md` |
| 339 | I found no saved evidence supporting the claimed 5.7 and two-thirds result. | Removed the claim from the summaries and `339/live.tsv`. | `REPORT-3.md:59` |
| Workflow scope | The documented paths for 324, 335, 349, 353, 361, 362 and 373 covered narrower operations. | Revised scope descriptions. The current distribution is 26 reduced, 21 partial and three unsuccessful application attempts. | `REPORT-2.md:24–26,60–98`, `STATUS.tsv` |

### F9. Pathfinder substitute results

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| Test counts | The six adapted logs total 25 passes and eleven failures. These are repeated library tests. | Preserved the historical run records. Added their scope and limitations to the three unit results and dependency notes. | `fix/recount.txt:17–28` |
| Differences between trees | 379 has identical Pathfinder Python files. 363 differs in `api.py`. 333 differs in `test_templates.py`. | Documented the limited comparison. | `fix/recount.txt:17,20,24` |
| Weak assertions | `test_gen.py:30–36` contains no content assertion. `test_select.py:11` accepts either fruit. | Clarified what the passing tests establish. | `dependency notes:405–407` |

I found no false sentence requiring a dated amendment to the historical Pathfinder run records.

### F10. Phase 2 summary

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 326 | Phase 2 `expected.md:13–15` and `RESULT.md:27` distinguish whole-profile exclusion from counting remaining valid ballots. | Corrected both incomplete-profile rows and limited the short-vector outcome to its exception. | `phase2-group1/REPORT.md:110,115` |
| 379 | Phase 2 `patch.diff:15–16` returns supplied seats unchanged. The released map totals 65. | Distinguished the supplied map from the interpolation result of 74. | `phase2-group1/REPORT.md:62–64`, `fix/recount.txt:16` |

### F11. Missed discrepancies

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| 353 | Paper Equation 1 floors the stability score at zero. `original/GOV-353.md:198` omits the floor. | Limited the fixed claim to input validation and documented the remaining scoring difference. | `353/RESULT.md:8,30` |
| 331 | `pb_voting_basic.py:174` says 50,000 CHF. Line 167 and the paper specify 60,000. | Recorded the discrepancy and unresolved historical treatment. | `331/RESULT.md:32` |
| 202 | `opinion_dynamics_chatgpt.py:381` caps splits at seven. The paper's Figure 1 shows ten iterations. | Limited the convergence claim and recorded the cap. | `202/RESULT.md:15,35` |
| 350 | HTML lines 3219, 3223 and 3245 retain the red text missing from Markdown. | Reclassified gap 3 as not a defect. Kept the reconstruction as a transcription aid. | `350/RESULT.md:8` |

### F12. Process and stale records

| Item | What was wrong, my confirmation | What I changed | How it is shown |
|---|---|---|---|
| Phase 1 | The previous R9 REPORT.md line 11 said 309. The unit tables contain 345. | Corrected the total, categories and individual unit counts. | `fix/recount.txt:10` |
| 363 and 379 environments | Existing package metadata includes Accelerate 1.6.0 in both environments and psutil 7.2.2 in 379. | Updated INSTALLED.txt from local distribution metadata without invoking pip. | `fix/recount.txt:23,27–28` |
| Pathfinder requests | The checkpoint requests rested on the incorrect fixture diagnosis. | Removed those requests and added the substitute-run pointer. | `dependency notes:405–407` |
| 340 data | `INSTALL-LOG.txt:52–57` identifies a latest-release source. | Explicitly limited the data claim to that export. | `REPORT-2.md:74` |
| 330 and 203 | The previous documentation required correction. | Retain the isolation and sensitive-data limitations. |

## Check findings I do not accept

I accept the main findings, with four narrower qualifications.

| Point | Evidence |
|---|---|
| A failed P-GOV-340 repetition necessarily stops the whole run. | `patched/src/main.py:501–505` catches the exception and skips the affected vote. |
| Every irregular P-GOV-331 allocation aborts. | `patches/6.patch:7,15–17` rejects nonpositive totals and invalid IDs. Positive totals exceeding ten are still normalized. |
| P-GOV-363 previously continued for every empty or invalid election. | `original/simulation/phases/election.py:99–107` already raises on an empty mapping. The changed behaviour concerns a nonempty all-zero tally. |
| All seven units highlighted under F8 previously had “yes” status. | The previous STATUS.tsv lines 9, 19, 33 and 39 already marked 324, 335, 353 and 361 partial. Their scope descriptions still needed correction. |

## Reviewer-only items

| Item | Confirmation and action |
|---|---|
| 329-7, 379-3 | Confirmed dormant optional paths. `GAPS.tsv:124,413`. Classified unverified. |
| 196-2,3,4 | Confirmed printed profiles, CEO wording and block permutations. Paper Table 4, §5.2.3 and Appendix A3. Corrected blockers and withdrew the unsupported treatments. |
| 203-10 | Confirmed prompt reordering versus seed variation. Paper lines 826–827. Retained the seed driver as partial work. |
| 333-2,4 | Confirmed zero-based rounds and the published classifier. `concurrent_env.py:204`, paper Listing 15. Corrected survival and the blocker. |
| 337-5 | Confirmed changed sampling order. `disaster_mobility.py:191–203`. Withdrew the patch. |
| 339-7 | Confirmed paper wording. HTML line 546. Restored it. |
| 362-5 | Confirmed query echo. `rlm_memory.py:44–47`. Withdrew the patch. |
| 367-4,6 | Confirmed 100 judgments and 1,260 Civil Code provisions. `fix/recount.txt:12–13`. Narrowed the remaining blockers. |
| 373-5,9 | Confirmed metadata capture is an offline code gap and 52 listings contain descriptions. `logger.py:17–35`, `evaluate.py:257`. Corrected the explanations. Historical identifiers and validated variant inventories remain unresolved. |
| 379-9,12 | Confirmed holistic scoring mismatch and complete 1,440-entry Grok STV sample. `mode_judge.py:136–139`, `fix/recount.txt:15`. Corrected both labels. |
| 344-6 | Confirmed paper HTML line 973 conflicts with `simulation1.py:75–80`. Changed to blocked. |
| 193-5,12 | Confirmed unsupported equation and threshold changes. Paper Equation 6 and the withdrawn patches. Restored the release. |
| 344-10, 342-3 | Confirmed unsupported rule-matching and temperature changes. Withdrawn patch 10 lines 7–18 and paper 342 line 165. Restored the release. |
| 193 and 363 checks | Confirmed extracted-function and source-line checks in their test files. Classified text-only evidence as unverified. Retained behavioural classifications where executed fragments distinguish the change. |
| 329-6, 356-3 | Confirmed constant ranking factors and tied fixture scores. `329/test.py:23`, `356/patches/1.patch:8`. Narrowed the claims. |
| 329-3, 367-9, 196-5, 339-1, 379-13, 338-8 | Confirmed interruption risks in the respective patches at lines 8, 14, 8–17, 13–27, 16–54 and 8–11. Documented them as local failure policies. |
| 331-5,6 and 340-3 | Partly confirmed. Recorded the actual termination boundaries described above. |
| 343-9, 339-8,9 | Confirmed embedded fixture logic. Withdrawn patches and moved adapters outside production code. |
| 357-1,3,4 | Confirmed global default and randomness changes. Withdrawn patches at lines 16, 7–9 and 9 respectively. Restored released behaviour. |
| 372-4, 373-6 | Confirmed threshold and resume changes. Withdrawn patches at lines 8–17 and 16 respectively. Restored released behaviour. |
| 324, 335, 349, 353, 361, 362, 373 | Confirmed limited application coverage. Corrected all seven scope descriptions. `REPORT-2.md:60–98`. |
| 379 seat map | Confirmed the released 65-seat map. `fix/recount.txt:16`. Corrected phase 2. |
| 331 budget, 202 iterations, 350 colour | Confirmed from `pb_voting_basic.py:174`, `opinion_dynamics_chatgpt.py:381` and HTML line 3219 respectively. Recorded or relabelled each. |
| 363 and 379 environment records | Confirmed existing installed versions through local package metadata. Updated both inventories. |

## Final consistency checks

| Check | Result |
|---|---:|
| Ledger rows matching unit status and evidence | 454/454 |
| Unit totals and kind counts matching STATUS.tsv | 50/50 |
| First and second report unit counts matching | 50/50 each |
| Third report and evidence live rows matching | 40/40 each |
| Ordered patches applied successfully | 357/357 |
| Distinct patch targets matching patched files | 245/245 |
| Corrected patches failing reversed and passing reapplied | 12/12 |
| `check.sh` exit 0 | 50/50 |
| `live.sh` exit 0 | 39 |
| P-GOV-363 `live.sh` exit 75 | 1, expected |
| Units without `live.sh` | 10 |

The commands, individual exits, failed attempts and retry conditions are in VERIFY.txt. The complete exit history is in scripts.tsv.

Important limits:

- The initial 200 reversal retried indefinitely. I stopped it and bounded the synthetic request test.
- Several replay attempts failed or timed out before correction. Units 357, 363 and 381 required bounded event-loop polling in the offline validation environment.
- Units 355 and 373 used synthetic embedding vectors to avoid model inference.
- Units 196, 339, 352 and 357 preserve historical replay inputs in their adapters. Their successful replays do not verify the restored treatments.
- The 327 reversals remove required fixture modules. The 333 preset reversal removes the added configuration. Reapplied checks exercise the resulting configurations.
- `git diff --check` flags empty final TSV fields and whitespace within unified patches. I preserved the ledger format and patch context.

## What I did not do

- No new experiments, model calls, network access, downloads, installations or pip commands.
- No changes to original sources, the independent check, protected launcher files or historical Pathfinder run records.
- No Unity execution. P-GOV-376 remains blocked for runtime verification.
- No full historical study replication or exhaustive reversal testing of every fixed finding.
- Sensitive-data remediation was outside the study.
- No staging, commit or push. The corrections remain local for owner review.
