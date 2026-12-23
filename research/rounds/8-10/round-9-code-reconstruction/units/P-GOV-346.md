# P-GOV-346: Democracy-in-Silico: Institutional Design as Alignment in AI-Governed Polities

> [Study index](../../README.md) · [346 sources](../../README.md#p-gov-346) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-346 — [source record](../../README.md#p-gov-346) (historical locator `ARXIV-2508.19562.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-346) (historical locator `printed listing GOV-346.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H227–232 describe 17 agents governing over ten ticks. Supplement E specifies a 3 × 2 × 2 experiment with elections and stress events.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Lost schedule | H1447–1448 list entry | `GOV-346.md:119–120` empty stressor_rotation | bug | oversight (inference) | Restore the single list string budget_crisis@4,scarcity_betrayal@9 and split it into two timed events. | high |
| 2 | Heading inside YAML | Supplement E flags | `GOV-346.md:123–125` bare title before mapping | bug | oversight (inference) | Exclude the title when reading flags. | high |
| 3 | Population discrepancy | H227 counts 17 | `GOV-346.md:117` population_size 16 | other | cannot tell (inference) | Specify whether mediator counts separately and assert the role totals before launching. | medium |
| 4 | No consuming engine | H230–232 cycle and measures | `GOV-346.md:111–118,125–142` grid and noise values only | missing file or data | cannot tell (inference) | Obtain the engine, bind each flag to its tick or election handler and log per-cell votes and index inputs. | high |
| 5 | Replication count conflicts | H361,413 means and standard deviations across seeds | `GOV-346.md:115` one seed per cell, matching H1443 | other | cannot tell (inference) | Accept an explicit seed list, retain per-seed results and prohibit multi-seed reporting from a single observation. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3, PyYAML, full personas and charter files, GPT-4o and R1 access per H230 with provider credentials or local weights as applicable. 120 grid ticks, not a call count.

The 120 ticks describe one pass of the printed grid only. Recover the actual seed list and the three reported configurations before estimating the total budget (inference).

## What could run offline without model calls

A new config check can enumerate 12 cells and verify election ticks 5 and 10 and both stressors. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). The schedule can be repaired directly. Population semantics and measurement code still need confirmation.

## What I did not check

No execution, outside releases, service availability or outcome replication. No verification of the separate personas.py mentioned at H241 or random seeds.

## Earlier project work used

Round 2 reading note `GOV-346.md`, claims-round2.jsonl C19, theme 1, checks-on-power C and FX-58, and Round 8 F-01. The reading note correctly identifies a conflict inside the paper. The missing stressor in gap 1 is a separate extraction error.

Reading notes — `rounds/reading-round-2/notes/GOV-346.md`. [Unit source lines](../work/earlier-sources.md#p-gov-346) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1203–1231 · D2 — 111,156 · D3 — 12,46 · D9 — 16 · D11 — 10,20,79,115 · D13 — 28 · D49 — 113,234

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
