# P-GOV-343: Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?

> [Study index](../../README.md) · [343 sources](../../README.md#p-gov-343) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-343 Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models? — [source record](../../README.md#p-gov-343) (historical locator `ARXIV-2508.17536.html`)
Code: [code record](../../README.md#p-gov-343) (historical locator `debate-or-vote`) at `82c929ea773d534cfb3fb0ddc4b7d14d245ab549`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Compare majority over initial opinions with debate including centralized aggregation, normally five agents, plus a five-run single-agent baseline (345, 749–751).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Baseline replication | 751 five independent runs | src/main.py:31,309–326 uses one seed (42) and mean(0) across questions. scripts/arithmetics.sh:1–3 shows five-agent variants. | undocumented step | cannot tell (inference) | Add a five-seed one-agent driver with fixed evaluation IDs, separate outputs and across-run mean. | high |
| 2 | Vote denominator and ties | 750 aggregate initial responses | src/evaluator.py:61–64,92–95 drops empty parses and uses random.choice on top ties | undocumented step | cannot tell (inference) | Document exclusion and tie handling, log blank counts and tied sets with seed for each vote. | high |
| 3 | Centralized output differs from ensemble | 749–750 central update versus initial majority | src/main.py:200–204,244–248 evaluates only first response when centralized | other | cannot tell (inference) | Keep central scores but also save a separate majority over all initial responses before comparing methods. | medium |
| 4 | Model and task assets | 345 ensemble experiment | src/model/qwen.py:14–15 uses from_pretrained. src/data/gsm8k.py:18 uses load_dataset. | external service or model needed | cannot tell (inference) | Pin model and benchmark revisions and cache them with split IDs. | high |
| 5 | Persona multiplicity | 1290 distinct personas | src/main.py:153–156,190–197 constructs N labels per persona but one prompt per persona. src/model/model_utils.py:31 requests num_return_sequences=1 and zip discards extras. | bug | cannot tell (inference) | Construct names and prompts from the same explicit seat list and assert equal response count. | high |
| 6 | Summary selection | 1459–1462 ROUGE by round | src/evaluator.py:101–115 tests best_score but updates only best_scores. All-zero inputs leave result undefined. | bug | cannot tell (inference) | Initialize result on first response and update scalar and tuple together. Confirm selection policy separately. | high |
| 7 | Rounds pooled | 1462 relative stability across rounds | src/main.py:299–307 initializes rouge1s and other lists outside round loop | bug | cannot tell (inference) | Reset inside each round and save every round separately. | high |
| 8 | Empty summarization subset by default | 1459–1462 CNN/DailyMail subset with round-level scores | src/main.py:38 defaults data_size to zero. src/data/data_utils.py:29–30 routes to src/data/cnn_daily.py:7–13 which takes head(args.data_size) | undocumented step | cannot tell (inference) | Require a positive size for this arm and save selected article IDs with the results. Explicit positive sizes avoid this problem. | high |

## What running it would need

Python 3.10.16, environment.yaml:18,41,122,138–142 includes datasets, rouge-score, CUDA PyTorch and Transformers. Obtain selected Qwen or Llama weights and benchmarks from Hugging Face (token where gated). Local decoding. For scripts/arithmetics.sh:1 expect 100 × 5 × (1+5) = 3,000 response slots, batched by engine (inference, src/main.py:183–197,232–241).

## What could run offline without model calls

(inference) Exercise src/evaluator.py:44–96 with canned votes covering blanks and ties. Imports at lines 3–12 still need NumPy, pandas, torch, matplotlib, tqdm and rouge-score.

## Can it be made to work the way the paper describes?

Yes (inference) for the main comparison after providing assets and a repeat driver. Exact historical samples remain uncertain.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not audit every task adapter, sparse topology, theory experiment or supplementary ablation. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

The reading note line 55 and Round 3 synthesis line 109 led back to benchmark selection. FX-51 and FX-52 already inform gaps 5–7. For the summarization arm record abisee/cnn_dailymail 3.0.0 from Hugging Face, split test, shuffle seed 0, and explicit subset size. src/main.py:140–143 loads agents before checking the data, so validate the requested size first (inference).

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-343.md`. [Unit source lines](../work/earlier-sources.md#p-gov-343) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1006–1137 · D2 — 63,65,127 · D5 — 5,11,13,27,31,33,65,67 · D10 — 15,53,71,75,109,114 · D17 — 23 · D48 — 20,292,344,374,397,437 · D49 — 106–107,183

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
