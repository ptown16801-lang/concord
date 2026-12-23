# P-GOV-365: Internal vs. External: Comparing Deliberation and Evolution for Multi-Agent Constitutional Design

> [Study index](../../README.md) · [365 sources](../../README.md#p-gov-365) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-365 — [source record](../../README.md#p-gov-365) (historical locator `ARXIV-2605.09128.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-365) (historical locator `printed listing GOV-365.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H310,382,769–776,877 describe six agents across three games, voting every ten turns and a multiplier sweep holding evolved rules fixed.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Seed lacks import | Appendix C.3 Python seed | `GOV-365.md:64–80` bare dataclass decorator | bug | oversight (inference) | Import dataclass from dataclasses before the seed and use Python 3.9+ for list annotations. | high |
| 2 | No vote engine | H877 up to two amendments, more YEA than NAY | `GOV-365.md:7–58,541–560` prompts and tool descriptions | prompt only (described as if executed) | cannot tell (inference) | Validate submissions, skip debate, tally cast ballots every ten turns and reject ties. | high |
| 3 | Ablation prompt fixed | H382,416 multipliers 1.5, 1 and 0.75 | `GOV-365.md:229–241` constant rate and payoff examples | setting has no effect | cannot tell (inference) | Render multiplier and both worked examples from the live payoff setting while freezing evolved rule text. | high |
| 4 | No evaluation loop | Appendices A–C | `GOV-365.md:562–584` table specifies one evaluator run then ten final | missing file or data | cannot tell (inference) | Implement game adapters, scoring and cascade gates, then bind the table to OpenEvolve and save each seed. | high |
| 5 | Penalty count unresolved | H2130 prose conflicts with Table 7 totals | `GOV-365.md:436–540` only representative final deliberated rules | missing file or data | cannot tell (inference) | Obtain all 30 rule sets and the classifier. Report matched rules by run and resolve the denominator before comparing methods. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Python 3.9+, dataclasses, Pydantic, OpenEvolve, original environments, seeds and GPT-OSS-120B weights or endpoint key. Six agents imply up to 480 or 240 action decisions for 80 or 40 turns before elimination, plus votes and mutation.

Recover final constitutions for all ten seeds per environment plus the Table 7 keyword rules. Compare the classification against the 30 run IDs before aggregating (inference).

## What could run offline without model calls

With the import restored check get_constitution_rules returns an empty list. Parse example constitutions separately and check names and priorities. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Blank seed and rule records are reusable. Game and optimizer semantics require new code.

## What I did not check

No execution, outside releases, service availability or outcome replication. No verification of Universal variant, all rule examples or learned outcomes.

## Earlier project work used

Round 2 reading note `GOV-365.md`, claims-round2.jsonl C24, themes 2 and 3, checks-on-power A:59, FX-66 and FX-84, and Round 8 F-01. H2130 says roughly half, while H2148–2155,2493–2496 place 29/30 under AdminPen. The earlier note correctly flagged this. GOV-365.md:29–35 also explicitly permits skipping proposals.

Reading notes — `rounds/reading-round-2/notes/GOV-365.md`. [Unit source lines](../work/earlier-sources.md#p-gov-365) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2022–2053 · D2 — 79,97 · D4 — 7,25,53,65,79 · D5 — 49 · D11 — 59,125 · D13 — 36 · D49 — 121,139,183

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
