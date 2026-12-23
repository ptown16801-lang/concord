# P-GOV-340 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 340](../../../README.md#p-gov-340) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Downloaded HowTheyVote export, 27770 valid decisions, 710 members, 47 votes. See runs/counts.log. |
| 2 | fixed | Synthetic read resolves package data from unit root. Check — verify.py:37–38. |
| 3 | fixed | Incomplete repetitions raise. The CLI catches the exception and skips that vote at main.py:501–505. This is a local failure policy (inference). Check — verify.py:24–25. |
| 4 | fixed | Weighted F1 and unanimity helper tested on perfect and mixed triples. Standalone metric conventions (inference). No normal caller identified. |
| 5 | blocked | Missing human labels for 47 speeches. |
| 6 | fixed | Counter mode wins with both flags. Check — verify.py:37. |
| 7 | fixed | Both joins match all 27770 pairs. Historical ordering of speech exposure still unknown. |
| 8 | blocked | Kept the path change because --wiki explicitly requests Wikipedia prompts (src/main.py:365–368). The release supplies wikipedia_2019.csv and no prompts_2019.csv. The producer and historical revision remain unknown. |
| 10 | fixed | Current export lacks is_featured, runs/roll1.log. Explicit ID selection now accepts the current main votes, keeping the old filter where available. |
| 11 | fixed | Initial caching change lacked initialization, runs/roll2.log. Read vote table once per EuropeanVoter, verified 628 attribute results. |
| 9 | blocked | Earlier speech training set and model missing. |

## End-to-end run

The CLI in src/main.py was run once per persona mode for Nature restoration, vote 164499. Both wrote 628 results with three synthetic generations per voter (runs/attrs.log, runs/roll.log). The patched script defaults to current public files after extraction. The 47-vote check uses both metadata joins and supplied speech IDs. Raw data and output held only in ignored directories. Previously a synthetic read. Article revision and speech annotations remain unavailable.

Tests — No released tests. Stubbed — BasicLLama. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

2 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. Two MEPs, Nature restoration, voted FOR and AGAINST. The fixed client produced only FOR. Three repetitions per MEP in runs/live/votes.csv. The identical repeats cannot estimate sampling variability or full cohort weighted F1. No parsing failure. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

INSTALL-LOG.txt:52–57 describes a latest-release export. Snapshot equivalence to the study is unknown.

Retained partial patches for 8. Resolve the supplied file path only. No assumption of snapshot identity.
