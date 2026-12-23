# P-GOV-193

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 193](../../../README.md#p-gov-193) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Graph load and both notebooks’ feedback and selection functions run on tiny cascades. Seed k is the loop variable. Stance and rejection rules are back to the release. Notebook suites and study statistics unverified. No live models. Evidence in runs/attempt2.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 193-1 | fixed | Graph file gives 4,039 nodes and 88,234 edges. Separate karate path retains 34 nodes and 78 edges with current NetworkX. Check — test.py:8–13. |
| 193-2 | fixed | Both constructor signatures bound with seeds |
| 193-3 | blocked | Withdrew the substitution of post_conf.csv for posts_1.csv. The 4,992-row file opens separately. Its identity as the tolerance corpus is unknown. |
| 193-4 | fixed | Two sanctions accumulate. Check — test.py:37. |
| 193-5 | blocked | Signed denominator and singular cases in Eq. 6 unresolved. Removed the direction multiplier over absolute distance. Earlier patch withdrawn from ORDER.txt. |
| 193-6 | fixed | Both spreaders retain changes. Check — test.py:37. |
| 193-7 | fixed | Empty negative pool returns None. test.py:32–33 returns None with either guard. |
| 193-8 | fixed | Neutral receipt and author excluded |
| 193-9 | fixed | Mesa import and both feedback routines work on installed stack. Check — test.py:35–37. |
| 193-10 | fixed | Ten seed schedule in both, conditions no longer skipped |
| 193-11 | fixed | Satisfaction sums with 0.1 scale. test.py:37 cannot separate this change from 193-4, which already sets agg_sanct to sum(lab). |
| 193-12 | blocked | Removed special case disabling rejection at 1.7. Scale remains unresolved. Earlier patch withdrawn from ORDER.txt. |
| 193-13 | fixed | Morales series on symmetric fixture |
| 193-14 | fixed | Endpoints assigned to bins 0 and 19. test.py:41 searches for the patched min expression. The old assignment never reaches the bin assertion. |
| 193-15 | blocked | Table 4 requires metric lineage |
| 193-16 | fixed | New scheduler seed loss. runs/seed-first.txt shows None, runs/lead.txt shows seed 7 and matching directed edges on repeated four-node cascades for both notebooks. Apply after 193-2. Check — test.py:50–52. |
| 193-17 | fixed | Filter potential_users before sampling to avoid reading unbound data in both notebooks See runs/second5.txt |
| 193-18 | fixed | Create CSV parents before writing in both drivers See runs/second5.txt |

Authors’ seed mapping, signed formula and underlying Table 4 analysis needed for exact comparison.

Lead added 193-16 after make.py. If regenerating, apply that patch before 17 and 18 from patched/ with patch -p1 and run check.sh from the unit directory. The full graph load passes with pandas FutureWarning on empty concatenations.

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second5.txt`. Stubs used — none. Both notebook drivers now run on the full graph and two source posts, with one seed and one condition each. Verified two rows per CSV in results_smoke. Unused display imports were skipped. The earlier checks covered individual functions. See also second4.txt for multiple conditions.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Not applicable. The notebook simulations used network data and numeric transition rules. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

test.py extracts functions. Seed-list and constructor text checks alone do not verify a ten-seed run.

Removed from the working tree and order: 193-12, 193-5. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Patch 193-3 is now in patches/not-applied/. The historical notebook run used the substitute input. A new tolerance run needs posts_1.csv.

Reversal and reapplication checks in runs/ — fix-193-1.log.
