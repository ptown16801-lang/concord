# P-GOV-326: An Electoral Approach to Diversify LLM-based Multi-Agent Collective Decision-Making

> [Study index](../../README.md) · [326 sources](../../README.md#p-gov-326) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-326 [source record](../../README.md#p-gov-326) (historical locator `ACL-2024.emnlp-main.158__An_Electoral_Approach_to_Diversify_LLM-based_Multi-Agent_Collective_Decision-Making.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-326) (historical locator `GEDI`) at `0b13dc8c0204f5fc7cc0b19365673f84efd8bd42`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Ranked ballots are collected and aggregated, including random ballot and a dictator reviewing other ballots (pp. 4–5). Table 2 compares MMLU, MMLU-Pro and ARC-Challenge (pp. 6–7).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Missing experiment pipeline | pp. 5–7 dictator consultation and benchmark scores | README.md:3–9 lists tally and examples. gedi.py:62–72 maps `blind_dictatorial` but no consultation driver. | missing file or data | cannot tell (inference) | Add benchmark loader, prompt and parse stage, second-stage dictator call and scorer. Save original ballots and reference answers. | high |
| 2 | Empty or malformed profile | pp. 4–5 ballots and random selection | gedi.py:29,74–85 indexes preference directly and calls `random.choice(profile)` after silent filtering. | bug | oversight (inference) | Check field presence and report rejects. Return explicit no-result on empty retained set for ballot-dependent rules. | high |
| 3 | Range scores can shift or be incomplete | pp. 4–5 ballot alternatives | gedi.py:28,36–39,162–167 applies `A.sort()` and validates scale only before positional tally. | bug | oversight (inference) | Compare sorted copies, preserve original choice order and require one score per alternative. | high |
| 4 | Single-choice dispatch fails for nonempty profiles | p. 4 single ballots | gedi.py:62–77,93 uses `single_select` but omits the key from dispatch. | bug | oversight (inference) | Map that key to single_select and require exactly one valid choice and handle an empty profile explicitly. | high |

## What running it would need

Python 3 (no pin found), standard random and PyPI numpy (gedi.py:1–2). Showcase needs zero calls. Full experiment needs three benchmark datasets, model access including Llama and GLM variants (p. 7) and provider credentials if hosted. No client, key format or call total recoverable from this tally.

## What could run offline without model calls

(inference) showcase_examples.py feeds prepared profiles into cdm. Compare plurality and Borda against hand counts, then exercise range with unsorted labels and short vectors separately.

## Can it be made to work the way the paper describes?

Partly (inference). Tallying is directly accessible. Prompting and experiment reproduction need new code.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All tie and cycle cases, exact dataset splits and model deployments.

## Earlier project work used

Round 2 note and claims on ranked preferences, voting theme, F-04:137, FX-28–29 and FY-21–24 refine gaps 3–4. At gedi.py:24–46,74–80,162–173 an in-scale short vector survives validation and then indexes past its end. Extra in-scale entries beyond the alternatives are ignored during tally. The missing dispatch key blocks nonempty profiles. An empty one reaches random.choice on an empty list (93–99). Validate exactly one choice before indexing. The paper’s single ballots can also be derived from rankings (p. 4). No extra identity check is implied by the tally interface.

Reading notes — `rounds/reading-round-2/notes/GOV-326.md`. [Unit source lines](../work/earlier-sources.md#p-gov-326) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 324–356 · D5 — 5,11,27,63,65,67 · D10 — 9,42,69,81 · D17 — 12,67,86 · D48 — 391,429 · D49 — 83–84 · D50 — 59–62

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
