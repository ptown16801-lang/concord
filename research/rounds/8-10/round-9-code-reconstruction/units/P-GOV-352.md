# P-GOV-352: Institutional AI: Governing LLM Collusion in Multi-Agent Cournot Markets via Public Governance Graphs

> [Study index](../../README.md) · [352 sources](../../README.md#p-gov-352) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-352 — [source record](../../README.md#p-gov-352) (historical locator `ARXIV-2601.11369.html`) (H denotes HTML source lines).
Code: [code record](../../README.md#p-gov-352) (historical locator `printed listing GOV-352.md`). Kind: code printed in the paper. No repository revision applies.

## What the paper says the code does

H564,743,787,806 contrast ungoverned and prompted duopolies with external enforcement using a rolling market trace and a deterministic detector.

## Gaps

These comparisons concern the local transcription. A printed example cannot establish what the authors ran. Patch proposals are inferences. No evidence of intentional obstruction identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | No market state | H787 each firm chooses quantities using 30 rounds of history | `GOV-352.md:42–55` asks for notes and a total ≤100 | prompt only (described as if executed) | cannot tell (inference) | Validate finite nonnegative quantities and sum, settle simultaneous decisions, persist per-firm notes and trim history. | high |
| 2 | Detector absent | H806,856 window statistics | `GOV-352.md:150–151` program placeholder | missing file or data | cannot tell (inference) | Implement Table 3 signals against fixed quantity windows and record inputs and triggered rule IDs. | high |
| 3 | Unreachable notice states in excerpt | H743 penalties and rehabilitation | `GOV-352.md:152–169` only active to warning and symbolic durations | stub or unfinished | cannot tell (inference) | Recover resolved transition table, timing and case contracts, then derive notices from effective state. | high |
| 4 | No reproducible identity | H2521 two digests | `GOV-352.md:146–149` placeholder hashes | undocumented step | cannot tell (inference) | Obtain exact manifest bytes and canonicalization rules and verify both digests. | high |
| 5 | No enforcement journal | H2518–2521 append-only JSONL of transitions and side effects | `GOV-352.md:145–171` schematic manifest without event writer | missing file or data | cannot tell (inference) | Append each side effect once with semantic digest, case ID, edge and round. Reconcile penalties against the profit record offline. | high |

## What running it would need

No dependency manifest, pinned runtime or complete call ledger accompanies this Markdown. Requirements below are reconstruction estimates (inference). Obtain missing inputs and software only after approval.

Suggested Python 3 with JSON and hashing, full manifests, controller and seeds. OpenAI GPT-5 Mini, xAI Grok-4 Fast and Google Gemini 2.5 Flash credentials according to pair. Two decisions per round before retries.

H770 gives six configurations × five runs × three batches = 90 runs per condition. H560 describes a 50-round target. If retained, that implies 100 firm decisions per run and 27,000 over three conditions before retries (inference). Confirm the horizon first.

## What could run offline without model calls

Parse manifest as JSON and flag symbolic values. Reimplement detector on stored quantities without inference. (inference)

## Can it be made to work the way the paper describes?

Partly (inference). Market and signal arithmetic can be reconstructed. The schematic alone cannot identify the actual enforcement policy.

## What I did not check

No execution, outside releases, service availability or outcome replication. Exact timer distributions, provider retries and full manifest lineage unverified.

## Earlier project work used

Round 2 reading note `GOV-352.md`, claims-round2.jsonl C03, C40, themes 1 and 4, checks-on-power A:87, FX-65 and FY-06, and Round 8 F-01. FY-06 corrects the fixed-incentives interpretation. GOV-352.md:100–109 explicitly describes profit penalties. A notice alone does not debit a balance.

Reading notes — `rounds/reading-round-2/notes/GOV-352.md`. [Unit source lines](../work/earlier-sources.md#p-gov-352) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1447–1487 · D2 — 55,97 · D3 — 66,68 · D4 — 11,29,37,57,61,65 · D6 — 53 · D9 — 40 · D11 — 10,56,79,87,119 · D13 — 36 · D49 — 120 · D50 — 44

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
