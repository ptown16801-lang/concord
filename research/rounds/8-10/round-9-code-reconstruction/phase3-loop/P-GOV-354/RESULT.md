# P-GOV-354

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 354](../../../README.md#p-gov-354) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.
Full CSV analysis and five plots, no model. See runs/baseline and runs/lead.txt. Patches apply in order 7,2,3,4,5,6. Original figures use released definitions.

| id | status | evidence |
|---|---|---|
| 1 | blocked | SQLite partitions, query and date policy missing upstream of the three hashed CSVs. |
| 2 | fixed | Dropping dump_date collapses 5712 observations to 2856 unique IDs. Both distributions printed. Diagnostic output only. |
| 3 | fixed | Both median splits report counts and fractions by risk, including ties below (inference, exploratory cut). Diagnostic output only. |
| 4 | not a defect | 2151 posts lack authors, but zero unmatched responses and zero missing influence metrics here. Missing post identities remain unknown. |
| 5 | fixed | Per-token variant tested on empty and two-token inputs and all posts. Whitespace is an inference, exact tokenizer unknown. Diagnostic output only. |
| 6 | blocked | Four examples score zero under release. Exact vocabulary and weighting unknown, probe only. |
| 7 | fixed | New Matplotlib incompatibility at line 156. tick_labels restored Figure 5, exit 0. Check — check.sh:4 (analysis_openclaw.py:156–158, runs/original2.txt:11). |

## End-to-end run

`timeout 150 bash second.sh` runs analysis_openclaw.py twice without stubs, from an isolated baseline directory and then patched/. The original failed at the Matplotlib labels argument (runs/original2.txt). The patched script regenerated five PNGs. The second pass also verified each image and checked all four response counts double exactly across snapshots. See runs/patched2.txt and runs/second-initial. No upstream tests supplied. Gaps 1 and 6 still require the pre-CSV extraction records and complete author scoring vocabulary.

## Live-answer run

Not applicable. The CSV analysis and plotting script used no language model. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

Retained partial patches for 6. Separate example diagnostic only.
