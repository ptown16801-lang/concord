# Independent check of round 9 (the papers' code made to run), 2026-12-18

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: `rounds/round-9-code-reconstruction/` at commit `49ff5e4`. All paths below are relative to that folder unless they start with `sources/` or `rounds/`.

The review used separate readers and a coordinating reviewer.

## Verdict: REVISE

Round 9's bookkeeping is sound and its scripts are repeatable. Its gap reports (what differs between each paper and its code) mostly hold. But the headline result, "305 gaps fixed", cannot be relied on as it reads. "Fixed" covers very different things, several "fixed" patches are wrong, several "blocked" and "not a defect" labels give reasons the files contradict, and the summary reports say more than the evidence shows. Nothing was found that looks invented or falsified. It is not a REJECT because the underlying work is real and the problems can be corrected by relabelling and by fixing a known list of patches.

What can be relied on today:
- The 50 gap reports in `units/` as a list of paper-versus-code differences (see Coverage for how many rows were checked).
- That every unit's check script and saved-answer replay runs again and gives the same exit code.
- That each `patched/` folder is exactly `original/` plus the unit's patch files.

What cannot be relied on without rework:
- The counts "305 fixed / 26 not a defect / 123 blocked" as a measure of defects repaired in the papers' code.
- Any `patched/` tree as "the paper's code, corrected". Some patches change the authors' experiment, and some are wrong.
- Any outcome figure from the run 3 "live answers" or from the Pathfinder tests as evidence about the papers.

## What holds (checked by rerunning or recounting)

- **Counts agree everywhere.** `phase3-loop/GAPS.tsv` has 454 rows: 305 fixed, 26 not a defect, 123 blocked. The per-unit sums in `phase3-loop/STATUS.tsv` and the 50 `RESULT.md` tables give the same numbers, unit by unit. 383 patch files; 487 saved answers. (Coordinator recount; reviewer X recounted independently, `reviewers/X.md` lines 11-33.)
- **All 50 `check.sh` scripts rerun offline and exit 0** (`reruns/check.tsv`, logs `reruns/check-NNN.log`). Run with no network and a 3 GB memory cap.
- **All 40 `live.sh` replays rerun offline:** 39 exit 0, P-GOV-363 exits 75 (the "answer limit reached" code round 9 reports). 10 units have no `live.sh`, as `REPORT-3.md` line 169 says (`reruns/live.tsv`).
- **All 383 patches apply in `ORDER.txt` order to `original/` and reproduce `patched/`** in all 49 units that have patches. No code file in any `patched/` tree differs from `original/` without a patch naming it, except new files round 9 says it added (`live_run.py` drivers, run output, and two downloaded libraries in P-GOV-270) (`reruns/patch-replay.tsv`).
- **Reruns are deterministic.** The only content change in tracked files after my reruns was timestamps and appended log lines (`reruns/tracked-files-changed-by-rerun.diff`).
- **Gap rows mostly hold.** Reviewers judged 353 gap rows in 48 units against the paper and the code: 309 hold, 33 hold in part, 5 are wrong, 6 not checked. Four of the five "wrong" rows are bugs in code round 9 wrote itself, listed as gaps (F1). I confirmed a sample (F-numbers below and P-GOV-354 gaps 2, 4, 5 against the data: 5,712 comment rows with 2,856 distinct ids; 2,151 posts without author; no per-token division at `analysis_openclaw.py` lines 35-43).
- **Answers are labelled honestly.** Every saved answer says `Codex gpt-6.3-astra`, `medium`; no file claims a paper's model produced it. `REPORT-3.md` line 18 says so plainly.

## Findings

Severity: HIGH = a reported result is wrong or cannot be relied on. MEDIUM = overstated, untested or partly wrong. LOW = wording, counts, tidiness.

