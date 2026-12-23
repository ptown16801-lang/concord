# P-GOV-348: Can Lessons From Human Teams Be Applied to Multi-Agent Systems? The Role of Structure, Diversity, and Interaction Dynamics

> [Study index](../../README.md) · [348 sources](../../README.md#p-gov-348) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-348 — [source record](../../README.md#p-gov-348) (historical locator `ARXIV-2510.07488.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-348) (historical locator `printed listing GOV-348.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H370–381 describe flat debate and leader delegation. H410,443–449 describe judging, model families and four datasets. H262 points to a separate repository.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Undefined first consensus | Appendix A.2 Algorithm 1 | `GOV-348.md:12–15` r starts at zero and tests r−1 | bug | oversight (inference) | Short-circuit the consensus check on round zero. | high |
| 2 | Ambiguous vote | H370–372 odd teams and majority | `GOV-348.md:10–21` MajorityVote undefined | other | cannot tell (inference) | Specify handling of 1–1–1 multiclass votes, invalid answers and no majority. | medium |
| 3 | Round boundary | H370 two to four rounds | `GOV-348.md:13,33–44` inclusive zero through R | other | cannot tell (inference) | Define R as refinements or change to R total passes, then verify leader finalizes once after all replies. | medium |
| 4 | No experiment harness | H410,443–449 evaluation | `GOV-348.md:112–128` probes and scoring prompts | prompt only (described as if executed) | cannot tell (inference) | Bind dataset IDs, persona assignments and model revisions, retain answers and run judging separately. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Recover ai-agents release referenced H262 and datasets H449. Local inference stack and LLaMA, Qwen, Mistral and R1 weights per H443, OpenAI key for GPT-4o judging. Literal loops imply up to n(R+1) flat queries or (m+1)(R+1)+1 hierarchical per question before probes.

H1551 specifies temperature 0.7 for both the participating models and GPT-4o evaluator, with A800 80 GB GPUs used in the study. Equivalent hardware has not been established as necessary.

## What could run offline without model calls

New scripted replies can expose a tie and check finalization order. No callable voting function is printed. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Algorithms constrain a rebuild. Check the linked release before choosing tie and round conventions.

## What I did not check

No execution, outside releases, service availability or outcome replication. Repository contents, exact checkpoint IDs and benchmark sampling unverified.

## Earlier project work used

Round 2 reading note `GOV-348.md`, claims-round2.jsonl C04, C39, theme 2 and FX-59, and Round 8 F-01. FX-59 is supported by GOV-348.md:12–21. Early consensus can reduce flat-team calls. The hierarchy at lines 32–44 uses a different stop condition. The maximum in the run estimate remains an upper bound.

Reading notes — `rounds/reading-round-2/notes/GOV-348.md`. [Unit source lines](../work/earlier-sources.md#p-gov-348) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1272–1311 · D2 — 25 · D4 — 13,19,37,51,77,79 · D49 — 114

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
