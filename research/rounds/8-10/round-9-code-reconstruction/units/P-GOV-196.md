# P-GOV-196: Generative agent-based modeling: An introduction and tutorial

> [Study index](../../README.md) · [196 sources](../../README.md#p-gov-196) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-196 — [source record](../../README.md#p-gov-196) (historical locator `Generative_agent-based_modeling_An_introduction_and_tutorial.pdf`). Code: [code record](../../README.md#p-gov-196) (historical locator `GABM-Tutorial-Models`) (REGISTER-FILES.csv revision `a787f9660710`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 8–10 describe workers choosing shirts after observing yesterday’s count. Table 3 on p.13 lists twelve experiments including manually edited variants. F below means Tutorial_for_GABM_Full_Code.ipynb.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 196-1 | Baseline differs across notebooks | Table 3 E1 and E12 repeat baseline | Tutorial_for_GABM_Full_Code.ipynb:184–191 vs Tutorial_for_GABM_100_iterations.ipynb:187–196 changes William and George to conformist | undocumented step | cannot tell (inference) | Use one versioned roster across both paths after confirming intended traits. | high |
| 196-2 | Persona variants | Table 3 E2–4, E6, E11 | Tutorial_for_GABM_Full_Code.ipynb:119–128,184–191 fixed names and trait sentence | undocumented step | cannot tell (inference) | Support omitted, extended and replacement traits and alternate name list. | high |
| 196-3 | CEO | All green plus blue CEO p.16 | Tutorial_for_GABM_Full_Code.ipynb:44–48 random.random() <0.5 and Tutorial_for_GABM_Full_Code.ipynb:123–128 ordinary office | undocumented step | cannot tell (inference) | Expose initial probability zero and append CEO cue for E5/E6. | high |
| 196-4 | Temperature and ordering | Table 3 E7–10 | Tutorial_for_GABM_Full_Code.ipynb:98,119–141 fixed order and default zero | undocumented step | cannot tell (inference) | Pass 0.25 or 0.5 and select the two alternate template orders. | high |
| 196-5 | Parsing bias | Worker chooses color pp.8–10 | Tutorial_for_GABM_Full_Code.ipynb:150–172 parse failures and invalid responses default to blue | bug | oversight (inference) | Record invalid separately and requery or stop before tally. | high |
| 196-6 | Retry exhaustion | Daily choices p.9 | Tutorial_for_GABM_Full_Code.ipynb:101–116 returns response even after 30 exceptions, Tutorial_for_GABM_Full_Code.ipynb:142–145 retries helper once | bug | oversight (inference) | Raise explicit last error, checkpoint worker position. | high |
| 196-7 | Repeat output | Table 3 repeated runs | Tutorial_for_GABM_100_iterations.ipynb:193 os.mkdir("./outputs") assumes fresh directory | bug | oversight (inference) | Allocate per-run output directory. | high |
| 196-8 | Model access | GPT-3.5 pp.4–5 | Tutorial_for_GABM_Full_Code.ipynb:83,98–107 placeholder key and gpt-3.5-turbo-0613 | external service or model needed | cannot tell (inference) | Read secret from environment and require verified model ID, label replacements separately. | high |

## What running it would need
Python 3 Jupyter, minor unconfirmed. F:12–18 requests openai, cohere, tiktoken and imports pandas, numpy, matplotlib (PyPI). No external data for baseline. OpenAI credential and historical endpoint required. F:65–71,191 implies 140 calls before retries, 14,000 for 100 repeats.

## What could run offline without model calls
Skip install and client cells. world initialization and set_clothes_info can check starts and counts with fixed worker records. (inference)

## Can it be made to work the way the paper describes?
Partly. Treatments can be reconstructed following manual edits. Historical endpoint availability and original completions are unverified. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not validate multiprocessing portability (README.md:4 warns of hangs), or recover historical run data.

## Earlier project work used

Round 5 reading note GOV-196. Note C21 and the paper p.28 describe both sequential and multiprocessing runs. Tutorial_for_GABM_with_multiprocessing.ipynb:214–225 creates a four-process pool for 100 iterations and also creates ./outputs. Apply the existing output-directory repair to this path too.

Facet F-18 line 72 and correction FX-13 prompted a scheduling check. The multiprocessing notebook lines 56–74 freezes one prior-day total before individual decisions. Workers parallelize replications, not within-day shirt choices. Retain that boundary in a rebuild (inference).

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-5-library-reading/run/notes/GOV-196.md`. [Unit source lines](../work/earlier-sources.md#p-gov-196) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 39 · D49 — 68

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
