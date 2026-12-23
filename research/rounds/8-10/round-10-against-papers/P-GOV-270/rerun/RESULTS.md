# P-GOV-270 · Mandrake · Step C

> [Study index](../../../README.md) · [270 sources](../../../README.md#p-gov-270) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Both trees completed 270 main trials and 270 separate observation trials. Both policies beat no recovery in every lossy cell. Checkpoint used more Patient messages than retry in five original cells and one patched cell. The largest mean saving came when all agents were lossy.

| Tree | MATCH | MISS | BLOCKED | REDUCED |
|---|---:|---:|---:|---:|
| Original | 14 | 5 | 0 | 0 |
| Patched | 12 | 7 | 0 | 0 |

## Frozen targets

[Rules](../TARGETS.md) and scoring code. Values are rounded only for display. M and D apply to both trees.

| ID | Measure | Paper | Original | Patched | Original decision | Patched decision | Run | Patches beyond common set |
|---|---|---|---|---|---|---|---|---|
| T1 | Patient emissions, zero loss | 1,000 | 30/30 at 1,000 | 30/30 at 1,000 | MATCH | MATCH | M | A |
| T2 | Doctor messages, zero loss | doubling | 15/15 doubled, 1,000 → 2,000 | 15/15 doubled, 1,000 → 2,000 | MATCH | MATCH | D | A |
| T3 | Patient message minimum | 1000 | 1000 | 1000 | MATCH | MATCH | M | A |
| T4 | Patient message maximum | 3000 | 2318.8 | 2362.4 | MISS | MISS | M | A |
| T5 | Patient packet minimum | 1000 | 1000 | 1000 | MATCH | MATCH | M | A |
| T6 | Patient packet maximum | 1080 | 1080 | 1084.8 | MATCH | MATCH | M | A |
| T7 | Recovery | “effective at recovering from loss in all cases” | 30/30 higher | 30/30 higher | MATCH | MATCH | M | AB |
| T8 | Baseline | “completion decreases proportionally to cumulative loss” | 5/5 strictly decreasing | 4/5 strictly decreasing | MATCH | MISS | M | B |
| T9 | Extra work | “Both have to send additional messages” | 30/30 above 1,000 | 30/30 above 1,000 | MATCH | MATCH | M | A |
| T10 | Retry | “sensitive to the loss rates of both Doctor and Pharmacist” | 1010.6, 1054.4, 1332.2 / 1009.8, 1054.4, 1332.4 | 1011.4, 1054.4, 1316.8 / 1009.6, 1054, 1333.6 | MATCH | MATCH | M | A |
| T11 | Doctor sensitivity | “much less sensitive to Doctor’s loss rate” | 321.6, 254 | 305.4, 276.4 | MATCH | MATCH | M | A |
| T12 | Dominance | “never performs worse than the retry policy” | 13/18 no higher | 17/18 no higher | MISS | MISS | M | A |
| T13 | Largest advantage | “outperforms it to the greatest extent when only Doctor is lossy” | 17.2667, 26.7333, -3.5333, 50.2667, 71.2667 | 12.4667, 12.9333, 0.8667, 60.4667, 62.8 | MISS | MISS | M | A |
| T14 | Packets | “similarly shaped results” | 20, 16.6 / 11/18 no higher / 0.8, 1.2667, -0.2, 2.0667, 2.5333 | 19, 18.6 / 16/18 no higher / 0.5333, 0.4, 0.2667, 3.2667, 2.4667 | MISS | MISS | M | A |
| T15 | Batching | “total numbers are much lower” | 1015.36, 1242.3733 / 1014.0667, 1209.9733 | 1015.76, 1246.12 / 1014.3733, 1216.2133 | MATCH | MATCH | M | A |
| T16 | Speed | “slightly more efficient to execute than the checkpoint policy” | 3782.4678, 3142.8513 | 4064.5052, 3337.1489 | MATCH | MATCH | M | AC |
| T17 | Speed loss | “throughput is much less effected by loss” | 284.6148, 242.6559 | 263.0741, 271.9902 | MATCH | MISS | M | AC |
| T18 | Other cases | “performance seems similar” | 3.959, 2.7595, 4.5388, 15.0016% | 5.5821, 9.9993, 9.1114, 15.3525% | MISS | MISS | M | AC |
| T19 | Timeout | “rarely reached” | 0/270 (0.00%) | 0/270 (0.00%) | MATCH | MATCH | D | ABC |

T3–6 use 36 five-trial means. T10 gives Doctor then Pharmacist at 1%, 5%, 25%. T11 gives growth from 1% to 25% for retry then checkpoint. T12 includes the three controls. T13 lists retry minus checkpoint in order Patient, Doctor, Pharmacist, Doctor + Pharmacist, all. T14 repeats T11–13 for packets. T15 gives packets then emissions for retry / checkpoint. T16–17 give retry then checkpoint in completions per second. T18 follows T13 order excluding Doctor alone. The last set exceeded 10% in both trees.

## Commands and scale

The coordinator’s followup1 waiver removed the namespace requirement. From rerun/work, run each tree once, original first, with fresh output directories. Then score both.

_Local command block omitted. The recorded conditions and results follow the source report._

- **M**. Launcher used Round 9 Python and local libraries. Each batch ran `timeout -k 5 1800 "$py" treatment_experiment.py run --start="$i" --end="$((i+5))" - to_string` for i = 0 to 265 by 5. Each trial requested 1,000 complaints. Six loss sets × three rates × three policies × five trials. Native randomness, one-second recovery, 30-second cutoff. The original checks for unchanged completions every 0.1 s. The patched idle rule waits over 1 s. We kept both implementations.
- **D**. Fresh copies with the prescribed Doctor and timeout counters, unbuffered output and `--verbose=True` after `run`. All 15 zero-loss pairs in each tree had 1,000 completions and 1,000 Patient emissions on both sides. Each Doctor trace contained 1,000 retry and 2,000 checkpoint increments. T19 counts actual timeout markers over all D trials. Three Doctor markers shared a line with policy output at lossy steps 252 original and 265 patched. The scorer counted marker occurrences within each step. All zero-loss markers were on separate lines.
- **Network**. Scratch original received 270-10. Both copies explicitly bound outgoing UDP sockets to 127.0.0.1 on an ephemeral port to avoid automatic wildcard binding. The guard restricted sends to 127.0.0.1 ports 8000–8002. Before each trial, `ss -ulnp` checked process sockets and that the three ports were free. Unrelated host services were present. No Mandrake listeners or processes remained at the end. The checks add time inside each Spearmint interval (inference).
- **Records**. All 108 batches per tree exited 0. All four passes had 270 unique expected keys. No child crash was found. The original printed three warnings about escape sequences in TeX strings. Each pass directory holds compressed console logs by start index, preflight checks and timestamped JSON lines in treatment/logs. Trial CSVs include source names and consecutive timestamp differences from batch start. Only patched records include separate Patient durations. Rates use Spearmint time for both.

| Tree | Batch exits | M trials | M cell means and sample SDs | D trials |
|---|---|---|---|---|
| Original | Exits | Main | Cells | Trace |
| Patched | Exits | Main | Cells | Trace |

## Changed verdicts and baseline

- T8. With Doctor and Pharmacist both lossy, patched mean completions rose from 885 at 1% to 910.6 at 5%. The five 1% counts were 976, 981, 849, 781 and 838. One patched control without recovery completed 964 of 1,000 despite no configured loss. Its pooled control mean was 997.6 against 1,000 original.
- The cell summaries compare completion fractions without recovery to the product of the three delivery probabilities. The maximum absolute differences were 1.65 percentage points original and 9.51 patched. Packet batching and process timing may affect that comparison (inference).
- T17. For Doctor-only loss, the retry rate fell more than checkpoint in the original. The order reversed in the patched tree.

## Possible patch effects (inference)

Letters combine in the table. T8 and T17 changed verdict. The runs used native randomness and live timing. No individual patch effect was isolated. See the Round 9 record and [frozen map](../TARGETS.md).

- All rows depend on 270-1 through 270-4 (message history), 270-6 (results available) and 270-10 (addresses).
- **A** adds 270-13 for policy construction and recovery. **B** adds 270-5 for stopping without recovery. **C** adds 270-7 for the raw Patient timer. Spearmint replaces that timer for rates. T19 requires the timeout branch itself.
- 270-8 and 270-11 concern tests and dependencies, 270-9 TeX and 270-12 memory reporting. No direct traffic change expected.
