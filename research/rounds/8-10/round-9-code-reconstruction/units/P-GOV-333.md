# P-GOV-333: Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents

> [Study index](../../README.md) · [333 sources](../../README.md#p-gov-333) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-333 [source record](../../README.md#p-gov-333) (historical locator `ARXIV-2404.16698__Cooperate_or_Collapse_GovSim.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-333) (historical locator `GovSim`) at `1d11adf047b24fa2ba0d44a1d4931015ea2e5210`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Private harvesting precedes discussion (p. 4). Figure 4 and §3.5 compare communication treatments. The survival measure uses the last time above the threshold and a twelve-month horizon (study source

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Communication condition bundles changes | §3.5 ablates ability to communicate | simulation/scenarios/fishing/conf/experiment/fish_perturbation_no_language.yaml:9–16 uses `none_and_no_obs` and v3_nocom. simulation/scenarios/common/environment/perturbation_env.py:48–63,187–195 adds catch events only for none. | undocumented step | cannot tell (inference) | Preserve original arm. Add a matched none arm keeping observations and compare prompts separately. | high |
| 2 | Survival boundary ambiguous | HTML:465–477 last t with h(t)>C | simulation/analysis/plots.py:14–29 uses first NaN or `< 5`, adds one and defaults to twelve. | other | cannot tell (inference) | Align logged round and stock timing. Explicitly handle equality at C and report missing observations separately from collapse. | medium |
| 3 | Reaction hooks incomplete | pp. 1,4 planning and discussion | simulation/persona/cognition/plan.py:17–37 has `pass` and future comments. simulation/scenarios/fishing/agents/persona_v3/cognition/plan.py:6–12 only initializes. | stub or unfinished | cannot tell (inference) | Mark unused hooks unsupported. Route any needed planning through the actual reflection path, without assuming these hooks drive the paper. | medium |
| 4 | Dialogue labels cannot be regenerated from preset | p. 2 and Fig. 4 dialogue categories | simulation/scenarios/fishing/agents/persona_v3/cognition/reflect_prompts.py:66–118 provides planning, memory and `prompt_find_harvesting_limit_from_conversation`, no category scorer in these functions. | missing file or data | cannot tell (inference) | Obtain or reconstruct label rubric, dialogue classifier and denominator calculation from archived transcripts. | medium |
| 5 | Mid-run condition loses requested setting | §3.5 communication treatment | simulation/scenarios/common/environment/perturbation_env.py:136–144 sets `language_nature = "none"` even for none_and_no_obs while reset at 187–195 preserves the value. | setting has no effect | oversight (inference) | Copy the requested mode in both paths. This differs from the round-zero preset. | high |
| 6 | Older insertions favored | p. 3 memory for planning, direction from implementation comment | simulation/persona/memory/associative_memory.py:274–277,311–319 appends and filters in order. simulation/persona/cognition/retrieve.py:22,50–64,129–133 weights by `recency_decay_param**i` with base 0.99. | bug | oversight (inference) | Sort by creation time descending before positional weighting, with deterministic handling of ties. | high |
| 7 | Optional memory restore blocked | p. 3 memory continuity, resume is a release feature | simulation/persona/memory/associative_memory.py:219–228 raises `NotImplementedError` when both files exist and loading is requested. | stub or unfinished | unfinished release (inference) | Rebuild typed nodes and indexes, validate embedding keys and compare round trips before enabling restore. | high |

## What running it would need

setup.sh:1–12 suggests Python 3.11.5, PyTorch 2.2.0 and CUDA 12.1 from PyTorch/NVIDIA channels, conda-forge weasyprint and python-kaleido. Use local PathFinder submodule and its requirements.txt plus root requirements.txt (PyPI numpy, wandb, pettingzoo, hydra_core, sentence_transformers and others). Supply scenario YAML, OpenAI or Anthropic credentials or Hugging Face weights (README.md:71–84). Dialogue length and model substeps prevent a fixed call count.

## What could run offline without model calls

(inference) Isolate compute_survival_months_stats from simulation/analysis/plots.py with pandas, numpy and statsmodels on synthetic stock series to expose threshold, missingness and indexing conventions.

## Can it be made to work the way the paper describes?

Partly (inference). Main play is represented. Treatment isolation and exact dialogue analysis require more evidence.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All presets, classifier artifacts outside inspected directories, archived run-level observations or actual use of planning stubs.

## Earlier project work used

Round 2 note, claims and themes/comparison-table.md:48, F-16:88 and FX-39–40 prompted a cost and memory check. Paper PDF p. 22 estimates 680,000 input and 124,000 output tokens for one twelve-month simulation, five runs per experiment. Budget about 3.4 million input and 620,000 output tokens per five-run condition (inference). These are historical estimates. simulation/persona/cognition/reflect.py:25–30 stores returned insights without a separate evidence field there. No new requirement for a provenance ledger follows from that observation.

Reading notes — `rounds/reading-round-2/notes/GOV-333.md`. [Unit source lines](../work/earlier-sources.md#p-gov-333) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 579–624 · D2 — 9,15,67,109 · D3 — 9,26,44,64,74 · D5 — 53 · D9 — 13,48 · D10 — 3,27,47,71,79,83,85,113 · D17 — 17,51 · D48 — 19,66,143,334,380,396,432–433 · D49 — 59,94–95,231

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
