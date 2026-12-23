# P-GOV-375: Can Agents Adapt Their Institutions And Sacrifice Themselves During Collapse? Executable Self-Governance in a GovSim Commons

> [Study index](../../README.md) · [375 sources](../../README.md#p-gov-375) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-375 — [source record](../../README.md#p-gov-375) (historical locator `ARXIV-2609.22600.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-375) (historical locator `printed listing GOV-375.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H359,397 describe five agents, at most twelve rounds, copied-state previews, two repair attempts and majority enactment. H538 specifies eight model bases.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | World missing | H359,397 renewable fishery | `GOV-375.md:10–51` API described in prompt | missing file or data | cannot tell (inference) | Build a typed state fixture and implement harvest, renewal, accounts, active membership and round order. | high |
| 2 | Validator ends early | Appendix B and H397 | `GOV-375.md:104–126` conservation rollback then ellipsis | stub or unfinished | cannot tell (inference) | Recover complete validator and return all interventions. Reject incomplete validation and discard preview changes. | high |
| 3 | No repair or vote controller | H397 two repairs and persistent laws | `GOV-375.md:76–99` example feedback and ballot | prompt only (described as if executed) | cannot tell (inference) | Bind each preview to a state version, cap repairs at two and persist only approved laws. | high |
| 4 | Example not standalone | Appendix I.1 cap | `GOV-375.md:278–285` return annotation world needs a binding under eager evaluation and denominator counts active agents | other | cannot tell (inference) | Use a defined World type or defer annotations and stop before computing caps on an empty roster. | medium |
| 5 | Replay placeholders | H596 threshold and branch crossed | `GOV-375.md:253–273` template only | undocumented step | cannot tell (inference) | Recover branch variants and threshold values and compare preview and later activation on identical states. | high |
| 6 | Replay presentation uncontrolled | H4304 temperature-zero summaries held fixed across voters | `GOV-375.md:253–273` source template without summary cache or assignment | undocumented step | cannot tell (inference) | Recover summary text by variant and threshold, freeze it once and log code versus summary assignment separately from the preview. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Python 3.6+ syntax, actual sandbox version unknown. Need isolated validator, original game settings, seeds, model clients and keys for Anthropic, OpenAI, Qwen and Mistral variants H538. At most 60 player-rounds before removals, with variable discussion, voting and repairs.

H813 describes a separate release including configurations, matched seeds, scripts and audit manifests. H3646 and GOV-375.md:181–191 specify 5,760 control ballots, separate from the interactive runs. H4049 reuses saved ballots, requiring no additional model calls for that analysis.

## What could run offline without model calls

Use a separate trusted fixture for conservation at and above 0.001 and hand-transcribed cap arithmetic. The excerpt cannot safely validate generated programs. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Individual effects are testable. Full enactment requires the omitted checks and sandbox.

## What I did not check

No execution, outside releases, service availability or outcome replication. No safety certification, generated law execution or exhaustive replay of all ballot variants.

## Earlier project work used

Round 2 reading note `GOV-375.md`, claims-round2.jsonl C03, C34, C46, themes 1 and 3, checks-on-power A:39 and FX-94/95, and Round 8 F-01. The displayed ballot is a request. It cannot establish an enforced voting rule. H4304 adds a specific control missing from the replay template.

Reading notes — `rounds/reading-round-2/notes/GOV-375.md`. [Unit source lines](../work/earlier-sources.md#p-gov-375) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2447–2496 · D2 — 9,15,89,114,121,125,156 · D3 — 17,26,52,60,66,72,74 · D5 — 53,61 · D6 — 37,53 · D9 — 21,43 · D11 — 10,39–40,79,88–89,130,138 · D12 — 20 · D13 — 32,55 · D48 — 16,111,386,395 · D49 — 149–151,236

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
