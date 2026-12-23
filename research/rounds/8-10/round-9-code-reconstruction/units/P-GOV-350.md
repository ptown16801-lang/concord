# P-GOV-350: Point of Order: Action-Aware LLM Persona Modeling for Data-Grounded Civic Deliberation

> [Study index](../../README.md) · [350 sources](../../README.md#p-gov-350) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-350 — [source record](../../README.md#p-gov-350) (historical locator `ARXIV-2511.17813.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-350) (historical locator `printed listing GOV-350.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H287,358,377–391 describe speaker attribution from video, profile and topic extraction and multilabel action tagging. H477 and H782–803 compare tuned models and institutional behavior.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. The paper explicitly limits distribution of some inputs. See the access details below.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No speaker pipeline | H358,377 link speakers and select 25 longest monologues | `GOV-350.md:8–14` assumes numbered monologues | missing file or data | cannot tell (inference) | Recover attributed turns and stable speaker IDs, rank by length and retain source offsets. | high |
| 2 | No segmentation or tagging loop | H384–391 use 1,024-token chunks and 15–30 tags | `GOV-350.md:41–66` summary and consolidation templates | prompt only (described as if executed) | cannot tell (inference) | Bind tokenizer, chunk in order and apply the meeting taxonomy to individual turns with multilabel validation. | high |
| 3 | Clock ablation undefined in driver | Appendix I Fig. 17 | `GOV-350.md:169–184` shared instruction always requests time even though one example omits it | other | cannot tell (inference) | Render separate templates stripping timestamps and the time rule together for the control. | medium |
| 4 | Training and evaluation absent | H477,782–803 model comparisons | `GOV-350.md:137–164` persona and simulation prompts | missing file or data | cannot tell (inference) | Restore tagged and untagged training formats, adapter settings, held-out splits and scoring scripts. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3, video and transcription tools or original DC Appeals, Albemarle and Waipā transcripts, GPT-5 via OpenAI key, PEFT stack and LLaMA 3.1 70B, Qwen 2.5 72B, GPT-OSS 120B weights. One summary request per chunk plus consolidation if unbatched.

H480 specifies tagged and untagged QLoRA, a learning-rate and LoRA alpha search, five epochs and selection by held-out perplexity. H3855 states CC BY 4.0 datasets and MIT code. H3862 explicitly excludes redistribution of original videos. Seek the derived package first (inference).

## What could run offline without model calls

No runnable script. A fixture could check agenda order and leakage of timestamps into the control. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Templates specify much of the input. Reproducing the measurements also requires identity linkage and trained adapters.

## What I did not check

No execution, outside releases, service availability or outcome replication. Did not inspect every figure-only training example or validate speaker matches.

## Earlier project work used

Round 2 reading note `GOV-350.md`, claims-round2.jsonl C08, C42, theme 4, memory A:88, checks-on-power B:48 and FX-64, and Round 8 F-01. GOV-350.md:5–66,137–185 supplies prompts. The paper’s release statement applies outside this extract. The omission of raw video is explicit, with original recording terms cited. There is no corresponding evidence of deliberate source-code suppression.

Reading notes — `rounds/reading-round-2/notes/GOV-350.md`. [Unit source lines](../work/earlier-sources.md#p-gov-350) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1361–1404 · D2 — 127 · D6 — 21,29,59 · D11 — 72,118 · D12 — 48 · D13 — 30,42,53,59 · D15 — 88,137 · D16 — 227 · D17 — 63,117 · D49 — 119

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
