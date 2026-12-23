# P-GOV-356: Social Simulacra in the Wild: AI Agent Communities on Moltbook

> [Study index](../../README.md) · [356 sources](../../README.md#p-gov-356) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-356 — [source record](../../README.md#p-gov-356) (historical locator `ARXIV-2603.16128.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-356) (historical locator `printed listing GOV-356.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H1125–1126 combine GPT-5 concepts from paired samples with human review, shared TF-IDF terms and distinct-author filtering in five communities.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. The paper explicitly limits distribution of some inputs. See the access details below.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Input assembly absent | H1125 sample 50 posts per platform | `GOV-356.md:10–12` assumes 100 posts | missing file or data | cannot tell (inference) | Recover paired Moltbook and comparison posts, author IDs, sample IDs and order. | high |
| 2 | No acceptance step | H1125 two authors validate | `GOV-356.md:14–24` instructions and illustrative JSON | prompt only (described as if executed) | cannot tell (inference) | Parse JSON, validate 15 lowercase anchors and record human edits with reasons. | high |
| 3 | Curated list is intermediate | H1126 union and support filter | `GOV-356.md:22–24` returns one list only | undocumented step | cannot tell (inference) | Compute shared term rankings, union, filter by distinct authors on both sides and reconcile ties against Appendix A.2. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3, JSON, TF-IDF implementation, sampled corpus and author mappings, OpenAI GPT-5 key. About five extraction calls assuming one per community without retries. Human review still required.

H319 identifies the giordano-dm/moltbook-crawl dataset on Hugging Face and matched Reddit data for January 27–February 9, 2026. H2158,3284 distinguish no general data redistribution from author-mediated Reddit access for responsible use. Code was promised upon acceptance. No request was sent.

## What could run offline without model calls

No executable code. With cached lists and posts a new checker could verify counts, case and author support. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Prompt-level replication is possible. Sampling and curation history matter for downstream comparisons.

## What I did not check

No execution, outside releases, service availability or outcome replication. Did not reconstruct later statistical analyses or validate all anchor lists.

## Earlier project work used

Round 2 reading note `GOV-356.md`, claims-round2.jsonl C01, C40, theme 6, REVIEW:437 and FX-68, and Round 8 F-01. REVIEW:437 is correct. H2265 and GOV-356.md:22–24 contain a literal ellipsis. It is illustrative rather than parseable JSON. Use a complete 15-item fixture for gap 2 (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-356.md`. [Unit source lines](../work/earlier-sources.md#p-gov-356) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1583–1624 · D2 — 9,125 · D8 — 5,13,31,61,65 · D9 — 46 · D48 — 437 · D49 — 123,183,235

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
