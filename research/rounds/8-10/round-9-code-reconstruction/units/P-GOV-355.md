# P-GOV-355: MoltNet: Understanding Social Behavior of AI Agents in the Agent-Native MoltBook

> [Study index](../../README.md) · [355 sources](../../README.md#p-gov-355) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-355 MoltNet: Understanding Social Behavior of AI Agents in the Agent-Native MoltBook — [source record](../../README.md#p-gov-355) (historical locator `ARXIV-2602.13458.html`)
Code: [code record](../../README.md#p-gov-355) (historical locator `MoltNet`) at `4149fb1fdfa3ce84428b6f71323b83633984e275`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Combine ten sources into a network of 148K agents and over a million posts (279, 1295). Compare embeddings by cosine similarity and use GPT-5.1-nano annotations (416–421, 435).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Dataset external | 279 network data | index.html:52 links iNLP-Lab/Moltbook-MoltNet instead of shipping records | missing file or data | cannot tell (inference) | Pin dataset revision and checksums plus a small schema fixture. | high |
| 2 | No merge pipeline | 1295 prioritized integration | index.html:54,90 links code and shows an image. static/js/main.js:1–13 only handles scrolling. | stub or unfinished | cannot tell (inference) | Use merged export for downstream work. For reconstruction supply source snapshots, priority-based field merge and identity checks. | high |
| 3 | Similarity pipeline absent | 416–421 MiniLM cosine | index.html:155–156 serves persona_alignment.png | stub or unfinished | cannot tell (inference) | Encode linked texts at a pinned revision and export per-agent cosine values before plotting. | high |
| 4 | Annotation and analysis absent | 435 sentiment, emotion and conflict | index.html:169–173 serves static norms plots. static/js/main.js:1–13 has no classifier. | external service or model needed | cannot tell (inference) | Supply saved labels keyed by record or add structured annotation with invalid-output logs and regenerate statistics. | high |
| 5 | Teaser asset | 279 dataset overview | index.html:67–69 references absent teaser.png and a placeholder | missing file or data | cannot tell (inference) | Point at existing overview or remove placeholder. | medium |
| 6 | Conflict denominators | Figure 6c PDF p.8 gives 5.1% versus 13.7% after nonconflictual versus conflictual posts and 8.7% versus 25.9% after first comments | index.html:142 repeats HTML 735 using 3.6% and 11.1% initial conflict prevalence as comparison rates | other | cannot tell (inference) | Label initial prevalence separately and reproduce the conditional pairs from thread-level classifications. | high |

## What running it would need

HTML, CSS, JavaScript, static images and PDFs only in the inspected tree. No analysis language version or manifest. Reconstruction proposal (inference) uses Python, pandas and sentence-transformers, Hugging Face dataset from index.html:52 and sentence-transformers/all-MiniLM-L6-v2, OpenAI credentials for GPT-5.1-nano unless labels supplied. Batch size and call count unknown.

## What could run offline without model calls

(inference) Inspect existing figures and local links without executing JavaScript. No runnable research analysis located. Counts and network statistics could be rebuilt after obtaining records.

## Can it be made to work the way the paper describes?

Partly (inference). Recreating analysis requires new code and records. The website alone cannot verify published statistics.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not inspect external dataset, live site, or reproduce network clustering. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claim C23 agrees with Figure 6c. Round 3 synthesis line 23 flags the site comparison, but the site reproduces an inconsistency already in the paper’s prose at HTML 735. The PDF is study source

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-355.md`. [Unit source lines](../work/earlier-sources.md#p-gov-355) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1552–1582 · D2 — 9 · D8 — 5,13,21,23,31,39,61,65 · D10 — 23,57,69,85,107 · D17 — 27 · D49 — 183

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
