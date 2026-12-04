# XV-3
Notes checked: GOV-020, GOV-022, GOV-027
Re-checks: V-3

## Claims

| Claim | Verdict | Material | Evidence |
|---|---|---|---|
| GOV-020-C34 | confirmed | no | p. 11. Section 5 explicitly pairs each abductive solution with a revision through a one-to-one mapping. |
| GOV-020-C35 | confirmed | no | p. 12. Section 5.1 gives both properties of the transformations before and after learning. They retain the answer sets and require no solver invocation. |
| GOV-020-C36 | confirmed | no | p. 11. The authors include constraints and aggregates among the features supported for revision in AnsProlog. |
| GOV-020-C37 | confirmed | no | pp. 13–14. (inference) Figure 4 assigns identifier 0 to all three abduced atoms, below the stated minimum of 1. Its exception head starts with 4, while the guard starts with a termination term. |
| GOV-022-C35 | confirmed | no | p. 10. Section 3.20 links circulating reputation lists with increased stability. The survey identifies the underlying artificial-society experiments on p. 15. |
| GOV-022-C63 | confirmed | no | p. 10. Section 3.20 connects forgiveness to online acquisition through horizontal or oblique transmission. The authors qualify the implementation gap by their knowledge of real systems. |
| GOV-022-C65 | confirmed | no | pp. 4–5. Sections 2.14–2.15 discuss expectations and responses to conduct, then trace the gains and losses to participants and society. |
| GOV-022-C66 | confirmed | no | p. 5. Section 2.18 contrasts system-wide compulsory rules with rules each agent chooses whether to follow. |
| GOV-022-C67 | confirmed | no | p. 9. Section 3.15 cites conversation as a means by which people recognize a group’s norms. |
| GOV-022-C68 | confirmed | no | p. 9. In section 3.15 the normative agents already know the rule. Their interactions reveal which agents deviate from it. |
| GOV-022-C69 | confirmed | no | p. 10. Section 3.19 describes a penalty that limits mating, reducing the opportunity to transmit deviance to offspring. |
| GOV-022-C70 | confirmed | no | p. 10. Section 3.21 assigns the internal penalty to the action cost in games with rational agents. |
| GOV-022-C71 | confirmed | no | p. 13. Section 3.32 ties sanction magnitude to the extent of adoption and distinguishes the incentives for acquiring a norm and continuing to obey it. |
| GOV-022-C72 | confirmed | no | p. 14. Section 3.36 reports evidence for combining individual and social learning and leaves their relative contributions dependent on context. |
| GOV-022-C73 | confirmed | no | p. 15. Section 4.4 reports that power affected how norms spread and how agents enforced them in the property experiments. |
| GOV-022-C74 | confirmed | no | p. 18. Section 5.6 identifies power in human transmission, selective choice of whom to learn from and local clusters that guide conformity. |
| GOV-022-C75 | confirmed | no | p. 18. Section 5.8 describes the compliance probability set by agent autonomy and questions its suitability for representing deliberation. |
| GOV-027-C46 | confirmed | no | pp. 4–5, p. 31. The authors report deviations in every one of the fifteen societies and associate the largest departures with dependence on cooperation and the extent of exchange. |
| GOV-027-C64 | confirmed | no | p. 30. The authors propose that a ranking of values can itself favor or disfavor a metavalue. |
| GOV-027-C77 | confirmed | no | p. 4. The hypothetical transfer yields three to one player and two to the other, both above the mutual-defection payoff of one. Ordinary play precludes advance agreement. |
| GOV-027-C78 | confirmed | no | pp. 16–18. The power example connects restraint and generosity to workers’ deference. Difficulty punishing powerful agents is offered as a reason generosity might be enforced only by peers. |
| GOV-027-C79 | confirmed | no | p. 22. The initial sanction has zero cost to the punisher. The proposal for a small levy to support a designated enforcer explicitly assumes few offenders. |
| GOV-027-C80 | confirmed | no | p. 25. Potential penalties reduce the attraction of violating a rule even in an emergency when an exception would advance its underlying purpose. |
| GOV-027-C81 | confirmed | no | p. 29. Several audiences can explain the decisions. Requiring all agents to adopt one audience’s ordering would embody the designer’s own moral judgment. |

## Omissions

| Note | Ref | Result |
|---|---|---|
| GOV-020 | pp. 11–12 | resolved — C34–C36 cover the correspondence with revisions, the solver-free transformations that preserve answer sets, and support for constraints and aggregates. |
| GOV-020 | pp. 13–14 | resolved — C37 identifies the identifier bound and the conflicting argument positions in the worked example. |
| GOV-022 | pp. 4–5 | resolved — C65 and C66 cover norm function, distribution of costs and benefits, and whether software agents have discretion. |
| GOV-022 | p. 9 | resolved — C67 and C68 cover human conversation and the prior knowledge granted to the normative group in the software examples. |
| GOV-022 | p. 10 | resolved — C69 and C70 describe the intergenerational effect of a reproductive penalty and the internal sanction represented by an action payoff. |
| GOV-022 | p. 13 | resolved — C71 gives the rationale for adjusting sanctions as uptake changes. |
| GOV-022 | p. 14 | resolved — C72 records the need for both types of learning and the uncertainty about their best combination. |
| GOV-022 | pp. 15, 18 | resolved — C73 and C74 cover power in the property model and the discussion of power, choice of teachers and local examples in social learning. |
| GOV-022 | p. 18 | resolved — C75 gives the threshold mechanism and the objection to modeling deliberation with a random choice. |
| GOV-027 | p. 4 | resolved — C77 gives the payoffs with a transfer and the standard restriction on negotiation. |
| GOV-027 | pp. 16–18 | resolved — C78 covers both sets of social expectations and the explanation for treating generosity as a peer convention. |
| GOV-027 | p. 22 | resolved — C79 states the cost and frequency assumptions in the two examples of enforcement. |
| GOV-027 | p. 25 | resolved — C80 records the deterrent effect on a justified exception. |
| GOV-027 | p. 29 | resolved — C81 distinguishes the set of compatible rankings from a designer’s choice to require one. |

## Version, kinds, copying and coverage

| Note | Check | Result |
|---|---|---|
| GOV-022 | evidence kinds | ok — C35 now labels the norm-stability result formal. The evidence comes from modeled social control in artificial societies (pp. 10, 15). |

## Summary

- GOV-020 has 4 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. Both omissions are resolved.
- GOV-022 has 13 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All seven omissions and the evidence-kind issue are resolved.
- GOV-027 has 7 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 wrong_page and 0 removed. All five omissions are resolved.
