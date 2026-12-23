# P-GOV-335: Project Sid: Many-agent simulations toward AI civilization

> [Study index](../../README.md) · [335 sources](../../README.md#p-gov-335) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-335 — [source record](../../README.md#p-gov-335) (historical locator `ARXIV-2411.00114.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-335) (historical locator `printed listing GOV-335.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

Minecraft agents specialize, vote on tax amendments before the midpoint and generate goal histories for role inference (H538,560,646 and Appendices C–E).

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No world controller | H538 village actions | `GOV-335.md:14–30` spawn and memory data | missing file or data | cannot tell (inference) | Bind configurations to the matching Minecraft world, inventory and action scheduler. | high |
| 2 | Manager scope unclear | H560 creates amendments | `GOV-335.md:151–155` trait says do not take actions | other | cannot tell (inference) | Separate physical actions from scheduled election tasks and test both permissions. | medium |
| 3 | Election only specified | H560 updates constitution | `GOV-335.md:192–205` asks for parsable amendments | prompt only (described as if executed) | cannot tell (inference) | Collect feedback, assign proposal IDs, validate votes and apply winners by 480 seconds and distribute the revised text at 600 seconds (H659). | high |
| 4 | No role or meme analysis | H646 rolling goals and Appendix E | `GOV-335.md:338–353` formats two strings with external variables | stub or unfinished | cannot tell (inference) | Supply timestamped intents and names, call summarizer and store rolling role labels separately. | high |
| 5 | Malformed ballot example | H2325,2341 ordered votes and supplied results | `GOV-335.md:245–248` last no lacks a closing quote | bug | oversight (inference) | Close the quoted token and check one allowed vote per amendment before applying the documented tally rule. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Minecraft server, matching world and agent bridge, original configurations, goal logs, Python 3.6+ for f-strings, YAML reader and GPT-4o access (OpenAI key if direct). Role queries depend on agent windows.

H656–662 specify 25 voting constituents, three influencers and one remote manager. Guards and police were explicitly omitted for complexity. The 1,200-second tax study needs S3 feedback storage or an equivalent fixture, feedback at 300 seconds, proposals at 360, votes at 420 and four repeats for each of three conditions and two influencer directions. Keep the cultural run separate from taxation. H576,669 report one analyzed 500-agent run lasting 9,000 seconds after responsiveness problems at larger scale. GOV-335.md:250,261 assigns GPT-4o to voting and GPT-4o-mini to the tally prompt.

## What could run offline without model calls

Isolate JSON examples and format the Appendix E strings with synthetic names and intents. This checks interpolation only. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Examples can seed a reconstruction. The cognitive architecture and live world integration require substantial new work.

## What I did not check

No execution, outside releases, service availability or outcome replication. World version, concurrency, full cultural diffusion and individual agent trajectories unverified.

## Earlier project work used

Round 2 reading note `GOV-335.md`, claims-round2.jsonl C36–37, themes 1 and 6, FX-42 and FX-119, and Round 8 F-01. The tally template receives already-decided pass flags (GOV-335.md:252–259). It cannot establish a voting threshold. The malformed vote example is also in H2325, so it predates transcription.

Reading notes — `rounds/reading-round-2/notes/GOV-335.md`. [Unit source lines](../work/earlier-sources.md#p-gov-335) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 648–692 · D2 — 23,77,95,117 · D3 — 10,28,38,40,48,64 · D8 — 45 · D9 — 14,48,54 · D49 — 97,179,233

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
