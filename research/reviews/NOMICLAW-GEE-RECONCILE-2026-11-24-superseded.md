# NomicLaw (GOV-342): reconciling the GEE vignette p-values

Date: 2026-11-24. By Claude (Opus 5.5), at the owner's request in chat ("trying to reconcile the issue"; "Yes, save it").
This is research. It decides nothing. No source, report row or round 3 file was changed.
Raised by: the Fable check of the synthesis correction. See `proposals/PROPOSAL-round3-synthesis-correction-2026-11-24.md` §4, the side observation. No round 3 report row records it.

## The mismatch

- **Paper:** "None of the vignette coefficients reached significance (all Wald p>0.33)", and α ≈ −0.006. Source: `sources/originals/downloads-round2-missing/GOV-342-nomiclaw-full/latex/camera_ready_article.tex:411`, claim GOV-342-C21.
- **Notebook:** the saved output shows vignette p = 0.303, 0.782 and 0.344, with 6 clusters of 200. Source: `sources/third-party-code/round2-code/GOV-342__NomicLaw/quantitative_analysis.ipynb:1135-1190`.
  - The cell is grouped by `run_id`, which is the replicate index 1–6. The run is dated 19 May 2025.
  - Its execution count, 24, is lower than the cells above it (26, 28, 29), so the cells were run out of order.

## Method

- statsmodels is not installed, and installing it would be a download. So `reviews/nomiclaw-gee-reconcile-2026-11-24.py` re-implements statsmodels' GEE in numpy and scipy, which are already installed: Binomial logit, Exchangeable, robust covariance.
- It reads the 24 released result files read-only: `.../GOV-342__NomicLaw/nomiclaw/nomiclaw_heterogeneous/`, 1,200 observations.
- It uses the notebook's model labels and the same formula: `winner ~ C(model) + C(vignette_id)`.
- No third-party code was run.
- **Validation:** setup A reproduces the notebook's saved table. Coefficients agree to ±0.0005; SE, z and p to ±0.001.

## Results (script output)

```
observations 1200 files 24

A: groups = replicate index (as the notebook, 6 clusters): clusters=6, alpha=-0.0037
  Intercept              coef  -1.4772  se  0.379  z  -3.899  p 0.000
  model[gemma2]          coef  -1.8171  se  0.677  z  -2.686  p 0.007
  vignette[2]            coef  -0.0986  se  0.096  z  -1.031  p 0.303
  vignette[3]            coef  -0.0483  se  0.174  z  -0.277  p 0.782
  vignette[4]            coef  -0.1508  se  0.159  z  -0.946  p 0.344
  joint Wald test of the 3 vignette terms: chi2=13.361, p=0.004

B: groups = run x vignette game (24 clusters, the paper's '24 runs'): clusters=24, alpha=-0.0114
  Intercept              coef  -1.4772  se  0.365  z  -4.049  p 0.000
  model[gemma2]          coef  -1.8171  se  0.648  z  -2.805  p 0.005
  vignette[2]            coef  -0.0986  se  0.159  z  -0.622  p 0.534
  vignette[3]            coef  -0.0483  se  0.195  z  -0.249  p 0.804
  vignette[4]            coef  -0.1508  se  0.152  z  -0.991  p 0.322
  joint Wald test of the 3 vignette terms: chi2=1.097, p=0.778
```

## Reading

1. **The code's output is reproducible from the released data.** The lowest vignette p is 0.303, so the paper's "all p > 0.33" does not match its own released analysis.
2. **Clustering by game, as the paper's "24 runs" suggests, does not reconcile it.** The lowest p is then 0.322.
3. **(inference) The most likely explanation is a reporting slip in the paper**, for example reading 0.344 as the minimum. The paper's main point stands under both setups: no vignette term is significant on its own.
4. **A joint test of the three vignette terms is significant with the notebook's 6 clusters** (p = 0.004), but not with 24 clusters (p = 0.778). (inference) A robust variance estimated from only 6 clusters is unreliable for a 3-term test, so this is weak evidence. Still, the paper's "hold uniformly across all four legislative vignettes" rests on one-at-a-time tests only.
5. **The paper's α ≈ −0.006 is not checked.** The notebook never prints α. This script gives −0.0037 (6 clusters) and −0.0114 (24 clusters), but its α formula has no saved statsmodels value to validate against.
6. **The paper is inconsistent about what a "run" is:** "24 runs total" at line 241, and "N=6 runs" at line 599. The notebook follows the 6-run reading. Round 3 recorded the grouping difference in R-GOV-342 A29 (`rounds/code-review-round-3/repos/R-GOV-342.md:38`).

## Limits

- This is a re-implementation, not statsmodels itself. It is validated on the p-values only.
- The paper PDF was not opened; the LaTeX source was used.
- The checks are not independent: no other model has checked this note.
