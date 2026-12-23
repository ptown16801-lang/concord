# Check of T4 batch 2 (thirteen RUN PARTLY units) by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex's `RESULTS.md` for P-GOV-196, 203, 325, 326, 327, 330, 332, 334, 338, 339, 342, 343, 347 and `REPORT-T4-2.md`, scored against the targets frozen at `bf1ae73`.

## What I checked
- **Frozen files unchanged:** `git diff bf1ae73` on every `TARGETS.md`, `TARGETS-SUMMARY.md`, `PRD.md` is empty.
- **Nothing outside the job's folders changed:** `git status` shows no modified tracked file; new files are only the 13 unit `RESULTS.md` and `work/` folders and `REPORT-T4-2.md` (plus old stopped-worker scratch of batch 3 units, not committed).
- **Reruns:** P-GOV-347 and P-GOV-342, from scratch copies of `work/` with the saved answers, offline in a sealed network space (`unshare -Urn`, 2 GB cap). Standard output was identical to Codex's saved `out/run.txt` (0 differing lines for both). I used system python3 where the round 9 unit has no venv.
- **Cross-checks with round 9 evidence:** P-GOV-342 run count 80 against the paper's 24 and the round 1 history, P-GOV-330 duplicate admission, P-GOV-347 excerpt-only original: consistent with the round 9 gaps. One disagreement: round 9 gap 203-3 says all three voucher amounts reach the policy lookup in months 4 to 6; Codex finds month 6 carries no amount, so T1 is MISS in both trees. The frozen rule for T1 requires the amount in every active month, so MISS follows the rule. The disagreement stays open.
- **Sockets.** The check found no remaining experiment listener. Host details omitted.
- **Secrets:** no key-shaped strings in the 2.5 MB committed.

## What the batch says
- Counted from the unit tables: patched code matches every class A row in 7 of 13 units (325, 326, 332, 334, 342, 343, 347); it misses a row in 203 (month 6 amount), 330 (no named before/after event hooks), 338 and 339 (second row; 339 has 2,295 id pairs, 70 above the stated count); 196 is reduced (one day) and 327 has a blocked row. Original code misses a row in 6 units (203, 330, 338, 339, 342, 347) and is blocked on 326, 327, 332, 334 where the original is an excerpt or lacks code.
- Class C headline claims: all NOT TESTED. Passing rows show the code does what the paper says about its design, not that any finding replicates.

## Limits (Codex's, and mine)
- The answerer ran at medium effort where low was planned; parser code was visible during inspection, so exploratory comparisons are not blind. P-GOV-327 lacks three StrategyQA items. P-GOV-332 and 334 patched results concern reconstructions.
- I reran 2 of 13 units and did not re-read the papers for result values (paper values were checked at freeze, `CHECK-T1.md`).

## Verdict: ACCEPT batch 2, with the limits above.

## Addendum: 12 values recomputed from the saved raw output, 2026-12-18
Each value below was read again from the unit's saved `work/out/run.txt` and compared with the `RESULTS.md` row and the frozen target. All 12 agree; no decision changes.
1. P-GOV-342 original design: 4 vignettes × 20 runs = 80 runs; 80 × 50 = 4,000 agent-rounds (paper 24 and 1,200): MISS.
2. P-GOV-342 patched: 4 × 6 = 24 runs; 24 × 50 = 1,200: MATCH.
3. P-GOV-342 both trees: ballots of 10 voters give tallies [10,0…], [5,5,0…], [5×10]: matches T2.
4. P-GOV-339 original judge range −1 to 10: MISS.
5. P-GOV-339 patched range 0 to 9 (reversing patch 2 gives −1 to 10 again): MATCH.
6. P-GOV-339 distinct topic records 2,295 against the stated 2,225: 70 above, both trees: MISS.
7. P-GOV-203 original: no vouchers in any month for 100, 1,000, 2,000: MISS.
8. P-GOV-203 patched: months 4 and 5 carry the amount; month 6 reads "final month" with no amount (all three amounts): MISS under the frozen rule (amount in every active month).
9. P-GOV-330 original: the same action admitted twice (['A','A'], both orders): MISS.
10. P-GOV-330 patched: one entry (['A']); reversing patch 2 restores two: MATCH.
11. P-GOV-326 original: no `consult.py` in the tree (BLOCKED).
12. P-GOV-326 patched: consultation present, 10 plural ballots with B first: MATCH.
The paper values are the ones frozen in `TARGETS.md` (checked against the papers at `CHECK-T1.md`); I did not re-read the PDFs again here.