### F1. HIGH. "305 fixed" mixes five different things, and the totals do not separate them
`phase3-loop/REPORT-3.md` line 14 ("Cumulative gaps fixed | 305"); `GAPS.tsv`; `STATUS.tsv`.
- **Code round 9 wrote itself.** 15 units are "code printed in the paper" (`rounds/round-8-code-against-concord/inputs/PROJECTS.csv`). Their `original/` is one Markdown excerpt. 34 of the 305 fixed gaps are in these units. Example: `phase3-loop/P-GOV-348/patches/1.patch` lines 1-12 create a new six-line function and assert it on a fixture written in the same file; gap 1 is then "fixed". Each `RESULT.md` says so in its header (for example `P-GOV-348/RESULT.md` line 2, "Fixed means the named mechanism on the fixture only"), but the totals and `REPORT-3.md` do not.
- **Bugs in round 9's own code or test set-up, counted as gaps fixed.** Of the 22 "new gaps patched" in run 3 (`GAPS.tsv` rows with origin `third`), I read all 22 evidence texts: 2 concern a mechanism in the authors' code (333-12, 338-9), 2 concern the authors' error handling reached only by the replay client (333-11, 363-20), 4 are bugs in round 9's own reconstruction (332-5, 352-7, 358-6, 371-5), and 14 are replay or seeding changes so round 9's own harness can run (for example 363-19 adds a seed variable that exists nowhere in the authors' code). `REPORT-3.md` line 82 heads a table of these "genuine defects"; four of its six entries are round 9's own code.
- **Functions nobody calls.** P-GOV-340 gap 4: `patched/src/main.py` line 44 defines `score()`; nothing calls it (`GAPS.tsv` line 194, "fixed"). P-GOV-338 gap 3 patches `get_target_gossips_info`, which has no caller in `original/` (`GAPS.tsv` line 177). P-GOV-329 gap 7 and P-GOV-379 gap 3 likewise (reviewer only: `reviewers/U2.md` line 304, `reviewers/U3.md` line 76).
- **Printed diagnostics.** P-GOV-354 gaps 2 and 5 are "fixed" by lines appended after the analysis that print an alternative number (`P-GOV-354/patches/2.patch`, `5.patch`); the figures and scores the script produces are unchanged.
- **Edits to the authors' tests.** Patches change the projects' own test files in at least 7 units (my grep of patch headers: 270, 333, 344, 349, 357, 362, 372; reviewer X also counts 325). `P-GOV-344/patches/18.patch` lines 7-8 change `assert trust_after_action > 0.8` to `== 0.4 + 0.2 + 0.2`. `P-GOV-333/patches/8.patch` replaces the body of `test_vicuna`. P-GOV-349's legacy tests go from 63 to 139 passing through patches 9-12, which touch only test files (`reviewers/X.md` lines 75-83).
Why it matters: a reader takes "305 fixed" to mean 305 defects in the papers' code repaired and shown by a run. The real number of those is much smaller and is not stated anywhere.

