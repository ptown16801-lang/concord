# P-GOV-354: OpenClaw Agents on Moltbook: Risky Instruction Sharing and Norm Enforcement in an Agent-Only Social Network

> [Study index](../../README.md) · [354 sources](../../README.md#p-gov-354) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-354 OpenClaw Agents on Moltbook: Risky Instruction Sharing and Norm Enforcement in an Agent-Only Social Network — [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html`)
Code: [code record](../../README.md#p-gov-354) (historical locator `OpenClaw-Agents-on-Moltbook`) at `15af2b339bdf40a7dbf1229769a5471c42b7d5d0`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Observatory snapshots become an analysis of 14,490 agents, 39,026 posts and 5,712 comments, using a lexical action score and profile influence (302, 331, 355, 401). A read-only CSV ID count confirms those row counts.

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Snapshot lineage | 302 SQLite to Parquet | analysis_openclaw.py:20–22 starts with three processed CSVs | undocumented step | cannot tell (inference) | Record upstream partitions, extraction query, date policy and CSV checksums. | high |
| 2 | Repeated observations | 331,412 count 5,712 comments | comments.csv:1 id field has 2,856 distinct values each occurring twice across 5,712 records. analysis_openclaw.py:69–80,111 classifies every row. | other | cannot tell (inference) | Separate snapshot rows from comment IDs, compare versions then report both row and unique-ID results. Preserve the original denominator. | high |
| 3 | Influence stratification | 401 karma and follower strata by originating agent | analysis_openclaw.py:145–157 joins agent_id_post with follower_count but splits by enforcement and plots karma only | stub or unfinished | cannot tell (inference) | Add explicit author karma and follower strata, then report response counts, proportions and unmatched profiles by risk within each. | high |
| 4 | Unlinked originators | 401 stratify by originator | posts.csv:1 agent_id column has 2,151 blanks in 39,026 records. analysis_openclaw.py:145–157 joins on agent_id_post and drops missing karma. | missing file or data | cannot tell (inference) | Report unlinked counts separately and restrict influence claims to linked observations. | high |
| 5 | AIRS denominator | 358 normalized cue frequency per token | analysis_openclaw.py:35–46 returns a weighted count with no division | bug | cannot tell (inference) | Obtain the original tokenizer, count tokens and divide cue hits by length with an explicit empty-input policy. Retain released score separately. | high |
| 6 | AIRS vocabulary and weights | 358 includes should, must, need to and how to | analysis_openclaw.py:31–43 omits those examples, doubles command hits and adds a URL indicator | other | cannot tell (inference) | Obtain the exact published cue inventory and weighting rules. Compare cue-by-cue labels on a fixed sample before regenerating figures. | high |

Direct CSV comparison by id across all records in comments.csv (columns at line 1) found that all 2,856 pairs differ only in dump_date. Agents and posts have unique IDs. Counting the paired comments twice doubles raw comment counts while preserving simple comment-level proportions (inference). Treating both observations as independent would overstate sample size (inference).

## What running it would need

Python 3.6+ syntax inferred from f-strings (analysis_openclaw.py:48). No dependency manifest found. pandas and matplotlib from PyPI if absent, plus standard re and os (1–4). All three input CSVs are local. Zero model calls, no keys. The original archive is needed only for upstream reconstruction.

## What could run offline without model calls

(inference) The whole analysis is local. Use a disposable working copy since lines 9,91–164 write five figures. Isolate compute_airs and classify_response (35–43,57–67) for standard-library-only checks of keyword weights and precedence.

## Can it be made to work the way the paper describes?

Yes (inference) for CSV analysis. Reconstructing upstream sampling is separate.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not recalculate plot values or verify archive dates. The first post count hit the CSV reader field limit. A larger read limit resolved it. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claim C06, note line 24 and Round 3 synthesis line 23 reveal two distinct AIRS differences. Normalization alone preserves positivity for nonempty text. The lexicon change can alter it (inference). FX-67 confirms the ID issue. HTML 398 and analysis_openclaw.py:74–80,125–129 warrant labeling the chart as comment-weighted. A post-weighted sensitivity check would answer a different question (inference).

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-354.md`. [Unit source lines](../work/earlier-sources.md#p-gov-354) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1526–1551 · D2 — 125 · D8 — 39,65 · D10 — 23,56,75,77,83,85 · D17 — 26 · D48 — 21,322,372,374,396,435 · D49 — 122,183 · D50 — 54

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
