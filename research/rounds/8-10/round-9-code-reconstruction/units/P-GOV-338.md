# P-GOV-338: Reputation as a Solution to Cooperation Collapse in LLM-based MASs

> [Study index](../../README.md) · [338 sources](../../README.md#p-gov-338) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-338 [source record](../../README.md#p-gov-338) (historical locator `ARXIV-2505.05029__Reputation_as_a_Solution_to_Cooperation_Collapse_in_LLM-based_MASs.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-338) (historical locator `RepuNet`) at `a2d7bc6163567853bdc926bbc22fd0f48a9c5f00`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Direct encounters and indirect gossip shape reputation across the prisoner’s dilemma, voluntary participation and investment scenarios (p. 1 and study source

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Required local configuration absent | Fig. 1 simulation inputs | start.py:25 imports utils. scripts/run_simulation.py:21 needs `fs_storage`. .gitignore:32 excludes utils.py. README.md:123 directs user configuration. | missing file or data | cannot tell (inference) | Supply a nonsecret configuration template including storage path, model, API base and environment lookup. Documented local configuration is evidence of exclusion, not intentional suppression of research. | high |
| 2 | Seed discovery differs | HTML:303 scenario comparisons | scripts/run_simulation.py:37–39,67–78 derives `investment` and sign_up paths and regenerates when absent. .gitignore:19–22 and sim_storage/ contain invest_seed and sign_seed. | bug | oversight (inference) | Map scenarios to existing step_0 directories explicitly and require confirmation before generating a different cohort. | high |
| 3 | Gossip helper assumes a mapping | Fig. 1 gossip | reputation/gossip_database.py:24,52,61 initializes and appends to a list, then uses `self.gossips.items()`. | bug | oversight (inference) | Iterate directly over records and verify expected fields. Main simulation dependence unconfirmed. | high |
| 4 | Finish command lacks promised checkpoint | Fig. 1 evolving state | start.py:459–476 comments out `self.save()` for fin but supports explicit save. Other saves at 231,310,391. | bug | oversight (inference) | Save on finish if dirty or correct the command description. | high |
| 5 | Parameter does not select engine | p. 1 model-driven interactions | prompt_interface.py:13–15,55–73 explicitly ignores `engine` in gpt_param and uses resolved model. | setting has no effect | cannot tell (inference) | Use one validated model setting, reject conflicting engine values and require an explicitly trusted API base. | high |
| 6 | Investment context lost on reload | p. 5 investor and trustee interaction, restart is a release feature | persona/persona.py:15–40,71–77 initializes two empty role lists and omits them from save. task/investment/prompt_template/run_gpt_prompt.py:31,108 reads both | bug | oversight (inference) | Persist the latest interaction per role with the same committed step and flag missing legacy context. | high |

## What running it would need

Python ≥3.13. pyproject.toml:6–24 lists infomap, ipykernel, matplotlib, networkx, numpy, openai, pandas, pip, ruff, seaborn, statsmodels and tqdm with a Tsinghua PyPI mirror. Local sim_storage/profiles.json and three seeds. Configure OpenAI-compatible credentials and approved endpoint. The fallback points to a third-party host (prompt_interface.py:15). Do not send keys there implicitly. Calls vary by interactions and gossip.

## What could run offline without model calls

(inference) reputation/gossip_database.py:9–15,23–54 permits synthetic sign-up condition and gossip list checks with local fixtures, NumPy and isolated output. This tests storage behavior without generating messages.

## Can it be made to work the way the paper describes?

Partly (inference). Launch and seed selection are repairable. Matching original backend and trial histories is unresolved.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. Full cohort contents, all wrapper imports, gossip helper reachability and every treatment combination.

## Earlier project work used

Round 2 note and claims, comparable-simulations theme, memory A-evidence.md:49 and B-concord-use.md:35, F-29:181, FX-120 and FY-44 led to a separate check of loaded investment state. Even a fully written snapshot can lack role history. Compare next-prompt inputs before and after a reload (inference). The paper describes the game, without a verified promise of exact restart.

Reading notes — `rounds/reading-round-2/notes/GOV-338.md`. [Unit source lines](../work/earlier-sources.md#p-gov-338) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 808–834 · D2 — 23,110 · D3 — 11,28,44 · D9 — 15,42 · D10 — 21,49,71,73,77,95,102,113 · D15 — 49,58,83,132 · D16 — 35,239 · D17 — 19,57,59,80 · D49 — 180 · D50 — 82

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
