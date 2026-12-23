# P-GOV-331: LLM Voting: Human Choices and AI Collective Decision-Making

> [Study index](../../README.md) · [331 sources](../../README.md#p-gov-331) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-331 [source record](../../README.md#p-gov-331) (historical locator `ARXIV-2402.01766__LLM_Voting_Human_Choices_and_AI_Collective_Decision-Making.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-331) (historical locator `LLM_voting`) at `409d41c322f77ad0929d8316b623d4814331a34c`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Four voting formats use project identifiers, cumulative normalization and Borda scores (p. 4). Temperature varies from zero to two in half steps (p. 5).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Launch paths conflict | p. 4 human project experiment | README.md:35–38 changes to scripts/ while scripts/pb_voting_basic.py:371 reads `data/lab_meta.csv` in working directory. Data is one level up. | bug | oversight (inference) | Resolve inputs and output roots against repository path and document module launch from root. | high |
| 2 | Missing dependency | p. 5 model runs | llm/api.py:6 imports `dotenv`, absent in requirements.txt:1–13. | version or dependency problem | cannot tell (inference) | Add python-dotenv to the tested environment. | high |
| 3 | Model label can misidentify results | pp. 4–5 model comparison | scripts/pb_voting_basic.py:368,375 uses `llama2_cot` for paths. llm/api.py:12–24,62 chooses GPT-4 with key. | setting has no effect | cannot tell (inference) | Choose endpoint and artifact label from one verified model setting. | high |
| 4 | Only one condition enabled | pp. 4–5 formats and temperature | scripts/pb_voting_basic.py:369–370,383–393 selects `[1]`, kapp and CoT. | undocumented step | cannot tell (inference) | Parameterize model, temperature, method, rationale and presentation, with separate output names. | high |
| 5 | Five choices only requested | p. 4 exactly five | scripts/pb_voting_basic.py:59,314–318 counts a set of `selected_projects` without cardinality check. | prompt only (described as if executed) | cannot tell (inference) | Record raw outputs and invalid status before deciding whether to include them. Report strict and original tallies separately. | high |
| 6 | Duplicate identifiers overwrite | p. 4 normalized ten points and five ranks | scripts/pb_voting_basic.py:142–151 assigns `votes[int(project_id)]` and builds a rank dictionary without uniqueness checks. | bug | oversight (inference) | Reject duplicate ranks and validate point conservation after grouping. | high |
| 7 | Reversed identifiers disagree | pp. 6–7 presentation order | scripts/pb_voting_basic.py:314–321 counts displayed IDs before applying `25 - p` to saved votes. | bug | oversight (inference) | Map to original IDs before both aggregation and storage. | high |

## What running it would need

Python 3 (no exact pin seen), PyPI requirements.txt including pandas 2.1.1, numpy 1.26.1, requests 2.31.0 and PyYAML plus missing dotenv dependency. Local data/lab_meta.csv and human voting files. OPENAI_API_KEY for GPT-4-1106-preview or local server on port 8000 with verified Llama weights. Default 180 × 2 = 360 chat requests before failures (scripts/pb_voting_basic.py:12,256–301 and agent/agent.py:15–19).

## What could run offline without model calls

(inference) Isolate parse_cumu_votes, parse_rank_votes and borda_score (scripts/pb_voting_basic.py:136–162) on saved or constructed ballots and check point totals.

## Can it be made to work the way the paper describes?

Partly (inference). Tally repair is tractable. Historical server identity and exclusion rules require additional evidence.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All exported ballots, analysis notebook cells and actual provider versions.

## Earlier project work used

Round 2 note and claims, memory B-concord-use.md:201, F-04:64 and FY-05 clarify the reasoning treatment. The paper’s Addition of Chain-of-Thought section intentionally delays project disclosure. scripts/pb_voting_basic.py:279–301,327 elicits and stores a separate first response, then presents the projects. agent/agent.py:15–22 stores both messages. Recount project IDs from the ballot response only (inference). This corrects the earlier single-reply generalization and leaves the 360-request estimate unchanged.

Reading notes — `rounds/reading-round-2/notes/GOV-331.md`. [Unit source lines](../work/earlier-sources.md#p-gov-331) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 520–550 · D5 — 5,59,67 · D10 — 3,10,33,46,75,85,99 · D15 — 72,81,129 · D16 — 46,201,217,238,245 · D17 — 16,63,69,79,87 · D48 — 9,76,246,354,356,391,429 · D49 — 92,178 · D50 — 43,63–64

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
