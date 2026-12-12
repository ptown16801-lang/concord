# NomicLaw (GOV-342): reconciling the GEE vignette p-values

Date: 2026-11-24. By Claude (Opus 5.5), at the owner's request in chat ("trying to reconcile the issue"; "Yes, save it"; "Yes, correct them").
**Revision 2.** It is corrected after a check by Codex (GPT-6.2 Sol, xhigh): `reviews/NOMICLAW-GEE-CODEX-CHECK-2026-11-24.md`. Revision 1 and its script are kept as `…-superseded.md` and `…-superseded.py`; the corrections are listed at the end.
This is research. It decides nothing. No source, report row or round 3 file was changed.
**Already recorded in round 3:** row A30, `rounds/code-review-round-3/repos/R-GOV-342.md:39`, verdict "differs". Revision 1 wrongly said no report row records it. This note adds the re-computation and the alternatives tried.

## The mismatch

- **Paper:** "None of the vignette coefficients reached significance (all Wald p>0.33)", and α ≈ −0.006.
  - Source: `sources/originals/downloads-round2-missing/GOV-342-nomiclaw-full/latex/camera_ready_article.tex:411`, and claim GOV-342-C21.
  - Codex reports that the arXiv v1 PDF (`2508.05344.pdf` p. 6) gives the same two numbers.
- **Notebook:** the saved output shows vignette p = 0.303, 0.782 and 0.344, with 6 clusters of 200 (`sources/third-party-code/round2-code/GOV-342__NomicLaw/quantitative_analysis.ipynb:1135-1190`).
  - It is grouped by `run_id`, the replicate index 1–6.
  - The run is dated 19 May 2025.
  - The cell's execution count, 24, is lower than the counts of the cells above it, so the notebook was run out of order.

## Method

- statsmodels is not installed, and installing it would be a download. So `reviews/nomiclaw-gee-reconcile-2026-11-24.py` re-implements statsmodels' GEE in numpy and scipy: Binomial logit, Exchangeable, robust covariance.
- It reads the 24 released result files read-only (1,200 observations), with the notebook's formula `winner ~ C(model) + C(vignette_id)`.
- No third-party code was run.
- **Validation:** setup A reproduces all 13 rows of the notebook's saved table exactly, at the printed precision: coefficients to 4 decimals, SE and p to 3.

## Results (script output, revision 2)

```
observations 1200 files 24

A: groups = replicate index (as the notebook, 6 clusters): clusters=6, alpha=-0.0037
  Intercept              coef  -1.4775  se  0.379  z  -3.899  p 0.000
  model[gemma2]          coef  -1.8175  se  0.677  z  -2.685  p 0.007
  vignette[2]            coef  -0.0986  se  0.096  z  -1.030  p 0.303
  vignette[3]            coef  -0.0484  se  0.174  z  -0.277  p 0.782
  vignette[4]            coef  -0.1509  se  0.160  z  -0.946  p 0.344
  joint Wald test of the 3 vignette terms: chi2=13.355, p=0.004

B: groups = run x vignette game (24 clusters, the paper's '24 runs'): clusters=24, alpha=-0.0115
  Intercept              coef  -1.4707  se  0.366  z  -4.024  p 0.000
  model[gemma2]          coef  -1.8173  se  0.648  z  -2.804  p 0.005
  vignette[2]            coef  -0.0888  se  0.157  z  -0.566  p 0.571
  vignette[3]            coef  -0.0396  se  0.193  z  -0.205  p 0.837
  vignette[4]            coef  -0.1988  se  0.155  z  -1.285  p 0.199
  joint Wald test of the 3 vignette terms: chi2=1.711, p=0.635
```

## Reading

1. **The code's output is reproducible from the released data.** The lowest vignette p is 0.303, so the paper's "all p > 0.33" does not match its own released analysis.
2. **Clustering by game, as the paper's "24 runs" suggests, does not reconcile it.** The lowest p is then 0.199.
3. **Why the paper says 0.33 cannot be settled from the records.**
   - Codex found setups that clear 0.33 on their own:
     - vignette 3 as the reference;
     - a small-sample covariance correction (6 clusters);
     - model-based standard errors (24 clusters).
   - Each keeps α at −0.0037 or −0.0115, so none also gives the reported α. These are Codex's results; Claude has not re-run them.
   - A reporting slip is possible, but there is no basis for ranking it first.
4. **The joint test of the three vignette terms disagrees between the two setups:** p = 0.004 with 6 clusters, and 0.635 with 24. Codex notes that the 6-cluster sandwich covariance has rank 5 for 13 coefficients, so the 6-cluster result deserves little weight (inference).
5. **The paper's α ≈ −0.006 does not fit the notebook's setup.**
   - The notebook never prints α.
   - The script gives −0.0037 (6 clusters) and −0.0115 (24 clusters).
   - With clusters of 200, an exchangeable correlation must be greater than −1/199 ≈ −0.0050. So −0.006 is not possible for 6 clusters of 200. This is Codex's point; the arithmetic checks out.
6. **The paper's "hold uniformly across all four legislative vignettes" is not tested.** The model has no model-by-vignette interaction. Main-effect vignette terms cannot show that model differences are the same in each vignette (Codex; Claude agrees from the formula at `quantitative_analysis.ipynb:1185-1189`).
7. **The paper is inconsistent about what a "run" is:** "24 runs total" at line 241, and "N=6 runs" at line 599. The notebook follows the 6-run reading. Round 3 records this as R-GOV-342 A29 (`repos/R-GOV-342.md:38`).

## Limits

- This is a re-implementation, not statsmodels itself, but it now matches the whole saved table.
- The authors' statsmodels version and any GEE-specific exclusion list are unknown.
- The paper PDF was read only by Codex.

## Corrections in revision 2

- **Script bug.** Revision 1's loop stopped after the first α update without refitting the coefficients. The 6-cluster p-values still rounded to the saved ones, but the coefficients were off slightly; for example, gemma3 was −3.2291 against −3.2302. Fixed: the loop now also waits for α to settle (`diff` against the superseded script: 2 lines).
- **24-cluster numbers.** Revision 1 gave p = 0.534, 0.804 and 0.322, joint 0.778. Corrected: 0.571, 0.837 and 0.199, joint 0.635.
- **"No report row records it"** was wrong: A30 records it. That statement came from the Fable check and was repeated here without checking.
- **"Most likely a reporting slip"** is withdrawn as unsupported.
- **Added:** the α bound (5), the untested uniformity claim (6), and Codex's alternative setups (3).
