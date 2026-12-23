# P-GOV-324: Preventing harassment and increasing group participation through social norms in 2,190 online science discussions

> [Study index](../../README.md) · [324 sources](../../README.md#p-gov-324) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-324 — [source record](../../README.md#p-gov-324) (historical locator `incoming-2026-11-28/GOV-324/GOV-324__Preventing_harassment_and_increasing_group_participation.pdf`). Code: [code record](../../README.md#p-gov-324) (historical locator `CivilServant-Analysis`) (REGISTER-FILES.csv revision `afe55c97c7fa`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 2–4 describe a randomized rules notice in 2,190 article discussions and analysis of newcomer participation, compliance and removals. Code citations relative to papers/r_science_2016/.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 324-1 | Comment input | Newcomer analysis pp.2–3 | science_analysis_final_paper-08.2018.R:33 opens filename missing .toptime compared with r_science_comments_science_sticky_09.24.2016.toptime.csv:1 | missing file or data | cannot tell (inference) | Use shipped filename and assert eight columns. | high |
| 324-2 | Figure output | Fig.2 p.3 | science_analysis_final_paper-08.2018.R:321,356,389 ggsave under absent illustrations/ | missing file or data | cannot tell (inference) | Create dedicated output directory before saving. | high |
| 324-3 | Sample labels | Fig.2 labels 62,759 newcomers, Table p.3 reports 18,264 comments | science_analysis_final_paper-08.2018.R:33–47,316,351,384 uses nrow of filtered newcomer records | other | cannot tell (inference) | Label 62,759 article comments and 18,264 newcomer comments separately. Local CSV counts after exclusions support both totals. | high |
| 324-4 | Significance labels | Fig.2 A/C 0.0446 p.3 | science_analysis_final_paper-08.2018.R:297,330,363,385 uses pvalue for H1/H2 and hardcodes H3 threshold | undocumented step | cannot tell (inference) | Select named adjustment consistent with published table and derive each label from that column. | medium |
| 324-5 | Pre-period path | Context for experiment pp.1–2 | science_analysis_final_paper-08.2018.R:602 opens ../../outputs/ while README.md:7 lists local file | missing file or data | cannot tell (inference) | Resolve relative to deposited analysis directory. | high |
| 324-6 | Missing identifier | Context example pp.1–2 | science_analysis_final_paper-08.2018.R:605–606 selects id, absent from r_science_posts_2016.07.04_04.45.23-2016.08.01_22.14.00.csv:1 | missing file or data | cannot tell (inference) | Request approved aggregate for example or skip with explicit unavailable marker. | high |
| 324-7 | Exposure audit | Automated reply removal p.3, interim stop p.4 | science_analysis_final_paper-08.2018.R:33–38,51–68 consumes final outcomes without reply-parent or interim history | missing file or data | cannot tell (inference) | Request redacted exclusion and stopping ledger for independent replay. | high |
| 324-8 | Optional extraction fails after database setup | pp.2–3 underlying comment records | Repo root pipeline/v2/civilservant.py:27–45,58–59 creates a session then calls self.super(). Repo root pipeline/v2/__init__.py:26–31 takes no exclusion argument | bug | oversight (inference) | Initialize the base once at construction and assign a fresh exclusion list in connect. | high |
| 324-9 | Resume is masked | pp.2–3 reconstruction of moderation history | Repo root pipeline/v2/__init__.py:27,57–66 assigns resume over the method. pipeline/v2/civilservant.py:331–343,356–366 indexes the last row and compares a timestamp to None | bug | oversight (inference) | Rename stored resume state, handle empty rows, parse UTC times and initialize the maximum from the first valid timestamp. | high |
| 324-10 | Newcomer history semantics | pp.2–3 earlier participation | Repo root R Science Experiment Analysis (Peek Point).ipynb:1032–1044,1066–1070 replaces even populated authors and counts removed comments | undocumented step | cannot tell (inference) | Preserve both source identities privately, flag conflicts and compare all-history versus visible-history classifications before selecting the paper definition. | medium |

Read-only check of the deposited comments CSV using the exclusions at R lines 34–36 and newcomer definition at 44–47 found 68,717 remaining records, including 20,385 newcomers. Restricting to post.ama FALSE gives 62,759 and 18,264 respectively. These are comment records, not independently verified unique people.

## What running it would need
The separate extraction path would also need Python 3, pytz, tqdm, SQLAlchemy and authorized database access (pipeline/v2/civilservant.py:1–23,27–59). The CSV check does not need this path. These pipeline issues do not establish which extraction version was used in the study.

R 3.5.1 (README.md:12 onward provides session info). Script lines 1–15 require ggplot2, lubridate, stargazer, texreg, lme4, lmerTest, gmodels, pscl, data.table, boot, MASS, rms, ri2, beepr, xtable from CRAN or CRAN archives. Three local CSVs. No keys or model calls for analysis.

## What could run offline without model calls
Base R read.csv and subset operations on copies of comments and posts can verify exclusions and counts without additional packages. Isolate full script because line 22 clears workspace and line 688 saves an image. (inference)

## Can it be made to work the way the paper describes?
Partly. Deposited data support outcome analysis after repairs. Field intervention and upstream classification cannot be verified from final tables alone. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not refit models, verify p-values or reconstruct moderation logs. The file ends with save.image, contrary to a prior review claim.

## Earlier project work used

Round 6 reading note GOV-324. Reading note C23 and PDF p.4 concern spoiled blocks and the two discussion strata. REPORT-2.md FY-20 corrects the separate-stream interpretation. At repository root, 08.13.2016.generate-random-assignments-sticky_experiment_1.R:1–25 sets one seed, then generates the non-AMA and AMA lists in order.

An allocation replay needs blockrand from CRAN, the historical R random-number settings and the original order (inference). Keep the article and Q&A block sizes of ten and six separate. Rebuilding those lists does not verify actual assignments or the 24 exclusions. No extra package is needed for a CSV-only count.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-6-library-reading/run/notes/GOV-324.md`. [Unit source lines](../work/earlier-sources.md#p-gov-324) cover the matching facets and corrections. Source key for the indexed passages below.

D11 — 46,79,89,112,137 · D12 — 39,73 · D13 — 11,34,58 · D15 — 42,93,124 · D16 — 63,95,236,241 · D17 — 7,45,55,82 · D48 — 20,268,322,333,374,435 · D49 — 77–79,176,232 · D50 — 58

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
