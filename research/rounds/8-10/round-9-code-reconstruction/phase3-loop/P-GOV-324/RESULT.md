# P-GOV-324

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 324](../../../README.md#p-gov-324) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Python moderation replay with fake database and real CSV audit. R edits statically checked only, no Rscript. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 324-1 | fixed | Corrected input opened in R, runs/second5.txt |
| 324-2 | fixed | Output directory created during the R run, runs/second5.txt |
| 324-3 | fixed | R confirms 62,759 article comments and 18,264 newcomer comments, runs/second5.txt. Corrected labels count comments. Unique authors remain unknown. |
| 324-4 | blocked | Dynamic H3 label, figure p-value conventions unresolved |
| 324-5 | fixed | R loaded pre-period input, runs/second5.txt |
| 324-6 | blocked | Missing id guarded with NA, need unredacted linkage |
| 324-7 | blocked | Interim moderation history absent |
| 324-8 | fixed | Connection and exclusion copy pass with stub database. Check — test.py:8. |
| 324-9 | fixed | Empty and populated UTC replay pass. Check — test.py:9–11. |
| 324-10 | blocked | Need source identities and removal timeline |
| 324-11 | fixed | Add preparation-only mode with base R hour conversion so unavailable fitting packages do not block data checks See runs/second5.txt |
| 324-12 | fixed | Unrelated plotting and mixed model imports prevented H2 and H3 estimates. Isolated the same formulas behind FIT_SUBGROUPS, verified convergence and finite coefficients. See runs/adjusted.txt. |

CivilServant private Reddit history and participant linkage, size unknown. Full fitting needs CRAN packages including ggplot2, lme4 (minqa needs Fortran) and ri2 with a compatible Fortran toolchain.

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second5.txt`. Stubs used — none. A locally extracted CRAN R binary now runs science_analysis_final_paper-08.2018.R with PREP_ONLY=yes. The full analysis failed at ggplot2 in second2.txt. The preparation run loads 3,954 pre-period posts and outputs counts.csv including AMA threads with cells 4370, 4140, 5840, 6035. With FIT_SUBGROUPS=yes, runs/adjusted.txt also confirms four converged MASS subgroup fits and two pscl preregistered fits, producing subgroups.csv and adjusted.csv. H1, randomization inference and the final figures remain unrun. Unadjusted H3 non-AMA p=0.000216 cannot establish the figure’s adjusted convention. The earlier check used Python.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Not applicable. The R pipeline used released data and statistical estimation. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

R preparation, four subgroup fits and two preregistered estimates (runs/adjusted.txt). No H1, randomization inference or figures.

Retained partial patches for 324-4, 324-6. Fit-derived label and missing-column guard only. No linkage or figure convention inferred.
