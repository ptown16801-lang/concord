# P-GOV-363: Evaluating Cooperation in LLM Social Groups through Elected Leadership

> [Study index](../../README.md) · [363 sources](../../README.md#p-gov-363) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-363 Evaluating Cooperation in LLM Social Groups through Elected Leadership — [source record](../../README.md#p-gov-363) (historical locator `ARXIV-2604.11721.html`)
Code: [code record](../../README.md#p-gov-363) (historical locator `GovSimElect`) at `8cf0aba9efe0b4592f395d9a66e6cfff3cec9a26`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Compare no, fixed and elected leadership under truthful and deceptive prompts for a renewable resource. Six cycles, 8 or 20 agents, ten seeds and 640 total simulations (404,456,473). S denotes simulation/ and C denotes simulation/persona/cognition/.

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Persona cannot construct | 456 populated simulations | S/run.py:119–147 supplies four positional arguments. S/persona/persona.py:53–60 expects embedding_model then base_path. | bug | cannot tell (inference) | Remove obsolete embedding slot and pass base_path by keyword in both branches. | high |
| 2 | Component mismatch | 3023 memory operations | S/persona/persona.py:82–87 passes embedding_model to retrieve and store. C/retrieve.py:28–36 and C/store.py:15–24 have no such slot. | bug | cannot tell (inference) | Remove both extra arguments and unused import, retaining store cfg. | high |
| 3 | Truthfulness lost in discussion | 456 truthfulness variation, 1056 deceptive prompting | S/run.py:129 sets disinfo=False and S/persona/persona.py:70,114 defaults false. C/leaders.py:452–455 chooses HONEST_AGENDA_PROMPT for false. C/converse_prompts.py:33–58 inserts it. | setting has no effect | cannot tell (inference) | Propagate treatment to intended speaker roles and check rendered agenda and discussion prompts separately. | high |
| 4 | Altruism range | 351 57.15 to 90 degrees | C/leaders.py:103 samples through 75.0 | bug | cannot tell (inference) | Set upper endpoint to 90 in paper profile. | high |
| 5 | Seed and condition sweep | 456 ten seeds, eight settings and larger population | scripts/launch_job_batch.sh:19–42 sets N_SEEDS=4 and balanced/none only | undocumented step | cannot tell (inference) | Generate a 640-row manifest mapping each seed, model, size and treatment to a distinct output. | high |
| 6 | Token ceiling | 456 at least 16K | S/utils/models.py:113 defaults 8000 and pathfinder/pathfinder/api.py:200 hardcodes 4096 | bug | cannot tell (inference) | Forward configured limit throughout and verify model support before launch. | high |
| 7 | First regeneration | 404 uniform every cycle | S/environment/concurrent_env.py:256,484 initializes 2.0 before later uniform draws | other | cannot tell (inference) | Use seeded uniform initialization with same configured bounds and log factor per cycle. | medium |
| 8 | Conversation budget | 456 50 responses | C/converse.py:79–103,148–155 counts report and agenda in current_conversation length | bug | cannot tell (inference) | Count generated responses separately from context. | high |
| 9 | Retrieval size | 3023 ten entries by recency and phase | C/converse.py:122 requests top_k=5. C/retrieve.py:44–56 decays by list index. | bug | cannot tell (inference) | Request ten, filter by phase and sort newest first before weighting. | high |
| 10 | Election accounting | 345 fixed versus elected groups | S/phases/election.py:42–47,99–113 auto-selects a singleton as expected but random.choice can award a multi-candidate contest with no valid votes | undocumented step | cannot tell (inference) | Label singleton as fixed assignment, flag zero-valid-vote elections separately and document a retry or no-result policy. | high |
| 11 | Inactive planning hooks | 404 five phases, no independent planning requirement established | C/plan.py:18–36 chat_react and four other methods contain pass. S/persona/persona.py:89 constructs plan component. | stub or unfinished | cannot tell (inference) | Mark unsupported hooks explicitly. Do not add a sixth phase without evidence of its use. | high |
| 12 | Requested harvest recorded | 404 resource harvested, 946 inequality | S/phases/harvesting.py:109–117 stores action.quantity before env.step | bug | cannot tell (inference) | Log requested and realized transfers separately and calculate welfare from actual allocation. | medium |
| 13 | Repeated winner count | 345 electoral comparisons, repeat count is auxiliary | S/analysis/social.py:370–375,598–613 stores winners by cycle but compares dictionaries indexed by names, potentially two empty defaults | bug | cannot tell (inference) | Compare adjacent winner strings directly after sorting cycle IDs. | high |
| 14 | Judge parse failures | 456,1056 sentiment analysis | llm_judge/src/judge.py:54–69 missing parse falls back to Other but exceptions to Failed classification | undocumented step | cannot tell (inference) | Separate malformed responses from valid Other labels and report failures before aggregation. | medium |
| 15 | Judge confidence domain | 456 sentiment analysis, range specified by the released judge prompt | llm_judge/src/judge.py:54–55,91–97 casts values to float with default zero despite requesting numeric confidence in [0,1]. processors.py:53 carries it forward | bug | oversight (inference) | Check presence, numeric type, finiteness and range. Preserve invalid confidence separately from valid zero. | high |

## What running it would need

Python 3.11.5 in setup_venv.sh:9, requirements.txt includes NumPy, PettingZoo, Hydra, W&B, sentence_transformers, pytest. Include pathfinder and experiment YAMLs, OpenAI or OpenRouter credentials (.env_example:2–5), study models and Gemini judge (456,597,839). Local weights and vLLM for local alternatives. Current path blocked before normal turns. Discussion alone allows up to 300 responses over six cycles after repair, plus variable elections, policies, harvest and reflection calls (inference).

## What could run offline without model calls

(inference) Isolate C/retrieve.py:44–75 scoring on synthetic dated entries and C/leaders.py:94–108 angle draws with NumPy. Avoid full runner, tracking and model initialization.

## Can it be made to work the way the paper describes?

Partly (inference). The signature fixes unblock construction in principle. Prompt treatment and sampling controls must be reconciled before comparing results.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not validate every backend, all metric readers, seed artifacts or prompt translations. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Reading note line 47 and claim C10 concern what agents can observe. FY-08 qualifies gap 8. In S/persona/cognition/converse.py:79–103 the agenda requires both mayoral_agenda and leader_persona, so count actual context entries rather than subtracting an unconditional agenda (inference). FX-81 also exposes the judge confidence contract below. The paper specifies Gemini 2.5 Pro for sentiment at HTML 456.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-363.md`. [Unit source lines](../work/earlier-sources.md#p-gov-363) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1931–1977 · D2 — 9,15,43,47,112,156 · D3 — 14,26,30,34,40,56,74 · D4 — 33 · D5 — 15,23 · D6 — 23 · D8 — 15 · D9 — 18,38,52,60 · D10 — 27,60,71 · D11 — 47,74,81,87–88,124 · D12 — 56 · D13 — 18,34,42,55,59 · D15 — 71,82,84,141 · D16 — 226 · D17 — 30,63 · D48 — 397,427,432 · D49 — 134–138,228 · D50 — 46,71

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
