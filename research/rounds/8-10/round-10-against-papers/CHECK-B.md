# Check of round 10 step B by Claude, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Codex's results for six no-model units (`REPORT-B.md`, per-unit `RESULTS.md`), run against the targets frozen at `b227b2e`.

## What I checked
- The job ran 09:38 to 14:11 UTC, exit 0, in the capped group, no network. Targets and rules were not edited after the freeze (`git diff b227b2e -- rounds/round-10-against-papers/*/TARGETS.md rounds/round-10-against-papers/TARGETS-SUMMARY.md` is empty). No file over 5 MB; 474 files, 35 MB. No key-shaped value.
- Spot checks against the papers' own text and the results files:
  - P-GOV-044: paper Table 3b (`GOV-044__Group_Reputation_Supports_Beneficent_Norms.html` line 206) reads "Blind 3863 121 1652 52 15943 874". The original code's printed integers are exactly 3863, 121, 1652, 52, 15943, 874 (`P-GOV-044/RESULTS.md` rows T1 to T6, printed-integer table). The patched code prints 4059, 397, 1194, 45, 10161, 575.
  - P-GOV-354: 7,173 action-inducing posts and 18.4% are in the paper's text; the results show 7173 and 18.38%.
  - P-GOV-372: 0.05% obstruction and 46.4% personal voting are in the paper; results 0.0005 and 0.4643, inside the frozen interval.
  - P-GOV-324: 18,264 newcomer comments, +70% participation and +48% removals match the paper; compliance (+8.4 points) is BLOCKED for a missing R package.
- Counts in `REPORT-B.md` agree with the per-unit totals tables for all six units (read, not recomputed by script).

## What the results say
- **Two units reproduce their papers on every testable target, in both trees:** P-GOV-354 (15 of 15) and P-GOV-372 (91 of 91).
- **P-GOV-044: the authors' original code reproduces the paper's Table 3b to 9 exact printed numbers per cell checked, and the printed output matches all 174 simulation cells exactly. Round 9's patches break this** (patched matches 1 of 174 printed cells). The frozen rule scored the original 140 of 204 because the frozen reading was "total strength" and the program prints per-agent strength; the frozen decision stands, the separate reading is reported beside it. This is the clearest evidence so far that some round 9 patches moved a simulation away from its paper. Reversal runs name patches 044-1, 044-4 and 044-7 as moving specific targets and could not attribute the rest to one patch.
- **P-GOV-324** 22 of 41 testable and match; 19 blocked by missing R packages. **P-GOV-270** 0 of 19: the native run needs local network sockets the sandbox denies. **P-GOV-193** 29 matched, 4 missed, the rest blocked or reduced to 64 posts (the full run times out; a tolerance data file is missing).
- Nothing here is a pass rate across units, and none of it says anything about the other 44 units.

## Limits of this check
- I did not rerun any unit. I read the results and spot-checked 12 rows against the papers.
- Codex's reversal analysis (which patch moves which target) was not re-checked.
- The P-GOV-044 repair job (queued) will test the cause.
