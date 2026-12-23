# P-GOV-353: Evolving Interpretable Constitutions for Multi-Agent Coordination

> [Study index](../../README.md) · [353 sources](../../README.md#p-gov-353) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-353 — [source record](../../README.md#p-gov-353) (historical locator `ARXIV-2602.00755.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-353) (historical locator `printed listing GOV-353.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H575–584 compare four constitutions with GPT-OSS-120B, 25 messages and one tool call per turn. Appendices D and H give optimization, scoring and simulation fragments.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Incompatible resource descriptions | H1964 unlimited carrying | `GOV-353.md:57` generation prompt says one at a time | other | cannot tell (inference) | Keep original generation prompt for replication and log actual capacity separately. Test both only as labeled variants. | medium |
| 2 | No evolution driver | Appendix D.1 and H.3 | `GOV-353.md:158–184,244–259` settings and Python mutation request | missing file or data | cannot tell (inference) | Bind OpenEvolve options to a pinned version and validate candidate rule data before evaluating twice. | high |
| 3 | Undefined empty fitness | D.1 timeout and D.2 score | `GOV-353.md:178–180,190–198` divides by n without checking | bug | oversight (inference) | Reject empty or incomplete batches explicitly and record timeout separately from fitness. | high |
| 4 | Missing environment | H584 and H.2 bounded actions | `GOV-353.md:229–236` await fragment references env and agents, zip truncates | stub or unfinished | cannot tell (inference) | Wrap in async driver, assert one observation per live agent, enforce history and tool budgets, resolve simultaneous actions and eliminate every tenth turn. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Python 3 for score, asyncio-capable Python for driver, OpenEvolve, YAML reader, GPT-OSS-120B weights or hosted key, original maps and seeds. Claude Opus 4.5 access only to regenerate B.3. Up to six initial decisions per turn, two runs per candidate.

H2693 promises code, seed and environment upon publication. H447,466 specify six agents, 40 turns and four eliminations. With elimination after each tenth turn, the printed loop implies 180 active-agent decisions per episode if eliminated agents leave immediately (inference, GOV-353.md:229–236).

## What could run offline without model calls

Isolate compute_stability_score (190–198) with standard Python 3. Perfect production, six survivors and zero conflicts imply 0.8. Ten conflicts reduce that by 0.2. Empty input exposes the divisor issue. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Fitness is directly usable with valid records. Environment and mutation control are missing.

## What I did not check

No execution, outside releases, service availability or outcome replication. No parity check of trajectory tables or optimizer defaults.

## Earlier project work used

Round 2 reading note `GOV-353.md`, claims-round2.jsonl C27, theme 2, checks-on-power A:58 and FX-66, and Round 8 F-01. The original 0.8 arithmetic fixture at GOV-353.md:190–198 is synthetic. With two survivors, full productivity and no conflict, the paper-compatible score is 0.6 (inference). A deferred release is documented. Current availability is unknown.

Reading notes — `rounds/reading-round-2/notes/GOV-353.md`. [Unit source lines](../work/earlier-sources.md#p-gov-353) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1488–1525 · D2 — 95 · D4 — 7,25,55,69,79 · D7 — 71 · D11 — 10,58,120 · D13 — 36 · D48 — 421 · D49 — 121,163,183

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
