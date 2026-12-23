# Round 10, step B: six no-model units against their papers, 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

By Codex (gpt-6.3-astra, effort high). Targets frozen at the commit that added the TARGETS.md files. Verified against the [Step A register](TARGETS-SUMMARY.md) at `b227b2eb6d54a46c5ccade46722e0b08029bf221`.

## Result

Counts are **MATCH / MISS / BLOCKED / REDUCED**. Each link gives the observations, commands, exits and decisions.

| Unit | Targets | Original | Patched |
|---|---:|---|---|
| [P-GOV-354](P-GOV-354/RESULTS.md) | 15 | 15 / 0 / 0 / 0 | 15 / 0 / 0 / 0 |
| [P-GOV-372](P-GOV-372/RESULTS.md) | 91 | 91 / 0 / 0 / 0 | 91 / 0 / 0 / 0 |
| [P-GOV-044](P-GOV-044/RESULTS.md) | 204 | 140 / 64 / 0 / 0 | 54 / 150 / 0 / 0 |
| [P-GOV-324](P-GOV-324/RESULTS.md) | 41 | 22 / 0 / 19 / 0 | 22 / 0 / 19 / 0 |
| [P-GOV-270](P-GOV-270/RESULTS.md) | 19 | 0 / 0 / 19 / 0 | 0 / 0 / 19 / 0 |
| [P-GOV-193](P-GOV-193/RESULTS.md) | 250 | 29 / 4 / 217 / 0 | 29 / 4 / 102 / 115 |

## What matched, what did not, in plain words

- **354.** Both counted 7,173 flagged posts out of 39,026. Enforcement rose from 3.51% to 5.30% of replies. Original failed on a later plot after all 15 measurements.
- **372.** Both matched all 91 targets. In fragmented parliaments, passage rose from 0.05% under obstruction to 46.43% under personal voting. The four institutions ranked as predicted at all nine nonzero discipline levels.
- **044.** Original matched every dispersion and attack cell. All 58 strength cells missed under the frozen total-strength rule. Maximum deaths were five original and eleven patched, above the paper’s two. Original deliberately exited 1 after completing all 1,600 runs.
- **324.** The isolated analyses matched 22 targets, including 18,264 newcomer comments and estimated gains of 70% in participation and 48% in removals. Neither full R script completed. Independent logistic and permutation checks are separate.
- **270.** Neither tree reached its first trial.
- **193.** All eight initial percentages matched. The spread of sharing preferences and activity, mean political inclination and balance of agent opinions missed.

### Separate reading for P-GOV-044

| Comparison | Original | Patched |
|---|---:|---:|
| Native printed integers equal to paper cells | 174/174 | 1/174 |

The program prints per-agent strength. (inference) The exact agreement points to a difference in how strength was summarized. The frozen decisions stand.

## Where the patched code differs from the original

- **044.** Patch 044-1 corrected attack cost from 1 to 4 per participant. Patch 044-4 corrected eating gain from 19 to 20. Patched was closer on both. Original was closer on 139 of 174 simulation values, patched on 35. No single reversal restored any original numerical simulation value.
- Removing 044-1 restored the original answers to T180, T183, T185, T188 and T194. Original was closer except on T188. Removing 044-7 also restored T194. No single reversal explained T195, T197 or T198. See all reversals.
- **193.** Reversing 193-1, 9, 10 or 18 separately prevented a complete reduced result through graph loading, data processing, a skipped case or saving. No original trajectory was available to judge closeness. No other unit showed a difference on jointly scored targets.

## Blocked and reduced

- **324** needs the missing R packages, corrected original data paths and all 13 tests for adjusted probabilities.
- **270** needs private loopback UDP. The sandbox denied socket creation. The approval request for an isolated retry failed. No listener started.
- **193** needs IPython for native startup, the missing tolerance file `posts_1.csv`, and a working original graph loader. Patched exposure timed out at post 426 of 4,992. A full run needs more time and another memory check. All 40 primary runs completed at 64 posts. The 115 REDUCED observations carry no full-scale verdict. Graph positions differed from node IDs in 3,683 cases.

## Commands I had to correct

I ran copied code in round 10 scratch. For 324, R rejected spaces in the temporary path. I set `TMPDIR=..` to reach the same directory. For 270, I restricted the original scratch bindings and destinations to 127.0.0.1 using 270-10. For 193, I used the prescribed isolated driver after native imports failed.

## What I did not do

I did not change frozen rules, tune results, install or download anything, call models, commit or push. I verified all 620 target rows and removed large scratch intermediates. These results say nothing about the other 44 units.
