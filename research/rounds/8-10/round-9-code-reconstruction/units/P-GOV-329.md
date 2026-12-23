# P-GOV-329: Generative Agents: Interactive Simulacra of Human Behavior

> [Study index](../../README.md) · [329 sources](../../README.md#p-gov-329) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-329 [source record](../../README.md#p-gov-329) (historical locator `ARXIV-2304.03442__Generative_Agents_Interactive_Simulacra_of_Human_Behavior.pdf`). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-329) (historical locator `generative_agents`) at `fe05a71d3e4ed7d10bf68aa4eda6dd995ec070f4`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

Agents retrieve memories using recency, importance and embedding similarity, form evidence-linked reflections, then plan daily and refine plans (pp. 2, 9–10).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Stale daily record | p. 2 daily plans feed memory | reverie/backend_server/persona/cognitive_modules/plan.py:455–458,488–502 updates daily_plan_req but assigns `daily_req = persona.scratch.daily_req` back to itself and iterates old list. | bug | oversight (inference) | Parse today's broad plan into daily_req once and use it for scheduling and the dated memory. | high |
| 2 | Placeholder evidence | p. 10 cite supporting records | reverie/backend_server/persona/cognitive_modules/reflect.py:51–55,121–132 returns `this is blank` with string node_1 on exception, then passes evidence to memory. | bug | oversight (inference) | Validate evidence indices, reject malformed insights and skip insertion on failure. | high |
| 3 | Provider failures become text | pp. 2,9 generated and retrieved content | reverie/backend_server/persona/prompt_template/gpt_structure.py:223–224 returns `TOKEN LIMIT EXCEEDED`. | bug | oversight (inference) | Return typed failure and retry only transient errors before suppressing failed actions. | high |
| 4 | Legacy model interfaces | p. 9 embedding and retrieval | reverie/backend_server/persona/prompt_template/run_gpt_prompt.py:69,141 names `text-davinci-002` and -003. reverie/backend_server/persona/prompt_template/gpt_structure.py:276 names ada-002. | version or dependency problem | cannot tell (inference) | Verify model access before runs. For substitutes port requests and regenerate embeddings consistently in a separately labelled experiment. | medium |
| 5 | Recency direction and time basis | p. 9 decay 0.995 per simulated hour since last retrieval | reverie/backend_server/persona/cognitive_modules/retrieve.py:145–150,223–232 sorts oldest access first and decays by position | bug | oversight (inference) | Compute 0.995 raised to elapsed game hours for each record before normalization. | high |
| 6 | Unequal retrieval weights | p. 9 all coefficients one | reverie/backend_server/persona/cognitive_modules/retrieve.py:238–249 multiplies by 0.5, 3 and 2 on top of unit defaults in persona/memory_structures/scratch.py:57–59 under reverie/backend_server | other | cannot tell (inference) | Use unit multipliers for the paper preset and log actual loaded coefficients. | high |
| 7 | Record cap differs from token budget | p. 9 highest ranked memories fitting model context | reverie/backend_server/persona/cognitive_modules/retrieve.py:199,258–268 selects n_count records, default 30, without token accounting there | other | cannot tell (inference) | Budget remaining prompt tokens after fixed content and pack ranked records at assembly. Check downstream truncation first. | medium |

## What running it would need

README.md:12–37,98–104 specifies Python 3.9.12, locally supplied backend utils.py with OpenAI key and paths, base_the_ville_n25 or three-person world with matching histories. Download requirements.txt pins from PyPI including Django 2.2 and openai 0.27.0. GPT-3.5/4 branches also appear at reverie/backend_server/persona/prompt_template/gpt_structure.py:23–74. Requests vary with agent activity, memory, retries and duration.

## What could run offline without model calls

(inference) reverie/backend_server/path_finder.py:8,164–198 provides coordinate and route logic for a tiny synthetic maze with NumPy. This probes movement geometry alone.

## Can it be made to work the way the paper describes?

Partly (inference). Memory bookkeeping is repairable. Exact early model responses and human evaluation are outside those fixes.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. Exhaustive prompts, world transitions, all stored histories and the ablation study.

## Earlier project work used

Round 2 note, claims and memory theme:49 describe the paper’s retrieval rule. Memory synthesis A-evidence.md:17,82 and B-concord-use.md:45, F-16:88 and FX-31 prompted the comparison below. reverie/backend_server/persona/persona.py:110–123,221 invokes the ordinary keyword path (cognitive_modules/retrieve.py:33–46). The numerical discrepancies concern new_retrieve only. An offline fixture with equal relevance and importance and unequal access times would isolate them (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-329.md`. [Unit source lines](../work/earlier-sources.md#p-gov-329) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 429–472 · D2 — 99 · D8 — 11,17,21,23,29,47,49,53 · D9 — 41 · D10 — 20,33,44,69,71,73,81,97,114 · D15 — 17–18,25,69,81–82,127 · D16 — 44–46,245 · D17 — 14,49,51,77–79 · D48 — 13,210,394,433 · D49 — 86

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
