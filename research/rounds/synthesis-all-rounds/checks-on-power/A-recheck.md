# Check of A-evidence (Checks on power)

Verdict: PASS

| # | Severity | Where | Problem | Evidence | Fix |
|---|---|---|---|---|---|
| — | — | Corrections in scope | No remaining finding | All seven material findings and all four named minor corrections checked clean | None |

## Checked clean

- **Democracy-in-Silico and LegalSim.** Both mentions of PPI identify what it measures, give the three reported scores and disclose the conflicting seed counts. Both LegalSim passages distinguish the authors’ claim about stricter sanctions from the Round 2 reader’s interpretation. All five Table 3 means are correct. (`GOV-346-C13/C14/C19`, `GOV-347-C25`)
- **Emergency powers and electoral removal.** The emergency specification requires declarations from the president and health secretary. The text attributes the finding that the printed model cannot reach the emergency state to the reviewer, as Round 5 `XV-4` confirms. The electoral example now explains the incentive correctly. An incumbent can divert funds before removal, and future gains from staying in office restrain that temptation. (`GOV-030-C28/C79`, `GOV-103-C09`)
- **AgentCity and GovSim.** AgentCity’s single-adjudicator fallback and post-mission audit are identified as proposed rules. The reviewed listings show signer, conflict and rotation checks but no roster minimum. GovSim’s peer-removal ballots and replay are distinguished from the dictatorship arm. The paper reports dictator immunity and protection for the last active agent. The validator excerpt ends before it shows enforcement of either protection. (`GOV-361-C25`, `R-GOV-361 A1.68/A1.69`, `GOV-375-C17/C18/C20/C32`, `R-GOV-375 A1.39`)
- **GOV-230.** The corrected title, *Formal model and policy specification of usage control*, and year, 2005, match the register and Round 6 note. Claim C22 supports the conflicting-role example. (`REGISTER.csv`, row `GOV-230`, `GOV-230-C22`)
- **Other named corrections.** Emergence World distinguishes citizen approval from execution by the administrator and accurately states what the public guide confirms. The market comparison attributes the severe-collusion rates to the full treatment. The caretaker and human-oversight analogies carry inference labels, and the harvest challenge cites an observed dialogue. (`GOV-374-C04/C06/C28`, `R-GOV-366 A23`, `GOV-352-C25/C37`, `GOV-268-C15/C16`, `GOV-363-C28`)
- **Screening.** Rerunning the stated filters reproduced all corrected counts. Round 2 yielded 631 unique candidates with literal question labels and 633 with normalized labels. Rounds 5 and 6 yielded 224 and 607. The code search reproduced 23/27, 2/4 and 10/19 matching reports, with 121, 16 and 45 matching table lines. Six of the eight named reports matched the search. GOV-353 and GOV-371 were correctly identified for separate examination.

## Could not be checked

All in-scope corrections were checkable from the offline records. The underlying Democracy-in-Silico seed count and enforcement of GovSim’s two validator protections remain unresolved, as the corrected document states. `rg` was unavailable, one lookup for GOV-103 in Round 6 missed, and some terminal output was truncated. Bounded reads, the Round 2 GOV-103 note and read-only Python checks recovered the evidence needed for the verdict.