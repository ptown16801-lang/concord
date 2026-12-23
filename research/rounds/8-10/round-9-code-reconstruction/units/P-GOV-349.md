# P-GOV-349: Law in Silico: Simulating Legal Society with LLM-Based Agents

> [Study index](../../README.md) · [349 sources](../../README.md#p-gov-349) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-349 Law in Silico: Simulating Legal Society with LLM-Based Agents — [source record](../../README.md#p-gov-349) (historical locator `ARXIV-2510.24442.html`)
Code: [code record](../../README.md#p-gov-349) (historical locator `Law-in-Silico`) at `40be9886ea79ad224147a3e46ee5dd1d092050da`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Batch macro choices through vLLM (381). In micro worlds a legislature can create, change or remove laws. Six simulations per comparative condition (394, 545). Guilty judgments require legal grounds and specific remedies (4626, 4677–4679).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No repeal path | 394 removal | legal_simulation/legal/LLM_system.py:318–343 dispatches AMEND and CREATE then announces. legal_simulation/legal/pollution_legal_system.py:567,580 has corresponding branches. | stub or unfinished | cannot tell (inference) | Add REMOVE to schema and handlers, archive retired law with effective date and announce only successful changes. | high |
| 2 | Legal validation | 4626,4677–4679 citations and lawful amounts | legal_simulation/legal/LLM_system.py:140–153 applies returned penalty and compensation on guilty without an independent check there | prompt only (described as if executed) | cannot tell (inference) | Require valid cited article, validate numeric bounds and check explicit formula before transfer. Route ambiguous rules to review. | high |
| 3 | Fine destination | 4679 fine paid to state | legal_simulation/legal/LLM_system.py:146–155 debits both amounts but credits only compensation | other | cannot tell (inference) | Record state fine receipts or explicitly model a sink and reconcile total balances. | medium |
| 4 | Replication driver | 545 six per setting | legal_simulation/auto_main.py:116 instantiates one Simulation in this entry point | undocumented step | cannot tell (inference) | Provide 36-row condition and seed manifest, separate run folders and aggregate by condition. | high |
| 5 | Macro installation | 381 batched decisions | README.md:140 explicitly excludes vLLM from requirements.txt | version or dependency problem | cannot tell (inference) | Add tested optional GPU lockfile and checkpoint revision. | high |
| 6 | Inconsistent fallback only | 4332–4340 safety 0.15 and others 0.85/3 | legal_simulation/agents/laborer.py:69–79,308–309 supplies those weights on the cash path. Only explicit None triggers 0.2 and 0.8/3 at 352–369. No effect established on the normal cash path. | other | cannot tell (inference) | Reuse the initialized weights when None is passed. Preserve the ordinary calculation. | high |
| 7 | Coupled legal switch | 545 pre-legal versus evolving system | legal_simulation/simulation.py:789–795,832–836 HAS_JUDGE gates both lawsuits and legislation | undocumented step | cannot tell (inference) | Label as joint treatment in experiment manifest. Separate toggles only for independent effects. | medium |
| 8 | Legal decoding differs by default | 542 legal system temperature 1.0 | legal_simulation/simulation.py:49–74,223–228 gives the legal system the Game Master client with default 0. legal/LLM_system.py:119–124,286–300 supplies no temperature override. base/llm_interface.py:445–457 uses client temperature | undocumented step | cannot tell (inference) | Pass temperature 1 explicitly for both legal calls and capture the effective model. LAW_SIM_GM_LLM_TEMPERATURE also affects other shared-client calls. | high |

## What running it would need

Python 3, minor unspecified. requirements.txt lists openai, python-dotenv, xmltodict, tqdm, numpy, matplotlib, pandas, seaborn and pytest. Use configured OpenAI-compatible endpoint with LAW_SIM_LLM_API_KEY (README.md:194) for live micro calls, local GPU/vLLM and model weights with scene JSON for macro (117,140). Call count depends on turns, agents and lawsuits.

## What could run offline without model calls

(inference) tests/test_phase2_bugfixes.py:55,87,102,113 targets mock response schema, constructor, party normalization and JSON parsing. Use mock-only cases with requirements installed (README.md:219).

## Can it be made to work the way the paper describes?

Partly (inference). State changes and run manifests can be repaired. Legal interpretation and unavailable historical generations limit replication.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not audit all scenario distributions, translations, monetary edge cases or test fixtures. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Round 3 synthesis line 28 and claim C03 expose the legal decoding default. FX-61 accurately describes the None fallback but overstates its relevance to normal calls. The cash path passes initialized weights as documented in gap 6. For a reconstruction, record the effective legal model and temperature separately from worker settings and preserve any distinct Game Master settings (inference).

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-349.md`. [Unit source lines](../work/earlier-sources.md#p-gov-349) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1312–1360 · D2 — 85 · D6 — 5,37,44,51,63 · D9 — 42 · D10 — 28,55,81,83,85,96,107 · D11 — 31,49,80,86,117 · D12 — 21,70,72 · D13 — 16,30,34,54 · D15 — 39,91,136 · D16 — 36,235,241 · D17 — 25,55,81 · D48 — 25,122,386,431 · D49 — 115–118,181,233

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
