# Round 5 pilot report

The owner approved GOV-004, GOV-091 and GOV-174 on 2026-11-26. All three reader tasks and the independent verifier were promoted on their first attempt.

## Tasks

| Task | Role | Attempts | First checker result | Final checker result | Elapsed, attempt 1 |
|---|---|---:|---|---|---|
| R-GOV-004 | reader | 1 | PASS | PASS | 3m 14s |
| R-GOV-091 | reader_formal | 1 | PASS | PASS | 4m 12s |
| R-GOV-174 | reader | 1 | PASS | PASS | 2m 35s |
| V-1 | verify | 1 | PASS | PASS | 6m 26s |

## Independent verification

- GOV-004 had 58 confirmed, 0 wrong, 0 unsupported, 1 overstated and 0 wrong_page.
- GOV-091 had 53 confirmed, 0 wrong, 0 unsupported, 0 overstated and 0 wrong_page.
- GOV-174 had 44 confirmed, 0 wrong, 0 unsupported, 2 overstated and 0 wrong_page.
- Material omission in GOV-004 (p. 15, p. 30). Tambe argues that deeply nested cooperation favors integration with the agent architecture. He identifies team operators, group state and restrictions on modifying it as the minimum changes, while keeping the rest of STEAM in a replaceable rule module.
- Material omission in GOV-004 (p. 19). A dependency failure affecting just one participant has a distinct repair path. The dependent participant can find another role-holder to depend on, including another subteam, without replacing the original role-holder for everyone.
- Material omission in GOV-091 (pp. 7–8). The preference agenda over three or more alternatives meets both obstruction conditions, yielding the Arrow case. For the baseline non-dictatorship theorem with monotonicity imposed, total blocking alone suffices for impossibility.
- Material omission in GOV-091 (pp. 11–12). Theorem 4 and Corollary 3 also permit anonymity to be imposed along with monotonicity. Their veto-free rules already preserve unanimity and exclude oligarchy, strengthening what can be required simultaneously.
- Material omission in GOV-174 (pp. 6–8). The reviewed US evidence distinguishes party sorting, selective recruitment and activist feedback from broad public radicalization. It also describes professionalization and increasing homogeneity of voluntary associations as a channel through which opportunities for cross-group contact diminish.
- Material omission in GOV-174 (p. 11). The authors distinguish the availability of similar people in a group from a person’s preference for similar discussants. They explicitly model the latter, citing empirical evidence that people exercise choice within groups. Footnote 5 describes an earlier dynamic model by Carley in which shared information changes the likelihood of later interaction.
- Material omission in GOV-174 (pp. 12, 14–15). The authors distinguish two routes to little opinion change. Indifferent people seldom discuss the issue, while strongly committed people change less per discussion. They cite prior human evidence that moderately interested people are most susceptible, and say that varying the update scale changes the speed while preserving substantive outcomes.

V-1 marked all three overstatements nonmaterial and recorded five additional nonmaterial omissions. All 15 version, shorter-version, evidence-kind, copying and coverage checks were marked ok. [Full V-1 report](verify/V-1.md)

## Script runs

| Script and arguments | Runs | Result |
|---|---:|---|
| `check_sources.py` | 1 | 87 checked, 0 problems, OK. Expected missing prepared text for GOV-147, GOV-158 and GOV-309. |
| `check_task.py R-GOV-004` | 1 | R-GOV-004: PASS |
| `check_task.py R-GOV-091` | 2 | R-GOV-091: PASS on both runs |
| `check_task.py R-GOV-174` | 1 | R-GOV-174: PASS |
| `promote.py R-GOV-004` | 1 | R-GOV-004: PROMOTED |
| `promote.py R-GOV-091` | 1 | R-GOV-091: PROMOTED |
| `promote.py R-GOV-174` | 1 | R-GOV-174: PROMOTED |
| `check_task.py V-1` | 1 | V-1: PASS |
| `promote.py V-1` | 1 | V-1: PROMOTED |

Promotion ran its validation on each task. The setup session reports usage separately.

## Failures and unexpected findings

- GOV-004 required 33 page images to check OCR, equations, tables and figures. The reader reported that Figure 9 shows a smaller message gap than the prose’s 10–20-fold characterization in two conditions. Table 2 prints 38% next to counts of 110 out of 283 rules.
- GOV-091’s first image render used an incorrect relative path and succeeded after a path correction. PDF images resolved formula extraction errors and confirmed apparent proof typos on pp. 18, 20 and 26.
- GOV-174’s opinion-update equation disagrees with its worked example. Its kurtosis prose and Figure 9 caption also disagree with the figures. The held working paper supplied no published page span for comparison.
- The helpers reported that `rg` was unavailable and used fallback searches. The verifier recovered from a closed pipe and an incorrect filename. All verifier page images rendered and opened.

## Owner decisions before the full run

- Does GOV-004’s OCR result, including the 33 image checks, justify preparing OCR for GOV-147, GOV-158 and GOV-309?
- Should independent verification cover every note or a sample, given the time recorded here, the seven material omissions and the usage totals reported separately? If sampling, which notes should receive priority?

The pilot stops here. Correction and re-verification tasks were outside this pilot.
