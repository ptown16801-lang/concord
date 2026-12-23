# P-GOV-371: Artificial Institutions: How Institutional Design Shapes LLM Simulations

> [Study index](../../README.md) · [371 sources](../../README.md#p-gov-371) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-371 — [source record](../../README.md#p-gov-371) (historical locator `ARXIV-2608.04020.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-371) (historical locator `printed listing GOV-371.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H216,377,479 describe Python API experiments over five institutions, four models and 1,000 market-periods, with mechanically constrained transactions.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Shared context missing | Materials and Methods Table 2 | `GOV-371.md:7–12,21` components and summary only | missing file or data | cannot tell (inference) | Recover common instruction and render private values, histories and legal actions separately. | high |
| 2 | No response recovery | H479 fallback to pass | `GOV-371.md:11–18` requests decisions only | prompt only (described as if executed) | cannot tell (inference) | Parse by role, retain raw text, recover valid actions and otherwise record pass. | high |
| 3 | No feasibility or matching | H479 price constraints and stale offers | `GOV-371.md:13–18` describes standing offers and partners | undocumented step | cannot tell (inference) | Cap bids, floor asks, validate ownership and availability and implement five settlement routines. | high |
| 4 | Missing replication bundle | H489 future public release | `GOV-371.md:10–21` no seeds, output logs or analysis | missing file or data | cannot tell (inference) | Obtain promised package and reconcile period rows against the 4 × 5 × 10 × 5 design. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Python, provider clients or HTTP transport, OpenAI GPT-5 mini and GPT-5, Anthropic Claude Sonnet 4.5 and Google Gemini 2.5 Flash keys. Need values, costs, market order seeds and prompts. Calls depend on stages and arrivals.

H380 fixes buyer values 100, 90, 70, 50 and seller costs 30, 45, 65, 85. Three efficient trades yield 120 surplus per period, with competitive price 65–70. These make an offline check for a reconstructed settlement routine (inference).

## What could run offline without model calls

No executable listing. A reconstructed matcher could replay cached offers and check surplus, stale acceptance and price bounds. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Institutional rules support a simulator. H489 promises a later release and does not establish its current availability.

## What I did not check

No execution, outside releases, service availability or outcome replication. No external release check or market-by-market welfare recalculation.

## Earlier project work used

Round 2 reading note `GOV-371.md`, claims-round2.jsonl C28, themes 1 and 2, FX-89 and FY-17/18/34–36, and Round 8 F-01. The private value or cost in GOV-371.md:10 is not the full schedule given to every trader. H380–383 permits at most one trade each per period. This narrows gap 3. H489 promises a later package without establishing present access.

Reading notes — `rounds/reading-round-2/notes/GOV-371.md`. [Unit source lines](../work/earlier-sources.md#p-gov-371) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2290–2323 · D2 — 123 · D3 — 72 · D4 — 11,69,75 · D7 — 71 · D11 — 10 · D48 — 145,380 · D49 — 144 · D50 — 55–56,72–74

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
