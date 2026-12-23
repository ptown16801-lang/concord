# P-GOV-362: Persistent Identity in AI Agents: A Multi-Anchor Architecture for Resilient Memory and Continuity

> [Study index](../../README.md) · [362 sources](../../README.md#p-gov-362) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-362 Persistent Identity in AI Agents: A Multi-Anchor Architecture for Resilient Memory and Continuity — [source record](../../README.md#p-gov-362) (historical locator `ARXIV-2604.09588.html`)
Code: [code record](../../README.md#p-gov-362) (historical locator `soul.py`) at `b4f54d409cc030029f0f73c4b5d8c7c42d76b2b8`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Version 0.1 injects both Markdown files, version 1 uses Qdrant, hybrid retrieval routes focused queries to vector lookup and exhaustive questions to chunk synthesis (683,686,711,717,824–838).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Basic memory truncated | 683 entire files | soul.py:31,81–85,118–129 sets MAX_MEMORY_CHARS = 6000 and may select modules | other | cannot tell (inference) | Add historical mode disabling modules and character clipping. Fail explicitly on context overflow. | high |
| 2 | Vector fallback | 686,717 Qdrant and embeddings | hybrid_agent.py:209–221 chooses bm25 without both endpoints. rag_memory.py:253–268 then uses keyword lookup. | undocumented step | cannot tell (inference) | Require both services for vector experiment and report actual backend per request. | high |
| 3 | Routing criterion | 824,838 threshold of 0.5 | router.py:8–24 asks for a word and uses EXHAUSTIVE substring, otherwise FOCUSED | other | cannot tell (inference) | Use calibrated class probabilities with the paper threshold, reject invalid outputs and log scores. | high |
| 4 | Recursive depth | 711 recursive synthesis | rlm_memory.py:31–58 runs one extraction pass and one synthesis | other | cannot tell (inference) | Add bounded hierarchical reduction when summaries exceed context. Retain two levels for short inputs and disclose depth. | medium |
| 5 | Persona coverage varies by route | 665–674 defines identity and interaction log, 711 describes hybrid retrieval | hybrid_agent.py:334–340 includes SOUL and session history for focused calls. Lines 352–370 return rlm_memory.py:31–61 synthesis from query and findings without those inputs | other | cannot tell (inference) | Log actual context fields by route. For a controlled identity comparison supply the same identity and permitted history to both answer paths. | medium |

## What running it would need

Python ≥3.10 and requests ≥2.28, optional Anthropic or OpenAI SDK and pytest (pyproject.toml:21–30). SOUL.md and MEMORY.md, provider key, Qdrant service and Azure embedding endpoint and keys for vector mode (hybrid_agent.py:209–221). Automatic exhaustive route costs one classifier plus ceil(entries/10) chunk calls and at most one synthesis before any further response (inference, router.py:16–24, rlm_memory.py:11–16,28–58).

## What could run offline without model calls

(inference) tests/test_soul.py:15–30,43–56,73 mocks client construction and checks persistence and clipping. For a package-free first check isolate router.classify with a canned client, using only time (router.py:6–24). Test invalid or negated EXHAUSTIVE.

## Can it be made to work the way the paper describes?

Partly (inference). File persistence and routing are reconstructible, but exact classifier calibration and historical versions are unresolved.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not measure retrieval quality, historical latency, or inspect all provider-specific adapters. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claim C01, memory A-evidence.md:31, Round 3 synthesis lines 22 and 109 and FX-78 qualify the call estimate. The synthesis answer itself is returned and optionally appended, with no additional answer call on this branch. A persistence test alone does not demonstrate that every answer consumes the persona (inference). The six-anchor extension at HTML 417 remains a proposal.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-362.md`. [Unit source lines](../work/earlier-sources.md#p-gov-362) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1897–1930 · D2 — 59 · D8 — 7,17,23,63 · D9 — 41 · D10 — 22,59,69,71,73,77,81,109 · D15 — 31,140 · D16 — 19 · D17 — 29,49,51,53,77–78,80 · D48 — 211,368 · D49 — 133

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
