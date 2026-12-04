# XV-6
Notes checked: GOV-025, GOV-026, GOV-028
Re-checks: V-6

## Claims

| Claim | Verdict | Material | Evidence |
|---|---|---|---|
| GOV-025-C45 | confirmed | no | Page 15 gives both fixed protocols a three-recipient limit and allows the full nominal bandwidth. The adaptive protocol begins there and reconsiders the limits every 50 steps. Table I on p. 16 gives its recipient range of 1–11 and its bandwidth range above zero through 100%. |
| GOV-025-C74 | confirmed | no | Page 17 identifies 0.3 as the median degree of violation. In Figure 8a on p. 19, the red bar for fixed 2-LAMA lies below its compliance baseline in each of the three groups with violators. The plotted quantity is average sharing time. |
| GOV-025-C75 | confirmed | no | (inference) In Figure 7 on p. 18, BT and fixed 2-LAMA have mean ranks near 2.5 and 2.1. In Figure 8b on p. 19 they are near 3.0 and 1.8. Both differences exceed the respective 1% critical differences, 0.1682 and 0.52, in the direction favouring fixed assistance. |
| GOV-025-C76 | confirmed | no | Page 14 explains that reuse weights stored solutions by their evaluations. The authors identify differences between the current and stored problems as another possible input to adaptation and say their calculation uses the solutions alone with those weights. |
| GOV-026-C24 | confirmed | no | (inference) The examples on p. 8 need an institutional input to start the chain producing its opposite. Definition 3 supplies only updated brute facts. The first contradiction reached from consistent brute input would therefore need rules for both signs whose premises can hold together, a pair excluded on p. 6. |
| GOV-026-C46 | confirmed | no | (inference) On pp. 9–10, alignment imposes a consequence when its premise holds. With empty rule sets a consistent state may contain the designated violation. At that state the antecedent of Ax Regiment on p. 12 holds and its consequent is false. |
| GOV-026-C47 | confirmed | no | (inference) The relation on p. 10 includes every pair matching an action's precondition and postcondition. With no rules, the matched states can assign opposite signs to an unrelated brute atom. Choosing that atom as the preserved formula in Ax Frame on p. 12 falsifies the axiom. |
| GOV-026-C48 | confirmed | no | (inference) The state-set clause on p. 10 admits a singleton with a true guard and false effect. The same page's relation then has no edge for that action. Ax Executability on p. 12 requires a successor there. |
| GOV-026-C49 | confirmed | no | (inference) The constructors on pp. 10–11 permit regular combinations of action labels. Tests merely filter states and cannot uniformly count matching repetitions of two labels. Equal-length blocks of the two actions give a nonregular family outside the general assertion in footnote 1 on p. 13. The two-action passenger example on p. 14 is expressible. |
| GOV-026-C50 | confirmed | no | (inference) The expansion on p. 11 ends its sequence with a negated formula. The grammar on p. 10 requires a program there, and its test constructor turns the exit condition into one. |
| GOV-028-C15 | confirmed | no | Pages 16–17 give message terms with roles and times and use a unifying substitution to detect opposing positions. Pages 31–32 describe the distributed adoption procedure, its exclusions and the later revision that emits update commands. |
| GOV-028-C26 | confirmed | no | Page 29 uses agent type to order derivations from attitudes and supplies obligations at design time. It says the agent constructs complete extensions and selects one for the remaining conflicts. It gives no criterion for that selection. |
| GOV-028-C34 | confirmed | no | Pages 27–28 restrict Li's method to direct conflicts at design time under shared governance. Negative traces guide revision of the institution with lower precedence. The survey attributes correctness and completeness to the generated repairs and specifies a choice requiring the fewest changes. |
| GOV-028-C47 | confirmed | no | Page 16 defines strong conflict in Li's formal model using obligation and prohibition. For a weak conflict the second modality paired with prohibition is permission, allowing the agent to abstain. |
| GOV-028-C98 | confirmed | no | (inference) Page 7 first pairs permission with prohibition. The direct-conflict definition then pairs permission with obligation. An agent performing the same permitted and required act can exercise the permission and discharge the obligation together. |
| GOV-028-C99 | confirmed | no | Page 13 limits the 1995 presentation to its axiomatic part. Page 14 describes FUSION's semantics and inference rules alongside its axioms. |
| GOV-028-C100 | confirmed | no | Page 17 credits the 2012 extension with a new interpretation of normative positions and a definition of violation. It explicitly carries forward the earlier norm representation and conflict test. |
| GOV-028-C101 | confirmed | no | Page 31 attributes the decision to change the earlier strategy to its computational cost. Vasconcelos and Norman examine clauses and curtail potential overlaps before the contract takes effect. |
| GOV-028-C102 | confirmed | no | Pages 31–32 explain that annotations exclude substitutions when a position is adopted. The stated procedure narrows the prohibition. Its authors also identify narrowing the obligation as a choice that system requirements could justify. |
| GOV-028-C103 | confirmed | no | Page 33 calls for an override between commitments when concurrent roles conflict. For inconsistency within a role, it allows changes to the antecedents or to the commitments included in the role. |
| GOV-028-C104 | confirmed | no | Page 34 pairs fulfillment of either norm with breach of the other in both architectures. ANA combines the signed influence of the regulated goal with reward motivation and uses punishment motivation for breach. NBDI includes incentives when comparing contributions to desires or intentions. ANA permits either choice at a tie. |
| GOV-028-C105 | confirmed | no | (inference) The exclusion relation on p. 21 can put a conflict on each chosen edge between duties. With preferences tied, the cardinality criterion on pp. 26–27 asks for a maximum independent set of the resulting graph. Table 9 on p. 40 gives one linear classification for this resolver, without identifying a particular heuristic or graph restriction. |

