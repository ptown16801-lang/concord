# XV-RECHECK (round 3, 2026-12-01)

Commits confirmed: GOV-330 yes, GOV-379 yes, GOV-381 yes

| Report | Row | Verdict | Resolves the flag | Evidence |
|---|---|---|---|---|
| R-GOV-330 | A1.13 | confirmed | yes | `examples/concordia_island/island_simulation.py:387-403` installs the sequential engine when selected. `examples/concordia_island/prefabs/island_gm.py:1945-1961` wires the clock and selector. In that file, lines 1203-1221, 1286-1300 and 1480-1498 show the ordinary daytime path skipping counted players, choosing the first eligible player and registering the resolved actor. Conversations have a separate eligibility rule at lines 1164-1169. `examples/concordia_island/sim/fixed_clock.py:547-570` advances the tick when the counted players cover the roster. (inference) This establishes the shipped example of ordered turns within one tick. |
| R-GOV-379 | B7 | confirmed | yes | `simulation/run.py:270-279` derives `p635` from the persona filename. `simulation/policy_ranking.py:725-737` inserts the tag between mode and model. Both issue files ship, with different bills for the same issue and voting system at `scores/divisive-12.issue.llama-3.3-70b-instruct.json:1-4` and `scores/divisive-12.issue.p635.llama-3.3-70b-instruct.json:1-4`. `simulation/mode_compare.py:219-253` omits the tag from both input lookups, lines 286-289 and 325-345 join the configured personas to bills by voter and system, and lines 441-452 open an untagged output for writing. (inference) A 635-person run can use untagged bills and overwrite an earlier comparison. |
| R-GOV-381 | B7 | confirmed | yes | `skills/index-network/scripts/welcome.ts:717-740` stores the run timestamp and counts alongside optional refusal records, returned IDs and the count of successes without IDs. `skills/index-network/scripts/welcome.ts:687-691` constructs a refusal record from retained resident text, feedback, code, timestamp and keys. `skills/index-network/scripts/welcome.ts:831-846` passes the resident’s line into that branch. `plugins/av-godconst/__init__.py:449-458` and `plugins/av-godconst/__init__.py:1225-1254` also support the ballot claim about the session nonce, saved statement order and pool hash. |

## Summary

none

## Could not be checked

Whether the GOV-330 paper used the same implementation as the current Island example. The local Concordia clone is shallow.