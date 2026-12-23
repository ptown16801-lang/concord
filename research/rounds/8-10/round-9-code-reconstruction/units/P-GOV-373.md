# P-GOV-373: Loop-Back Authority in LLM Agent Teams: A Paired Experiment on Flat and Hierarchical Coordination

> [Study index](../../README.md) · [373 sources](../../README.md#p-gov-373) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-373 — [source record](../../README.md#p-gov-373) (historical locator `ARXIV-2609.14767__Loop-Back_Authority_in_LLM_Agent_Teams.pdf`). Code: [code record](../../README.md#p-gov-373) (historical locator `loop-back-authority-llm-agents`) (REGISTER-FILES.csv revision `6f26a97cafb0`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 1–4 compare two five-role teams on 43 matched products under five judges. The intended intervention changes routing and revision authority.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 373-1 | Product count | 43 pairs p.4 | run_experiment.py:41,583 defaults to 15 | undocumented step | cannot tell (inference) | Set 43 and assert eligible ASIN list. | high |
| 373-2 | Manager exposure | Flat latest output only p.3 | flat_graph.py:164–170 sends CURRENT BLACKBOARD | bug | oversight (inference) | Pass last worker event alone, preserving worker board. | high |
| 373-3 | Text controls routing | Fixed sequence and Critic approval p.3 | flat_graph.py:145–151 matches headings and hierarchical_graph.py:137–139 tests APPROVED: substring | bug | oversight (inference) | Use typed completion events and a validated verdict. | high |
| 373-4 | Budget mismatch | 9 versus 15 steps p.3 | flat_graph.py:73,140 counts both roles. hierarchical_graph.py:124–133 increments manager and guards with > | setting has no effect | cannot tell (inference) | Define shared step unit and enforce both limits before invocation. | high |
| 373-5 | Returned ID | Record actual identifier p.3 | logger.py:17–35 uses datetime.now and drops provider response metadata | missing file or data | cannot tell (inference) | Capture returned model ID, request IDs and time at invocation. | high |
| 373-6 | Pair integrity | Identical models within pair p.3 | run_experiment.py:85,386–390 skips selection seeding for explicit ASINs, lines 397–440 rewrite config and skip by ASIN and architecture | bug | oversight (inference) | Persist per-product assignments and compare immutable config before resume. | high |
| 373-7 | Setup | Pinned endpoints p.3 | README.md:51–65 lists direct provider keys and calls dataset ignored. config.py:8–9 expects OPENROUTER_API_KEY and dataset_final.json is present | version or dependency problem | cannot tell (inference) | Document active routing, checksum and build local index. | high |
| 373-8 | Analysis inputs | Judge scores and paired results p.4 | run_experiment.py:399–403 creates results tree absent in checkout, run_stats.py:16–17 imports scipy absent from requirements.txt | missing file or data | cannot tell (inference) | Pin analysis dependencies and supply original evaluation records. | high |
| 373-9 | Repaired accuracy absent from the supplied evaluator | PDF §4.3 pp.4–5 and supplement p.22 require exact variants, precision and recall across listing specifications | evaluate.py:250–285 counts only reported GPU, RAM, CPU and storage, scoring 3.0 if none are verifiable | missing file or data | cannot tell (inference) | Retain the original metric, add a separate exact-variant extractor per p.22 and count omitted ground-truth attributes as false negatives. | high |

## What running it would need
Python 3.10+ recommended README.md:40. PyPI requirements.txt lists langchain, langchain-openai, langchain-community, langgraph, chromadb, pydantic, sentence-transformers, langchain-huggingface, python-dotenv, openpyxl, streamlit, plotly. Add NumPy and SciPy. ingest.py:33–44 needs Hugging Face all-MiniLM-L6-v2 weights. OpenRouter key for GPT, Gemini, Qwen, GLM and Mistral pools (config.py:22–78). Nominal flat path five manager plus four worker visits and five judges per report. Revisions, tools and retries vary total.

## What could run offline without model calls
Count eligible reviews from local JSON and use run_stats.py on supplied evaluations. Index construction uses a model. (inference)

## Can it be made to work the way the paper describes?
Partly. Routing can be repaired, historical ratings and provider versions remain external. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. No validation of human ratings, hardware variant rescoring, historical logs or supplemental analyses. PDF font warning, relevant passages readable.

## Earlier project work used

Round 2 reading note GOV-373. Note lines 26–31 and claims C16–C17 identify an accuracy repair. The missing HTML supplement is available in the registered PDF at p.22. Added 373-9 after inspecting the evaluator.

The Round 2 team theme line 21 and Round 3 synthesis line 79 call attention to independent evaluation and shared traces. Reuse saved reports and product listings for scoring offline, with model calls disabled (inference). Judge preference alone cannot establish exact hardware accuracy.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-373.md`. [Unit source lines](../work/earlier-sources.md#p-gov-373) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2350–2384 · D2 — 25 · D4 — 21,23,37,71,77 · D9 — 52 · D10 — 16,64,69,73,79,81,115,121 · D13 — 22,36,56 · D17 — 34,78 · D48 — 133,392,430 · D49 — 148

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
