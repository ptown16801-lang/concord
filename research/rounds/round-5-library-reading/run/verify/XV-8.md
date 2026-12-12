# XV-8
Notes checked: GOV-121, GOV-123, GOV-138
Re-checks: V-8

## Claims

| Claim | Verdict | Material | Evidence |
|---|---|---|---|
| GOV-121-C45 | confirmed | no | The discussion crossing pp. 37–38 attributes shared roles to HAPN and identifies Splee as the BSPL extension with that capability. |
| GOV-121-C46 | confirmed | no | On p. 38 the authors attribute the assessment of writing BSPL to Winikoff and colleagues’ own experience. They give compilation from a meaning-based language as a separate example of BSPL’s use. |
| GOV-123-C23 | confirmed | no | Table 2 on p. 22 lists C5 and C6 separately. Violation of S1 triggers the manufacturer's duty to pay, and violation of S2 triggers the operator's duty to release S1. |
| GOV-123-C59 | confirmed | no | (inference) Definition 21 on p. 13 gives the ordering and six arguments. The test on p. 14 uses five arguments and requires equality whenever the candidate dominates a competitor in the same state. A distinct weaker competitor therefore disqualifies the candidate. |
| GOV-123-C60 | confirmed | no | (inference) Definition 22 on p. 13 specifies eight permitted labels. Definitions 32 and 34 on pp. 17–18 include an additional label P among the states passed to the maximal-set function. |
| GOV-123-C61 | confirmed | no | (inference) On p. 26 the proof infers violation from the agent's belief that a supporting goal cannot be restored. Theorem 1 and the restoration definition on p. 25 provide no link from this belief to belief in the failure proposition required by Definition 30 on p. 16. |
| GOV-123-C62 | confirmed | no | (inference) Theorem 2 on p. 26 relies on consideration and activation of trigger goals. The text on p. 17 gives agents discretion over these rules. The progress condition on p. 25 concerns existing goals and leaves open whether an agent ever adopts one for the conditional commitment. |
| GOV-123-C63 | confirmed | no | (inference) The rules on pp. 19–21 test entailment using both new and existing supports. Including a redundant goal can preserve entailment. The proofs on pp. 26–27 use minimal sets without providing a rule that discards redundant members. |
| GOV-123-C64 | confirmed | no | (inference) The rule on p. 20 requires a Monitoring goal and makes detachment a condition of the offer. Table 3 on p. 23 lists only C1 for the operator at step 1. Table 2 on p. 22 conditions C1 on receipt of the engine and creation of S1. |
| GOV-123-C65 | confirmed | no | On p. 28 the authors explain that prospective recipients cannot observe a sender's mental state and describe mandatory sincerity as impractical. They use these limitations to motivate interpreting a message by its effects on social commitments. |
| GOV-138-C47 | confirmed | no | (inference) The exclusion described on p. 3 is qualified by the actual calculation on p. 9. All four situations receive weight one quarter, and the already-shattered bottle contributes zero. Conditioning instead on the three intact bottles would divide 5/8 by 3/4, yielding 5/6. |
| GOV-138-C48 | confirmed | no | On p. 13 the authors give a linear query allowance as the sequential upper bound, and obtain logarithmic-query hardness from a single possible situation. They use a second-level polynomial hierarchy oracle for general models and an NP oracle for binary models. |
| GOV-138-C49 | confirmed | no | (inference) The postprocessor on p. 11 receives only the oracle function’s answer. A polynomial-size formula on pp. 18–19 yields polynomially many different counts at a fixed input length. Those counts cannot identify exponentially many inputs. Replaying the machine with the decoded answers also needs its input. |
| GOV-138-C50 | confirmed | no | (inference) On p. 19 each complementary pair contributes one to every witness. If no witness exists, both optimization functions have value −1, so subtracting the number of pairs from the sentinel would give an incorrect result whenever there is at least one pair. |

## Omissions

| Note | Ref | Result |
|---|---|---|
| GOV-121 | pp. 37–38 | resolved — C45 identifies how HAPN and Splee support shared roles. C46 distinguishes the cited authors’ writing experience from the example of a higher-level language that compiles into BSPL. |
| GOV-123 | pp. 14, 17–18 | resolved — C59 identifies the ordering and omitted argument in the maximality test. C60 identifies the out-of-domain state in the two support lookups. |
| GOV-123 | pp. 16, 25–26 | resolved — C61 identifies the missing premise linking failed restoration of a goal to the commitment's violation rule. |
| GOV-123 | pp. 17, 24–26 | resolved — C62 explains where the proof assumes eventual use of optional rules for adopting and activating goals. |
| GOV-123 | pp. 19–21, 26–27 | resolved — C63 distinguishes sufficient support in a rule from the minimal support claimed by the theorems. |
| GOV-123 | pp. 20, 22–23 | resolved — C64 checks both the missing Monitoring goal and the different offer condition in the displayed trace. |
| GOV-123 | p. 28 | resolved — C65 adds the observability and sincerity reasons for the authors’ account of messages between agents. |
| GOV-138 | p. 3, p. 9 | resolved — C47 identifies the prose exclusion and calculates the effect of retaining the original prior weights in the formal example. |
| GOV-138 | p. 13 | resolved — C48 records the sequential query bounds and oracle types that qualify the parallel completeness result. |
| GOV-138 | p. 19 | resolved — The held page prints the original X and the fresh complementary variables together in the existential block. The correction accurately disputes that part of V-8. C50 records the separate treatment of the no-witness value. |
| GOV-138 | p. 11, pp. 18–19 | resolved — C49 explains both the output-count obstruction to the printed reduction and why the replay requires the original input. |

## Version, kinds, copying and coverage

| Note | Check | Result |
|---|---|---|
| GOV-123 | evidence kinds | ok — C23 reports the formal commitments in Table 2 on p. 22. C65 reports an agent communication design rationale on p. 28. |

## Summary

- GOV-121 had 2 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. Its one omission was resolved.
- GOV-123 had 8 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All six omissions were resolved.
- GOV-138 had 4 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All four omissions were resolved, including the disputed reading of the quantifier on p. 19.
