# P-GOV-340 · Batch 1

> [Study index](../../README.md) · [340 sources](../../README.md#p-gov-340) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 27,770 decisions, 710 members, 47 votes | Missing votes.csv | 27,770 / 710 / 47 | BLOCKED | MATCH | Streamed member votes in chunks. Dated membership and Wikipedia joins agree. |
| T2 | A | FOR, AGAINST, ABSTENTION | All three in order | All three in order | MATCH | MATCH | One fixed JSON triple through vote before aggregation. |
| T3 | C | approximately .793 | — | — | NOT TESTED | NOT TESTED | Weighted F1. Excluded because this requires persona and model grid (inference). |

Original — 1 MATCH, 1 BLOCKED, 1 NOT TESTED. Patched — 2 MATCH, 1 NOT TESTED. All other counts zero.

The original has only a README in the vote data directory. Reversing patch 1 removed the audit script. Repeating its calculation on the same read-only export still gave the same counts. The data availability difference cannot be isolated to a code patch.

Seed 1 unless specified. No model answers. Fixed inputs only.
