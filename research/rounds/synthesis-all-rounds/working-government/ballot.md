# From identity to certification · implementation specification

**Proposed first milestone of the [Concord PRD](requirements.md)** · Python · synthetic records only · 2026-12-21

## Goal and definition of done

A participant can submit one choice on a fixed motion, lose the reply, restart and retrieve the original receipt with current read permission. A second participant cannot use that reference to learn the first participant’s choice. Closing the motion and replaying it produces the same counted identities, denominator, outcome and authorized effect. Any unresolved input prevents certification. No model, phone, general account, forum identity or shared reader can make these decisions.

Primary sources are the [published baseline](https://github.com/ptown16801-lang/concord/tree/ce54d8d8723f901b9f4afcbd8794f2bb722632c6), [POPULATION_VOTING_BOUNDARIES.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/POPULATION_VOTING_BOUNDARIES.md#L59), [SEALED_CENSUS.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/SEALED_CENSUS.md#L19), [SECURITY_DOMAIN_CONTRACT.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/SECURITY_DOMAIN_CONTRACT.md#L24) and [IDENTITY_PERSISTENCE_CONTRACT.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/IDENTITY_PERSISTENCE_CONTRACT.md#L108). The [research trace](evidence.md) explains each experimental input. Verify current decisions and tests before preparing a repository patch.

## Implementation boundaries

| Responsibility | Existing source and proof | Change to test |
|---|---|---|
| Canonical identity | [registry.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/population/registry.py) · [test_registry.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/tests/population/test_registry.py) | Keep exact keys. Wrap internal reads with a domain-local projection. No external raw lookup or headroom. |
| Eligibility | [eligibility.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/eligibility.py) · [test_eligibility.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/tests/governance/test_eligibility.py) | Read the durable projection at a verified version. Demonstrate a restriction that survives restart. Start with an explicit synthetic authority. |
| Authority and recovery examples | [impeachment_authorities.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/impeachment_authorities.py) · [impeachment_store.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/impeachment_store.py) · [test_impeachment_store.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/tests/governance/test_impeachment_store.py) | Reuse retry and journal patterns. Keep chamber, eligibility and ordinary ballot ownership separate. |
| Ballot admission | [ballots.json](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/ballots.json) | Proposed Python ballot box with a single domain writer and serialized close. |
| Accounting | [accounting.json](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/accounting.json) | Proposed `governance/accounting.py` reads a consistent cutoff. No methods to create a ballot or mutate eligibility. |
| Recovery and tests | [replay.json](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/qa/jon58/fixtures/replay.json) | Add corresponding Python integration cases under `tests/governance/`. Compare JS fixtures where present. Keep prototypes outside the public checkout until reviewed. |

### Three local operations

1. **Resolve a permitted view.** The target gateway receives an authenticated subject, purpose, audience, object reference, requested fields, expected policy generation and revision. The local custodian returns only approved fields and a version reference, or one unavailable response for protected or missing targets. Never give the model an unfiltered row.
2. **Verify at the issuer.** The grant issuer checks holder, scope, issuer, start, expiry, revocation and action against the same operation. A body name, identity class, successful scheduler allocation or previous checkpoint is insufficient. Authorize current reads even on retry. Record exposure in the protected domain.
3. **Recover at the producer.** Bind operation ID to actor, action, normalized input, election and versions. Return a permitted receipt for a matching committed retry. Reject changed input. An unknown operation is never evidence of acceptance. Recover from a lost reply before trying another write.

## Ordered transaction

Freeze question, choices, opening roll, exact threshold rule and producer revisions. Check canonical ID, permitted voting class, roll membership, current eligibility, revisions, source and validated choice together with close at one serialized admission point. Cross-domain proof must bind the same operation. A local SQLite lock alone cannot confer external authority.

The producer records attempts separately. A valid admission binds a unique first receipt for (election, identity). An identical retry can recover it only with current permission to read the receipt. A different submission cannot overwrite it. If close committed first, refuse admission. If admission committed first, finish the admitted scope once, even across restart. Preserve refusal and rollback evidence outside the rolled-back mutation. Stop certification if a producer, authority generation or required audit trail is unavailable.

At the verified cutoff, B contains opening-roll voters with valid receipts including abstentions. U contains eligible opening-roll nonvoters. Require disjoint sets, D = |B| + |U| and a complete source history. No threshold passes when D is zero. Count only affirmative ballots as yes. Use integer arithmetic. A certificate binds versions, counts, rule and result. The executor validates the exact approved artifact and uses an idempotent effect receipt. Reopening the view never reapplies the action.

## Synthetic acceptance vectors

| Case | Setup and action | Expected |
|---|---|---|
| V1 | Opening roll A, B, C, D. A yes then restricted. B abstains. C restricted before voting. D eligible and silent. | B set A and B. U set D. D denominator 3. One yes fails an example two-thirds rule needing two. No execution. |
| V2 | Restore C before close and replay V1. Repeat with restoration after close. | Before close denominator 4 and threshold 3. After close retain 3 and 2. A remains counted in both. |
| V3 | Two eligible voters both vote yes. Crash after admission before reply, again after the effect before cursor advance. | Exactly two receipts and one effect. Same certificate after restart. |
| V4 | Malformed choice then correction, conflicting retry, duplicate, reordered visible options and equal-time close race in both commit orders. | Only the first valid pre-close choice counts. Refusals cannot mutate it. Client time cannot settle order. |
| V5 | No receipts and all identities ineligible at cutoff. Then remove one required authority. | Empty denominator never passes. Missing evidence pauses certification instead of returning zero. |
| V6 | Public, foreign custodian, expired reader, secret investigator, missing ID and terminal identity after restore. | No hidden existence signal or new authority. Expiry preserves old protected evidence. An unsealed investigator cannot vote. |
| V7 | Reuse an operation ID with different input or actor. Supply stale roster or incompatible policy. Drop a required delivery. | No silent overwrite, second receipt or inferred success. Reconcile missing history before certification. |
| V8 | Replace authorized effect after review. Duplicate observation and replay after a crash. | Reject substitution. Keep one accepted action and distinct observation records. |

The names A–D above are test identities. Two-thirds is a selected test rule. It is not a universal threshold. Tests must use both positive and negative controls and report unsupported cases.

## Delivery

First prove V1–V7 against the existing Python producers, naming every mock or missing integration. V8 can use a synthetic effect sink until the real executor exists. Then add real issuer checks, independent process and store isolation, durable failures and ordered handoff. The [plan](plan.md) separates the review and release dependencies. A test-only pass cannot close the production issues.

Run relevant Python tests, `npm run check` and `npm test` for cross-component runtime changes in a dedicated checkout. Record the exact tested revision and environment, full diff, negative cases and remaining limits. Use the project’s [review procedure](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/decisions/WORKFLOW.md). No approved governance decision, new simulator rules, activation or automatic merge follows from this document.


## Two tests for the next implementation

1. **Count the vote after permission expires.** Accept a vote, lose the reply, revoke the credential and reopen the store. A lookup, identical retry and changed retry must expose no receipt, conflict or existence information to the former reader. Compare with an unknown operation. Issue a fresh read grant for the correct actor and election. Recover the unchanged first receipt. Verify the tally in both states.
2. **Race admission against close.** Give two processes the same clock reading and simultaneous release. Record the durable order in the writer. If admission committed first, require one unchanged receipt after restart. If close committed first, require zero new receipts. Repeat with simultaneous submissions from one voter. Do not infer a cross-domain order from independent database locks.

Separate a new submission after disqualification from recovery of an old operation. Test the precedence of closed, duplicate and ineligible outcomes internally. Keep the public response independent of sealed eligibility facts. The [admission contract](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/POPULATION_VOTING_BOUNDARIES.md#L57-L76) governs the evidence a receipt must bind.

## What a preliminary demonstration established

A single-process experiment with synthetic data reused Concord’s Python population registry and eligibility reducer. It simulated the grant issuer, ballot writer and accounting. An authorized lookup recovered a lost reply. Revocation blocked later receipt disclosure while the accepted vote still counted. With two affirmative votes, one abstention and no eligible nonvoters, the majority threshold was two. Reopening the stores reproduced the tally and result digest.

This is a reported observation. The prototype and logs are outside this publication. The demonstration does not establish concurrent admission, process isolation, real authority, sealed census enforcement or execution of a certified effect. The vectors above are independent test requirements.
