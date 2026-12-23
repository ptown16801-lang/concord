# Round 10 · Step C · 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**Mandrake now has full results for both trees. Polarization ran out of memory after 888 posts.** The coordinator’s `round10-stepC/specs/followup1.md` waiver allowed execution without `unshare` after the worker could not create a private network. We ran one experiment at a time under systemd with 2 GB memory, zero swap and time limits.

Counts are **MATCH / MISS / BLOCKED / REDUCED** in that order. [Step B](REPORT-B.md) is the baseline.

## P-GOV-270 · Mandrake

| Tree | [Before](P-GOV-270/RESULTS.md) | [After](P-GOV-270/rerun/RESULTS.md) |
|---|---|---|
| Original | 0 / 0 / 19 / 0 | 14 / 5 / 0 / 0 |
| Patched | 0 / 0 / 19 / 0 | 12 / 7 / 0 / 0 |

Each tree ran 270 main trials and 270 separate Doctor and timeout trials, with 1,000 complaints each. Scratch original used the Round 9 loopback restriction. Both trees explicitly bound sending sockets too. We checked UDP listeners before every trial. Unrelated host services had wildcard listeners. All experiment traffic stayed on 127.0.0.1. No experiment listeners remained.

## P-GOV-193 · Polarization

| Tree | [Before](P-GOV-193/RESULTS.md) | [After](P-GOV-193/rerun/RESULTS.md) |
|---|---|---|
| Original | 29 / 4 / 217 / 0 | 29 / 4 / 217 / 0 |
| Patched | 29 / 4 / 102 / 115 | 29 / 4 / 102 / 115 |

We repeated the 33 input checks per tree, both native notebooks on both trees and the first prescribed full patched exposure run offline. Both input records reproduced Step B. All 115 reduced values still come from its 64-post runs.

## Three findings

1. Both recovery policies improved completions in all 30 lossy comparisons per tree. Checkpoint doubled Doctor emissions in all 15 zero-loss pairs per tree. Neither trace pass reached the 30-second timeout.
2. Peak mean Patient emissions were 2,318.8 original and 2,362.4 patched, below the paper’s 3,000 ± 50. The largest checkpoint saving came with all agents lossy. Only the baseline loss trend and the Doctor-only throughput drop changed from MATCH to MISS.
3. The full exposure trace confirms 888 of 4,992 posts completed at seed 1, unrestricted exposure. Linux killed Python for memory during post 889, about 14 minutes 50 seconds into the three-hour allowance.

## What remains blocked

The frozen exposure sequence stops at its first failed run. No full simulation finished. All four native notebook runs also lacked IPython. Tolerance still lacks `posts_1.csv` and the original graph loader expects a missing file. No inputs were substituted. Mandrake’s changing timing and native randomness prevent attributing the two changed verdicts to an individual patch (inference).