## Omissions

| Note | Ref | Result |
|---|---|---|
| GOV-025 | p. 19 | resolved — C74 records the three fixed-protocol groups in which median deviation lowers average time. |
| GOV-025 | pp. 18–19 | resolved — C75 compares the fixed-protocol and BT ranks with the critical difference from each experiment. |
| GOV-025 | p. 14 | resolved — C76 identifies the inputs to the reuse calculation and the alternative involving differences between problems. |
| GOV-026 | pp. 9–12 | resolved — C46, C47 and C48 supply separate counterexamples to the regimentation, frame and executability axioms under the printed model clauses. |
| GOV-026 | pp. 10–11, p. 13 | resolved — C49 gives a nonregular trace family beyond the grammar and explains why the passenger's finite sequence is representable. |
| GOV-026 | p. 11 | resolved — C50 identifies the missing test on loop exit. |
| GOV-028 | p. 7 | resolved — C98 identifies the compatible permission and obligation in the direct-conflict definition. |
| GOV-028 | pp. 13–14 | resolved — C99 records what the two presentations supply about their logics. |
| GOV-028 | p. 17 | resolved — C100 identifies the semantic additions and the parts retained in the 2012 extension. |
| GOV-028 | p. 31 | resolved — C101 gives the computational motivation for pre-enactment revision. |
| GOV-028 | pp. 31–32 | resolved — C102 identifies both the prohibition curtailed in the procedure and the alternative offered by its authors. |
| GOV-028 | p. 33 | resolved — C103 gives the distinct remedies for conflicts across concurrent roles and within a single role. |
| GOV-028 | p. 34 | resolved — C104 specifies both fulfillment/breach combinations and the components that contribute to ANA's scores. |
| GOV-028 | p. 21, pp. 26–27, p. 40 | resolved — C105 exhibits the independent-set instance and identifies the unexplained scope of the linear complexity entry. |

## Version, kinds, copying and coverage

| Note | Check | Result |
|---|---|---|
| GOV-025 | code and data | ok — The BitTorrent reference on p. 25 is a written protocol specification. Section 7 correctly lists the authors' own comparator from pp. 15–16 along with the simulator, heuristic, CBR implementation and preliminary case data. |
| GOV-028 | evidence kinds | ok — C47 now carries formal evidence in both files, matching the distinction defined within Li's institutional model on p. 16. |
| GOV-028 | code and data | ok — The overview linked on p. 13 documents the language. The revised list identifies Pellet as the reasoner, preserves the Conflict Checker link on p. 10 and accounts for the implementations marked in Table 7 on p. 36. |

## Summary

- GOV-025 has 4 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All 3 omissions and the code and data check are resolved.
- GOV-026 has 6 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All 3 omissions are resolved.
- GOV-028 has 12 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All 8 omissions and both per-note checks are resolved.
- Rendering GOV-025 produced Type 3 glyph bounding-box warnings. The table entries, plotted values and labels used for this check were legible.
