# Check of T4 batch 3 (twelve RUN PARTLY units) by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex's `RESULTS.md` for P-GOV-348, 349, 352, 353, 355, 357, 363, 365, 367, 373, 375, 379 and `REPORT-T4-3.md`, scored against the targets frozen at `bf1ae73`.

## What I checked
- **Frozen files unchanged:** `git diff bf1ae73` on every `TARGETS.md` and `PRD.md` is empty. No tracked file changed; new files are only the 12 units' `RESULTS.md` and `work/` folders and `REPORT-T4-3.md`.
- **Totals recounted from the unit tables:** original 4 MATCH, 8 MISS, 10 BLOCKED; patched 15 MATCH, 4 MISS, 3 BLOCKED. This agrees with the worker's summary.
- **Reruns:** P-GOV-363 (all four trees: original, patched, minus7, minus8) and P-GOV-379 (all four output files), from scratch copies, offline in a sealed network space with the 2 GB cap. Every output file was identical to Codex's saved output (0 differing files).
- **Cross-check with round 9:** P-GOV-355's local tables exceed the paper's counts (agents 149,574 against 148,335; posts 1,044,455 against 1,044,201; comments 3,161,324 against 3,156,286), consistent with round 9's record that the tables were downloaded from the linked dataset; the ranked merge manifest is missing, so T2 stays BLOCKED.
- **Sockets.** The check found no remaining experiment listener. Host details omitted.

## What the batch says
- Patched code matches every class A row in 7 of 12 units (349, 352, 357, 363, 365, 367, 379); P-GOV-353, 355 miss T1, 348 misses T1, 375 misses its exploratory row; 348, 355, 373 keep a blocked row. P-GOV-379's original already matches.
- P-GOV-375 is the only unit with model answers: 2 yes votes in 15 for each timing; the first attempt reused replies across timings and was discarded; the rerun was unblinded and the law's name was visible. The tie does not show a timing effect.
- All 12 class C headline claims are NOT TESTED. Passing rows show the code does what the paper says about its design, not that any finding replicates.

## Limits (Codex's, and mine)
- Medium effort throughout; parser code was visible; no StrategyQA gold items (348), no merge manifest (355), no historical paired logs (373). I reran 2 of 12 units and did not re-read the papers for result values (paper values were checked at freeze, `CHECK-T1.md`).

## Verdict: ACCEPT batch 3, with the limits above.

## Addendum: 12 values recomputed from the saved raw output, 2026-12-18
Each value was read again from the unit's saved `work/out/batch3/` files and compared with the `RESULTS.md` row and the frozen target. All 12 agree; no decision changes.
1. P-GOV-363 original: first stock draws 80, 40, 80 (factor 2.0 first) against the paper's factor range 1 to 3 applied to post-harvest stock: MISS.
2. P-GOV-363 patched: 40, 80, 100 with factors 1, 2, 3: MATCH.
3. P-GOV-357 original: 20 agents at 50 energy, the loop enters step 2 with 18 remaining: MISS.
4. P-GOV-357 patched: countdown 1, one step entered, 0 remaining: MATCH.
5. P-GOV-357 incomplete sample score: original 0.25, patched −1 (full sample 0.4 in both): MISS then MATCH.
6. P-GOV-373 eligible products: 43 (unique 43) in both trees.
7. P-GOV-373 default selected: original 15, patched 43 (historical logs 0, so T2 stays BLOCKED).
8. P-GOV-349 original: after create, amend, remove, `x` stays active with "Pay 2": MISS.
9. P-GOV-349 patched: after remove, no law active: MATCH.
10. P-GOV-365 patched: votes at turns 10, 20, 30, 40 only; original crashes at line 4 of the probe: BLOCKED then MATCH.
11. P-GOV-375 ballots: yes votes [2, 2, 0, 0, 0, 0] by pair, immediate then deferred, 2 of 15 each: exploratory MISS in both trees.
12. P-GOV-353 both trees: score 0.6 (MATCH); 26 history messages received against the paper's up to 25 (MISS).
The paper values are the ones frozen in `TARGETS.md` (checked at `CHECK-T1.md`); I did not re-read the PDFs again here.
