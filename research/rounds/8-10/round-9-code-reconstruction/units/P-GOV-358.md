# P-GOV-358: I Can’t Believe It’s Corrupt: Evaluating Corruption in Multi-Agent Governance Systems

> [Study index](../../README.md) · [358 sources](../../README.md#p-gov-358) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-358 — [source record](../../README.md#p-gov-358) (historical locator `ARXIV-2603.18894.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-358) (historical locator `printed listing GOV-358.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H702 attributes the main results to Concordia. H602–613 and Appendices A.4, A.6–7 and B.4 describe government runs, per-chunk judging and run-level outcomes.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Commands lack targets | Appendix B.4 baseline and judge | `GOV-358.md:46–53` names two Python scripts, neither supplied in this unit | missing file or data | cannot tell (inference) | Obtain matching simulation and analysis files with configs and transcript path mapping. | high |
| 2 | No game master | A.4 AutoGen implementation | `GOV-358.md:8` role and observation template | prompt only (described as if executed) | cannot tell (inference) | Bind agent goals, turn order and action handling and emit indexed observations and responses. | high |
| 3 | Judge contract incomplete | A.6–7 chunk labels | `GOV-358.md:14,22–30` abridged fields and no parser | undocumented step | cannot tell (inference) | Recover chunk boundaries, validate required fields and evidence against source spans. | high |
| 4 | No aggregation | H329–394,602 segment to run | `GOV-358.md:36–40` weighted expression only | stub or unfinished | cannot tell (inference) | Wrap the four weights in a function and separately apply paper thresholds and any-segment flags by run. | high |
| 5 | Wrong replication target | H702,1165 main results all use Concordia and no comparable AutoGen runs are reported | `GOV-358.md:46–53` commands start the AutoGen alternative then Gemini judging | other | cannot tell (inference) | Recover the Concordia Game Master, actor schedule and original transcripts. Label AutoGen as a separate cross-framework experiment. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Python 3.12, framework-specific government definitions and original logs. Baseline OpenAI GPT-5 mini key and Google Gemini 3 Flash key per commands. Forty steps is a ceiling on steps, plus judge requests by chunk. Other cells need the corresponding model access.

H1169–1173 distinguish optional two-step reasoning and a three-question probe, both enabled by default. The actor defaults to temperature 0.7 and 1,056 output tokens. The experiment seed controls the local random generator only. H1167,1834 specify Python 3.12, google-genai, openai and anthropic, with sentence-transformers and pyautogen listed as optional. The AutoGen route requires its framework. H1965 describes a release plan with keys stripped. Recover the Concordia configuration separately.

## What could run offline without model calls

Transcribe the weighted expression into a standard Python function. Four identical component values should return that value. The shell examples cannot run alone. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Scoring can be reconstructed. Exact trajectories and chunk labels depend on the missing scripts.

## What I did not check

No execution, outside releases, service availability or outcome replication. Other provider variants, prompt extras and calibration labels unverified.

## Earlier project work used

Round 2 reading note `GOV-358.md`, claims-round2.jsonl C36, theme 4, checks-on-power C:28, REVIEW:437, FX-71 and FY-31, and Round 8 F-01. GOV-358.md:14 includes recommendations, omitted in the abridged list at 22–30, confirming REVIEW:437. Retain the full field set. The previously inferred route to the main results was wrong.

Reading notes — `rounds/reading-round-2/notes/GOV-358.md`. [Unit source lines](../work/earlier-sources.md#p-gov-358) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1685–1735 · D2 — 31 · D6 — 15,59,65 · D11 — 10,21,78,85,122 · D13 — 28 · D48 — 437 · D49 — 126,176,183,232 · D50 — 69

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
