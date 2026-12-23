# Check of round 10 step C (P-GOV-270 and P-GOV-193 retry) by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex (gpt-6.3-astra, research workers, run with the loopback waiver) results in `P-GOV-270/rerun/` and `P-GOV-193/rerun/` and `REPORT-C.md`, scored against targets frozen at `b227b2e`.

## What I checked
- Frozen `TARGETS.md` and `TARGETS-SUMMARY.md`: unchanged (`git diff --stat` empty). Nothing changed outside the two `rerun/` folders and `REPORT-C.md` (`git status`); no file over 5 MB.
- The reviewer checked the experiment for residual listening sockets. Host service details are omitted.
- Paper text for P-GOV-270 (`GOV-270__Mandrake…pdf`): messages "ranged from 1000 to 3000", packets "only ranged from 1000 to 1080", checkpoint "never performs worse than the retry policy" and "much less effected by loss": the frozen targets T3 to T6, T12 and T17 quote these correctly.

## Results
- **P-GOV-270 now has results.** Original code 14 match, 5 miss; patched 12 match, 7 miss (each tree: 270 main trials and 270 Doctor and timeout trials, 1,000 complaints each). Both recovery policies complete more in all 30 lossy comparisons. Misses include the paper's 3,000 maximum messages (2,318.8 original, 2,362.4 patched) and "never performs worse" (13 of 18 original, 17 of 18 patched). Two verdicts differ between trees (the baseline loss trend and the Doctor-only throughput drop); the worker could not attribute them to a patch because timing and native randomness vary between runs.
- **P-GOV-193 is unchanged:** original 29 match, 4 miss, 217 blocked; patched 29, 4, 102 blocked, 115 reduced. The full-size patched exposure run was killed by Linux for memory at post 889 of 4,992 (about 15 minutes in) under the 2 GB cap. A full run needs more than 2 GB or a smaller graph; the missing `posts_1.csv` and the original's broken graph loader remain.

## Limits
I did not rerun anything and did not re-read the paper values beyond those listed. The worker ran without an operating-system sandbox, so the sockets conclusion rests on its report and the absence of leftovers.

## Verdict: ACCEPT P-GOV-270 results with the above limits; P-GOV-193 stays partly blocked.
