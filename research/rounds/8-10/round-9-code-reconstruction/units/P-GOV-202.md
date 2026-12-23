# P-GOV-202: AI agents can coordinate via majority-following beyond human scale

> [Study index](../../README.md) · [202 sources](../../README.md#p-gov-202) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-202 [source record](../../README.md#p-gov-202) (historical locator `AI_agents_can_coordinate_via_majority-following_beyond_human_scale__arXiv_preprint.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-202) (historical locator `LLMs-Opinion-Dynamics`) at `889567cc50ca708e976bbf8a3ca5c010743f40c3`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

The experiments use temperature 0.2 for main results and distinguish nonzero magnetization from complete coordination at absolute magnetization one (p. 8). Figure 6 varies temperature at N=50 (p. 13).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Population driver cannot bind arguments | p. 8 temperature control | opinion_dynamics_chatgpt.py:152,336,352 defines required `T` but passes only five arguments. | bug | oversight (inference) | Pass T as argument six. | high |
| 2 | Replicates share end state | p. 8 magnetization depends on opinion counts | opinion_dynamics_chatgpt.py:341–352 sets Na once then assigns `m, t_cons, Na` inside loop while m0 stays fixed. | bug | oversight (inference) | Keep initial Na immutable and store final count separately. | high |
| 3 | Terminal state can lag one update | p. 8 coordination criterion | opinion_dynamics_chatgpt.py:159–164,203–217 computes m before updating Na and returns `m, i, Na` at time limit. | bug | oversight (inference) | Recompute and log final m after last update. | high |
| 4 | Partial majority counted as consensus | p. 8 requires absolute m=1 | opinion_dynamics_chatgpt.py:356–359 increments counts_consensus on `m<0` or positive. | bug | oversight (inference) | Count only ±1 and mark censored runs separately. | high |
| 5 | Inset paths omit directory | Fig. 1 trajectories | plots_main_v2.py:233–234 uses bare `magnetization_0_0_150` and second file, both under data_first_plot/. | bug | oversight (inference) | Resolve files against script directory plus data_first_plot/. | high |
| 6 | Splitting budget differs | p. 3 and Fig. 1 start at 150 with ten attempted updates per person on average | opinion_dynamics_chatgpt.py:376–399 sets 300 and 7 × group size | other | cannot tell (inference) | Provide an explicit figure preset with N=150 and 10 × group size as the per-decision ceiling. | high |
| 7 | Cohesive groups keep reentering | p. 3 stop after two consecutive cohesive decisions | opinion_dynamics_chatgpt.py:377–408 iterates seven times and retains group size without a stability streak | bug | oversight (inference) | Maintain a streak by group lineage, retire after two, reset children on a split and report any remaining groups at a safety ceiling. | high |

## What running it would need

Python 3, exact version and pins unspecified. From opinion_dynamics_chatgpt.py:1–10,49–62,221 and plots_main_v2.py:1–12 obtain openai, anthropic, replicate, numpy, pandas, matplotlib, scipy from PyPI. Configure client credentials and Replicate token for active Llama route. OpenAI and Claude need adapter selection and keys. N=50 driver alone after repair allows 20 × 500 = 10,000 accepted updates, potentially more requests with retries (lines 334–352,197–216). Separate top-level experiments add traffic.

## What could run offline without model calls

(inference) Isolate load_magnetization_data and identify_stable_groups (plots_main_v2.py:46,192) with supplied trajectories and group sizes to inspect evolution and persistence. Avoid importing the live experiment driver.

## Can it be made to work the way the paper describes?

Yes (inference) for the named population procedure after repairs. Historical endpoint equivalence remains uncertain.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All supplementary fits, every trace and cross-provider parity.

## Earlier project work used

No note or claim found in the designated reading sets. Memory synthesis C-build.md:44, Round 8 F-16:23, F-29:172 and FX-15–16 led to a second comparison of the splitting experiment. The script carries group sizes forward and reinitializes each nonsingleton near half. The paper does not settle how a new issue should initialize opinions. Keep that choice explicit (inference).

Reading notes — none linked in PROJECTS.csv. [Unit source lines](../work/earlier-sources.md#p-gov-202) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 7,44 · D48 — 427 · D49 — 70–71

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
