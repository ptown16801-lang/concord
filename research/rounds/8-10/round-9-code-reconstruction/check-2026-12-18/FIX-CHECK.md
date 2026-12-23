# Check of the round 9 fix, 2026-12-18

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

The first correction followed a review that requested changes. It ran offline in a 2 GB group and exited successfully. See the [pass report](../fix-2026-12-18/REPORT.md).

The review used separate readers and a coordinating reviewer.

Paths are relative to `rounds/round-9-code-reconstruction/` unless they start with `fix-check/`.

## Result: the fix holds as far as it goes; nine items are still open

The fix did what the check asked on the main points and made nothing worse in the code. It is not complete: one record-keeping problem (O1) and eight smaller items remain. None of them changes the new totals by more than a few rows.

New ledger (`phase3-loop/GAPS.tsv`, recounted by me and by reviewer C): 291 fixed, 28 not a defect, 135 blocked (was 305 / 26 / 123). The 291 fixed split by the new `kind` column:

| kind | rows | meaning |
|---|---:|---|
| authors-code-behaviour | 132 | change to the authors' code that a check shows by behaviour |
| authors-code-unverified | 73 | change to the authors' code with no behaviour check |
| authors-test-edit | 13 | the project's own tests or fixtures were changed |
| reconstruction | 32 | code round 9 wrote for a paper that only prints code |
| harness | 41 | round 9's own stand-in, replay or reduced settings |

So the number that answers "how many defects in the papers' code were repaired and shown" is at most 132, not 305, and by the sampling below a few fewer.

## What I verified

- The review found no changes to unrelated units. Private operational details are excluded.
- **Reruns, plainly, with my own scripts (no stubs, no switches, no network):** all 50 `check.sh` exit 0; 39 `live.sh` exit 0; P-GOV-363 exits 75 as before; 10 units have no `live.sh` (`fix-check/reruns/check.tsv`, `live.tsv`). This matters because Codex's own verification used a stub for 355 and 373 and switches for 327, 333, 357, 363, 381; the plain runs pass too.
- **Patch replay:** all 357 patches left in the `ORDER.txt` files apply to `original/` and reproduce `patched/`; no unrecorded code change (`fix-check/reruns/patch-replay.tsv`). The 26 withdrawn patches are kept byte-identical under `patches/not-applied/`.
- **Ledger:** same 454 rows in the same order; 18 status changes, all listed in `../fix-2026-12-18/REPORT.md` and each one traceable to a finding; `GAPS.tsv`, `STATUS.tsv` and the 50 `RESULT.md` tables agree (reviewer C, 0 mismatches).
- **Wrong patches from finding F2, each read by me:** 203-3 now uses months 4, 5, 6 with the authors' wording (`phase3-loop/P-GOV-203/patches/203-3.patch` lines 8-10); 200-4 tests success before it gives up (`P-GOV-200/patched/run_API.py` lines 41-43); 352-6 withdrawn and the printed example is byte-identical to the original again; 333-1 leaves the authors' preset untouched and adds `fish_perturbation_matched_none.yaml`; 376-1 now changes only the bike pot (`P-GOV-376/patches/376-1.patch`, one line) and the check expects riders 2 and 1, pot 1.
- **F3.** Three Pathfinder gaps were reclassified to distinguish fixture incompatibility from unavailable model behavior. Two additional labels were corrected.
- **`kind` column:** reviewer C read the patch and check for 59 fixed rows in 34 units: 2 over-claims (193-7, 344-2), 1 under-claim. Reviewer B found 2 more doubtful rows in its units (363-17, 373-3); reviewer A 1 (333-1). No row labelled behaviour is one my earlier take-one-fix-out test found unnoticed.
- **Reports:** "independent" is gone from the phase 3 and phase 2 reports for same-model reruns; every outcome comparison row carries "Reduced run with supplied answers only. No study inference."; the unsupported P-GOV-339 "5.7" claim is removed; phase 1 `REPORT.md` now says 345 gaps and its per-unit and per-class counts recount correctly (reviewer C).
- **Before-and-after logs:** 12 exist (`phase3-loop/P-GOV-*/runs/fix-*.log`). Reviewers judged 7 to be real behaviour tests (203-3, 200-4, 333-2, 270-10, 325-9, 344-3 in part, 376-1 as a static probe) and 5 to fail only because the reversed patch removes a file (327 x3, 333-1, 193-1). Reviewer only.

## Still open

Severity as before: HIGH = a record is wrong or cannot be relied on; MEDIUM = overstated, untested or partly wrong; LOW = wording, tidiness.