### F2. HIGH. Some "fixed" patches are wrong
- **P-GOV-203 gap 203-3 (voucher schedule).** The paper runs months 0-11 with the voucher policy in months 4-6 (pdftotext of `study source` (historical locator `GPLab_...pdf`), lines 426 and 483). The authors' own commented-out settings use keys "4", "5", "6" (`P-GOV-203/original/config/config_exp1.yaml` lines 80-82). `P-GOV-203/patches/203-3.patch` lines 9-11 insert keys "3", "4", "5". The patched treatment starts one month early. `GAPS.tsv` line 55 says fixed.
- **P-GOV-200 gap 4 (retry limit).** `P-GOV-200/patched/run_API.py` lines 41-43: the loop raises `TimeoutError` at the fourth pass before it tests whether the third request succeeded, so a good third reply is thrown away. `GAPS.tsv` line 43 says fixed.
- **P-GOV-352 gap 6.** `P-GOV-352/patches/6.patch` lines 8-11 rewrite the example printed in the paper (prices 40 and 55 become 70 and 77.5; round profit 1600 becomes 1450), and line 27 then asserts the new number is "in paper", where "paper" is the file just edited. The check proves nothing.
- **P-GOV-333 gap 1.** The gap report proposed "Preserve original arm. Add a matched none arm" (`units/P-GOV-333.md` line 16). `P-GOV-333/patches/1.patch` lines 7-8 and 13-15 instead overwrite the authors' no-communication setting and system prompt in place. Anyone using `patched/` for that experiment gets a different experiment from the authors'.
- **P-GOV-327 gap 1.** The paper gives the real sample counts; `P-GOV-327/patches/1.patch` lines 7-8 and 18-21 fill the five experiment templates with `2`, `"fixture"` and a fixture data path. The configs parse, but they are no longer the study's.
- **P-GOV-339 gap 7.** `P-GOV-339/patches/7.patch` lines 8 and 11 change the instruction given to the model from "more than 50%" to "at least 50%". The paper's own prose says "more than 50%" (reviewer only for the paper line: `reviewers/U5.md` line 129).
- **P-GOV-193 gap 193-1 (side effect).** The patch's second hunk breaks an unrelated function: `P-GOV-193/patched/Data.py` lines 99-107 now assert a 4,039-node graph on a 34-node toy graph and use `n` after its definition was removed. The function is unused, so no check noticed.
- Reviewer only, not re-checked by me: 196-3 and 196-4 (`reviewers/U4.md` lines 67-68), 203-10 (the paper's five runs reorder prompt modules, pdftotext line 768; round 9 varied seeds; `reviewers/U1.md` line 261), 333 gap 2 off-by-one (`reviewers/U1.md` line 189), 337 patch 5 (`reviewers/U6.md` line 62), 362 patch 5 (`reviewers/U6.md` line 120).

### F3. HIGH. Several "blocked" and "not a defect" labels give reasons the files contradict
- **Pathfinder fixture incompatibility.** The released test passed two extra arguments to a constructor that accepts none. The resulting type error occurs before any model choice can repair it. Check the adapted fixture separately from model availability.
- **P-GOV-342 gap 4** says "Historical fallback records cannot be recovered" (`GAPS.tsv` line 205). The released result files contain the text "Fallback vote due to parse failure." 253 times (`P-GOV-342/original/nomiclaw/nomiclaw_heterogeneous/`, counted by grep).
- **P-GOV-366 gap 8** is "not a defect" because the release "explicitly" has nine metrics (`GAPS.tsv` line 355). The paper says eleven (`study source` (historical locator `ARXIV-2606.08367.html`) line 1170). The check asserts the release's nine (`P-GOV-366/check.py` line 24). The gap stands.
- **P-GOV-363 gap 5** is blocked for a "missing full historical condition manifest" (`GAPS.tsv` line 329). The eight population settings are in the authors' code (`P-GOV-363/original/simulation/persona/cognition/leaders.py` lines 83-91).
- Reviewer only: 196-2 and 196-4 (inputs printed in the paper, `reviewers/U4.md` lines 52-53), 367-4 and 367-6 (`reviewers/U4.md` lines 124-125), 373-5 and 373-9, 379-9, 379-12, 344-6 (`reviewers/U3.md` lines 71-72, 202-203, 329), 333 gap 4 (`reviewers/U1.md` line 190).

### F4. MEDIUM. "Blocked" does not mean untouched: 76 blocked gaps have a patch applied in `patched/`, and some of those patches do harm
`GAPS.tsv`: 76 rows with status blocked and a patch file (my count).
- **P-GOV-376 gap 376-1.** `patches/376-1.patch` lines 7-8 set `matchingColourPoints` from 2 to 1 to fix the bike pot. The same value pays riders (`original/.../Assets/Scripts/Core/GameController.Setup.cs` line 198; `Assets/Scripts/Loot/CollectibleBox.cs` line 102), so the matching-colour bonus the paper describes is gone. `P-GOV-376/check.py` line 13 asserts the new value. The unit report's own proposal was to keep rider awards (`units/P-GOV-376.md`, row 376-1).
- **P-GOV-349 gap 2.** `patches/2.patch` lines 7-15 make a guilty verdict raise an error unless its amounts equal a number stored in the law. The shipped laws are text, and `INITIAL_LAW_CODES = {}` (`original/.../config.py` line 50).
- Reviewer only: 193-5 and 193-12, 344 patch 10, 342 gap 3 (`reviewers/U2.md` lines 203-204, `reviewers/U3.md` line 330, `reviewers/U5.md` line 413).

### F5. MEDIUM. The checks pass, but many cannot fail for the reason they claim
- No unit has a saved log of its new check failing on the unpatched code.
- I tested this directly: copy a unit to scratch, take one patch out, rerun `check.sh`, `second.sh` and `live.sh` (`reruns/mutation.sh`, controls in `mutation-control.tsv` and `mutation-live.tsv`, results in `mutation-summary.tsv`). In 35 units, of 185 patches for "fixed" gaps: 116 were noticed by a script, 33 were not noticed by any of the three, 36 could not be taken out alone. So most checks do react to their patch being present.
- But reacting to a patch is not testing behaviour. Examples confirmed by reading: P-GOV-376 `check.py` is a text search of the C# source (line 13 and the rest; Unity never ran); P-GOV-352 asserts text it wrote (F2); P-GOV-337 gap 1 asserts `update.await_count==3` (`P-GOV-337/test.py` lines 16-17), which the original code also satisfies (`original/.../point_intercept.py` lines 44-55 update each of three sampled agents); P-GOV-348's checks are asserts on its own toy functions. Reviewer only: 363, 193, 329 gap 6, 356 gap 3 (`reviewers/U2.md` lines 53, 206, 305; `reviewers/U6.md` line 183).
- The 33 unnoticed include P-GOV-333 patches 5, 8, 11, 12; P-GOV-203 patches 13-15, 17; P-GOV-344 patches 11-18; P-GOV-349 patches 9-12; P-GOV-270 patches 8, 10, 12. Some of these are test-file edits that a different script (the project's own test suite) would exercise; I did not rerun those suites.

### F6. MEDIUM. Many patches turn "carry on" into "stop the whole run", and this is called a fix
Confirmed: P-GOV-363 `patches/10.patch` lines 8-10 (no valid votes now raises); P-GOV-349 gap 2 (F4); P-GOV-200 gap 4 (F2). Reviewer only: 329 patch 3, 367 patch 9, 331 patches 5-6, 196-5, 339 patch 1, 379-13, 338 patch 8, 340 patch 3 (`reviewers/U2.md` line 306; `reviewers/U4.md` lines 70, 137, 357; `reviewers/U5.md` line 130; `reviewers/U3.md` line 75; `reviewers/U1.md` line 324). With a real model that sometimes answers oddly, these would end long runs. No run tested that.

### F7. MEDIUM. Some patches change the authors' experiment or put test-only code into it
- `P-GOV-270/patches/270-10.patch` lines 42-45 change the experiment's defaults from 1000 complaints / 30 s to 5 / 3 s inside `patched/`, counted "fixed" (`GAPS.tsv` line 80).
- `P-GOV-325/patches/9.patch` lines 6-13 add code to the authors' `machine.py` that detects the mock test objects and substitutes made-up identical ballots, so the authors' own test passes.
- Reviewer only: 343 patch 9 puts a fixed-answer fake model in the authors' `main.py`; 339 gaps 8-9; 357 patches 1, 3, 4; 372-4; 373-6 (`reviewers/U3.md` lines 391, 520, 204; `reviewers/U5.md` lines 131, 537).

### F8. MEDIUM. The summary reports say more than the evidence shows
- **"Independently reran"** (`phase3-loop/REPORT-2.md` line 10; `REPORT-3.md` lines 5, 20, 152; `phase2-group1/REPORT.md` line 11): the reruns were by the same model that wrote the work. The live rerun logs hold a command, a replay count and an exit code.
- **Outcome comparisons** (`REPORT-3.md` lines 106-114, for example "Harvest increased from 25 to 49 tons"): both numbers come from answer sources round 9 chose (a stand-in that always says the same thing, then Codex's own answers), at reduced settings. They say nothing about the mechanism or the paper. `REPORT-3.md` line 116 has a caveat; the unit table does not.
- **P-GOV-339 "scored 5.7, passing simple majority and failing two thirds"** (`REPORT-3.md` lines 53 and 112; `P-GOV-339/live.tsv` line 1): no committed run output contains 5.7 or a two-thirds run (`git grep` at `49ff5e4`).
- **"End to end: yes"** (29 units in `STATUS.tsv`) means the reduced workflow completed with the model replaced by fixed strings or Codex-written answers. Reviewers found the wording stronger than the run in 335, 361, 353, 349 (no lawsuit ever reached), 362 (only the command-line shell ran), 373, 324 (`reviewers/U4.md` lines 193-194, 304, 465; `reviewers/U1.md` lines 389, 508; `reviewers/U6.md` line 122; `reviewers/U3.md` line 206). Reviewer only.
- **Run 3 was not blind.** The brief asked that whoever answers has not read the parser (`phase3-loop/MSG-run3.md` line 6). `REPORT-3.md` line 168 admits this was not done. The same model wrote the code, the prompts for printed units and the answers.

### F9. MEDIUM. Pathfinder substitute run: counts are right, meaning is narrow
`pathfinder-substitute/`. Recount of the logs gives 25 pass, 11 fail, as reported. The model was SmolLM2-135M-Instruct on CPU, stated clearly. But: the test fixture had to be replaced to run at all (F3); the "36 runs" are 6 tests on 2 versions of the library (the original and patched trees are identical for 379, differ only in an unused file for 363 and only in a rewritten test for 333); two of the four passing tests assert nothing or accept either answer. The passes show that the library's generic generate/select path works with a small substitute model. They show nothing about the papers' code with the papers' model. (`reviewers/X.md` lines 206-273; I confirmed the fixture error and the log line counts, not each test body.)

### F10. MEDIUM. Phase 2 summary is stale in two places
- `phase2-group1/REPORT.md` lines 110 and 115 still show P-GOV-326's first expectations as met. `phase2-group1/P-GOV-326/expected.md` lines 6-7 mark them "Superseded", and `RESULT.md` line 27 says "The patch still counts the remaining valid ballot", which the revised expectation excludes.
- `phase2-group1/REPORT.md` line 62 reports "65 with frozen map" as a restored result for P-GOV-379. The patch returns the seat numbers it is handed (`phase2-group1/P-GOV-379/patch.diff` lines 15-16), and the release already stores that 65-seat map (reviewer only for the release file: `reviewers/X.md` lines 173-176).

### F11. LOW. Gaps round 9 missed
- P-GOV-353: the paper's stability score is `max(0, ...)`; the printed function has no floor (`phase3-loop/P-GOV-353/original/GOV-353.md` lines 189-198). Phase 3 marks the scoring gap fixed without mentioning it (no hit for "max(0" or "floor" in the unit's phase 3 files); phase 2 had noticed it (`phase2-group1/REPORT.md` line 48).
- Reviewer only: P-GOV-331 prompt says 50,000 CHF where the paper says 60,000 (`reviewers/U4.md` line 358); P-GOV-202 `N_splits = 7` against the figure's 10 iterations (`P-GOV-202/patched/opinion_dynamics_chatgpt.py` line 381, confirmed; paper side reviewer only); P-GOV-350 gap 3 is an artifact of the Markdown copy losing colour (`reviewers/U6.md` line 349).

### F12. LOW. Process and records
- A historical credential-handling finding requires separate private review. No value or retrieval directions are included here.
- A P-GOV-330 run wrote outside the job folder: `the temporary run directory` exists, dated 2026-12-17 20:36. Disclosed in `REPORT-2.md` line 293.
- P-GOV-340 data came from a "latest" release link (`P-GOV-340/INSTALL-LOG.txt` lines 52-57), so it is today's data, not the paper's snapshot.
- The Pathfinder job added packages to the P-GOV-363 and 379 environments without updating `INSTALLED.txt` (reviewer only: `reviewers/X.md` lines 265-266).
- `REPORT.md` (phase 1) still says 309 gaps; the unit files hold 345 (`reviewers/X.md` lines 113-114; my count of the unit tables is 345).
- Earlier dependency requests overstated the need for a specific model. Distinguish constructor incompatibility from unavailable model behavior.
- Downloads beyond PyPI (for example GitLab archives in `P-GOV-270/INSTALL-LOG.txt` lines 1-9) were inside the widened permission in `phase3-loop/PERMISSION-UPDATE.md`. No breach found.

## What a revision should do (for the owner to decide; this check decides nothing)
1. Split the "fixed" count by kind: authors' code repaired and shown by a behaviour test; authors' tests edited; unused helper or printed diagnostic; round 9's own reconstruction; round 9's own harness.
2. Correct or withdraw the wrong patches in F2 and the harmful "blocked" patches in F4.
3. Correct the labels in F3 (start with the three Pathfinder gaps and the dependency notes).
4. Reword the reports per F8-F10.
5. Have a different model than the author do any "independent" rerun in future.

## Coverage: what was checked

- **By rerunning (coordinator):** all 50 `check.sh`; all 40 `live.sh`; replay of all 383 patches against `original/`; comparison of every `patched/` tree with `original/` for unrecorded changes; a take-one-patch-out test on 250 patches in 35 units (not 357, whose environment points at the real tree; not the 9 largest units 193, 324, 325, 329, 330, 337, 340, 366, 379; not 354, 372, 338, 339 and most of 200, stopped for time; 381 has no patches).
- **By recount (coordinator and reviewer X):** `GAPS.tsv`, `STATUS.tsv`, all 50 `RESULT.md` tables, patch files, answer counts, Pathfinder pass/fail lines.
- **By reading against paper and code (six reviewers):** 48 of the 50 units, 353 gap rows judged; every patch in those units read and replayed in a scratch copy; check scripts, saved logs and live answer files read. Depth varies by unit and is listed in each reviewer's coverage block.
- **By reading (coordinator):** the other two units in part: P-GOV-348 (gap 1, all patches, the check) and P-GOV-354 (gaps 2, 4, 5 against data, code and paper; patches 2, 5, 7).
- **Reviewer X:** the three summary reports in full, 19 headline claims followed to their logs, all 8 phase 2 experiments (expected, patch, test, both logs, paper passage), and the Pathfinder folder.
- **Confirmed by the coordinator against the files:** every item in F1-F12 not marked "reviewer only" (about 45 separate checks; commands were grep, sed, git show, pdftotext and the rerun scripts in `reruns/`).

## What was not checked

- No paper result was reproduced, and no real model was run. This check says nothing about whether the papers' findings hold.
- Gap rows: 6 rows the reviewers marked not checked; P-GOV-348 gaps 2-4 and P-GOV-354 gaps 1, 3, 6, 7 only skimmed. For most rows the paper passage was read by one reviewer only.
- Findings marked "reviewer only" were not re-checked by the coordinator. Reviewers' LOW findings (about 100) were not re-checked and are not listed here; they are in `reviewers/`.
- The projects' own test suites (for example P-GOV-349 legacy tests, P-GOV-357's 968 tests, P-GOV-372's 80) were not rerun; their reported numbers were read from saved logs by reviewer X only.
- `second.sh` was run only inside the take-one-patch-out test (35 units), not as a clean rerun of all 50.
- Unit environments (`venv/`), `pip-cache/`, downloaded datasets and model caches were not inspected. `PACKAGES.md` and `EVIDENCE.md` (run 1) were not read. Install logs were only sampled.
- Whether `expected.md` files were really written before the runs cannot be shown from the files.
- The content of the 487 Codex-written answers was read in full only in some units (reviewers' coverage blocks say which).
- P-GOV-376 (Unity) and the R analysis in P-GOV-324 were not executed beyond their own check scripts.
- Round 8 and whether round 9's findings should change round 8's conclusions.

## How this check was run

- Reviewers were read-only and ran no unit code. After the run, `git status` shows no change in the repository outside `check-2026-12-18/`.
- My reruns appended lines to 46 tracked log files and created 16 new log files under `phase3-loop/*/runs/`. I saved the diff (`reruns/tracked-files-changed-by-rerun.diff`), moved the 16 new files to `reruns/new-run-logs/`, and restored the 46 files to the commit, so round 9's results are unchanged. Reruns also left new output inside git-ignored folders (`patched/` run output, `runs/home/`).
- The first version of the take-one-patch-out test was wrong for `live.sh` (the scratch copy lacked a shared script, so every replay failed). A control run caught it; the `live.sh` column of `reruns/mutation.tsv` is void and `mutation-live.tsv` replaces it.

This report is research. It decides nothing; the owner accepts or returns it.

---

## Corrections after the independent recheck by Codex, 2026-12-18

The [independent recheck](../../independent-recheck-2026-12-18/REPORT.md) identified errors in the review. The technical corrections follow.

1. **F8, the P-GOV-339 "5.7" claim, was wrong.** I wrote that no committed run output contains 5.7 or a two-thirds run. The committed file `phase3-loop/P-GOV-339/runs/live/results/policon_logs/2/development/simple_majority/gpt-fixture.json` holds party scores 6 and 5, weights 0.7 and 0.3, and `voting_result` 5.699999999999999, with simple majority passed and two thirds failed. My text search for "5.7" could not find a long decimal, and I accepted reviewer X's finding over reviewer U5's contrary evidence (`reviewers/U5.md:123`). The first fix pass then removed the true claim. It is restored in the round 9 files (`live.tsv`, `STATUS.tsv`, `REPORT-3.md`, `EVIDENCE-3.md`, `RESULT.md` for P-GOV-339).
2. **F5, the take-one-patch-out numbers, overstated.** I reported 116 noticed, 33 not noticed and 36 not isolatable of 185 fixed-gap patches. Codex's recount is 113, 22, 14 incomplete comparisons and 36; my own stricter recount gives 109, 19, 14 and 35. About 14 of my "not noticed" results were incomplete comparisons, not evidence that no script notices. Use "roughly 110 noticed, 20 not noticed, 14 incomplete, 35 not isolatable".
3. **I left a real reviewer finding out of the final report.** Reviewer U2 (`reviewers/U2.md:104`) found that P-GOV-270 gap 270-7 adds a `duration` field that the library overwrites, so it is not a defect. Reviewer U1 (`reviewers/U1.md:61`) found a seed check that only checks printed text. Both are in the reviewer files and are not in this report's findings.
4. **Rerun evidence was described loosely.** The archived first-fix rerun script (`fix-check/reruns/rerun.sh`) points at a folder that no longer exists after I moved it. My first rerun also changed a compiled Java file (`P-GOV-044/runs/classes/NormSim.class`, restored from git), not only timestamps and log lines as I wrote.
