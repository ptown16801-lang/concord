# P-GOV-330: Generative agent-based modeling with actions grounded in physical, social, or digital space using Concordia

> [Study index](../../README.md) · [330 sources](../../README.md#p-gov-330) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-330 [source record](../../README.md#p-gov-330) (historical locator `ARXIV-2312.03664__Concordia_Generative_agent-based_modeling_with_actions.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-330) (historical locator `concordia`) at `15169db65cb00e9eadc126ecf19fe8aa6142e6f6`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

An agent consumes observations and proposes actions, and a game master resolves them (Fig. 1 p. 5). Appendix A (p. 23) names implementation files, component callbacks and the unique-name constraint.

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Paper paths and component API have changed | p. 23 basic_agent.py, environments/game_master.py and state/update | Neither named file appears under concordia/. setup.py:36 sets `2.4.0`. concordia/typing/entity_component.py:119–128,237–255 exposes get_state and pre_act/post_act hooks. | version or dependency problem | cannot tell (inference) | Identify a paper-era tag or translate one example to the prefab and engine interface with explicit callback ordering. | high |
| 2 | Unique names checked separately by role | p. 23 unique names | concordia/prefabs/simulation/generic.py:172–179,202–228 compares each role separately but writes both into `_entity_to_prefab_config` by name. | bug | oversight (inference) | Reject any previously used name across both roles before insertion. | medium |
| 3 | No inherent language backend | p. 1 LLM calls and retrieval | README.md:32–33 requires `standard LLM API`. setup.py:86–105 lists optional providers. | external service or model needed | cannot tell (inference) | Supply a scenario-specific language adapter, explicit embedder and provider configuration. | high |

## What running it would need

Python ≥3.12. setup.py:68–79 lists PyPI absl-py, ipython, matplotlib, numpy≥1.26, pandas, python-dateutil, reactivex, tenacity and termcolor. Add e.g. google-genai with Google credentials and scenario inputs, including chosen embedding resources. No single run size or fixed call count for this library.

## What could run offline without model calls

(inference) concordia/language_model/no_language_model_test.py:25–65 checks deterministic choices and global random state without inference. This tests the substitute's behavior only.

## Can it be made to work the way the paper describes?

Yes (inference) for architecture-level demonstrations after mapping the interfaces. Match the historical release before claiming example parity.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. All example notebooks, older revisions, every optional backend and empirical fidelity.

## Earlier project work used

Round 2 note and claims identify a framework (paper pp. 1–3). Memory B-concord-use.md:136, Round 8 F-16:31 and FX-36 clarify restart scope. concordia/prefabs/simulation/generic.py:349–400,610–657 explicitly restores component state and raw logs and excludes engine cursors. Use fresh starts or capture a separate engine position for continuation (inference). No extra paper defect or deliberate withholding inferred.

Reading notes — `rounds/reading-round-2/notes/GOV-330.md`. [Unit source lines](../work/earlier-sources.md#p-gov-330) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 473–519 · D2 — 95 · D8 — 5,7,21,45 · D10 — 20,45,73,81,83,98,108 · D13 — 12,42,59 · D14 — 29 · D15 — 48,74,128 · D16 — 35,136 · D17 — 15,49,53,57,59,61,67,77–78,80,84,86,123 · D18 — 37 · D48 — 12,110,188,200,221,236,244,257,267,323,368,395,432–433 · D49 — 87–91,183,227–228 · D50 — 40,78

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
