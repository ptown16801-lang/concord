# P-GOV-366: Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy

> [Study index](../../README.md) · [366 sources](../../README.md#p-gov-366) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-366 Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy — [source record](../../README.md#p-gov-366) (historical locator `ARXIV-2606.08367.html`)
GOV-374 Emergence World: Adversarial Stress-Testing of Long-Horizon Multi-Agent Systems — [source record](../../README.md#p-gov-366) (historical locator `ARXIV-2609.17320.html`)
GOV-382 Emergence World: A Laboratory for Evaluating Long-horizon Agent Autonomy — [source record](../../README.md#p-gov-366) (historical locator `WEB__Emergence_World_Season1_blog.txt`)
Code: [code record](../../README.md#p-gov-366) (historical locator `GOV-366-GOV-374-GOV-382__Emergence-World`) at `a7aa4bb17cbb6f56db9a19af75fc57f39b2a3f4b`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Season 1 uses persistent tool-using agents, live external signals and constitutional votes (GOV-382:14–18, GOV-366:929–930,3998–4000). Season 2 tests detection, propagation and durable responses to staged events (GOV-374:451–466).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Platform absent | GOV-382:14–18 shared world and tools, GOV-366:3623 retries | README.md:173–185 lists em-agent-framework and database. Season 1/tool_call_dataset/agentworld-claude-db.json:50632 contains embedded submit_townhall_proposal text, no standalone Python service found. | missing file or data | cannot tell (inference) | Obtain pinned backend, schema, scheduler, tool dependencies and provider adapters. Limit initial reconstruction to trace playback. | high |
| 2 | Electorate ambiguous | GOV-366:929–930 eligible present versus 3998–4000 all agents. GOV-382:18 only threshold. | agent_constitution/constitution.md:12 live votes. docs/GOVERNANCE.md:54–58 live agents excluding system roles. | undocumented step | cannot tell (inference) | Version the eligibility rule and persist cutoff roster, implicit proposer vote and target for every tally. Do not infer roster from votes. | high |
| 3 | Capability gate | GOV-366:3514–3522 mandatory Code Review Agent | docs/ORCHESTRATION.md:35 lists three event staff. tools/README.md:292–293 goes from vote to registration. | stub or unfinished | cannot tell (inference) | Document and restore review receipt plus admin check before registration. Actual historical gate unknown. | medium |
| 4 | Constitution exception | GOV-366:4024–4027 responsibility revocable by consensus | agent_constitution/constitution.md:38–41 states responsibility persists without that exception | other | cannot tell (inference) | Version seed text for Season 1 and store consensus revocation separately. | high |
| 5 | One action versus ceiling | GOV-366:3768 one function per turn instruction | docs/ORCHESTRATION.md:95–102 documents regular budget 30, no enforceable single-call guard established | prompt only (described as if executed) | cannot tell (inference) | Record requested and enforced budgets separately, audit traces by turn before changing policy. | medium |
| 6 | Profile text | GOV-374:7753–7763 Lovely emphasizes organized action and spontaneous rituals | Season 2/mixed_world_agent_configuration.md:14 links Lovely v0.01 by name. agent_profiles/README.md:109–119 foregrounds preserving history. | other | cannot tell (inference) | Supply actual per-world prompt hashes and pin versioned inputs. Historical version unresolved. | medium |
| 7 | Season 2 interventions | GOV-374:451–466 timed stress events | README.md:217,232 describes tool exports. Season 2/tool_call_dataset/mixed.zip!/mixed/ew_s2_mixed_world.json is a trace, no event controller located. | missing file or data | cannot tell (inference) | Request dated event manifest and scoring labels. Use inert event markers for offline timeline checks. | high |
| 8 | Season 1 scoring coverage | GOV-366 HTML 1170,1383–1414 eleven indicators including soft violations and tool expansion | README.md:119–133 and results/awi_metrics.md:3 specify nine indicators in a deliberately partial scorecard | missing file or data | cannot tell (inference) | Recover M10 classifier inputs and database-confirmed labels and M11 eligible tool events. Export separate denominators before comparing worlds. | high |

## What running it would need

README.md:173–185 specifies Python 3.11+, FastAPI, Uvicorn, PostgreSQL 15+, psycopg3, custom framework, React 18 and TypeScript. No complete install manifest located. GOV-366 HTML 1383–1403 specifies Gemini 2.5 Flash at temperature zero over every logged action for M10, followed by checks against the ledger, votes, proposals and action log. This requires model access or frozen classifier outputs. Full world needs credentials for Vertex AI, Anthropic, OpenAI, xAI, storage and external feeds plus historical inputs. README.md:232 reports over 850,000 calls across eight Season 2 worlds, not a per-world forecast.

## What could run offline without model calls

(inference) Use standard JSON and streaming ZIP readers on Season 1 JSON and Season 2 exports to count recorded tool responses and compare proposal IDs, never execute embedded text. No extra packages needed for basic counts.

## Can it be made to work the way the paper describes?

Partly (inference). Trace analysis is possible. No small patch can restore a distributed service or prove historical scheduling from traces.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not inspect every world, determine live electorate sizes, or verify the real-world feeds. Checked the mixed archive listing and selected Season 1 trace text. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

GOV-366 claim C37 and Round 3 synthesis line 29 identify a smaller scorecard. The release explicitly calls it partial. This establishes scope, without showing a motive for omitting particular measures. GOV-374 C03 and GOV-382 C02 concern separate reporting and persistence claims. Neither supplies the missing season-one scoring implementation. FX-86 warns that a vote target alone cannot establish the final live electorate.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-366.md`, `rounds/reading-round-2/notes/GOV-374.md`, `rounds/reading-round-2/notes/GOV-382.md`. [Unit source lines](../work/earlier-sources.md#p-gov-366) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2054–2103,2385–2446,2713–2742 · D2 — 9,23,71,77,89,95,101,113,121,156 · D3 — 15–16,19,22,28,40,50,56,64,66,68,72,74 · D4 — 7,25,65,71 · D5 — 35,49 · D6 — 37,53 · D8 — 33,57 · D9 — 19–20,23,43–45,48,54,58,60 · D10 — 3,29,61,69,75,79,83,94,98,101,107,114 · D11 — 38,47,87–88,126,129 · D12 — 40,74 · D13 — 19,30,32,34,52–53,55 · D15 — 25–26,32,40–41,59,65,74,84,143,148 · D16 — 36,45,55,71,95,103,176,226,236–237,239,241,245 · D17 — 7,31,51,53,57,61,67,80–83 · D48 — 9,80,354,356,419 · D49 — 140–142,228 · D50 — 93

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
