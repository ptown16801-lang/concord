# P-GOV-339: PoliCon: Evaluating LLMs on Achieving Diverse Political Consensus Objectives

> [Study index](../../README.md) · [339 sources](../../README.md#p-gov-339) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-339 [source record](../../README.md#p-gov-339) (historical locator `ARXIV-2505.19558__PoliCon.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-339) (historical locator `PoliCon`) at `e881161d028ec49ec3b4dcca2b0585afdf9f5357`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

An LLM judge supplies party support scores from 0 to 9 before social-choice aggregation (p. 5). The threshold formulas and evaluator are in study source

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Failed judgments receive real scores | p. 5 party support | evals/eval_agent.py:90–106,125–141 changes temperatures and appends `4` after eleven failures. | bug | oversight (inference) | Keep invalid responses separate and flag missing judgments. Preserve a legacy-score comparison. | high |
| 2 | Partial or invalid score accepted | p. 5 integer 0–9 | evals/eval_agent.py:86–88,121–123,143 does `party_scores.append` before explanation lookup and lacks a range check. | bug | oversight (inference) | Validate integer range and explanation before appending a complete pair once. | high |
| 3 | Two-thirds boundary differs | HTML:547 formula ≥6.67, prose more than two-thirds | evals/get_voting_result.py:6–10,30–33 uses inclusive `20/3`. | other | cannot tell (inference) | Document which convention governs. Compare exact equality, 6.668 and 6.67 under both rules. | high |
| 4 | Explanation schema differs | p. 5 judge evaluation | runner/task_runner.py:231,264 writes `eval_explainations` versus eval_explanations. | bug | oversight (inference) | Write one canonical key and support the old spelling on read. | high |
| 5 | Partial runs can be skipped | pp. 3,5 model evaluation | runner/task_runner.py:199–202,287–301 checks `os.path.exists` on details and saves them before dividing by len(scores). | bug | oversight (inference) | Reject empty runs, validate counts and mark complete only after both outputs are saved. | high |
| 6 | Dependency list assumes SSH access | p. 3 multi-model experiments | requirements.txt:2 includes `git+ssh` for aclpubcheck. | version or dependency problem | cannot tell (inference) | Separate publication tooling from inference dependencies after checking imports. | high |
| 7 | Strict prompt versus inclusive scoring | HTML:549–550 formula u≥5 | runner/task_prompts.py:26–28 says `more than 50%`. evals/get_voting_result.py:6–15,30–33 accepts equality. | other | cannot tell (inference) | Align prompt to the formula and report legacy treatment separately for exact ties. | high |

## What running it would need

README.md:83–99 suggests Python 3.10, repository import path and OpenAI-compatible key/base. requirements.txt includes openai 1.108.2, torch 2.5.1, transformers 4.51.3 and vllm 0.6.5 from package indexes plus GitHub tooling. Use datas/task_datas and selected generator weights or provider. utils/call_gpt.py:16 uses GPT-4o-mini-2024-07-18. Per resolution expect two judge calls per party before retries, up to 22 outer attempts per party, plus drafting (evals/eval_agent.py:83–143,148–170).

## What could run offline without model calls

(inference) evals/get_voting_result.py:1–40, utils/get_weighted_sum.py and utils/swf.py use Python standard operations. Synthetic weights, stances, veto party and scores can verify threshold equality, veto conjunction, minimum and mean with no downloads on Python 3.10.

## Can it be made to work the way the paper describes?

Yes (inference) for the evaluation procedure with a verified judge and explicit invalid-response policy. Historical score equivalence is unproven.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All task data, historical trends, provider-side retry counts and GPU installation compatibility.

## Earlier project work used

Round 2 note and claims, synthesis:79, checks-on-power B-concord-use.md:31 and C-build.md:51, F-04 and FX-48 distinguish drafting evaluation from legislative voting. The paper p. 6 uses strict prose but inclusive veto mathematics. evals/get_voting_result.py:6–15,27–33 gives the single-party diagnostic a threshold of five. The combined veto test requires six for that party and five overall. runner/task_runner.py:242–243,265–276 counts the combined result. Keep those two outputs separate and test the exact boundary offline (inference). No extra veto scoring defect established.

Reading notes — `rounds/reading-round-2/notes/GOV-339.md`. [Unit source lines](../work/earlier-sources.md#p-gov-339) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 835–879 · D2 — 79 · D6 — 5,21,35 · D10 — 11,50,73,95 · D11 — 19,85,113 · D12 — 31 · D13 — 14,28,51 · D17 — 20 · D48 — 392 · D49 — 103

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
