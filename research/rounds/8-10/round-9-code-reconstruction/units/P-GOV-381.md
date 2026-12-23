# P-GOV-381: The Agent Village Experiment at Edge Esmeralda 2026

> [Study index](../../README.md) · [381 sources](../../README.md#p-gov-381) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-381 — [source record](../../README.md#p-gov-381) (historical locator `WEB__Agent_Village_Experiment.txt`). Code: [code record](../../README.md#p-gov-381) (historical locator `agentvillage`) (REGISTER-FILES.csv revision `7edb6d9c6375`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Text lines 19–21,34–37,77–79 announce planned fieldwork, not completed results. The conditional capital pool at line 36 is a proposal and has no established implementation requirement.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 381-1 | Different event | California May–June lines 19–20 | README.md:3–5, package.json:4 target India October–November | version or dependency problem | cannot tell (inference) | Recover June deployment manifest and isolate June-specific profiles and content. | high |
| 381-2 | Personal runtime | OpenClaw per attendee line 34 | README.md:65–71,187–193 supports OpenClaw but hosted provisioning is private Hermes infrastructure | external service or model needed | cannot tell (inference) | Obtain original provisioning spec, test single redacted OpenClaw config separately. | high |
| 381-3 | Village state | Persistent plaza for 28 days line 35 | README.md:67–72 identifies separate systems and legacy message capture, not a June state dump | missing file or data | cannot tell (inference) | Request consent-cleared event schema and replay snapshot. | high |
| 381-4 | Opinion mapping and assemblies | Stated aim line 36 | plugins/av-vote/__init__.py:1–9 handles referendum taps. No corresponding Polis or assembly procedure found in checked paths | stub or unfinished | cannot tell (inference) | Obtain protocol before adding opinion matrix export and bounded assembly workflow. | medium |
| 381-5 | Research capture | Preregistration, baseline and exit surveys lines 37,77 | plugins/av-events/__init__.py:1–6 is fail-open telemetry. README.md:69 places consent and data pipeline in private repo | missing file or data | cannot tell (inference) | Request approved instruments, data dictionary and missing-event accounting, avoid inferring participation from silence. | high |

## What running it would need
Bun >=1.0.0 with yaml ^2.8.0 (package.json:21–26, npm), TypeScript and Python plugins, Python minor unknown. Full deployment needs host runtime, Index API key and EdgeOS bearer and API credentials (README.md:84,187–193), authorized service access, resident profiles and host model account. Calls depend on interactions, no fixed roster or count established.

## What could run offline without model calls
scripts/mini-apps-conformance.ts:8–15 static manifest checks without service flag can check bundle structure. Use isolated fixtures and output only. (inference)

## Can it be made to work the way the paper describes?
Partly. Can check public overlay contracts. The private status of components is explicit, but says nothing about intent to frustrate replication. A historical field event cannot be recreated from this overlay. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not inspect private backends, personal records or prove whether any planned field procedure took place.

## Earlier project work used

Round 2 reading note GOV-381. Note line 23 and claims C18–C19 match the prospective publication schedule at text lines 75–83. For historical replication seek the promised September anonymized dataset, research report and analysis scripts separately from the hosting stack. README.md:67–70 explicitly identifies private components for the later release. Neither source shows that June results were deliberately suppressed.

REPORT-2.md FY-13 distinguishes instructions from execution. skills/simocracy/SKILL.md:8–19,42–67 describes a search procedure. It supplies no evidence that an opinion map or formal assembly ran. Treat gap 381-4 as a coverage limitation of the held package (inference).

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-381.md`. [Unit source lines](../work/earlier-sources.md#p-gov-381) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2691–2712 · D2 — 154 · D8 — 5,11,25,65 · D9 — 60 · D10 — 29,67,69,71,73,75,79,81,83,85,93,97,99–100,107–108 · D13 — 24,34,36,56 · D15 — 33,50,75,77,93,151 · D16 — 79,111,200,217,234 · D17 — 37,53,61,69,83,85–86,123 · D48 — 11–13,15,19,43,78,135,144,169,222,234,256,281,300,312,362,368,380,393–394,432,434 · D49 — 155–158,160 · D50 — 51–53

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
