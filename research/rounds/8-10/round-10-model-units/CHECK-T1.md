# Check of T1 (targets for the 40 model-dependent units) by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex's `TARGETS.md` for 40 units, `TARGETS-SUMMARY.md` and `REPORT-T1.md`.

## What I checked
- 28 target values in 17 units (196, 200, 202, 203, 327, 329, 331, 333, 340, 342, 344, 352, 358, 362, 371, 373 and the summary rows) against the papers' own text. 26 confirmed outright (for example P-GOV-340 27,770 decisions, 710 members and 47 votes; P-GOV-342 24 runs and 1,200 agent-round observations; P-GOV-333 53.3, 33.3 and 9.3; P-GOV-329 recency 0.995; P-GOV-200 5,000 samples for Llama-3-70B; P-GOV-371 4 families, 5 institutions, 10 markets, 5 periods, which multiply to 1,000). Two are right but cited at the wrong line: P-GOV-331's ranked points 5,4,3,2,1 are at the paper's Borda note, not at the cited lines. P-GOV-203 and P-GOV-373 and P-GOV-196 papers could not be opened by my search script; their values were confirmed earlier by round 9 and round 8 evidence.
- Every unit has class A, B and C rows; class C rows name the paper's headline results (for example weighted F1 .793 for P-GOV-340) and set no match rule. Match rules are fixed before any run.

## What the register is
- 116 targets: 68 class A, 8 class B, 40 class C. About three per unit. Most class A rows are settings and mechanisms (months, counts, clock arithmetic, ballot format), not the papers' headline results; every headline result is class C because it needs the paper's own model or data. So passing this register shows the code does what the paper says about its design, not that the paper's findings hold.
- Recommendation by Codex: 10 RUN, 25 RUN PARTLY, 5 NOT WORTH RUNNING (335, 346, 350, 356, 361). Most class A checks need no model at all (a dry recorder or fixture), so the run step is cheap.

## Verdict: ACCEPT, with these notes
The targets are accurate where I checked them and the rules are fixed in advance. Treat the results as "design checks" only. The five flagged comparisons in `REPORT-T1.md` (196 T2, 327 T2, 334 T2, 348 T2, 375 T2) are the weakest and stay labelled exploratory.

## Not checked
Targets in the other 23 units were read, not compared with their papers. The paper locations (line numbers) were not all re-opened. Class C parking was not audited claim by claim.
