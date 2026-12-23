# Check of A-evidence (Memory)

Verdict: **PASS**

All nine material findings from the earlier check are resolved. Two minor clarifications remain.

| # | Severity | Where | Problem | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | minor | Memory and voting 2 | The 2-LAMA paragraph leaves one reason for using the heuristic implicit. Its final sentence also leaves unclear which tie preserves the current rule. | `GOV-025-C10` says the assistant uses the heuristic when retrieved recipient limits vary too widely. Under `C22`, equal blank and numeric weights lead to a numeric proposal. Under `C21`, a tie in the subsequent group vote preserves the current rule. | State the variation check before the weighting rule, and specify that a tied group vote preserves the current rule. |
| 2 | minor | Memory and voting 10, heading | The heading says reflection “did not improve agreement.” The paragraph accurately reports the narrower statistical finding. | `GOV-331-C14` and `R-GOV-331 A28` report no statistically significant improvement in individual similarity to human ballots for either model. | Use “Returning a voter’s reflection showed no statistically significant gain in agreement with human ballots.” |

## Checked clean

- The December 1 recheck confirms VoteSim B7 and resolves the review flag. The corrected text retains the two software findings: a comparison can read bills from the wrong cohort and overwrite an earlier output. (`R-GOV-379 B7`, Round 3 `XV-RECHECK.md`)
- The participatory-budgeting paragraph traces the reflection into the ballot request, reports LLaMA-2’s mean similarity falling from .21 to .19, and distinguishes agreement with human ballots from whether an individual model ballot changed. The NomicLaw paragraph correctly defines a switch as a change of target seat across rounds with fresh proposals. Its group sizes, replication, and retained random fallback match the sources. (`GOV-331-C14`, `R-GOV-331 A16/A28`, `GOV-342-C03/C04/C12/C34`, `R-GOV-342 A20/A22/B7`)
- The AgentCity finding is limited to the printed listing. It correctly identifies the missing repeat-voter check and the lack of an explicit target exclusion from the threshold denominator. The Concord certification inputs match the voting contract on Develo at `318d4f6`, including close revision and order, threshold-policy generation, and result digest. (`R-GOV-361 A1.81`, Round 7 `XV-16`, `POPULATION_VOTING_BOUNDARIES.md` §§5–6)
- The formal simulation tags and Sources entries are corrected. The small-firm account distinguishes the conceptual figure from the fixed attributes used in the simulation. The precedent theorem includes its starting and voting conditions. The Law in Silico claims identify the pollution scenario for historical lookup and the labor dispatcher for creation and amendment. (`GOV-037-C12/C13/C30`, `GOV-184-C02/C21`, `GOV-222-C17/C22/C33/C35`, `GOV-133-C34`, `R-GOV-349 B7/A1.26`)
- TerraLingua’s one-step and twenty-step history windows, population duration, artifact counts, and energy-giving result match the evidence. The Emergence World account correctly reports that the correcting citizen repeated the false claim and that the mixed world adopted quarantine after some exposed material had been stored. It retains the single-trajectory limit. (`R-GOV-357 A25`, `GOV-357-C15/C18/C48`, `GOV-374-C20–C23/C59`)
- The archive, signup, and eligibility statements now distinguish what guides describe from what code or exports establish. The fixed regime order, MALLM retrieved-information comparison, Civil Court’s 30-case subset, and role-continuity trace also check out. The Mistral passage is paraphrased, the two supplementary counts are removed, and the changed Sources entries match the register and cited identifiers. (`R-GOV-366 A22/B2`, `R-GOV-381 B4`, `GOV-037-C46/C50`, `GOV-327-C15`, `GOV-367-C09`, `GOV-222-C30`, `GOV-374-C26`)

## Could not be checked

No in-scope correction was blocked by missing evidence.