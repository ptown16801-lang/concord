# P-GOV-334: Simulating The U.S. Senate: An LLM-Driven Agent Approach to Modeling Legislative Behavior and Bipartisanship

> [Study index](../../README.md) · [334 sources](../../README.md#p-gov-334) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-334 — [source record](../../README.md#p-gov-334) (historical locator `ARXIV-2406.18702.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-334) (historical locator `printed listing GOV-334.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H227–240 describe six JSON profiles, per-step memories and two three-cycle debates. H250 samples participants for reflection.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Roster absent | H227–230 generated profiles | `GOV-334.md:12–14` only retrospective questions | missing file or data | cannot tell (inference) | Supply the six profile records with generation provenance. | high |
| 2 | No debate or memory | H233–240 update memory and debate two issues | `GOV-334.md:12–17` no issue template, turns or memory list | missing file or data | cannot tell (inference) | Recover both prompts and implement initial statements and three cycles with agent-specific perception logs. | high |
| 3 | Assessment timing ambiguous | H240 after three rounds versus H250 each cycle | `GOV-334.md:12–14` no sampling or timing rule | other | cannot tell (inference) | Record sampled IDs and cycle, expose both timings until clarified and compare reflections with transcripts. | medium |
| 4 | Human scoring absent | H253 two experts and ten simulations | `GOV-334.md:12–14` no rater records or correlation | missing file or data | cannot tell (inference) | Obtain paired ratings and their scoring unit, then calculate Pearson correlation offline on matched records. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3 with JSON, OpenAI key for GPT-3.5 profile generation, original issue text and scoring guide. Six agent opportunities per opening per issue. Free responses and question batching prevent an exact count.

H253 requires two domain experts, ten simulations, 0–10 believability scores and Pearson correlation. Preserve run and round identifiers because the passage uses both terms (inference).

## What could run offline without model calls

No executable fragment. A new transcript checker could link each reflection to preceding turns. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). The questions survive. Exact prompting, sampled respondents and original memory contents cannot be recovered here.

## What I did not check

No execution, outside releases, service availability or outcome replication. Debate model identity and human ratings remain unverified.

## Earlier project work used

Round 2 reading note `GOV-334.md`, claims-round2.jsonl C04, C06, theme 4 and FX-41, and Round 8 F-01. GOV-334.md:12–14 contains reflection questions only. The human rating stage is distinct from the sampled self-assessment in gap 3.

Reading notes — `rounds/reading-round-2/notes/GOV-334.md`. [Unit source lines](../work/earlier-sources.md#p-gov-334) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 625–647 · D6 — 21,29,65 · D49 — 96

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
