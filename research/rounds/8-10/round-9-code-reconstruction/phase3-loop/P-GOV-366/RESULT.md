# P-GOV-366 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 366](../../../README.md#p-gov-366) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 1 | blocked | Only exports available. Parsed five Season 1 trace files |
| 2 | blocked | Reconstructed both denominators, historical one unknown |
| 3 | blocked | Simulated mandatory review gate, actual event service unavailable |
| 4 | blocked | Need versioned constitution for exception |
| 5 | blocked | Simulated single call guard. Trace lacks verified turn boundaries |
| 6 | blocked | Need matching historical Lovely profile |
| 7 | blocked | Need Season 2 control script and intervention schedule |
| 8 | blocked | Paper HTML 1170 states eleven metrics. Released awi_metrics.md has nine metric headings. Two definitions remain unreconciled. |

| 9 | fixed | Season 2 openai_blogs.json contained two adjacent arrays, causing Extra data. Patched one array of 379 entries, 339 unique by full record. runs/invalid.log and runs/cli2.log. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-366. Completion — no. Substitution — none. Season 1 and 2 export validation and aggregation. No released test or executable backend in the distribution.

The only Python files are first-pass illustrations. runs/cli2.log and runs/seasons.json now cover all 21 tool and blog/news JSON files, 74,955 observations. This cannot execute a private runtime. Preserve duplicate records for provenance.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

Not applicable. The release supplied exports without the application backend. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

Retained partial patches for 2, 3, 5. Isolated reconstruction or demonstration only. No released experiment is changed.
