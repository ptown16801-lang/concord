# P-GOV-270 — Mandrake: Multiagent Systems as a Basis for Programming Fault-Tolerant Decentralized Applications

> [Study index](../../README.md) · [270 sources](../../README.md#p-gov-270) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-270) (historical locator `Mandrake_Multiagent_Systems_as_a_Basis_for_Programming_Fault-Tolerant_Decentralized_Applications.pdf`). Locations give PDF page and 1-based lines of `pdftotext "PAPER" -` (count newlines, retain blank lines).

Code [code record](../../README.md#p-gov-270) (historical locator `mandrake`), revision `be4f425ae75f` per `rounds/round-9-code-reconstruction/units/P-GOV-270.md`. Compare `original/` and `patched/` under `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-270`. Gap IDs follow its `RESULT.md`.

## Targets

Comparisons use Patient metrics unless named otherwise. Group comparisons require every specified cell. Results requiring parallel agents are conditional.

| ID | What | Paper value | Location | Kind | Match rule (inference) |
|---|---|---|---|---|---|
| T1 | Patient emissions, zero loss | 1,000 | 19 Fig 3 L756–758 | exact count | Every retry and checkpoint run exactly 1,000 |
| T2 | Doctor messages, zero loss | doubling | 19 L764–766 | exact count | Checkpoint = 2 × retry for each matched iteration, require nonzero retry |
| T3 | Patient message minimum | 1000 | 20 Figs 3–4 L880–882 | statistic over random runs | Minimum equals 1,000 |
| T4 | Patient message maximum | 3000 | 20 Figs 3–4 L880–882 | statistic over random runs | Maximum ± 50 |
| T5 | Patient packet minimum | 1000 | 20 Figs 3–4 L880–882 | statistic over random runs | Minimum equals 1,000 |
| T6 | Patient packet maximum | 1080 | 20 Figs 3–4 L880–882 | statistic over random runs | Maximum ± 5 |
| T7 | Recovery | “effective at recovering from loss in all cases” | 19 L753–754 | qualitative ordering or sign | Both policies exceed no recovery completions in every lossy cell |
| T8 | Baseline | “completion decreases proportionally to cumulative loss” | 19 L755–756 | qualitative ordering or sign | No recovery mean strictly decreases 0→1→5→25% within each loss set |
| T9 | Extra work | “Both have to send additional messages” | 19 L758–759 | qualitative ordering or sign | Mean > 1,000 for both in each lossy cell |
| T10 | Retry | “sensitive to the loss rates of both Doctor and Pharmacist” | 19 L759–760 | qualitative ordering or sign | Retry emissions 25% > 5% > 1% separately for Doctor-only and Pharmacist-only |
| T11 | Doctor sensitivity | “much less sensitive to Doctor’s loss rate” | 19 L760–761 | qualitative ordering or sign | Doctor-only emissions rise from 1 to 25% smaller under checkpoint |
| T12 | Dominance | “never performs worse than the retry policy” | 19 L760–761 | qualitative ordering or sign | Checkpoint emissions ≤ retry in every cell |
| T13 | Largest advantage | “outperforms it to the greatest extent when only Doctor is lossy” | 19 L760–761 | qualitative ordering or sign | Largest retry minus checkpoint emissions averaged over three rates strictly in Doctor-only |
| T14 | Packets | “similarly shaped results” | 19 L770–771 | qualitative ordering or sign | Repeat T11–13 on packets, require all three |
| T15 | Batching | “total numbers are much lower” | 19 L771–772 | qualitative ordering or sign | Pooled lossy packets < emissions for each policy |
| T16 | Speed | “slightly more efficient to execute than the checkpoint policy” | 20 L885–886 | qualitative ordering or sign | Pooled no-loss retry mean rate > checkpoint |
| T17 | Speed loss | “throughput is much less effected by loss” | 20 L887–888 | qualitative ordering or sign | Doctor-only retry rate drop 1 to 25% > checkpoint drop |
| T18 | Other cases | “performance seems similar” | 20 L886–887 | qualitative ordering or sign | Each other lossy set pooled across rates has absolute mean rate difference ≤ 10% of retry |
| T19 | Timeout | “rarely reached” | 19 L751–752 | qualitative ordering or sign | < 5% reach 30 s in each tree over all trials |

## Design and Step B (inference)

Paper pp18–19 L717–751, Fig 2 p20 L875–878, Fig 3 p21 L998–999, Fig 4 p22 L1114–1116 and Fig 5 p23 L1225–1228. Cross none, retry, checkpoint with no loss, Patient, Doctor, Pharmacist, Doctor + Pharmacist or all lossy. Use .01, .05, .25 even for the zero-loss control. Five trials per cell, 270 total per tree. No seeds specified. Keep native entropy. Each trial has 1,000 complaints, one-second recovery and minimum delay, completion or 30 s, also >1 s idle for none. Count distinct fulfilled sIDs. Average trial rates (completed divided by seconds), emissions and packets within cell. T3–6 refer to extrema of five-run means over the two recovery policies only. Sample SD bars are explicitly too small to see (L746–747). No numeric uncertainty. Use half a last assumed reporting interval for approximate upper endpoints (100 messages and 10 packets). Lower endpoints reflect one original send per complaint. T8 uses the pooled zero-loss mean and tests direction only. T10–13 refer to emissions. T15 pools with equal cell weights. For T18 exclude Doctor-only and no loss. Also compare no-policy fraction to product of three delivery probabilities descriptively. T18 uses one tenth for “similar”, T19 one in twenty for “rarely”, operational choices only.

**Conditional only.** Native main starts three concurrent processes using UDP. Under a one-process or no-sockets requirement the experiment is blocked. A serial callback test cannot measure these outcomes. The commands below require a later environment permitting these children in a private offline network namespace with only loopback up. Never expose the original wildcard listeners. Require non-Docker configuration. One experiment at a time.

_Local command block omitted. The recorded conditions and results follow the source report._

Keep fresh JSON records. Spearmint iterates the product of parameter lists with iteration last. Five successive indices therefore cover one cell. For T16–18 use its timestamp differences within each batch, including the initial step measured from batch start. The no-loss case is repeated at three nominal rates. Reject incomplete or duplicate keys. Spearmint experiment.py:36–90 uses consecutive timestamps from batch start, overwriting duration in the frame. Record separate Patient durations where available. For T2 and precise T19 use a separate instrumented pass in fresh scratch. Before the inner loop add the following observation code. It prints the Doctor counter and the timeout branch. Require a complete Doctor trace (termination can truncate it). Count lines per step using the step banner from adding `--verbose=True` after `run`, with unbuffered output.

_Local command block omitted. The recorded conditions and results follow the source report._

Expect seconds to ~30 s per trial plus startup, up to about 3 minutes per five, likely below 2 GB with shared pages (inference). If capped use single-index batches (step and slice width 1) retaining all five. If a trial fails for resources, try 500,250,100 in that order by replacing `"complaints": [1000]` in both scratch scripts. T1 scales with count and T2 retains ratio. T3–6 blocked since batching changes. Use T9 threshold equal to complaints and retain other signs as diagnostics only. If processes alone exceed memory, block.

## Conflicts and gaps (inference)

No numeric point labels or readable SDs to test beyond text ranges. Table 1 p10 L389 is an API list. L738 describes message loss, emitter.py:37–65 drops whole batched packets. L760 discusses Patient cost while L764–766 counts Doctor overhead. These can coexist. No direct numerical contradiction found.

270-1–4 affect history, hence potentially all. 270-5 affects no-policy T7–8,19. 270-6 affects availability of all rows. 270-7 adds a raw timer for T16–19 but Spearmint replaces it. 270-10 changes binding for every trial. Current defaults remain 1000/30 despite the earlier audit warning. 270-13 can affect policy construction and recovery outcomes. 270-8,11 tests, 9 TeX, 12 memory reporting have no intended effects on measured traffic.
