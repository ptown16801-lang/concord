# Check of C-build (Checks on power)

Verdict: PASS

| # | Severity | Where | Problem | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | minor | `C-build.md:30`, Emergence World recusal | The runtime limitation is correct, but the two cited review rows concern world composition and proposal execution. | `GOV-374-C57` supports the 76 dispute-resolution calls and five recusal cross-checks. `R-GOV-366.md:7` and `:56` identify the missing runtime and tool definitions. | Keep the claim ID for the counts and cite the report’s release inventory for the runtime limitation. |

## Checked clean

All six prior material findings are resolved in the corrected text. The recheck covered the named changes against the archived draft and their sources.

- **Findings 1–2.** C1–C2 assign reservation policy to JON-59 and atomic capacity changes to the population authority, while leaving physical storage open. C3 accurately describes the SQL update guards and carries collision and writer-access checks into migration acceptance. These agree with `POPULATION_VOTING_BOUNDARIES.md:93–113` and `001_population.sql:44–69`.
- **Finding 3.** The PoliCon comparison is conditional on the API drafting path passing fixtures for each case’s stances and veto holder. It also requires rendered inputs, retry history and a check that an incomplete scoring attempt cannot affect the result. `R-GOV-339 A1.10.1, A1.14, A1.22, B9`.
- **Finding 4.** The inventory now includes Concordia’s Apache-2.0 fishery example. The account correctly identifies whose ballots count, how ties are broken, which policy takes effect and what the smoke test asserts. It keeps the missing Riverbend implementation separate. `R-GOV-330 A1.26, B5` and `resource_dilemma_test.py:44–118`.
- **Finding 5.** The legislative comparison tests 16 and 17 votes in the 24-seat republican case, distinguishes ordinary bills from successful confidence bills under a semi-presidential veto, and separates cabinet reformation from presidential dismissal. The existing seed-42 test checks aggregate passage counts and rates. `R-GOV-372 A1.9, A1.13, A1.15, A1.16.1` and `tests/test_regression.py:20–55`.
- **Finding 6.** The corrected account distinguishes reported recusal-tool use, AMELI’s incompatible roles and coordinated closure, and the reviewer’s finding that the printed emergency specification cannot reach the required state. The citation issue above leaves those conclusions intact. `GOV-374-C57`, `GOV-008-C35/C36`, `GOV-030-C28/C79`.
- **Findings 7–9.** Both 100-citizen AgentSociety examples leave supervision unset. The named AgentSociety gate tests and GUARDIAN archived tests are present. The GovSim removal evidence is correctly identified as a printed ballot example. The AgentCity recommendation now cites the paper’s solo fallback and review limits separately from the ordinary signer checks. `R-GOV-337 A1.18, A1.20, A1.32`, `R-GOV-375 A1.41, A1.65`, `GOV-361-C25/C69`, `R-GOV-361 A1.68, A1.69`.

## Could not be checked

Static inspection at Concord commit `55014f9` established what the cited files and tests contain. Test outcomes and the effect of a recusal on case authority in Emergence World remain unverified. Broad terminal output was truncated during review. Bounded reads recovered the passages used for this verdict.