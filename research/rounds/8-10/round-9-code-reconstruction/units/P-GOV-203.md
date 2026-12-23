# P-GOV-203: GPLab: A Generative Agent-Based Framework for Policy Simulation and Evaluation

> [Study index](../../README.md) · [203 sources](../../README.md#p-gov-203) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-203 — [source record](../../README.md#p-gov-203) (historical locator `GPLab_A_Generative_Agent-Based_Framework_for_Policy_Simulation_and_Evaluation.pdf`). Code: [code record](../../README.md#p-gov-203) (historical locator `GPLab`) (REGISTER-FILES.csv revision `298863148297`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 6–7 describe memory, emotion and action normalization. Pages 9–14 compare consumption vouchers and vehicle policies, followed by consistency and transfer analyses on pp.15–16.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 203-1 | Population and provenance | Random 500 enriched CGSS profiles p.9 | config/config_exp1.yaml:30–33 samples 10 from cgsc2018_profiles.json, not raw extraction | undocumented step | cannot tell (inference) | Set 500 and obtain extraction recipe and sampled IDs. | high |
| 203-2 | Model mismatch | glm-4-9b pp.9,12 | config/config_exp1.yaml:8,17–19 selects glm-4-flash with four indices for one entry, config/config_exp2.yaml:7,14 selects Llama | version or dependency problem | cannot tell (inference) | Pin matching GLM endpoint and limit indices to active clients. | high |
| 203-3 | Voucher schedule | 12 months, 100/1000/2000 in months 4–6 p.9 | config/config_exp1.yaml:79–83,123 comments interventions and runs six epochs | setting has no effect | cannot tell (inference) | Provide 12-epoch baseline and three explicit treatment configs. | high |
| 203-4 | Vehicle sweep | Different subsidy amounts Fig.7 | config/config_exp2.yaml:77–84 repeats 1000 | undocumented step | cannot tell (inference) | Parameterize subsidy and publish matched-seed scenario grid. | high |
| 203-5 | Clock alias | Periodic government posts p.13 | src/simulation/scheduler.py:279,378 and src/simulation/time.py:19–21 mutate same object retained in src/subsystems/base.py:52. src/subsystems/exp2/opinion_system_exp2.py:203–210 and src/subsystems/exp2/economic_system_exp2.py:82–89 compare previous_epoch against it | bug | oversight (inference) | Store last applied integer epoch independently and reject duplicate applications. | high |
| 203-6 | Memory score | Recency and similarity Eq.1 p.6 | src/agents/memory.py:113–115,126,134–135 adds importance and refreshes last_access_time with hourly decay | other | cannot tell (inference) | Offer literal equation using creation timestamp and two terms with declared time unit. | high |
| 203-7 | Social action shape | Structured agent actions pp.6–7,9 | src/agents/agent.py:160–169 copies descriptions. config/config_exp1.yaml:103–104 supplies string. src/subsystems/exp1/opinion_system_exp1.py:129–133 skips non-dictionaries | bug | oversight (inference) | Emit typed array examples and validate decoded actions before applying. | high |
| 203-8 | Empty seed content | Peer discourse pp.9–11 | src/subsystems/exp1/opinion_system_exp1.py:50–56 declares five posts but list empty | stub or unfinished | cannot tell (inference) | Declare empty initialization or supply recorded posts if used. | medium |
| 203-9 | Missing decisions | Consistency of decisions p.15 | src/simulation/scheduler.py:323,332,349 applies fallback map yet persists state from src/agents/agent.py:199 last_decision | bug | oversight (inference) | Save applied map and explicit exception flag together. | high |
| 203-10 | Treatment replay | Five independent simulations p.16 | config/config_exp2.yaml:35–38,121 specifies one sample seed and eight epochs | undocumented step | cannot tell (inference) | Add repeat manifest with model, prompt, seeds and evaluation inputs per condition. | high |
| 203-11 | Feed selection differs from interest matching | PDF pp.12–13 interest and neighbor recommendations | src/subsystems/exp2/opinion_system_exp2.py:21–22,445–459 reads algorithm but combines neighbors with recent high engagement. The unused alternative at 502–515 reads the key “-” | setting has no effect | cannot tell (inference) | Dispatch on the selected algorithm, validate the interest field and implement matching on that field. Keep engagement as a separate control. | high |
| 203-12 | Selected and displayed feeds differ | PDF pp.12–13 describes agent perception, without a fixed count | config/config_exp2.yaml:101–102 requests eight. src/subsystems/exp2/opinion_system_exp2.py:451–459 puts neighbors first. src/agents/prompts/agent_prompt_template.py:32–37,111 displays five | undocumented step | cannot tell (inference) | Log selected and rendered IDs separately and use one explicit presentation limit. Check whether four neighbors crowd out three algorithmic choices. | high |

## What running it would need
README.md:65 says Python 3.8+, check wheel compatibility before choosing minor. PyPI requirements.txt pins pandas 2.2.2, openai 1.55.3, pydantic 2.8.2, langchain-huggingface 0.0.3, numpy 1.25.0, PyYAML 6.0.1, sentence-transformers 3.0.1, torch 2.3.1, transformers 4.42.3 plus huggingface-hub, Pillow, scikit-learn, scipy, tqdm. Local profile JSON, Hugging Face all-MiniLM-L6-v2 weights, GLM-compatible server and key (BigModel in exp1). src/agents/agent.py:46–50,107–109 implies 60 or 4,000 nominal decision requests in shipped examples, 6,000 in corrected voucher arm, plus emotion, repair, reflection and retry calls as applicable.

## What could run offline without model calls
src/simulation/time.py:19–21 and config schedule checks can demonstrate epoch transitions. Supply fixed decisions to isolate consumption aggregation from language model and embedding calls. (inference)

## Can it be made to work the way the paper describes?
Partly. Mechanisms are patchable. Historical profiles, treatment grids and analysis inputs need confirmation. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not validate raw survey transformation, every subsystem or reproduce personality, transfer and scaling analyses.

## Earlier project work used

Round 5 reading note GOV-203. Note C11 and facet F-23 line 124 led to gaps 203-11 and 203-12. The described interest feed and its exposure cannot be inferred from a saved recommendation list. Compare the rendered prompt to the source list offline (inference).

FX-19 also flags the yellow-code branch in src/subsystems/health_code_policy/citizen_health.py:381–387. The comment mentions a negative test while work permission is unconditional there. No corresponding study requirement was established in the reported voucher and vehicle scenarios. Do not count this as a paper discrepancy (inference).

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-5-library-reading/run/notes/GOV-203.md`. [Unit source lines](../work/earlier-sources.md#p-gov-203) cover the matching facets and corrections. Source key for the indexed passages below.

D15 — 19,116 · D17 — 40,49,77 · D48 — 289,374,397,428 · D49 — 72–74

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
