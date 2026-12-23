# P-GOV-200: Emergent social conventions and collective bias in LLM populations

> [Study index](../../README.md) · [200 sources](../../README.md#p-gov-200) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-200 [source record](../../README.md#p-gov-200) (historical locator `Emergent_social_conventions_and_collective_bias_in_LLM_populations.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-200) (historical locator `AI-norms`) at `e57aeef151a46108fd1521c66e345e557e57dbf6`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Paired agents choose names with limited personal history, receive matching rewards and face a committed minority (p. 3). Figure 2B (p. 5) separates empty-memory preference from collective bias.

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Bias sample truncated | Fig. 2B, p. 5 uses 10,000 except 5,000 for Llama-3-70B-Instruct | runner.py:49 fixes `repeats=5000` for all models. simulation_module.py:76 stops at that total. | bug | oversight (inference) | Set a target per model and record it in the output. | high |
| 2 | Baseline checkpoint can fail | p. 3 repeated pair play | runner.py:60,71 prefixes `temporary_` to data/... but temporary_data is absent. simulation_module.py:140 opens for writing. | bug | oversight (inference) | Prefix the basename only and ensure its parent exists. | high |
| 3 | Default omits conditions | p. 3 W=10, H=5 and adversarial trials | config.yaml:8,20–21 sets `[0]` and Q/M only. runner.py:160–164 routes zero to bias. | undocumented step | cannot tell (inference) | Supply separate paper presets including the ten-name pool, positive minority sizes and associated baselines. | high |
| 4 | Request can stall | p. 3 repeated choices | run_API.py:32,41,70 uses `requests.post` without timeout and overload loops. | external service or model needed | cannot tell (inference) | Bound attempts and timeouts and record incomplete pairs before resuming. | high |
| 5 | Failed resume can restart a trial | p. 3 retained interaction history | utils.py:54–60,102–108 catches all load failures via bare `except` and returns empty state. | bug | oversight (inference) | Initialize only on missing file. Halt on unreadable history and keep the original intact. | high |
| 6 | Prompt text can supply a choice | p. 3 compare independent outputs | run_local.py:52–78 decodes the complete decoder sequence and scans all quoted options, retaining the last matching option in options order | bug | oversight (inference) | Slice away input tokens before decoding. Require one valid answer, retain malformed completions separately. | high |

## What running it would need

Python 3 (exact version unspecified), PyYAML, munch, networkx, requests per utils.py:1–9 and run_API.py:1–32. Download missing packages from PyPI. Supply config.yaml and writable data/. Hugging Face inference token for Meta-Llama-3.1-70B-Instruct (config.yaml:26–31), or huggingface-hub, torch, transformers, quantization support and weights for local inference (run_local.py:7–20). Fresh default starts with 5,000 choices then two per baseline encounter across ten runs before retries (simulation_module.py:76–87,118–125).

## What could run offline without model calls

(inference) utils.py:62–100 get_outcome, update_dict and has_tracker_converged can check equal versus unequal choices and convergence on synthetic histories. Use local configuration and avoid untrusted pickles.

## Can it be made to work the way the paper describes?

Partly (inference). The game loop is present. Exact historical model serving and sample provenance remain unresolved.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. Archive payloads, all notebook cells, minority sweep completeness and model-specific response quality.

## Earlier project work used

No note or claim found in the designated reading sets. Memory synthesis C-build.md:43, Round 8 F-29:62,165 and FX-14 prompted a separate local-backend check. The API path requests return_full_text=False (run_API.py:15,22). Prompt echo is specifically a local decoding risk. The failed-load warning is visible even when recovery starts fresh.

Reading notes — none linked in PROJECTS.csv. [Unit source lines](../work/earlier-sources.md#p-gov-200) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 7,43 · D48 — 191,428 · D49 — 69,177

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
