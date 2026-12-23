# P-GOV-193 · Polarization · Step C

> [Study index](../../../README.md) · [193 sources](../../../README.md#p-gov-193) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**The patched run completed 888 of 4,992 posts.** It started post 889 and hit the 2 GB memory limit. Linux killed Python about 14 minutes 50 seconds after the isolated run began. The trace records a finished count after each post. The system and kernel records identify the same process group and confirm the memory kill. The launcher exited 143. The three-hour timer had time left.

The first required seed and condition failed. Following the [frozen stop rule](../TARGETS.md), we stopped the sequence there. None of 40 full runs completed. No final CSV was produced. All 115 reduced observations are still from [Step B](../RESULTS.md). No partial history was scored. A dash means no measurement.

| Tree | MATCH | MISS | BLOCKED | REDUCED | Total |
|---|---:|---:|---:|---:|---:|
| Original | 29 | 4 | 217 | 0 | 250 |
| Patched | 29 | 4 | 102 | 115 | 250 |

## Commands and scale

Under the followup1 waiver, the launcher ran offline without a separate network namespace. The Python guard blocked network operations. One tree at a time, original then patched, from rerun/work with fresh scratch copies. The inner limit was 10,800 seconds per command. See original exits and patched exits. Memory counters shown before the seed line cover the input and native checks only.

_Local command block omitted. The recorded conditions and results follow the source report._

| Run | Command using Round 9 Python | Actual progress |
|---|---|---|
| I | `timeout -k 5 10800 "$py" - < "$W/../../work/inputs.py"` | Original and patched exited 0. Both reproduced all 33 input checks. |
| E | `timeout -k 5 10800 "$py" drive.py Exp1_SE native 0 5000` | Original and patched exited 1 before any posts. |
| T | `timeout -k 5 10800 "$py" drive.py Exp2_TOL native 0 5000` | Original and patched exited 1 before any posts. |
| E patched full | `timeout -k 5 10800 "$py" drive.py Exp1_SE 1 0 5000` | Seed 1, unrestricted exposure, 888 complete. Step B printed 426 at its 30-minute limit. |

The prescribed driver omits unused display imports for isolated exposure. The scratch copy also printed the post number and number of shared posts after each completed iteration. The full sequence specifies seeds 1–5 then 11–15, indices 0/3/2/1 for none, low, medium and high exposure. Each run uses 4,039 agents, medium tolerance and 50 steps per ordered post. The pool is eight short of literal 5,000. Both trees lack the tolerance post file. T + E requires both experiments.

## Coverage and remaining blockers

- **I**. Both input calculations matched Step B byte for byte apart from timing. T22–29 use attributes averaged by ID across ten populations. T194–218 use the graph, full post pool and those populations. T204 and T208 missed the two reported standard deviations. T211 missed the sign of mean political inclination. T218 missed agent opinion balance. Individual inclinations ranged from −0.426421 to 0.584864 even though the averaged extrema matched.
- **E and T**. All four native calls stopped at the missing IPython import in Visualization.py. Without the display imports, Step B’s original graph loader failed on `../../data/facebook_combined.txt`. No substitution for the missing `posts_1.csv` was made. The 98 tolerance-only and four mixed targets remain blocked in both trees.
- **R64**. Step B ran `timeout -k 5 1800 "$py" drive.py Exp1_SE "$k" "$i" 64` on patched code. All 40 primary and 20 extra calls exited 0. Same agents, steps and primary settings as E. The 1–10 sensitivity is separate. The primary values cover only 64 posts. True and False refer to that prefix.
- T10–21 average the last state shares over ten runs with 4,039 agents each. T54–85 classify after averaging by ID. T122–157 use two 64-post series and divide the rank statistic by 127 for the effect. T176–193 use 4,039 matched IDs. Other readings include pooled state counts, classification order and boundary choices. Pooled counts omit one origin per post, 640 per condition.

## Possible patch effects (inference)

Codes refer to Round 9. The runs did not isolate any individual patch. No patch changes the fixed input rows.

- **S** covers all simulations. 193-1 affects graph loading and agent IDs. 193-4, 6, 7, 8, 10, 16 and 17 can affect feedback, receipt, author selection, seeds or run coverage. 193-11 affects satisfaction and overlaps 193-4. 193-9 and 18 affect compatibility and saving. Step B reversals lost results for 193-1, 9, 10 and 18. Graph order differed from IDs at 3,683 positions. This may change agent placement (inference).
- **T** adds 193-2 for tolerance constructors. **P** adds 193-13 for tolerance polarization. **H** adds 193-14 for homophily. **K** flags the unresolved source of Table 4 metrics under 193-15. Rank tests are reconstructed.
- 193-3, 5 and 12 were withdrawn. No numerical change can be assigned to an individual patch here.

## Frozen targets

Run codes give the commands and scale above. E / R64 means original exposure blocked and patched exposure observed only at reduced scale in Step B.

| ID | Measure | Paper | Original | Patched | Original decision | Patched decision | Run | Patch codes |
|---|---|---|---|---|---|---|---|---|
| T1 | Tolerance low · non-receiver | 60.12% | — | — | BLOCKED | BLOCKED | T | S T |
| T2 | Tolerance low · spreader | 14.49% | — | — | BLOCKED | BLOCKED | T | S T |
| T3 | Tolerance low · disinterested | 25.39% | — | — | BLOCKED | BLOCKED | T | S T |
| T4 | Tolerance medium · non-receiver | 53.95% | — | — | BLOCKED | BLOCKED | T | S T |
| T5 | Tolerance medium · spreader | 17.30% | — | — | BLOCKED | BLOCKED | T | S T |
| T6 | Tolerance medium · disinterested | 28.75% | — | — | BLOCKED | BLOCKED | T | S T |
| T7 | Tolerance high · non-receiver | 62.99% | — | — | BLOCKED | BLOCKED | T | S T |
| T8 | Tolerance high · spreader | 13.36% | — | — | BLOCKED | BLOCKED | T | S T |
| T9 | Tolerance high · disinterested | 23.65% | — | — | BLOCKED | BLOCKED | T | S T |
| T10 | Exposure none · non-receiver | 54.76% | — | 73.54543204% | BLOCKED | REDUCED | E / R64 | S |
| T11 | Exposure none · spreader | 16.88% | — | 12.02525378% | BLOCKED | REDUCED | E / R64 | S |
| T12 | Exposure none · disinterested | 28.36% | — | 14.40455558% | BLOCKED | REDUCED | E / R64 | S |
| T13 | Exposure low · non-receiver | 55.44% | — | 64.94924486% | BLOCKED | REDUCED | E / R64 | S |
| T14 | Exposure low · spreader | 16.48% | — | 14.60757613% | BLOCKED | REDUCED | E / R64 | S |
| T15 | Exposure low · disinterested | 28.08% | — | 20.4184204% | BLOCKED | REDUCED | E / R64 | S |
| T16 | Exposure medium · non-receiver | 58.90% | — | 79.39093835% | BLOCKED | REDUCED | E / R64 | S |
| T17 | Exposure medium · spreader | 13.80% | — | 8.920524882% | BLOCKED | REDUCED | E / R64 | S |
| T18 | Exposure medium · disinterested | 27.30% | — | 11.66377816% | BLOCKED | REDUCED | E / R64 | S |
| T19 | Exposure high · non-receiver | 82.63% | — | 83.8351077% | BLOCKED | REDUCED | E / R64 | S |
| T20 | Exposure high · spreader | 4.97% | — | 6.98687794% | BLOCKED | REDUCED | E / R64 | S |
| T21 | Exposure high · disinterested | 12.40% | — | 9.153255756% | BLOCKED | REDUCED | E / R64 | S |
| T22 | Initial · negative | 0.00% | 0% | 0% | MATCH | MATCH | I | — |
| T23 | Initial · zero | 100.0% | 100% | 100% | MATCH | MATCH | I | — |
| T24 | Initial · positive | 0.00% | 0% | 0% | MATCH | MATCH | I | — |
| T25 | Initial · activity low | 1.56% | 1.559792% | 1.559792% | MATCH | MATCH | I | — |
| T26 | Initial · activity medium | 64.82% | 64.818024% | 64.818024% | MATCH | MATCH | I | — |
| T27 | Initial · activity high | 33.62% | 33.622184% | 33.622184% | MATCH | MATCH | I | — |
| T28 | Initial · polarity low | 99.33% | 99.331518% | 99.331518% | MATCH | MATCH | I | — |
| T29 | Initial · polarity high | 0.67% | 0.668482% | 0.668482% | MATCH | MATCH | I | — |
| T30 | Tolerance low · negative | 52.09% | — | — | BLOCKED | BLOCKED | T | S T |
| T31 | Tolerance low · zero | 23.79% | — | — | BLOCKED | BLOCKED | T | S T |
| T32 | Tolerance low · positive | 24.11% | — | — | BLOCKED | BLOCKED | T | S T |
| T33 | Tolerance low · activity low | 4.51% | — | — | BLOCKED | BLOCKED | T | S T |
| T34 | Tolerance low · activity medium | 64.79% | — | — | BLOCKED | BLOCKED | T | S T |
| T35 | Tolerance low · activity high | 30.70% | — | — | BLOCKED | BLOCKED | T | S T |
| T36 | Tolerance low · polarity low | 97.50% | — | — | BLOCKED | BLOCKED | T | S T |
| T37 | Tolerance low · polarity high | 2.50% | — | — | BLOCKED | BLOCKED | T | S T |
| T38 | Tolerance medium · negative | 51.92% | — | — | BLOCKED | BLOCKED | T | S T |
| T39 | Tolerance medium · zero | 22.26% | — | — | BLOCKED | BLOCKED | T | S T |
| T40 | Tolerance medium · positive | 25.82% | — | — | BLOCKED | BLOCKED | T | S T |
| T41 | Tolerance medium · activity low | 4.51% | — | — | BLOCKED | BLOCKED | T | S T |
| T42 | Tolerance medium · activity medium | 64.52% | — | — | BLOCKED | BLOCKED | T | S T |
| T43 | Tolerance medium · activity high | 30.97% | — | — | BLOCKED | BLOCKED | T | S T |
| T44 | Tolerance medium · polarity low | 98.19% | — | — | BLOCKED | BLOCKED | T | S T |
| T45 | Tolerance medium · polarity high | 1.81% | — | — | BLOCKED | BLOCKED | T | S T |
| T46 | Tolerance high · negative | 50.11% | — | — | BLOCKED | BLOCKED | T | S T |
| T47 | Tolerance high · zero | 23.42% | — | — | BLOCKED | BLOCKED | T | S T |
| T48 | Tolerance high · positive | 26.47% | — | — | BLOCKED | BLOCKED | T | S T |
| T49 | Tolerance high · activity low | 4.33% | — | — | BLOCKED | BLOCKED | T | S T |
| T50 | Tolerance high · activity medium | 65.39% | — | — | BLOCKED | BLOCKED | T | S T |
| T51 | Tolerance high · activity high | 30.28% | — | — | BLOCKED | BLOCKED | T | S T |
| T52 | Tolerance high · polarity low | 98.54% | — | — | BLOCKED | BLOCKED | T | S T |
| T53 | Tolerance high · polarity high | 1.46% | — | — | BLOCKED | BLOCKED | T | S T |
| T54 | Exposure none · negative | 51.74% | — | 42.31245358% | BLOCKED | REDUCED | E / R64 | S |
| T55 | Exposure none · zero | 23.25% | — | 10.79475118% | BLOCKED | REDUCED | E / R64 | S |
| T56 | Exposure none · positive | 24.01% | — | 46.89279525% | BLOCKED | REDUCED | E / R64 | S |
| T57 | Exposure none · activity low | 4.48% | — | 50.06189651% | BLOCKED | REDUCED | E / R64 | S |
| T58 | Exposure none · activity medium | 64.82% | — | 41.04976479% | BLOCKED | REDUCED | E / R64 | S |
| T59 | Exposure none · activity high | 30.70% | — | 8.888338698% | BLOCKED | REDUCED | E / R64 | S |
| T60 | Exposure none · polarity low | 98.69% | — | 99.3315177% | BLOCKED | REDUCED | E / R64 | S |
| T61 | Exposure none · polarity high | 1.31% | — | 0.6684822976% | BLOCKED | REDUCED | E / R64 | S |
| T62 | Exposure low · negative | 51.40% | — | 46.91755385% | BLOCKED | REDUCED | E / R64 | S |
| T63 | Exposure low · zero | 22.93% | — | 10.42337212% | BLOCKED | REDUCED | E / R64 | S |
| T64 | Exposure low · positive | 25.67% | — | 42.65907403% | BLOCKED | REDUCED | E / R64 | S |
| T65 | Exposure low · activity low | 5.08% | — | 51.77024016% | BLOCKED | REDUCED | E / R64 | S |
| T66 | Exposure low · activity medium | 64.62% | — | 39.41569695% | BLOCKED | REDUCED | E / R64 | S |
| T67 | Exposure low · activity high | 30.30% | — | 8.814062887% | BLOCKED | REDUCED | E / R64 | S |
| T68 | Exposure low · polarity low | 98.69% | — | 99.40579351% | BLOCKED | REDUCED | E / R64 | S |
| T69 | Exposure low · polarity high | 1.31% | — | 0.5942064868% | BLOCKED | REDUCED | E / R64 | S |
| T70 | Exposure medium · negative | 45.26% | — | 46.34810597% | BLOCKED | REDUCED | E / R64 | S |
| T71 | Exposure medium · zero | 26.64% | — | 8.987373112% | BLOCKED | REDUCED | E / R64 | S |
| T72 | Exposure medium · positive | 28.10% | — | 44.66452092% | BLOCKED | REDUCED | E / R64 | S |
| T73 | Exposure medium · activity low | 7.30% | — | 52.21589502% | BLOCKED | REDUCED | E / R64 | S |
| T74 | Exposure medium · activity medium | 64.42% | — | 39.48997277% | BLOCKED | REDUCED | E / R64 | S |
| T75 | Exposure medium · activity high | 28.28% | — | 8.294132211% | BLOCKED | REDUCED | E / R64 | S |
| T76 | Exposure medium · polarity low | 97.03% | — | 99.38103491% | BLOCKED | REDUCED | E / R64 | S |
| T77 | Exposure medium · polarity high | 2.97% | — | 0.6189650904% | BLOCKED | REDUCED | E / R64 | S |
| T78 | Exposure high · negative | 23.75% | — | 46.19955435% | BLOCKED | REDUCED | E / R64 | S |
| T79 | Exposure high · zero | 53.97% | — | 4.407031443% | BLOCKED | REDUCED | E / R64 | S |
| T80 | Exposure high · positive | 22.28% | — | 49.39341421% | BLOCKED | REDUCED | E / R64 | S |
| T81 | Exposure high · activity low | 4.35% | — | 54.07279029% | BLOCKED | REDUCED | E / R64 | S |
| T82 | Exposure high · activity medium | 63.98% | — | 39.53948997% | BLOCKED | REDUCED | E / R64 | S |
| T83 | Exposure high · activity high | 31.67% | — | 6.387719733% | BLOCKED | REDUCED | E / R64 | S |
| T84 | Exposure high · polarity low | 96.73% | — | 99.3067591% | BLOCKED | REDUCED | E / R64 | S |
| T85 | Exposure high · polarity high | 3.27% | — | 0.6932409012% | BLOCKED | REDUCED | E / R64 | S |
| T86 | Tolerance L/M · polarization · H | 2784.62 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T87 | Tolerance L/M · polarization · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T88 | Tolerance L/M · polarization · ε² | 0.27 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T89 | Tolerance M/H · polarization · H | 2852.45 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T90 | Tolerance M/H · polarization · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T91 | Tolerance M/H · polarization · ε² | 0.28 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T92 | Tolerance H/L · polarization · H | 4178.42 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T93 | Tolerance H/L · polarization · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T94 | Tolerance H/L · polarization · ε² | 0.42 | — | — | BLOCKED | BLOCKED | T | S T P K |
| T95 | Tolerance L/M · homophily · H | 1894.71 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T96 | Tolerance L/M · homophily · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T97 | Tolerance L/M · homophily · ε² | 0.19 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T98 | Tolerance M/H · homophily · H | 15.27 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T99 | Tolerance M/H · homophily · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T100 | Tolerance M/H · homophily · ε² | 0.00 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T101 | Tolerance H/L · homophily · H | 2353.32 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T102 | Tolerance H/L · homophily · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T103 | Tolerance H/L · homophily · ε² | 0.24 | — | — | BLOCKED | BLOCKED | T | S T H K |
| T104 | Tolerance L/M · polarity · H | 67.88 | — | — | BLOCKED | BLOCKED | T | S T K |
| T105 | Tolerance L/M · polarity · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T106 | Tolerance L/M · polarity · ε² | 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T107 | Tolerance M/H · polarity · H | 1516.77 | — | — | BLOCKED | BLOCKED | T | S T K |
| T108 | Tolerance M/H · polarity · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T109 | Tolerance M/H · polarity · ε² | 0.15 | — | — | BLOCKED | BLOCKED | T | S T K |
| T110 | Tolerance H/L · polarity · H | 1981.18 | — | — | BLOCKED | BLOCKED | T | S T K |
| T111 | Tolerance H/L · polarity · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T112 | Tolerance H/L · polarity · ε² | 0.20 | — | — | BLOCKED | BLOCKED | T | S T K |
| T113 | Tolerance L/M · satisfaction · H | 1111.50 | — | — | BLOCKED | BLOCKED | T | S T K |
| T114 | Tolerance L/M · satisfaction · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T115 | Tolerance L/M · satisfaction · ε² | 0.11 | — | — | BLOCKED | BLOCKED | T | S T K |
| T116 | Tolerance M/H · satisfaction · H | 10.60 | — | — | BLOCKED | BLOCKED | T | S T K |
| T117 | Tolerance M/H · satisfaction · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T118 | Tolerance M/H · satisfaction · ε² | 0.00 | — | — | BLOCKED | BLOCKED | T | S T K |
| T119 | Tolerance H/L · satisfaction · H | 1075.30 | — | — | BLOCKED | BLOCKED | T | S T K |
| T120 | Tolerance H/L · satisfaction · p | < 0.01 | — | — | BLOCKED | BLOCKED | T | S T K |
| T121 | Tolerance H/L · satisfaction · ε² | 0.11 | — | — | BLOCKED | BLOCKED | T | S T K |
| T122 | Exposure N/L · polarization · H | 1336.62 | — | 6.140988372 | BLOCKED | REDUCED | E / R64 | S K |
| T123 | Exposure N/L · polarization · p | < 0.01 | — | 0.01320834656 | BLOCKED | REDUCED | E / R64 | S K |
| T124 | Exposure N/L · polarization · ε² | 0.13 | — | 0.04835423915 | BLOCKED | REDUCED | E / R64 | S K |
| T125 | Exposure N/M · polarization · H | 2918.22 | — | 36.63017805 | BLOCKED | REDUCED | E / R64 | S K |
| T126 | Exposure N/M · polarization · p | < 0.01 | — | 1.428037445e-09 | BLOCKED | REDUCED | E / R64 | S K |
| T127 | Exposure N/M · polarization · ε² | 0.29 | — | 0.2884265988 | BLOCKED | REDUCED | E / R64 | S K |
| T128 | Exposure N/H · polarization · H | 4317.15 | — | 8.64573492 | BLOCKED | REDUCED | E / R64 | S K |
| T129 | Exposure N/H · polarization · p | < 0.01 | — | 0.003278278747 | BLOCKED | REDUCED | E / R64 | S K |
| T130 | Exposure N/H · polarization · ε² | 0.43 | — | 0.06807665291 | BLOCKED | REDUCED | E / R64 | S K |
| T131 | Exposure N/L · homophily · H | 5038.38 | — | 20.7128956 | BLOCKED | REDUCED | E / R64 | S H K |
| T132 | Exposure N/L · homophily · p | = 0.04 | — | 5.335546334e-06 | BLOCKED | REDUCED | E / R64 | S H K |
| T133 | Exposure N/L · homophily · ε² | 0.50 | — | 0.1630936661 | BLOCKED | REDUCED | E / R64 | S H K |
| T134 | Exposure N/M · homophily · H | 7316.85 | — | 0.3720940879 | BLOCKED | REDUCED | E / R64 | S H K |
| T135 | Exposure N/M · homophily · p | < 0.01 | — | 0.5418650177 | BLOCKED | REDUCED | E / R64 | S H K |
| T136 | Exposure N/M · homophily · ε² | 0.73 | — | 0.002929874708 | BLOCKED | REDUCED | E / R64 | S H K |
| T137 | Exposure N/H · homophily · H | 7485.42 | — | 7.378766788 | BLOCKED | REDUCED | E / R64 | S H K |
| T138 | Exposure N/H · homophily · p | < 0.01 | — | 0.006599841046 | BLOCKED | REDUCED | E / R64 | S H K |
| T139 | Exposure N/H · homophily · ε² | 0.75 | — | 0.05810052589 | BLOCKED | REDUCED | E / R64 | S H K |
| T140 | Exposure N/L · polarity · H | 4.00 | — | 63.37632219 | BLOCKED | REDUCED | E / R64 | S K |
| T141 | Exposure N/L · polarity · p | < 0.01 | — | 1.707582764e-15 | BLOCKED | REDUCED | E / R64 | S K |
| T142 | Exposure N/L · polarity · ε² | 0.00 | — | 0.499026159 | BLOCKED | REDUCED | E / R64 | S K |
| T143 | Exposure N/M · polarity · H | 1813.12 | — | 40.35460765 | BLOCKED | REDUCED | E / R64 | S K |
| T144 | Exposure N/M · polarity · p | < 0.01 | — | 2.118053274e-10 | BLOCKED | REDUCED | E / R64 | S K |
| T145 | Exposure N/M · polarity · ε² | 0.18 | — | 0.3177528161 | BLOCKED | REDUCED | E / R64 | S K |
| T146 | Exposure N/H · polarity · H | 6349.25 | — | 16.33153553 | BLOCKED | REDUCED | E / R64 | S K |
| T147 | Exposure N/H · polarity · p | < 0.01 | — | 5.317169932e-05 | BLOCKED | REDUCED | E / R64 | S K |
| T148 | Exposure N/H · polarity · ε² | 0.63 | — | 0.128594768 | BLOCKED | REDUCED | E / R64 | S K |
| T149 | Exposure N/L · satisfaction · H | 2927.38 | — | 32.921875 | BLOCKED | REDUCED | E / R64 | S K |
| T150 | Exposure N/L · satisfaction · p | < 0.01 | — | 9.593766451e-09 | BLOCKED | REDUCED | E / R64 | S K |
| T151 | Exposure N/L · satisfaction · ε² | 0.29 | — | 0.2592273622 | BLOCKED | REDUCED | E / R64 | S K |
| T152 | Exposure N/M · satisfaction · H | 1232.89 | — | 36.45732649 | BLOCKED | REDUCED | E / R64 | S K |
| T153 | Exposure N/M · satisfaction · p | < 0.01 | — | 1.560454731e-09 | BLOCKED | REDUCED | E / R64 | S K |
| T154 | Exposure N/M · satisfaction · ε² | 0.12 | — | 0.2870655629 | BLOCKED | REDUCED | E / R64 | S K |
| T155 | Exposure N/H · satisfaction · H | 4286.36 | — | 39.63120004 | BLOCKED | REDUCED | E / R64 | S K |
| T156 | Exposure N/H · satisfaction · p | < 0.01 | — | 3.067433959e-10 | BLOCKED | REDUCED | E / R64 | S K |
| T157 | Exposure N/H · satisfaction · ε² | 0.42 | — | 0.3120566932 | BLOCKED | REDUCED | E / R64 | S K |
| T158 | Tolerance L/M · paired t · statistic | 1.35 | — | — | BLOCKED | BLOCKED | T | S T |
| T159 | Tolerance L/M · paired t · p | = 0.18 | — | — | BLOCKED | BLOCKED | T | S T |
| T160 | Tolerance L/M · paired t · d | 0.02 | — | — | BLOCKED | BLOCKED | T | S T |
| T161 | Tolerance M/H · paired t · statistic | 0.72 | — | — | BLOCKED | BLOCKED | T | S T |
| T162 | Tolerance M/H · paired t · p | = 0.47 | — | — | BLOCKED | BLOCKED | T | S T |
| T163 | Tolerance M/H · paired t · d | 0.01 | — | — | BLOCKED | BLOCKED | T | S T |
| T164 | Tolerance H/L · paired t · statistic | 2.06 | — | — | BLOCKED | BLOCKED | T | S T |
| T165 | Tolerance H/L · paired t · p | = 0.04 | — | — | BLOCKED | BLOCKED | T | S T |
| T166 | Tolerance H/L · paired t · d | 0.03 | — | — | BLOCKED | BLOCKED | T | S T |
| T167 | Tolerance L/M · ANOVA · statistic | 1.08 | — | — | BLOCKED | BLOCKED | T | S T |
| T168 | Tolerance L/M · ANOVA · p | = 0.30 | — | — | BLOCKED | BLOCKED | T | S T |
| T169 | Tolerance L/M · ANOVA · d | 0.02 | — | — | BLOCKED | BLOCKED | T | S T |
| T170 | Tolerance M/H · ANOVA · statistic | 0.26 | — | — | BLOCKED | BLOCKED | T | S T |
| T171 | Tolerance M/H · ANOVA · p | = 0.61 | — | — | BLOCKED | BLOCKED | T | S T |
| T172 | Tolerance M/H · ANOVA · d | 0.01 | — | — | BLOCKED | BLOCKED | T | S T |
| T173 | Tolerance H/L · ANOVA · statistic | 2.41 | — | — | BLOCKED | BLOCKED | T | S T |
| T174 | Tolerance H/L · ANOVA · p | = 0.12 | — | — | BLOCKED | BLOCKED | T | S T |
| T175 | Tolerance H/L · ANOVA · d | 0.03 | — | — | BLOCKED | BLOCKED | T | S T |
| T176 | Exposure N/L · paired t · statistic | 1.03 | — | 6.835241046 | BLOCKED | REDUCED | E / R64 | S |
| T177 | Exposure N/L · paired t · p | = 0.30 | — | 9.415160605e-12 | BLOCKED | REDUCED | E / R64 | S |
| T178 | Exposure N/L · paired t · d | 0.02 | — | 0.02304941576 | BLOCKED | REDUCED | E / R64 | S |
| T179 | Exposure N/M · paired t · statistic | 10.20 | — | 4.185474367 | BLOCKED | REDUCED | E / R64 | S |
| T180 | Exposure N/M · paired t · p | < 0.01 | — | 2.906299985e-05 | BLOCKED | REDUCED | E / R64 | S |
| T181 | Exposure N/M · paired t · d | 0.17 | — | 0.01612205071 | BLOCKED | REDUCED | E / R64 | S |
| T182 | Exposure N/H · paired t · statistic | 3.99 | — | 1.261765957 | BLOCKED | REDUCED | E / R64 | S |
| T183 | Exposure N/H · paired t · p | < 0.01 | — | 0.2071058936 | BLOCKED | REDUCED | E / R64 | S |
| T184 | Exposure N/H · paired t · d | 0.07 | — | 0.005077031615 | BLOCKED | REDUCED | E / R64 | S |
| T185 | Exposure N/L · ANOVA · statistic | 0.56 | — | 1.072911007 | BLOCKED | REDUCED | E / R64 | S |
| T186 | Exposure N/L · ANOVA · p | = 0.45 | — | 0.3003198564 | BLOCKED | REDUCED | E / R64 | S |
| T187 | Exposure N/L · ANOVA · d | 0.02 | — | 0.02304941576 | BLOCKED | REDUCED | E / R64 | S |
| T188 | Exposure N/M · ANOVA · statistic | 57.66 | — | 0.5249094881 | BLOCKED | REDUCED | E / R64 | S |
| T189 | Exposure N/M · ANOVA · p | < 0.01 | — | 0.4687759028 | BLOCKED | REDUCED | E / R64 | S |
| T190 | Exposure N/M · ANOVA · d | 0.17 | — | 0.01612205071 | BLOCKED | REDUCED | E / R64 | S |
| T191 | Exposure N/H · ANOVA · statistic | 9.48 | — | 0.05205513691 | BLOCKED | REDUCED | E / R64 | S |
| T192 | Exposure N/H · ANOVA · p | < 0.01 | — | 0.8195307823 | BLOCKED | REDUCED | E / R64 | S |
| T193 | Exposure N/H · ANOVA · d | 0.07 | — | 0.005077031615 | BLOCKED | REDUCED | E / R64 | S |
| T194 | Agents | 4,039 | 4039 | 4039 | MATCH | MATCH | I | — |
| T195 | Edges | 88,234 | 88234 | 88234 | MATCH | MATCH | I | — |
| T196 | Mean clustering | 0.61 | 0.6055467186 | 0.6055467186 | MATCH | MATCH | I | — |
| T197 | Issues | 6 | 6 | 6 | MATCH | MATCH | I | — |
| T198 | Posts in pool | ≈5,000 | 4992 | 4992 | MATCH | MATCH | I | — |
| T199 | Post stance mean | 0.00 | −1.07e−18 | −1.07e−18 | MATCH | MATCH | I | — |
| T200 | Post stance SD | 0.52 | 0.5232945 | 0.5232945 | MATCH | MATCH | I | — |
| T201 | Post stance minimum | −1 | -1 | -1 | MATCH | MATCH | I | — |
| T202 | Post stance maximum | 1 | 1 | 1 | MATCH | MATCH | I | — |
| T203 | Sharing preference mean | 0.5 | 0.500566 | 0.500566 | MATCH | MATCH | I | — |
| T204 | Sharing preference SD | 0.14 | 0.134985 | 0.134985 | MISS | MISS | I | — |
| T205 | Sharing preference minimum | 0 | 0 | 0 | MATCH | MATCH | I | — |
| T206 | Sharing preference maximum | 1 | 1 | 1 | MATCH | MATCH | I | — |
| T207 | Activity mean | 0.874 | 0.874365 | 0.874365 | MATCH | MATCH | I | — |
| T208 | Activity SD | 0.17 | 0.161636 | 0.161636 | MISS | MISS | I | — |
| T209 | Activity minimum | 0 | 0 | 0 | MATCH | MATCH | I | — |
| T210 | Activity maximum | 1 | 1 | 1 | MATCH | MATCH | I | — |
| T211 | POV mean | 0.01 | -0.005541 | -0.005541 | MISS | MISS | I | — |
| T212 | POV SD | 0.11 | 0.113946 | 0.113946 | MATCH | MATCH | I | — |
| T213 | POV minimum | −0.40 | -0.401676 | -0.401676 | MATCH | MATCH | I | — |
| T214 | POV maximum | 0.44 | 0.443794 | 0.443794 | MATCH | MATCH | I | — |
| T215 | Activity excess kurtosis | 1.54 | 1.537928351 | 1.537928351 | MATCH | MATCH | I | — |
| T216 | Issue balance | “equal number of posts for each issue” | 832 each | 832 each | MATCH | MATCH | I | — |
| T217 | Post signs | “equal support and opposition for each issue” | 415 each sign per issue | 415 each sign per issue | MATCH | MATCH | I | — |
| T218 | Agent signs | “equal support and opposition for each issue” | +36, −1878, −2368, +506, −164, −100 | +36, −1878, −2368, +506, −164, −100 | MISS | MISS | I | — |
| T219 | Tolerance polarization growth | “polarization grows slower” | — | — | BLOCKED | BLOCKED | T | S T P |
| T220 | Tolerance polarization path | “polarization is constantly lower” | — | — | BLOCKED | BLOCKED | T | S T P |
| T221 | Tolerance homophily growth | “Homophily grows faster” | — | — | BLOCKED | BLOCKED | T | S T H |
| T222 | Tolerance final homophily | “end up with higher homophily” | — | — | BLOCKED | BLOCKED | T | S T H |
| T223 | Tolerance satisfaction path | “constantly higher” | — | — | BLOCKED | BLOCKED | T | S T |
| T224 | Tolerance reach | “highest when tolerance is Medium” | — | — | BLOCKED | BLOCKED | T | S T |
| T225 | Tolerance disinterest | “highest when tolerance is High” | — | — | BLOCKED | BLOCKED | T | S T |
| T226 | Tolerance positive satisfaction | “highest when tolerance in users is High” | — | — | BLOCKED | BLOCKED | T | S T |
| T227 | Tolerance activity range | “User activity shows minor variation” | — | — | BLOCKED | BLOCKED | T | S T |
| T228 | Tolerance high polarity | “highest increase in highly polarized agents” | — | — | BLOCKED | BLOCKED | T | S T |
| T229 | Exposure polarization path | “constantly higher for higher levels of selective exposure” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T230 | Exposure final homophily | “Homophily is the highest when selective exposure is High” | — | True | BLOCKED | REDUCED | E / R64 | S H |
| T231 | Exposure final satisfaction | “User satisfaction is the highest” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T232 | Exposure reach | “lowest proportion of receiver agents” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T233 | Exposure positive satisfaction | “highest number of positively satisfied users” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T234 | Exposure negative satisfaction | “highest number of negatively satisfied users” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T235 | Exposure activity decline | “most decline when selective exposure is Medium” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T236 | Exposure high polarity | “highest number of highly polarized” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T237 | Tolerance final polarity | “less network polarity” | — | — | BLOCKED | BLOCKED | T | S T |
| T238 | Exposure satisfaction order | “higher for higher levels of selective exposure” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T239 | Exposure zero satisfaction | “highest when selective exposure is High” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T240 | Exposure disinterest | “number of disinterested is the lowest” | — | True | BLOCKED | REDUCED | E / R64 | S |
| T241 | Exposure spreaders | “low number of spreaders” | — | True | BLOCKED | REDUCED | E / R64 | S |
| T242 | Exposure homophily effect order | “highest when selective exposure is High, followed by Medium, and then Low” | — | False | BLOCKED | REDUCED | E / R64 | S H K |
| T243 | Table 4 significance | “null hypothesis can be rejected” | — | — | BLOCKED | BLOCKED | T + E | S T P H K |
| T244 | Table 5 magnitude | “either small or very small” | — | — | BLOCKED | BLOCKED | T + E | S T |
| T245 | Very strong effects | “very strong” | — | False | BLOCKED | REDUCED | E / R64 | S H K |
| T246 | Strong effects | “is strong” | — | — | BLOCKED | BLOCKED | T + E | S T P H K |
| T247 | Relatively strong effects | “relatively strong” | — | — | BLOCKED | BLOCKED | T + E | S T P H K |
| T248 | Lower exposure levels | “minor variations” | — | False | BLOCKED | REDUCED | E / R64 | S H |
| T249 | Exposure final polarization | “highest polarization” | — | False | BLOCKED | REDUCED | E / R64 | S |
| T250 | Exposure other levels / H negative share | ≈ 2× | — | 0.9782065023 | BLOCKED | REDUCED | E / R64 | S |
