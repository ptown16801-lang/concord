# P-GOV-327: Voting or Consensus? Decision-Making in Multi-Agent Debate

> [Study index](../../README.md) · [327 sources](../../README.md#p-gov-327) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-327 [source record](../../README.md#p-gov-327) (historical locator `ACL-2025.findings-acl.606__Voting_or_Consensus_Decision-Making_in_Multi-Agent_Debate.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-327) (historical locator `decision-protocols`) at `fd6f7c4146c29c620dc2fc56a9305e353262ce2a`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Experiments compare voting and consensus with Llama 3 8B and 70B, six knowledge and reasoning datasets, and a five-turn limit in the first experiment (pp. 3–5).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Templates need numeric substitution | p. 9 sampled subsets | experiment1.json:11 and line 11 of experiment2-1.json, experiment2-2.json, experiment2-3.json and experiment3.json use bare `<SAMPLES FOR DATASET>`. | undocumented step | cannot tell (inference) | Render integer counts and validate the resulting JSON. README.md:38–44 already calls for substitution. | high |
| 2 | Protocol logic external | pp. 3–5 debate protocols | README.md:25–29 specifies `pip install mallm` without a version. experiment1.json:26–27 names approval_voting. | version or dependency problem | cannot tell (inference) | Identify and pin the study MALLM version and verify protocol defaults and stopping behavior against paper examples. | high |
| 3 | Sample and evaluation provenance absent | pp. 4,9 six datasets and subsets | experiment1.json:5–9 contains `<DATASET NAME>` and placeholder endpoint. README.md:31–32,56–58 leaves datasets and metrics to user. | missing file or data | cannot tell (inference) | Supply exact sample IDs, converted datasets, task templates and metric map plus a local secret binding for each server. | high |
| 4 | Run outputs risk collisions across conditions | pp. 3–4 multiple models and datasets | experiment1.json:17–27 repeats fixed results paths such as `results/baseline.json` across template instantiations. | other | cannot tell (inference) | Namespace rendered paths by dataset, model and replicate unless the pinned runtime does this. | medium |
| 5 | Study context depends on external defaults | pp. 3,20 two visible turns | experiment1.json:2–27 declares max_turns only for the time bound, while experiment2-1.json:12–14 and experiment2-2.json:12–14 specify ten visible turns | undocumented step | cannot tell (inference) | Explicitly set visible_turns_in_memory to two for the main treatment and retain ten in the named sweeps. Check rendered history with the pinned runner. | high |

## What running it would need

README.md:22–32 specifies Python ≥3.9 and PyPI mallm. Obtain MMLU, MMLU-Pro, GPQA, SQuAD 2.0, StrategyQA and MuSR in MALLM format and Meta Llama 3 Instruct 8B/70B endpoints and keys. experiment1.json:2–13 specifies three repeats, five turns and concurrency 200. Calls depend on missing runtime, samples and early exit.

## What could run offline without model calls

(inference) No standalone executable here. Standard JSON parsing after rendering can verify protocol names and fields. Offline suitability of external evaluation is unknown.

## Can it be made to work the way the paper describes?

Partly (inference). Templates expose treatment choices. Runtime and historical sample details are missing.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. External MALLM behavior, exact result reconstruction and all challenge prompt variants.

## Earlier project work used

Round 2 note, claims and voting theme:55, Round 3 synthesis:107, F-16:29 and FX-30 support the distinction between configuration and execution. FY-45 points to a sibling transcription, ../in-paper-code/GOV-327.md:22. The paper confirms its two-turn default. A five-turn debate ceiling does not determine visible history.

Reading notes — `rounds/reading-round-2/notes/GOV-327.md`. [Unit source lines](../work/earlier-sources.md#p-gov-327) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 357–396 · D2 — 63,65,95,127,156 · D5 — 5,11,29,31,55,65,67 · D10 — 15,43,69,107 · D15 — 69,126 · D17 — 13,63 · D49 — 85 · D50 — 83

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
