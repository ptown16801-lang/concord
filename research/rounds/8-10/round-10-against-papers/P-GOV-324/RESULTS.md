# P-GOV-324 · Step B

> [Study index](../../README.md) · [324 sources](../../README.md#p-gov-324) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Frozen [targets and rules](TARGETS.md). Observations are rounded for display only.

| ID | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|
| T1 | 2,190 | 2190 | 2190 | MATCH | MATCH | Articles · A · preparation |
| T2 | 18,264 | 18264 | 18264 | MATCH | MATCH | Newcomer comments · A · preparation |
| T3 | 804 | 804 | 804 | MATCH | MATCH | With newcomer comments (links) · A · preparation |
| T4 | 24 | 24 | 24 | MATCH | MATCH | Q&A · A · preparation |
| T5 | 24 | 24 | 24 | MATCH | MATCH | Excluded posts · A · preparation |
| T6 | 29% | 29.1018% | 29.1018% | MATCH | MATCH | Newcomer share of article comments · A · preparation |
| T7 | 62,759 | 62759 | 62759 | MATCH | MATCH | Article comments (check label separately) · A · preparation |
| T8 | 1,845 | 1845 | 1845 | MATCH | MATCH | All commented article links (check label separately) · A · preparation |
| T9 | 0.34 | — | — | BLOCKED | BLOCKED | Treatment · N · lme4 missing |
| T10 | 0.16 | — | — | BLOCKED | BLOCKED | Treatment SE · N · lme4 missing |
| T11 | 0.10 | — | — | BLOCKED | BLOCKED | Intercept · N · lme4 missing |
| T12 | 0.12 | — | — | BLOCKED | BLOCKED | Intercept SE · N · lme4 missing |
| T13 | −10,772.37 | — | — | BLOCKED | BLOCKED | Log likelihood · N · lme4 missing |
| T14 | 2.66 | — | — | BLOCKED | BLOCKED | Link intercept variance · N · lme4 missing |
| T15 | 52.5% | — | — | BLOCKED | BLOCKED | Control compliance · N · lme4 missing |
| T16 | 8.4 percentage points | — | — | BLOCKED | BLOCKED | Compliance gain · N · lme4 missing |
| T17 | 70% | 70.25747% | 70.25747% | MATCH | MATCH | Participation gain · A · NB, also P for patched |
| T18 | 48% | 47.88696% | 47.88696% | MATCH | MATCH | Removal gain · A · NB, also P for patched |
| T19 | 0.532 | 0.5321416501 | 0.5321416501 | MATCH | MATCH | Comments NB estimate · A · NB, also P for patched |
| T20 | 0.1438 | 0.1438368077 | 0.1438368077 | MATCH | MATCH | Comments NB SE · A · NB, also P for patched |
| T21 | 0.0002 | 0.0002159218203 | 0.0002159218203 | MATCH | MATCH | Comments NB raw p · A · NB, also P for patched |
| T22 | 0.0009 | — | — | BLOCKED | BLOCKED | Comments NB adjusted p · N · incomplete 13 tests |
| T23 | 4.336 | 4.336073 | 4.336073 | MATCH | MATCH | Comments RI estimate · A · direct difference |
| T24 | 0.0364 | — | — | BLOCKED | BLOCKED | Comments RI raw p · N · ri2 missing |
| T25 | 0.0446 | — | — | BLOCKED | BLOCKED | Comments RI adjusted p · N · incomplete 13 tests |
| T26 | 0.391 | 0.3912780039 | 0.3912780039 | MATCH | MATCH | Removed NB estimate · A · NB, also P for patched |
| T27 | 0.1876 | 0.1876173637 | 0.1876173637 | MATCH | MATCH | Removed NB SE · A · NB, also P for patched |
| T28 | 0.0370 | 0.0370229755 | 0.0370229755 | MATCH | MATCH | Removed NB raw p · A · NB, also P for patched |
| T29 | 0.0446 | — | — | BLOCKED | BLOCKED | Removed NB adjusted p · N · incomplete 13 tests |
| T30 | 1.687 | 1.686758 | 1.686758 | MATCH | MATCH | Removed RI estimate · A · direct difference |
| T31 | 0.1134 | — | — | BLOCKED | BLOCKED | Removed RI raw p · N · ri2 missing |
| T32 | 0.1228 | — | — | BLOCKED | BLOCKED | Removed RI adjusted p · N · incomplete 13 tests |
| T33 | 0.038 | — | — | BLOCKED | BLOCKED | Compliance p (raw reading) · N · lme4 missing |
| T34 | 494 | 494.12707 | 494.12707 | MATCH | MATCH | July newcomers · Removed per day · A · July |
| T35 | 39.1% | 39.14008% | 39.14008% | MATCH | MATCH | July newcomers · Share of removals · A · July |
| T36 | 52.3% | 52.30794% | 52.30794% | MATCH | MATCH | July newcomers · Removal rate · A · July |
| T37 | “more likely to violate community policies than more experienced commenters” | 52.30794% > 38.41531% | 52.30794% > 38.41531% | MATCH | MATCH | July comparison · A · July |
| T38 | “increased the chance of individual rule compliance” | — | — | BLOCKED | BLOCKED | Compliance · N · lme4 missing |
| T39 | “increased the rate of newcomer participation” | — | — | BLOCKED | BLOCKED | Participation · N · incomplete 13 tests |
| T40 | “rate of comment removals also increased” | — | — | BLOCKED | BLOCKED | Removal · N · incomplete 13 tests |
| T41 | “failed to reject the sharp null” | — | — | BLOCKED | BLOCKED | Removal RI · N · incomplete 13 tests |

## Totals

Counts in order MATCH / MISS / BLOCKED / REDUCED.

| Kind | Targets | Original | Patched |
|---|---:|---|---|
| deterministic value | 23 | 14 / 0 / 9 / 0 | 14 / 0 / 9 / 0 |
| exact count | 7 | 7 / 0 / 0 / 0 | 7 / 0 / 0 / 0 |
| qualitative ordering or sign | 5 | 1 / 0 / 4 / 0 | 1 / 0 / 4 / 0 |
| statistic over random runs | 6 | 0 / 0 / 6 / 0 | 0 / 0 / 6 / 0 |
| All | 41 | 22 / 0 / 19 / 0 | 22 / 0 / 19 / 0 |

## Runs and coverage

Exits, original audit, patched audit, patched fits. Full files, no reductions. R and f are the executable and filename in TARGETS. R rejected the absolute temporary directory containing a space (all first attempts exit 2). TMPDIR=.. from each scratch tree kept the same directory. The patched copy already included three output CSVs. These were cleared from scratch before the corrected run. R warned of an incomplete last source line.

| Key | Command | Exit |
|---|---|---|
| N | `PREP_ONLY=no timeout 1800 "$R" --vanilla --slave -e "set.seed(324); source('$f',print.eval=TRUE)"` | Both 1 at ggplot2 |
| P | `PREP_ONLY=yes FIT_SUBGROUPS=yes timeout 1800 "$R" --vanilla --slave -f "$f"` | Patched 0, deterministic |
| A | `timeout 1800 "$R" --vanilla --slave < ../audit.R` | Both 0, identical output |

(inference) Count the frozen isolated audit for directly observed data, preparation and the specified MASS negative binomial (NB) formulas. T23 and T30 are observed differences of means. None of those rows requires a shuffle. These are isolated results. Neither full script reached the analysis. Only patched P independently printed T2, T7 and the article NB coefficients, errors and raw p values. The reconstructed logistic and permutation calculations below do not supply native model or test results.

August–September article denominator 2,190, including zero-comment articles. Removed blocks 058, 222, 037. July has 3,954 rows spanning 26.78663 days, 13,236 newcomer removals in 25,304 comments and 33,817 total removals in 78,879 comments. See denominators.

## Blocks and patches

Missing R libraries are ggplot2, lubridate, stargazer, texreg, lme4, lmerTest, gmodels, data.table, boot, rms, ri2, beepr and xtable. The logistic model needs lme4. Native randomization needs ri2. The adjusted values and decisions require the entire 13-test family. Original also expects the comments filename without .toptime and July data outside its folder.

No scored value differed. In P reversals, removing 324-1 lost the comments file (exit 1). A first context-based reversal failed to apply and ran unchanged. The corrected reversal changed just the filename. Removing 324-12 kept counts but lost the subgroup fits (0). Removing 324-11 after dependent 12 hit ggplot2 (1). See reversal record and corrected filename test. A uses actual paths and bypasses 1 and 5.

## Three findings

1. The data give 18,264 newcomer comments on 804 articles. Figure 2’s larger numbers describe all article comments and links.
2. The isolated models give 70.26% more newcomer comments and 47.89% more removals. Both round to the printed gains.
3. The native compliance model and all adjusted significance claims remain unverified.

## Independent reconstructions only

Both trees. Logistic approximation on 18,264 binary outcomes across 804 links. Randomization used 5,000 within-block shuffles of 2,190 articles per outcome, seed 324 reset each time. These checks use A, exit 0.

| ID | Observation | Frozen comparison only |
|---|---:|---|
| T9 | .3428925 | MATCH |
| T10 | .1669389 | MISS (.17 vs .16) |
| T11 | .0995847 | MATCH |
| T12 | .1183908 | MATCH |
| T13 | −10772.36060 | MISS (−10772.36 vs −10772.37) |
| T14 | 2.662903 | MATCH |
| T15 | 52.48756% | MATCH |
| T16 | 8.39735 points | MATCH |
| T24 | .0402 | MATCH within ±.011237 |
| T31 | .1038 | MATCH within ±.019025 |
| T33 | .03997565 | MISS (.040 vs .038) |
| T38 | positive and p below .05 | MATCH |

## Other readings and stars

| Claim | Raw comparison | Adjusted comparison |
|---|---|---|
| Figure 2 labels as newcomers | 62,759 vs 18,264 and 1,845 vs 804 both fail. Visible is success. | — |
| Compliance .038, .014, .0446 | Independent .039976 misses all three, below .05 | BLOCKED |
| Participation NB .0002, .0009, <.0001, <.001 | .00021592 meets .0002 and <.001 only | BLOCKED |
| Participation permutation .0364, .0446, .014 | Independent .0402 passes the raw band but equals none at printed precision | BLOCKED |
| Removal NB .0370, .0446, <.0001, .0487 | .03702298 meets .0370 only | BLOCKED |
| Removal permutation .1134, .1228, .121 | Independent .1038 passes the raw band but equals none at printed precision | BLOCKED |
| Table 2 stars | Raw values cannot establish these | T22 < .001, T25 and T29 < .05, T32 ≥ .05 all BLOCKED |
