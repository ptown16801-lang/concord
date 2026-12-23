# P-GOV-347: LegalSim: Multi-Agent Simulation of Legal Systems for Discovering Procedural Exploits

> [Study index](../../README.md) · [347 sources](../../README.md#p-gov-347) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-347 — [source record](../../README.md#p-gov-347) (historical locator `ARXIV-2510.03405.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-347) (historical locator `printed listing GOV-347.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H300,320,524 describe a rule engine, judge, cross-play ratings and structured model policy.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Partial regime | H300 codified gates | `GOV-347.md:8–35` two rules, no interpreter | missing file or data | cannot tell (inference) | Obtain remaining regimes and dispatch condition, gate duration, cost and extension effects against a turn clock. | high |
| 2 | Contract mismatch | H524 strict JSON | `GOV-347.md:55–62` examples omit required reasoning | bug | oversight (inference) | Add reasoning to examples and validate token and parameters against lines 41–44 before dispatch. | high |
| 3 | No adjudication or rating | H320 cross-play and Bradley–Terry–Luce fit | `GOV-347.md:76–87` separate unequal action sequences | undocumented step | cannot tell (inference) | Specify reply ordering and terminal behavior, replay through the judge and retain role-swapped outcomes for rating. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3 JSON and numerical fitting library, full rule packs, judge settings, policy checkpoints or training code for PPO and bandits. Model endpoint and credentials unresolved. Scripted policies require zero calls.

H556 alternates roles each game over ten seeds. In grant, sanction, calendar order use permissive (0.65, 0.25, 0.55) and strict (0.35, 0.70, 0.60) judge profiles. The judge is stochastic (H387), so scripted policy runs need a seeded judge, with zero judge model calls (inference).

## What could run offline without model calls

Parse Listing 1 with standard JSON and compare action references to Listing 2. A new clock fixture could check a 20-turn stay and a three-turn extension. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Tax examples are concrete enough for fixtures. They cannot reproduce learned policies or the judge sweep.

## What I did not check

No execution, outside releases, service availability or outcome replication. No validation of unseen regimes or policy training.

## Earlier project work used

Round 2 reading note `GOV-347.md`, claims-round2.jsonl C14, theme 4 and checks-on-power A:32, and Round 8 F-01. GOV-347.md:7–36 and 76–87 provide rules and traces only. This sharpens gap 3. The general statement that LegalSim enforces gates in the theme comparison describes the paper’s system, not an interpreter supplied here.

Reading notes — `rounds/reading-round-2/notes/GOV-347.md`. [Unit source lines](../work/earlier-sources.md#p-gov-347) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1232–1271 · D2 — 85,87 · D6 — 5,23,43,49,59 · D9 — 43,56 · D11 — 10,32,86,116 · D13 — 30,53

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
