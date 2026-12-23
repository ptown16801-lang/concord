# P-GOV-332: Modelling Political Coalition Negotiations Using LLM-based Agents

> [Study index](../../README.md) · [332 sources](../../README.md#p-gov-332) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-332 — [source record](../../README.md#p-gov-332) (historical locator `ARXIV-2402.11712.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-332) (historical locator `printed listing GOV-332.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H489–494,515,590 describe agreement annotation by retrieval and GPT-4, then statement selection and bounded negotiation with chat models.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No labels or retriever | H489–494 top-k agreement context | `GOV-332.md:12–15` starts at policy selection | missing file or data | cannot tell (inference) | Load manifesto and COALITIONAGREE splits, encode and normalize statements, retrieve with FAISS and cache annotation IDs. | high |
| 2 | State never advances explicitly | H515 two horizons and termination | `GOV-332.md:13–20` observes and chooses but does not apply action | undocumented step | cannot tell (inference) | Initialize a statement history, parse each tagged reply, update agreement and evaluate beta before another round. | high |
| 3 | Feedback not implemented | Algorithm 1 critique at both levels | `GOV-332.md:19–24` reward and Critique are names only | stub or unfinished | cannot tell (inference) | Build separate trajectories, score concessions and feed critiques back to the corresponding policy. | high |
| 4 | Unbound concession | Appendix A compromise | `GOV-332.md:107–114` free statement text | prompt only (described as if executed) | cannot tell (inference) | Map ANSWER to one eligible prior ID and reject unmatched replies. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3, FAISS, encoder weights, OpenAI key for GPT-4 labels and GPT-3.5 Turbo or LLaMA 7B/13B chat weights. At most HI horizon × LO horizon low-level decisions before retries and critiques.

H494,597 specify OpenAI text-embedding-ada-002, temperature 0.5, seed 111 and at most three rounds per statement, ending on agreement. H897 calls PolCA public. Its availability was not verified.

## What could run offline without model calls

No driver. Replay fixed replies to check termination and concession IDs in a new harness. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Control flow is recoverable. Matching labels and critique histories requires the original inputs.

## What I did not check

No execution, outside releases, service availability or outcome replication. Did not verify country splits or all reward variants.

## Earlier project work used

Round 2 reading note `GOV-332.md`, claims-round2.jsonl C06, C08, C25, theme 4, FX-38 and FY-03/28, and Round 8 F-01. The earlier transfer claim corrected by FY-03 overstates GOV-332.md:36–53. The fields describe information to supply. They do not transfer it. Preserve party and statement IDs when routing replies (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-332.md`. [Unit source lines](../work/earlier-sources.md#p-gov-332) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 551–578 · D6 — 5,11,27,59,65,67 · D49 — 93 · D50 — 41,66

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