- **O1. HIGH. True records were deleted while rewording.** The brief asked only to remove the Llama 2 requests. In the dependency notes and the per-unit the dependency notes files the whole needs paragraph was replaced for P-GOV-196, 363, 367, 373 and 379, removing true statements such as "All API calls simulated" and "Constant vectors cannot establish retrieval quality" (367), the unverified `randomname` package note (363, 379) and the original model named for 196 (the dependency notes, read by me). In `phase3-loop/EVIDENCE.md` the package lists for 367, 373 and 379 under "PyPI environments" were overwritten with gap text (reviewer only: `fix-check/reviewers/C.md` line 11). Nothing is lost (git has the old text, each unit's `INSTALLED.txt` has the packages), but the summaries are now wrong and the fix report does not mention it.
- **O2. MEDIUM. P-GOV-342 gap 4 is still "fixed / authors-code-behaviour".** The released results contain the fallback marker 253 times in the heterogeneous files and 198 more in the homogeneous ones (my grep). The published results were produced with random fallback votes; the patch replaces that with dropping the round. That is a change to released behaviour on an open question, not a repair. Should be blocked.
- **O3. MEDIUM. P-GOV-344 gap 3 changes the authors' output format.** `P-GOV-344/patches/3.patch` lines 4-5 and 15-16 replace the date string with a date object, so every logged violation now prints a full timestamp. Not mentioned in the fix report; the check asserts the new format.
- **O4. MEDIUM. A few `kind` labels are too generous.** 344-2 (no caller passes the checker since 344-1 was withdrawn; `crew_builder.py` line 19 only defines the argument), 193-7, 363-17, 373-3, 333-1 (now only adds a file). Moving these gives 127 rather than 132 behaviour-shown fixes. 193-7, 363-17 and 373-3 are reviewer only.
- **O5. MEDIUM. Blocked gaps still carry patches that change the authors' defaults.** 66 blocked rows keep a patch. Most are isolated reconstructions. Four edit released settings on unresolved questions: 203-1 (sample size 10 to 500), 203-2 (model index list cut to one), 193-3, 325-6 (`P-GOV-203/patches/203-1.patch` line 8 and `203-2.patch` lines 9-10 read by me; the other two reviewer only).
- **O6. MEDIUM. Two saved-answer replays rewrite the prompt before the lookup.** `P-GOV-339/agent3.py` lines 16-19 turn the restored "more than 50%" back into "at least 50%" in memory; `P-GOV-196/third.py` lines 6-9 re-insert one space. Disclosed in the fix report's limits, but each unit's "Live-answer run" paragraph and `live.tsv` still say the run completes. Those two replays (and 352, 357) do not test the corrected code.
- **O7. LOW. Stubs and switches now sit in unit scripts.** `P-GOV-355/live.sh` line 9 and `P-GOV-373/live.sh` line 9 accept a `FIX_STUBS` path; `phase3-loop/live.py` accepts `R9_THREAD_LOCKS` and `R9_OFFLINE_SELECTOR`; `P-GOV-381/check.py` reads the latter. All are off unless set, and my plain reruns pass without them.
- **O8. LOW. P-GOV-200 gap 4 still changes more than the bug:** three tries, a 15-second limit and an immediate stop at the hourly limit replace the authors' long waits (reviewer only: `fix-check/reviewers/A.md` finding 6).
- **O9. LOW. Leftovers.** `phase3-loop/REPORT.md` still says working repairs "across all 50 units" (five units have none); `EVIDENCE-2.md` still gives the old Pathfinder reason for 333; three small true limitations were dropped from `EVIDENCE-3.md` (335, 353, 361); "not a defect" now includes three rows that were round 9's own withdrawn patches (357-10, 372-8, 372-11), where "withdrawn" would be truer; the fix report cites `GAPS.tsv:226` where it means line 235; the conftest line cited for 333 is 40, not 42; 30 `RESULT.md` files renamed a heading that the old audit scripts look for (they were not run). All reviewer only.

## Not checked

- No paper result was reproduced and no real model was run, as before.
- `second.sh` and the projects' own test suites were not rerun on the fixed tree.
- My take-one-fix-out test was not repeated on the fixed tree.
- Run output files under `runs/` other than the 12 `fix-*.log` files were not read.
- Items marked "reviewer only" were not re-checked by me. The reviewers' LOW findings not listed here are in `fix-check/reviewers/`.
- Reviewer A's and B's first minutes overlapped with my reruns, which briefly appended lines to tracked log files; I removed those lines and confirmed the tree was byte-identical to Codex's result before the reviewers finished (both noted the change and re-read).

## For the owner to decide

1. Whether to send Codex a short second pass for O1 to O9 (each is a small edit; no experiment needed).

This is research. It decides nothing.

---

# Second pass, checked 2026-12-18

The second correction ran offline in a 2 GB group and exited successfully. See the [second pass report](../fix-2026-12-18/REPORT-2.md).

This pass was checked by the coordinator alone (no reviewers): I read every changed line of the diff (long table rows cut at about 350 characters), compared the ledger old-to-new by script, and reran everything.

## Result: the nine open items are closed, with two small exceptions noted below

New ledger (`phase3-loop/GAPS.tsv`, my recount): **289 fixed, 28 not a defect, 137 blocked.** Fixed by kind: 121 shown by a behaviour check on the authors' code, 81 authors' code not shown by a check, 13 test edits, 32 reconstruction, 42 harness.

| Item | State after the second pass | How I know |
|---|---|---|
| O1 deleted records | Restored. The old true sentences are back in the five unit the dependency notes files and the two summaries; the Llama 2 requests stay removed; the three package lists are back under "PyPI environments". | `git diff` of the five unit files and `EVIDENCE.md`, read |
| O2 P-GOV-342 gap 4 | Now blocked. Patch withdrawn to `patches/not-applied/`. Evidence gives both counts (253 and 198) and says the data and the paper's exclusion sentence disagree. The check now asserts the released fallback behaviour. | `GAPS.tsv` row; `P-GOV-342/verify.py` lines 34-37 |
| O3 P-GOV-344 gap 3 | Corrected. The logged date stays a string; only the copy passed to the trust calculation gets a date object. New before-and-after log. | `P-GOV-344/patches/3.patch`; `runs/fix-3.log` (exit 1 reversed, 0 applied) |
| O4 `kind` labels | 344-2 now blocked; 333-1 now harness; eight more rows moved from behaviour to unverified (193-7, 193-11, 193-14, 337-4, 372-9, 372-10, 379-6, 379-7). Most remaining behaviour rows now cite the check line. | ledger comparison by script |
| O5 blocked patches that change defaults | 193-3 and 325-6 withdrawn. 203-1 (500 agents) and 203-2 kept with reasons. 65 blocked rows still carry a patch, each with a reason in its `RESULT.md`. | paper says 500 (pdftotext lines 466 and 590, read); 203-2 reason not re-checked |
| O6 replays that rewrite the prompt | Said plainly in each unit's live paragraph, `live.tsv`, `STATUS.tsv`, `REPORT-3.md` and `EVIDENCE-3.md` for 196, 339, 352, 357. | diff read |
| O7 switches | Listed once in `phase3-loop/REPORT-3.md` ("Optional validation settings"). | diff read |
| O8 P-GOV-200 gap 4 | The differences from the authors' retry policy are now written out in `P-GOV-200/RESULT.md`. No code change. | diff read |
| O9 leftovers | Corrected, except as below. | diff read |

Codex declined three points, and I agree with all three after checking: 363-17 keeps "behaviour" (there is a separate test, `P-GOV-363/fault.py`, that asserts ERROR where the original logs SUCCESS); 373-3 keeps "behaviour" (not re-checked by me beyond the cited lines); and the Pathfinder fixture line is 42, not 40 (`P-GOV-333/original/pathfinder/tests/conftest.py` line 42, my grep; the reviewer had the wrong file).

## What I verified on the second-pass tree

- The second pass had a bounded file scope. Additional remediation was outside the test.
- Independent plain reruns without substitutes or switches recorded 50 of 50 successful component checks, 39 successful live replays and exit 75 for the capped 363 run. Earlier timeouts for 357 and 363 and the omitted 373 run were environment-specific.
- All 354 patches left in the `ORDER.txt` files replay onto `original/` and reproduce `patched/`. The three newly withdrawn patches are kept under `patches/not-applied/`.
- Ledger: same 454 rows and order; 2 status changes (342-4, 344-2), 11 `kind` changes, 2 more patches withdrawn without a status change; all listed above.

## Still open after the second pass

- **Small.** "Not a defect" still holds three rows that were round 9's own withdrawn patches (357-10, 372-8, 372-11); the evidence text now says "Withdrawn round 9 change", the status word is unchanged because the ledger has only three statuses.
- **Small.** The old audit scripts (`audit2.py`, `printed2.py`) would break on the renamed heading; noted in `VERIFY.txt`, not repaired, not run.
- **By design.** Four replays (196, 339, 352, 357) run saved answers against old prompt text and do not test the corrected code. New answers would be needed to test it.
- **Unchanged limits.** 81 fixed rows have no behaviour check; 65 blocked rows carry a patch; no paper result is reproduced; no real model was run (the P-GOV-373 and 355 replays use the small local MiniLM embedding model already on disk); the projects' own test suites and `second.sh` were not rerun; my take-one-fix-out test was not repeated.
- A historical credential-handling finding remains unresolved. The sensitive value and its location are omitted. No remediation is assumed.

This is research. It decides nothing.

---

## Corrections after the independent recheck by Codex, 2026-12-18

See the matching section at the end of `REPORT.md` in this folder. For this file: line 34's endorsement that the first fix pass was right to remove the P-GOV-339 "5.7" claim was wrong (the committed result file holds 5.699999999999999 with simple majority passed and two thirds failed); the claim is restored. The take-one-fix-out figures quoted here carry the same overstatement as in `REPORT.md` finding F5.
