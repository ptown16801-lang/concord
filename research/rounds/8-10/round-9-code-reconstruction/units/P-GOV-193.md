# P-GOV-193: Understanding Dynamics of Polarization via Multiagent Social Simulation

> [Study index](../../README.md) · [193 sources](../../README.md#p-gov-193) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-193 — [source record](../../README.md#p-gov-193) (historical locator `Understanding_Dynamics_of_Polarization_via_Multiagent_Social_Simulation.pdf`). Code: [code record](../../README.md#p-gov-193) (historical locator `MultiAgent-Social-Simulation`) (REGISTER-FILES.csv revision `64e5dcbf7160`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 4–7 describe cascading posts, feedback on the spreader and stance updates over a Facebook graph. Pages 10–11 compare initial and final populations.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 193-1 | Graph input | 4,039 nodes and 88,234 edges p.6 | Data.py:38 opens ../../data/facebook_combined.txt while data/facebook_graph.txt is shipped | missing file or data | cannot tell (inference) | Parameterize path and verify parsed counts before substitution. | high |
| 193-2 | Tolerance initialization | Tolerance experiment pp.7–11 | Exp2_TOL.ipynb:93,267 omit seed required by Data.py:15 and NetworkInformationDiffusionModel.py:23 | bug | oversight (inference) | Thread run seed through both constructors and callers. | high |
| 193-3 | Tolerance corpus | About 5,000 posts p.7 | Exp2_TOL.ipynb:122 requests absent posts_1.csv. create_initial_data.ipynb:252 uses generate_posts(2000, 6) | missing file or data | cannot tell (inference) | Validate and reuse data/post_conf.csv:1 (4,992 data rows, stance and issue) from Exp1_SE.ipynb:493 for both arms if balanced. | high |
| 193-4 | Activity | Summed sanctions p.5 | Exp1_SE.ipynb:157 and Exp2_TOL.ipynb:196 divide by len(lab) | bug | oversight (inference) | Use sum for activity, keep satisfaction separate. | high |
| 193-5 | Stance | Directional contributions pp.5–6 | Exp1_SE.ipynb:177–194 uses abs and differences of region means | bug | oversight (inference) | Use absolute distance for thresholds only, then sum signed equation terms and specify singular cases. | high |
| 193-6 | Cascade write loss | Multiple spreaders receive feedback pp.5–6 | Exp1_SE.ipynb:153–162 starts each update from data.copy() | bug | oversight (inference) | Read one snapshot and accumulate writes in updated_data, then sync graph. | high |
| 193-7 | Author pool | Aligned sharing p.6 | Exp1_SE.ipynb:71–82 checks <= 0 then filters < 0 | bug | oversight (inference) | Check actual eligible pool for emptiness before sampling. | high |
| 193-8 | Neutral role | Zero aggregate POV ceases participation p.6 | Agent.py:54–69,114–116 uses issue stance without aggregate gate | bug | oversight (inference) | Apply explicit neutral check at receipt and author selection. | medium |
| 193-9 | Library drift | Simulation pp.6–7 | Exp1_SE.ipynb:180 uses DataFrame.append, Agent.py:10 uses mesa.time | version or dependency problem | cannot tell (inference) | Pin compatible pandas before 2 and Mesa with RandomActivation or replace APIs. | high |
| 193-10 | Replicates | Ten runs per configuration p.8 | Exp1_SE.ipynb:537–552 selects seed 15 and skips one case if seed 3 is restored. Exp2_TOL.ipynb:516 uses range(1,6) | setting has no effect | cannot tell (inference) | Supply common ten-run manifest, remove skip unless verified data already exist and check condition counts. | high |
| 193-11 | Satisfaction | Accumulated sanctions pp.8,15 | Exp1_SE.ipynb:138,157,162 uses 0.1 times mean rather than sum | bug | oversight (inference) | Feed unnormalized sum to satisfaction update too. | high |
| 193-12 | High tolerance | Discard beyond 30% p.9 | Exp2_TOL.ipynb:226,513–514 retains rejection tail above 1.7 | other | cannot tell (inference) | Separate literal discard variant from general two-tail rule and specify scale. | medium |
| 193-13 | Primary polarization | Morales index p.7 | Exp2_TOL.ipynb:388,421,424 appends RMS with compute_polarization commented out | stub or unfinished | cannot tell (inference) | Restore Morales series and export independently as in Exp1_SE.ipynb:393. | high |
| 193-14 | Homophily | Twenty equally spaced groups p.8 | Exp1_SE.ipynb:382 and Exp2_TOL.ipynb:411 round tenfold inclination, permitting −10 to +10 inclusive | bug | oversight (inference) | Use twenty fixed intervals with right endpoint in last interval. | high |
| 193-15 | Statistical provenance | Table 4 p.12 labels H 4.00 as polarity, p < 0.01 | statistical_tests.ipynb:446,455–463 shows H 4.001361 with p 0.045464 under network_homophily | other | cannot tell (inference) | Bind each result to its metric and source CSV, regenerate table with unrounded p-values and compare. | medium |

## What running it would need
Python 3 notebooks, minor unconfirmed. Agent.py:3–14 and Exp1_SE.ipynb:16–34 imply Mesa, NumPy, pandas, matplotlib, NetworkX and seaborn from PyPI plus Jupyter. statistical_tests.ipynb:427,455 adds scipy and pingouin. Supply graph, initial_data files and corrected posts. No model, keys or calls.

## What could run offline without model calls
All numerical work including compute_sanction_score and network diffusion after input repairs. Check one two-spreader cascade against hand sums. (inference)

## Can it be made to work the way the paper describes?
Yes for the specified mechanisms. Reconstructing original random streams is uncertain because Agent.py:38 reseeds per agent and Exp1_SE.ipynb:537 selects only seed 15. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not reconcile all saved trajectories, statistical tests or graph identities.

## Earlier project work used

Round 5 reading note GOV-193. Note C11 and the Round 8 first correction FX-12 led to a check of feedback direction. The paper p.5 defines a sanction by a recipient toward the immediate sender. Agent.py:108–116 computes that score and writes a weighted edge in that direction. No reversal patch is warranted (inference).

Facet F-29 line 44 distinguishes receipt from forwarding. Exp1_SE.ipynb:294–302 counts spreaders plus disinterested agents and omits still-pending recipients. Record pending-state counts at closure before using this field as reach (inference). No evidence here establishes nonzero pending counts in published runs.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-5-library-reading/run/notes/GOV-193.md`. [Unit source lines](../work/earlier-sources.md#p-gov-193) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 38 · D48 — 21,346,372,374 · D49 — 67

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
