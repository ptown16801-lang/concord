# Check of T4 batch 1 (ten RUN units) by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex's `RESULTS.md` for P-GOV-200, 202, 329, 331, 333, 340, 344, 358, 362, 371 and `REPORT-T4-1.md`, scored against the targets frozen at `bf1ae73`.

## What I checked
- **Frozen files unchanged:** `git diff bf1ae73` on every `TARGETS.md`, `TARGETS-SUMMARY.md` and `PRD.md` is empty.
- **Nothing outside the job's folders changed:** `git status` shows only the ten unit folders, `REPORT-T4-1.md`, and the separate round 10 step C folders.
- **Reruns:** I reran the test files of P-GOV-362 and P-GOV-344 myself, offline in a sealed network space with the 2 GB cap, from scratch copies and the round 9 unit folders. Standard output was identical to Codex's saved raw output (0 differing lines for both).
- **Cross-checks with round 9 evidence (13 result rows in 8 units):** P-GOV-329 original's recency multiplier 1.0101 against the paper's 0.995 and weights 0.5/3/2 against all-one (round 9 gaps 5 and 6); P-GOV-333 stock exactly at the threshold counts as survival in the original and not in the patched code, which follows the paper's "stock > C"; P-GOV-340 27,770 decisions, 710 members, 47 votes reproduce in the patched tree (the original tree lacks the vote file); P-GOV-200 original schedules 5,000 samples per model, the paper says 10,000 except 5,000 for Llama-3-70B-Instruct; P-GOV-344 original blocks the next day after trade 51; P-GOV-362 original clips to 6,000 characters. All agree with round 9's gap findings.

## What the batch says
- Patched code matches the paper's stated design on every class A row in nine of ten units; the original code misses on class A rows in five of them (200, 329, 333, 344, 362). Four original checks were blocked for missing data or code (340 row 1, 358 row 1, and both rows of 371).
- P-GOV-331's exploratory order comparison misses in both trees (one top choice changed in three pairs; two were required).
- All ten class C headline claims are NOT TESTED. Passing rows show the code does what the paper says about its design with a stand-in answerer or fixed inputs, not that any finding replicates.

## Limits Codex disclosed, and mine
- Codex saw parser excerpts before writing the 26 answers (20 opinion prompts, six ballots), and answered at medium effort where the plan said low. So the two exploratory comparisons are not blind. They are labelled exploratory and do not change any class A result.
- I reran 2 of 10 units and did not recompute the paper values again (the targets were checked at freeze). I did not rerun the answer-dependent units (202, 331).

## Verdict: ACCEPT batch 1, with the limits above.

## Addendum, 2026-12-18 (after the audit)
- The run specification promised a check that no socket is left open. Done now: `ss -ltnu` shows no listener on any non-loopback address from this job; none of the ten units opens sockets.
- The issue also promised 12 values per batch checked against the papers. What I did: the targets' paper values were checked at freeze (`CHECK-T1.md`); for this batch I compared 13 result rows with round 9's findings and reran two units. I did not re-read the papers again for the result values.
- Workers: batch 1 ran alone with step C also running (two writers in different folders). Batches 2 and 3 were started in parallel with it and stopped by me after about 20 minutes because the owner's one-writer rule applies; their partial scratch folders are not results and are overwritten when the batches are rerun one at a time.
