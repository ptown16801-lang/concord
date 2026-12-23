# P-GOV-367: Civil Court Simulation with Large Language Models

> [Study index](../../README.md) · [367 sources](../../README.md#p-gov-367) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-367 Civil Court Simulation with Large Language Models — [source record](../../README.md#p-gov-367) (historical locator `ARXIV-2606.09632.html`)
Code: [code record](../../README.md#p-gov-367) (historical locator `Civil-Court`) at `bb723d7a1cf24541edb071d6c03e9ab738b8fb12`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Reformat CaseGen into staged hearings with within-stage history and cross-stage summaries (330,381–384). Compare direct versus simulated judgments and interventions on 100 and 30 cases, scored on five dimensions by Kimi at temperature zero (417,453,465,598,746).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Case selection | 330,453 CaseGen conversion and 30-case subset | run.py:13–21,221–225 reads an inclusive range from data/selected_cases.jsonl:1–100. No subset manifest found. | missing file or data | cannot tell (inference) | Supply source mapping, conversion script and exact analysis IDs. Add ID-list selection. | high |
| 2 | Model defaults | 465 Kimi judge and summary, Qwen3.5-27B parties | run.py:55–59 defaults judge to deepseek-v3.2 and others to qwen3-32b | undocumented step | cannot tell (inference) | Provide a named paper argument preset with endpoint/model revisions. Existing role overrides suffice. | high |
| 3 | Missing direct baseline | 465 facts only | run.py:233–241 always calls court.run. civil_court.py:582–599 traverses all stages. | stub or unfinished | cannot tell (inference) | Add direct mode before indexing that sends facts alone to matched judge. | high |
| 4 | Scoring absent | 417,453 Kimi evaluator and weighted mean | civil_court.py:573–576,597–599 records generated judgment and finalizes. No evaluator identified. | missing file or data | cannot tell (inference) | Supply reference judgments and rubric template, add separate zero-temperature scoring and aggregate by case ID. | high |
| 5 | No retrieval or facts controls | 601,746 NR and NF | run.py:217–219 builds index unconditionally. civil_court.py:344–362,551–566 checks retrieval and inserts fact. | stub or unfinished | cannot tell (inference) | Add explicit switches to bypass both indexing and queries or omit established facts from target prompt. | high |
| 6 | Source restriction | 746 local priority and Civil Code only | utils/knowledge_base.py:67–85 ranks entire index | stub or unfinished | cannot tell (inference) | Filter before indexing or rerank by jurisdiction and log selected statute IDs. | high |
| 7 | Role and order interventions | 746 PS, DS, EO and judge variants | run.py:50–78 exposes model settings. civil_court.py:40–57 conditionally includes profiles. No corresponding intervention manifest found. | undocumented step | cannot tell (inference) | Pin profile and pressure prompts plus evidence permutations per condition and case. | medium |
| 8 | Stale or invalid law matches | 601 grounding | utils/knowledge_base.py:17–18,33–36,59–65 uses fixed cache names and rebuilds from NumPy. Lines 79–81 accept negative indices. | bug | cannot tell (inference) | Key cache by ordered law digest and embedding model. Require 0 ≤ index < count before lookup. | high |
| 9 | Ambiguous replies silently resolved | 368,384 evidence objections and responses | civil_court.py:222–236,270–275 requires prefix 有 or records no defendant objection or no plaintiff reply | bug | cannot tell (inference) | Normalize whitespace, validate explicit positive and negative forms and retry uncertain responses before recording. | high |

## What running it would need

Python 3.10+ and OpenAI-compatible chat and embedding endpoints with OPENAI_BASE_URL and OPENAI_API_KEY or per-role settings (README.md:37–45, run.py:68–76). requirements.txt lists openai ≥1, faiss-cpu ≥1.7 and numpy ≥1.24. Bundled law_library.jsonl has 17,228 lines. Expect one embedding per nonempty law on cold start (utils/knowledge_base.py:22–45), up to four query embeddings on cited paths, two summaries and judgment plus variable dialogue and retrieval decisions per completed case (civil_court.py:329,344–362,437–517,551–573).

## What could run offline without model calls

(inference) Isolate load_cases and parse_optional_bool (run.py:13–32) with standard library only. Check inclusive ranges and case IDs. Avoid full entry point because it builds the index before reading cases.

## Can it be made to work the way the paper describes?

Partly (inference). Hearings have a defined path, but exact comparisons require missing experiment and scoring inputs.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not verify all Chinese prompts, score calibration, law provenance or actual provider compatibility. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claim C06, memory A-evidence.md:23 and checks-on-power A-evidence.md separate stage summaries from procedural discretion. HTML 365 specifies asking about recusal. civil_court.py:128–135 scripts both parties declining it. This fulfills the stated question but does not test independent recusal decisions. No extra gap counted. FX-88 already informs gap 9. For scoring, HTML 417 sets temperature zero for the evaluator, distinct from the judgment generator at civil_court.py:573 using 0.6.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-367.md`. [Unit source lines](../work/earlier-sources.md#p-gov-367) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2104–2143 · D2 — 55,85,87 · D6 — 5,11,21,45,47,61 · D9 — 44 · D10 — 28,37,62 · D11 — 29–30,49,81,86,89,127,138 · D12 — 20,72 · D13 — 20,30,34,53–54 · D15 — 23,144 · D16 — 47 · D17 — 32,51,79 · D48 — 25,121,386,392,431 · D49 — 143

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
