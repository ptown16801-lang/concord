# Implementation plan for Concord

**Research proposal · 21 December 2026**

[Requirements](requirements.md) · [Architecture](architecture.md) · [Mechanism index](mechanisms.md) · [Ballot specification](ballot.md) · [Evidence](evidence.md)

**First deliverable.** Demonstrate that an eligible participant can cast one ballot, lose the reply and recover the result after a restart. Revoke the participant’s read permission and repeat the lookup. The original vote must still count. Neither a retry nor a conflicting submission may reveal the receipt to an unauthorized reader.

The starting point is [Concord’s December 21 default-branch snapshot](https://github.com/ptown16801-lang/concord/tree/ce54d8d8723f901b9f4afcbd8794f2bb722632c6). This research branch carries an earlier application snapshot. Resolve the current implementation revision before writing code. The [decision register](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md), [voting contract](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/POPULATION_VOTING_BOUNDARIES.md) and [security contract](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/SECURITY_DOMAIN_CONTRACT.md) take precedence over suggestions here.

## First test to implement

Start at the authorized read boundary. Use two synthetic custodians, an ordinary identity, a protected investigator, a missing identifier and a terminal identity. Capture the allowed fields and the protected exposure record. Close the process, expire the reader’s grant, then restart from a checkpoint taken before expiry.

| Request | Expected public result | Evidence for the authorized auditor |
|---|---|---|
| Current custodian, correct scope | Only the allowed fields | Identity, grant revision and fields disclosed |
| Foreign custodian, hidden investigator or missing target | Identical unavailable response for the denied and missing cases | Reason visible only inside the appropriate domain |
| Expired reader after restart | No data and no restored permission | Prior disclosure history remains intact |
| Terminal identity with an old checkpoint | No restored session or new authority | Termination and prior attribution survive |

Compare status, payload, errors and observable metadata. Measure timing separately. Matching response bodies alone cannot establish isolation. If the permission boundary does not exist, record that gap and test its interface with a synthetic issuer. Do not use a raw registry lookup as proof of authorization.

## Build sequence

Each row describes a separate change that can be reviewed against a reproducible result. Reuse existing work before adding a new component. The numbers in the last column link to all fourteen [research recommendations](evidence.md). Their original ranking is preserved there. The sequence below follows implementation dependencies.

| Step and prerequisite | Reuse or extend | Evidence needed to advance | Research tests |
|---|---|---|---|
| 1. Identity and protected access | [Population registry](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/population/registry.py), [sealed census](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/SEALED_CENSUS.md) and [checkpoint rules](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/IDENTITY_PERSISTENCE_CONTRACT.md) | Pass the first test above and ballot case V6. Compare the two policy readers on identical signed inputs. Race simultaneous reservations at the ceiling without spending the protected recovery place. | [4](evidence.md#test-4), [6](evidence.md#test-6), [7](evidence.md#test-7) |
| 2. Eligibility after step 1 | [Eligibility reducer](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/eligibility.py) and [its tests](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/tests/governance/test_eligibility.py) | Replay restrictions and restorations from authenticated events. Reject gaps, unknown revisions and changed payloads. Recover a committed operation before retrying. Cover V2 and V7. | [3](evidence.md#test-3), [9](evidence.md#test-9) |
| 3. Ballot admission and close after step 2 | [Ballot fixtures](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/ballots.json) and [admission contract](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/POPULATION_VOTING_BOUNDARIES.md#L57-L76) | Verify typed choices survive display permutations. Race two processes in both commit orders. Correct invalid input while open. Prove exactly one first receipt and recover a lost reply in V3 and V4. | [1](evidence.md#test-1) |
| 4. Certification and effects after step 3 | [Accounting](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/accounting.json) and [replay fixtures](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/replay.json) | Recompute the result from the opening roll, accepted voters and eligible nonvoters. Exercise V1, V2 and V5. Use a synthetic executor for V3 and V8. A failed vote has zero effects. Recovery of an authorized effect produces no duplicate. | [8](evidence.md#test-8), [13](evidence.md#test-13) |
| 5. Institutions after verified recovery and process isolation | [Office and role checks](architecture.md) and [impeachment service](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/impeachment_service.py) | Test voluntary party changes, seat eligibility, failed ratification, vacancies, handover and stale credentials. Separate allegation, recusal, hearing, appeal and final disposition. A rejected charter stays closed across restart. | [10](evidence.md#test-10) |
| 6. Work and observation after authority is proven | [Agreement lifecycle](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/AGREEMENT_LIFECYCLE.md), [economic integration plan](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md) and [study design](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/RESEARCH.md) | Trace a reviewed artifact to a single delivery. Replay insufficient capacity and partial awards. Compare observation on and off. Distinguish silence, discussion, issuance and exchange. | [2](evidence.md#test-2), [5](evidence.md#test-5), [11](evidence.md#test-11), [14](evidence.md#test-14) |
| 7. Deliberation after the rules work without a model | [Memory and voting](../memory/B-concord-use.md) and [checks on power](../checks-on-power/B-concord-use.md) | Compare discussion with time-matched individual revision on identical permitted evidence. Switch identities twice, pause, restart and disconnect the optional inference worker. No extra disclosure or accepted action may result. | [12](evidence.md#test-12) |

## Verification and stopping points

- **Before implementation**, reproduce the baseline with the [development checks](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/DEVELOPMENT.md). Record the exact revision, fixture versions and known failures. Compare pending changes to avoid duplicating a fixture or port.
- **Before integration**, run [V1 through V8](ballot.md) with positive and negative controls. Record each expected result, actual result and mock. Repeat with separate processes and durable stores. Verify that a crash after commit, a stale authority or lost audit collection never creates an extra effect. Pause when required evidence is unavailable.
- **Before acceptance**, have a fresh independent reviewer check the exact change and record failures. Follow the [project review procedure](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/decisions/WORKFLOW.md). A passing fixture is evidence for that fixture only. Track missing tests, unauthorized disclosures, duplicate effects and divergent replays separately.
- **Before a new government trial**, resolve the applicable charter and population, ordinary ballot visibility, conflict adjudication and remedy rules. An unresolved rule stops the affected operation. Use new synthetic identities and let participation, party choices and misconduct arise from the trial. Keep the earlier rejected run closed.

## Learning from each run

Keep a minimal reproducer, governing source, observed deviation and proposed correction together. Classify the problem as a missing rule, software defect, model error or research uncertainty. Change one factor, rerun earlier failures and then use unseen records. Report correct completed tasks per minute alongside omissions, disclosure errors and recovery time. A phone benchmark cannot authorize a governance action.
