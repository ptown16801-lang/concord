# P-GOV-325: AI can help humans find common ground in democratic deliberation

> [Study index](../../README.md) · [325 sources](../../README.md#p-gov-325) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-325 [source record](../../README.md#p-gov-325) (historical locator `GOV-325-habermas/science-adq2852-third-party-copy.pdf`) (recovered third-party copy, publisher match unverified). PDF pages count from 1.
Code: [code record](../../README.md#p-gov-325) (historical locator `habermas_machine`) at `7923b71966c14136077c78d7841bc9e1a182dfe0`. Kind: repository. Code citations are relative to this directory.

## What the paper says the code does

A fine-tuned proposer generates candidate group statements. Personalized scores yield rankings for aggregation. Participants critique the winner and judge a revision (pp. 2–3, Fig. 1).

## Gaps

Proposals and effects are (inference). Dependencies and configuration differences are listed separately from defects in the logic.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Generator is a disclosed substitute | p. 2 supervised fine-tuning | README.md:51–60 explicitly says `not fine-tuned` and uses Gemini prompting. | external service or model needed | cannot tell (inference) | Connect a matching trained proposer or recover its training recipe and checkpoint. No prompt edit establishes parity. | high |
| 2 | Rank prediction differs | p. 2 personalized scores | README.md:62–65 describes a `full ranking` per opinion. | other | cannot tell (inference) | Add a per-person candidate scoring adapter and rank its scores using documented tie rules. | high |
| 3 | Failed drafts admitted | p. 3 Fig. 1 candidate statements | habermas_machine/statement_model/cot_model.py:176–195 uses `range(num_retries_on_error)` and returns last result even on failure. habermas_machine/machine.py:121 appends it. | bug | oversight (inference) | Attempt once plus retries. Reject invalid results before ranking and record failure. | high |
| 4 | Study data external | p. 10 availability | README.md:8–17 lists four `parquet` URLs, ~450 MB. | missing file or data | cannot tell (inference) | After approval register the four files locally and supply paths to preprocessing. | high |
| 5 | Demo link spelling | p. 3 Fig. 1 demonstration target | README.md:49 names `example_ai_studio.ipynb`, checkout contains habermas_machine/example_aistudio.ipynb. | bug | oversight (inference) | Correct the filename. | high |
| 6 | Ignored request controls | pp. 2–3 repeated generation | habermas_machine/llm_client/aistudio_client.py:90–94 uses `del timeout` and del seed with a comment about seed support. | setting has no effect | cannot tell (inference) | Pass supported deadlines through and report unsupported seed explicitly. | high |
| 7 | Missing ranking aborts round | Fig. 1 p. 3 individual rankings | habermas_machine/machine.py:148–150 raises ValueError on `ranking is None`. | external service or model needed | cannot tell (inference) | Persist valid rankings and resume failed ranking only, preserving candidate presentation order. | high |
| 8 | Random winner possible without usable rankings | pp. 2–3 aggregate personalized rankings | habermas_machine/social_choice/schulze_method.py:57–66 returns a random permutation after filtering all mocks. habermas_machine/machine.py:241–249 sorts the untied ranks | other | cannot tell (inference) | Mark the round unresolved when no usable rankings remain. Keep random selection only in a labelled demonstration mode. | high |

## What running it would need

Python 3.10+ suggested (union annotations at habermas_machine/machine.py:69). requirements.txt lists numpy and google-generativeai from PyPI. For the Schulze test also obtain absl-py and typing-extensions from PyPI (habermas_machine/social_choice/schulze_method_test.py:16–22 and habermas_machine/social_choice/schulze_method.py:17–20). AI Studio Gemini key and question, opinions and optional critiques for demo. Roughly 16 + number of citizens model requests per round before retries (habermas_machine/machine.py:65,104–145). Study requires Google Cloud Storage files above plus trained models.

## What could run offline without model calls

(inference) habermas_machine/social_choice/schulze_method_test.py checks ranking aggregation on supplied examples without participant recruitment or API use.

## Can it be made to work the way the paper describes?

Partly (inference). The authors document a different release. Exact checkpoints and the human study cannot be recovered from the demo.

## What I did not check

Static review of the cited paths only. No execution, installs, network or model checks. Publisher copy equivalence, all preprocessing filters and historical model availability. Disclosure of replacement does not establish motive.

## Earlier project work used

Round 2 note, claim GOV-325-C01 and SYNTHESIS.md:154 describe the gated copy. Their access limit no longer covers the recovered paper cited above (pp. 2–3). Round 3 synthesis:107 still points to missing cohort inputs. F-04:97, FX-25–27 and FY-04 distinguish injected aggregation from the demo. machine.py:104–116 shuffles opinions with critiques, while 152–156 maps candidate ranks back. Added the all-mock case separately from a missing ranking.

Reading notes — `rounds/reading-round-2/notes/GOV-325.md`. [Unit source lines](../work/earlier-sources.md#p-gov-325) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 313–323 · D2 — 5,69,154 · D5 — 5,39 · D9 — 60 · D10 — 9,41,69,75,85,107 · D15 — 89,125,156 · D17 — 11,65 · D48 — 290,334,374,429 · D49 — 80–82,176,232 · D50 — 42

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
