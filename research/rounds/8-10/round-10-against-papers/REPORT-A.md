# Round 10 · Step A

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**620 targets registered**, including conditional checks. [Coverage and scoring rules](TARGETS-SUMMARY.md)

| Unit | Exact counts | Deterministic values | Random-run statistics | Qualitative | Total |
|---|---:|---:|---:|---:|---:|
| [P-GOV-044](P-GOV-044/TARGETS.md) | 0 | 6 | 174 | 24 | 204 |
| [P-GOV-193](P-GOV-193/TARGETS.md) | 3 | 27 | 186 | 34 | 250 |
| [P-GOV-270](P-GOV-270/TARGETS.md) | 2 | 0 | 4 | 13 | 19 |
| [P-GOV-324](P-GOV-324/TARGETS.md) | 7 | 23 | 6 | 5 | 41 |
| [P-GOV-354](P-GOV-354/TARGETS.md) | 4 | 1 | 0 | 10 | 15 |
| [P-GOV-372](P-GOV-372/TARGETS.md) | 1 | 0 | 73 | 17 | 91 |
| **Total** | **17** | **57** | **443** | **103** | **620** |

## Three priorities per unit and first review points (inference)

| Unit | Three paper targets | Check first and limits |
|---|---|---|
| 044 | T190 communicating followers win in ten pure groups · T192 follower strength rises in two groups · T195 one swap reverses the win | Check total energy against the code’s per-agent mean. Earlier studies’ synchronous results are external benchmarks. |
| 193 | T219 high tolerance slows polarization · T249 exposure raises final polarization · T19 high exposure leaves 82.63% unreached | Tolerance lacks `posts_1.csv`. Check Table 1’s final-state wording against the code’s across-post totals. Full histories likely exceed 2 GB. Short runs cannot establish final results. |
| 270 | T7 both policies improve recovery · T12 checkpoint never sends more Patient messages · T17 Doctor loss hurts retry throughput more | The native experiment needs three concurrent agents and local UDP. Block it under a one-process limit. Exact plotted points and uncertainties are unavailable. |
| 324 | T16 compliance +8.4 percentage points · T17 participation +70% · T18 removals +48% | Check conflicting p-values and Figure 2 sample labels. Missing R packages block the native compliance and randomization analyses. Independent estimates cannot verify the full 13-test correction. |
| 354 | T4 7,173 action-inducing posts · T11 enforcement share rises · T12 endorsement share falls | Check reply shares against post-level probabilities. The code uses weighted cues. The paper’s full normalized lexicon and upstream sampling cannot be recovered. |
| 372 | T1 obstruction passage 0.05% · T5 personal voting 46.4% · T74 rescue order holds at 9/9 levels | Keep Tables 3 and 4 separate. Their polarised rates differ and the two runners draw bills in different orders. Unlabelled figure values and eight-core timing are outside this test. |

I checked target numbering, counts, cited passages, paths and shell/Python snippet syntax. The P-GOV-372 PDF raised a font warning. Its tables remained readable.

**No unit code ran.** I opened no saved unit runs and made no commit. Resource estimates and fallback scales are prospective. Step B awaits review and commit.
