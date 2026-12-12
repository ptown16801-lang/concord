# XV-2

| Report | Row | Verdict | Evidence |
|---|---|---|---|
| R-GOV-044 | A1.4 | confirmed | The correction resolves the renewal flag. §2.5 removes the food before choosing a replacement cell. (inference) The eater's cell is then eligible. The code selects a food-free cell before removing the same item from its old position, moves it and refreshes ownership. GOV-044, p. 1. `Agent.java:324-338` `SimEnvironment.java:230-234` `SimEnvironment.java:264-285` |
| R-GOV-044 | A1.23 | confirmed | The correction resolves the timing flag. §2.10 specifies eating and Table 2 describes attacks on owners. Ownership is assigned at placement. The defender checks ownership when attacked, and the callback precedes the strength comparison that decides who gets the food. (inference) An owner attacked in the food cell before its pickup action can already mark the attacker. Marked targets remain subject to the strength test. GOV-044, p. 1. `FoodItem.java:57-81` `Agent.java:208-245` `Agent.java:324-338` `Agent.java:455-463` `Agent.java:496-506` |
| R-GOV-044 | GOV-044-C14 | confirmed | The correction resolves the assignment-count flag. Both random conditions create 25 agents of each strategy. The creation loop draws one label from 0 through 9 for every agent, making 50 draws without a group-size check. The note's five-member groups and reported strength rankings follow §5.3 and Table 6. §§5.5–5.6 give the explanation for the Strategic-like behavior. GOV-044-C14, GOV-044, p. 1. `NormSim.java:46-53` `NormSim.java:90-96` `NormSim.java:181-195` `com/davidhales/support/db.java:35-43` |

## Summary

3 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 missed.
