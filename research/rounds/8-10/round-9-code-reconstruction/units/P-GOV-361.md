# P-GOV-361: AgentCity: Constitutional Governance for Autonomous Agent Economies via Separation of Power

> [Study index](../../README.md) · [361 sources](../../README.md#p-gov-361) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-361 — [source record](../../README.md#p-gov-361) (historical locator `ARXIV-2604.07007.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-361) (historical locator `printed listing GOV-361.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H1182 specifies a 200-agent, 200-round economy and a separate scaling study. H1915 explicitly calls these preregistered hypotheses. H797 describes a three-iteration refinement budget.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No experimental runner | H1182 four configurations and ten seeds | `GOV-361.md:1260–1274` worked session with abbreviated IDs | missing file or data | cannot tell (inference) | Implement seeded persona and capability sampling, ten milestone graphs and per-configuration logs before adding a model. | high |
| 2 | Two reputation stores | Appendix B.3 registration and update | `GOV-361.md:53,62–64,87–93` initializes both but updates ledger only | other | cannot tell (inference) | Use the ledger as sole source or synchronize the record and assert equality after penalties. | medium |
| 3 | Fault classification incomplete | Appendix B.11.4 refinement | `GOV-361.md:1642–1654` STATE_TRANSITION_FAILURE listed without explicit class | undocumented step | cannot tell (inference) | Require fault attribution for that case and stop for review when ambiguous. | high |
| 4 | Call not fully specified | Appendix B.3 rationale required | `GOV-361.md:83,1678` penalty passes ellipsis | stub or unfinished | cannot tell (inference) | Supply event-linked rationale and verify caller authorization. | high |
| 5 | No deployment substrate | Appendices B.3 and B.11 | `GOV-361.md:910–920,1543–1563` deployment and memory protocols in pseudocode | missing file or data | cannot tell (inference) | Implement an in-memory contract and event adapter first, then validate freeze and recovery against durable snapshots. | high |
| 6 | Release precondition missing | H8661 reconciliation before final release | GOV-361.md:669–684,691–695 neither automatic nor manual release requires the PASS defined at 1800–1844 | bug | oversight (inference) | Require a current, mission-specific pre-release PASS on both paths and invalidate it on relevant state changes. | high |
| 7 | Circular start condition | H3985,7605 first route starts execution but detailed guard requires execution already | `GOV-361.md:335–341,377–386,1374–1387` short route also omits the live code-hash guard | bug | oversight (inference) | Permit an atomic first route from ACTIVE after all node checks including code hash. Require EXECUTING on subsequent routes. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

No selected language for a complete simulator. Suggested Python 3 for event replay, contract toolchain only for actual deployment. Need graphs, persona draws and seed list. H1182 leaves frontier model TBD, so endpoint, keys and calls unresolved.

H1884,2787,11200 distinguish a five-agent feasibility pilot with Python mock contracts and a five-node LangGraph design from the larger proposed experiments. H11240 explicitly reports omitted recursive committees and constitutional pre-screening in the lightweight version. These are documented scope limits.

## What could run offline without model calls

No executable protocol supplied. A model-free state machine could check registration, clamping to 0–1000, authorized penalties and recovery budgets. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). A simulation prototype is feasible. The pilot and the proposed large-scale evaluation require separate reconstructions.

## What I did not check

No execution, outside releases, service availability or outcome replication. No formal proof, security audit, deployment or exhaustive review of every branch in the 36 listings.

## Earlier project work used

Round 2 reading note `GOV-361.md`, claims-round2.jsonl C02, C30, C47, theme 1, checks-on-power A:37, memory A:74, REVIEW:436, FX-76 and FY-12, and Round 8 F-01. The previous verdict was too broad. Pilot evidence exists. REVIEW:436 correctly identifies two distinct inconsistencies. Gap 6 covers release and gap 7 covers mission start.

Reading notes — `rounds/reading-round-2/notes/GOV-361.md`. [Unit source lines](../work/earlier-sources.md#p-gov-361) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1805–1896 · D2 — 5,15,41,55,117 · D3 — 5,13,26,30,38,60,74 · D4 — 15,31 · D9 — 17,38,42,46 · D11 — 10,22,37,48,60,80,88–89,123 · D12 — 19,21–22,39–40,70,72–73 · D13 — 28,32,34,36,52,54,57–58 · D15 — 74,139 · D16 — 168 · D17 — 67,86 · D48 — 436 · D49 — 127–132,176,183,232 · D50 — 50,70

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
