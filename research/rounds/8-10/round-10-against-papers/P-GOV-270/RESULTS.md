# P-GOV-270 · Step B

> [Study index](../../README.md) · [270 sources](../../README.md#p-gov-270) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Frozen [targets and rules](TARGETS.md). Observations are rounded for display only.

| ID | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|
| T1 | 1,000 | — | — | BLOCKED | BLOCKED | Patient emissions, zero loss · UDP |
| T2 | doubling | — | — | BLOCKED | BLOCKED | Doctor messages, zero loss · UDP |
| T3 | 1000 | — | — | BLOCKED | BLOCKED | Patient message minimum · UDP |
| T4 | 3000 | — | — | BLOCKED | BLOCKED | Patient message maximum · UDP |
| T5 | 1000 | — | — | BLOCKED | BLOCKED | Patient packet minimum · UDP |
| T6 | 1080 | — | — | BLOCKED | BLOCKED | Patient packet maximum · UDP |
| T7 | “effective at recovering from loss in all cases” | — | — | BLOCKED | BLOCKED | Recovery · UDP |
| T8 | “completion decreases proportionally to cumulative loss” | — | — | BLOCKED | BLOCKED | Baseline · UDP |
| T9 | “Both have to send additional messages” | — | — | BLOCKED | BLOCKED | Extra work · UDP |
| T10 | “sensitive to the loss rates of both Doctor and Pharmacist” | — | — | BLOCKED | BLOCKED | Retry · UDP |
| T11 | “much less sensitive to Doctor’s loss rate” | — | — | BLOCKED | BLOCKED | Doctor sensitivity · UDP |
| T12 | “never performs worse than the retry policy” | — | — | BLOCKED | BLOCKED | Dominance · UDP |
| T13 | “outperforms it to the greatest extent when only Doctor is lossy” | — | — | BLOCKED | BLOCKED | Largest advantage · UDP |
| T14 | “similarly shaped results” | — | — | BLOCKED | BLOCKED | Packets · UDP |
| T15 | “total numbers are much lower” | — | — | BLOCKED | BLOCKED | Batching · UDP |
| T16 | “slightly more efficient to execute than the checkpoint policy” | — | — | BLOCKED | BLOCKED | Speed · UDP |
| T17 | “throughput is much less effected by loss” | — | — | BLOCKED | BLOCKED | Speed loss · UDP |
| T18 | “performance seems similar” | — | — | BLOCKED | BLOCKED | Other cases · UDP |
| T19 | “rarely reached” | — | — | BLOCKED | BLOCKED | Timeout · UDP |

## Totals

Counts in order MATCH / MISS / BLOCKED / REDUCED.

| Kind | Targets | Original | Patched |
|---|---:|---|---|
| exact count | 2 | 0 / 0 / 2 / 0 | 0 / 0 / 2 / 0 |
| qualitative ordering or sign | 13 | 0 / 0 / 13 / 0 | 0 / 0 / 13 / 0 |
| statistic over random runs | 4 | 0 / 0 / 4 / 0 | 0 / 0 / 4 / 0 |
| All | 19 | 0 / 0 / 19 / 0 | 0 / 0 / 19 / 0 |

## Runs and blockers

Both first batches exited 1 at mandrake/emitter.py L26 while creating an IPv4 datagram socket. See original, patched and standalone loopback check. The sandbox returned EPERM before bind. The request to retry the check in a private network namespace failed at approval. No child agents started or listened. No trial reached a random draw. No seeds were imposed.

From each scratch scenarios/treatment, PYTHONPATH pointed to that scratch tree and both round 9 local library directories as in TARGETS. U is the round 9 unit.

_Local command block omitted. The recorded conditions and results follow the source report._

Requested 1,000 complaints, 30 s, five trials per cell, native entropy. Actual 0/270 trials per tree. All target denominators are missing. The separate Doctor and timeout pass was blocked at the same prerequisite. Smaller batches cannot create sockets. No reductions.

## Patches

Only the scratch original received the 270-10 address restriction before launch. The authors’ wildcard listeners were never allowed. No target difference to isolate. Reversing the restriction would violate the address limit.

## Three findings

1. No zero-loss message counts were measured.
2. Recovery and packet comparisons have no observations.
3. No speed or timeout estimate is available. All three require a private environment allowing UDP on 127.0.0.1 and the three concurrent processes.
