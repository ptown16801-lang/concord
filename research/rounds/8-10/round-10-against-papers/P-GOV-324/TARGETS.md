# P-GOV-324 — Preventing harassment and increasing group participation through social norms in 2,190 online science discussions

> [Study index](../../README.md) · [324 sources](../../README.md#p-gov-324) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-324) (historical locator `incoming-2026-11-28/GOV-324/GOV-324__Preventing_harassment_and_increasing_group_participation.pdf`). Locations give PDF page and 1-based lines of `pdftotext "PAPER" -` (count newlines, retain blank lines).

Code [code record](../../README.md#p-gov-324) (historical locator `CivilServant-Analysis`), revision `afe55c97c7fa` per `rounds/round-9-code-reconstruction/units/P-GOV-324.md`. Compare `original/` and `patched/` under `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-324`. Gap IDs follow its `RESULT.md`.

## Targets

Table cells are separate. Repeated sample sizes share IDs. Conditional targets remain unscored when dependencies are missing.

| ID | What | Paper value | Location | Kind | Match rule (inference) |
|---|---|---|---|---|---|
| T1 | Articles | 2,190 | 2 L195, 3 Table 2 L400 | exact count | Equal |
| T2 | Newcomer comments | 18,264 | 2 Table 1 L219, 3 L400 | exact count | Equal |
| T3 | With newcomer comments (links) | 804 | 2 Table 1 L220, 4 L429 | exact count | Equal |
| T4 | Q&A | 24 | 4 L425–426 | exact count | Equal |
| T5 | Excluded posts | 24 | 4 L424 | exact count | Equal |
| T6 | Newcomer share of article comments | 29% | 2 L195 | deterministic value | Equal at printed precision |
| T7 | Article comments (check label separately) | 62,759 | 3 Fig 2 L244,261,297 | exact count | Equal |
| T8 | All commented article links (check label separately) | 1,845 | 3 Fig 2A L244 | exact count | Equal |
| T9 | Treatment | 0.34 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T10 | Treatment SE | 0.16 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T11 | Intercept | 0.10 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T12 | Intercept SE | 0.12 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T13 | Log likelihood | −10,772.37 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T14 | Link intercept variance | 2.66 | 2 Table 1 L206–221 | deterministic value | Equal at printed precision |
| T15 | Control compliance | 52.5% | 2 L199–201 | deterministic value | Equal at printed precision |
| T16 | Compliance gain | 8.4 percentage points | 3 L304–305 | deterministic value | Equal at printed precision |
| T17 | Participation gain | 70% | 3 L307 | deterministic value | Equal at printed precision |
| T18 | Removal gain | 48% | 4 L452–453 | deterministic value | Equal at printed precision |
| T19 | Comments NB estimate | 0.532 | 3 Table 2 L363–386 | deterministic value | Equal at printed precision |
| T20 | Comments NB SE | 0.1438 | 3 Table 2 L363–386 | deterministic value | Equal at printed precision |
| T21 | Comments NB raw p | 0.0002 | 3 Table 2 L363–386 | deterministic value | Equal at printed precision |
| T22 | Comments NB adjusted p | 0.0009 | 3 Table 2 L363–386 | statistic over random runs | BH |
| T23 | Comments RI estimate | 4.336 | 3 Table 2 L363–386 | deterministic value | Equal at printed precision |
| T24 | Comments RI raw p | 0.0364 | 3 Table 2 L363–386 | statistic over random runs | RI |
| T25 | Comments RI adjusted p | 0.0446 | 3 Table 2 L363–386 | statistic over random runs | BH |
| T26 | Removed NB estimate | 0.391 | 3 Table 2 L366–398 | deterministic value | Equal at printed precision |
| T27 | Removed NB SE | 0.1876 | 3 Table 2 L366–398 | deterministic value | Equal at printed precision |
| T28 | Removed NB raw p | 0.0370 | 3 Table 2 L366–398 | deterministic value | Equal at printed precision |
| T29 | Removed NB adjusted p | 0.0446 | 3 Table 2 L366–398 | statistic over random runs | BH |
| T30 | Removed RI estimate | 1.687 | 3 Table 2 L366–398 | deterministic value | Equal at printed precision |
| T31 | Removed RI raw p | 0.1134 | 3 Table 2 L366–398 | statistic over random runs | RI |
| T32 | Removed RI adjusted p | 0.1228 | 3 Table 2 L366–398 | statistic over random runs | BH |
| T33 | Compliance p (raw reading) | 0.038 | 2 L199 | deterministic value | Equal at printed precision |
| T34 | July newcomers · Removed per day | 494 | 2 L157–159 | deterministic value | Equal at printed precision |
| T35 | July newcomers · Share of removals | 39.1% | 2 L157–159 | deterministic value | Equal at printed precision |
| T36 | July newcomers · Removal rate | 52.3% | 2 L157–159 | deterministic value | Equal at printed precision |
| T37 | July comparison | “more likely to violate community policies than more experienced commenters” | 2 L160 | qualitative ordering or sign | Newcomer rate > remaining rate |
| T38 | Compliance | “increased the chance of individual rule compliance” | 3 Fig 2 L299–300 | qualitative ordering or sign | T9 > 0 and raw p < .05 (Table 1 L223) |
| T39 | Participation | “increased the rate of newcomer participation” | 3 Fig 2 L300–301 | qualitative ordering or sign | T19 > 0 and T22 < .001 |
| T40 | Removal | “rate of comment removals also increased” | 3 Fig 2 L301–302 | qualitative ordering or sign | T26 > 0 and T29 < .05 |
| T41 | Removal RI | “failed to reject the sharp null” | 4 L453 | qualitative ordering or sign | T32 ≥ .05 |

## Step B (inference)

Article stratum, Aug 25–Sep 23 2016 (p2 L193–196). Use final visibility, prior comments zero as proxy for six months, omit treatment replies as supplied (p3 L344–358). Remove blocks 058, 222, 037 as at R lines 34–36,64–66. Retain zero-count discussions. Assignment blocks of 10 articles and 6 Q&A (p4 L414–415). Fit article random-intercept logistic and negative binomial (NB) regressions once, unadjusted for covariates (p4 L430–446, original R85,98,169). T15–16 use inverse logit at intercept and difference after adding treatment. T17–18 use 100 × (exp(coefficient) − 1). Use unrounded coefficients. SE denotes standard error. Classify T38–41 as directional or decision checks. Assess the printed stars separately at their stated thresholds, including T25 < .05 and T32 ≥ .05.

Randomization inference (RI) estimates are observed treated minus control means. Both SE cells are NA (p3 L380,392). No paper draw count, seeds or simulation errors. Use 5,000 upper-tail shuffles within blocks, preserving treated totals (R101–124,172–194), seed 324 per analysis. RI tolerance = 3√(2p(1−p)/5000) at printed raw p for two independent simulations. BH requires the complete 13-test Benjamini–Hochberg adjustment (p3 L400–402, p4 L455, R244–277). Use absolute 0.02 for adjusted p (inference, approximately three two-sample simulation errors near .12, a screening margin only as ranks can move). Keep stars as separate strict checks. No four-test substitution. Missing family members block all BH and dependent decisions.

_Local command block omitted. The recorded conditions and results follow the source report._

The last command is an isolated audit using both releases' preparation and formulas with the actual filename and base hour conversion. Its permutation test is an independent reconstruction. Label separately from native code. Expect native failure on missing packages and original filename. Local R includes MASS and pscl, lacks lme4 and ri2. T9–16, T33 and T38 are conditional for native execution. The independent base R check groups binary observations by discussion and integrates each random intercept by the Laplace approximation at its conditional mode. It estimates uncertainty from the inverse Hessian (curvature of the negative log likelihood). Report separately using the same targets, including variance for T14. It cannot certify the authors’ package output or recover full BH. No installs. Allow minutes and about 1 GiB for isolated work. At cap split by outcome, retain full data and reduce only independent shuffles to 1,000 replacing 2/5000 by 1/5000 + 1/1000 in RI variance. No reduced BH. Otherwise blocked.

## Conflicts and attribution (inference)

- Prefer Tables 1–2. Fig 2 says 62,759 newcomers and 1,845 posts in A versus 18,264 comments and 804 links. T7–8 test a possible all-comment explanation only. Also compare those labels literally to T2–3. Unique people unavailable. A says removal at L242 versus compliance L229. Use visible as success.
- Compliance p .038 vs .014 (p4 L448) vs .0446 (Fig 2A). Participation NB .0002/.0009 vs <.0001 (L307,448), Fig 2B <.001. Participation RI .0364/.0446 vs .014 (L450). Removal NB .0370/.0446 vs <.0001 (L309–310), .0487 (L453) and Fig 2C .0446. Removal RI .1134/.1228 vs .121 (L453). Report each alternative at its printed precision or inequality against the corresponding raw and adjusted statistic. Never substitute a closer value. The Table 2 stars use adjusted p. T33 uses the raw model convention of R297.
- Gaps 324-1,11 gate experimental data and downstream T1–33,38–41. 324-12 enables separate fits for T17–18,19–21,26–28 and inputs to BH. 324-2,3,4 affect plots and labels only. 324-5 enables T34–37. 324-6 lacks the ID for 1,497/2,186 (L135). 324-7–10 do not alter deposited outcomes. No upstream identities, moderation history or stopping sequence to check 2,200 assignments and >20% interim change (L422–424), bans or monthly people projections (L280–282).
