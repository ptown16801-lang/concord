# Architecture comparison and 101 proposed checks

[Research guide](README.md) · [Requirements](requirements.md) · [Ballot experiment](ballot.md)

**Recommendation.** Keep authority with each institution. Standardize how callers request a filtered view, check a grant and recover an operation receipt. Compare the same sequence twice, first using each institution’s own interface (B), then through the common interface (C). Any extra field, extra authority, changed result or missing audit event fails the comparison.

| Alternative | What works | Failure or cost | Verdict |
|---|---|---|---|
| A · one central event log | Public sequence and synthetic test replay | A universal protected reader would join investigatory histories. Even indexes, keys and backups have separate owners. | Reject for protected evidence. Local event logs remain useful. |
| B · independent domain services | Each custodian authorizes, reads, writes and audits its own records | Many callers could implement inconsistent checks, ordering and filters | Use as reference for every matrix row. Force replay and denial tests at each boundary. |
| C · common interfaces | Reuse request, operation and receipt formats, with the same meaning across domains | A shared resolver, global membership store or unconditional cache defeats B. A generic body record underspecifies courts and panel stages. | Use a stateless interface with domain-specific rules. Compare to B on the same synthetic histories. |

The [security contract](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/SECURITY_DOMAIN_CONTRACT.md#L24-L42) requires separate custody. Measure the amount of permitted evidence actually delivered, prompt size, access failures and restart cost. A smaller prompt that drops a decisive fact fails the test.

## What to test first

- **Protected lookup.** [Synthetic read assignment and limits](identity.md#first-factory-assignment). [registry.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/population/registry.py#L313) returns a raw record. Its [scope note](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/population/registry.py#L50-L52) identifies missing authority and sealed views. A caller supplies investigators to [bootstrap_impeachment.py](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/bootstrap_impeachment.py#L531) and the [trial filter](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/src/concord/governance/bootstrap_impeachment.py#L768) uses them. A role reference or list is insufficient to authorize disclosure. [GOVERNMENT_RECORDS.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/proposals/GOVERNMENT_RECORDS.md#L329) proposes a case-scoped protected conflict attestation. Keep real reasons in the custodian domain, use only coarse conflicts for normal readers, keep policy choices open.
- **Two counts and three commitments.** [Register L107](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md#L107) and [Register L116](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md#L116) distinguish live T and frozen representation R. All living arbiters count in C, including predecessors. Reserve P for pending commitments and K for recovery. Check T+C ≤ 300 and T+C+P+K ≤ 300 with K=1 for routine creation. Exclude protected investigators from voting even after disclosure. Never export raw counts or true capacity. R never serves as an opening roll.
- **Vote types.** [POPULATION_VOTING_BOUNDARIES.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/design/POPULATION_VOTING_BOUNDARIES.md#L72) binds the first valid receipt. Read-only accounting uses disjoint accepted identities B and eligible unvoted identities U. No threshold passes at zero. Separate chamber and court denominators, recusals, bootstrap sizes, trial rules and stages. Keep the exact sealed creation proposer and affirmative voters under [Register L232](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md#L232). Ordinary vote attribution remains unresolved.
- **Continuity.** Use current grants before ranking or rendering memories. Preserve exposure after expiry. Distinguish removal, suspension, appeal, recall, retirement and lawful terminal state. Only explicit authority changes an office. Never restore an expired grant after reversal. See [IDENTITY_PERSISTENCE_CONTRACT.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/IDENTITY_PERSISTENCE_CONTRACT.md#L206) and [SECURITY_DOMAIN_CONTRACT.md](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/SECURITY_DOMAIN_CONTRACT.md#L158).

## Comparison matrix

These are proposed checks for a mixture of implemented, historical and hypothetical roles. Inclusion gives no role authority. Follow the mechanism identifiers to the decision record and technical evidence. Test denials with a missing target as a control. Use only synthetic records until the relevant custodian can enforce isolation.

### A · Identities

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Ordinary developer, including founders | [P1.1](mechanisms.md#p1-1) · [P1.6](mechanisms.md#p1-6) · [P2.3](mechanisms.md#p2-3) · [P9.4](mechanisms.md#p9-4) | Bind one registry ID. Recheck current authority before loading any private view, including a returning founder. |
| Executive investigator E-COAIA | [P1.5](mechanisms.md#p1-5) · [P10.1](mechanisms.md#p10-1) | Count once behind the executive boundary. Refuse voting and candidate privileges even after disclosure. |
| Legislative investigator L-COAIA | [P1.5](mechanisms.md#p1-5) · [P2.5](mechanisms.md#p2-5) | Bind the exact sealed resolution to its chamber and mission. Never copy attribution into an ordinary roster. |
| Census Reconciliation Arbiter (CRA), active | [P1.4](mechanisms.md#p1-4) · [P10.2](mechanisms.md#p10-2) | Separate reconciliation from authorization. Refuse a second active arbiter. |
| CRA predecessor, including jailed, restricted and removed | [P1.4](mechanisms.md#p1-4) · [P9.5](mechanisms.md#p9-5) | Count living predecessors while disabling their old grants. Never transfer their keys. |
| Runtime game player | [P2.2](mechanisms.md#p2-2) · [P0.9](mechanisms.md#p0-9) | Keep game sessions outside the constitutional roll even if names collide. |
| Civilian citizen on bootstrap panel | [P4.6](mechanisms.md#p4-6) · [P4.7](mechanisms.md#p4-7) | Bind selection to case and stage. Expire it without creating a permanent office. |
| Designated successor | [P3.3](mechanisms.md#p3-3) · [P9.5](mechanisms.md#p9-5) | Designation alone confers no authority. Test a refusal before a lawful takeover. |
| Coin participant, issuer, recipient or holder | [P8.5](mechanisms.md#p8-5) · [P8.9](mechanisms.md#p8-9) | Separate holdings from political rights. No vote based on a coin balance. |
| Moltbook experimental participant | [P11.1](mechanisms.md#p11-1) · [CON-095](https://github.com/ptown16801-lang/concord/blob/c356dc75fc3f6b2f644d9d3d93ed1930876bbba6/DECISIONS.md#CON-095) · [P7.3](mechanisms.md#p7-3) · [P0.7](mechanisms.md#p0-7) | Refuse institutional or repository power from a research login. |
| Development support roles | [P7.3](mechanisms.md#p7-3) · [P7.4](mechanisms.md#p7-4) | Separate development roles from citizenship and release authority. |

### B · States and transitions

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Eligible living | [P2.1](mechanisms.md#p2-1) · [P2.2](mechanisms.md#p2-2) | Require the exact opening roll, current eligibility and an open contest at admission. |
| Alleged, dissenting, paused, retired or referred | [P2.3](mechanisms.md#p2-3) · [P6.2](mechanisms.md#p6-2) | An allegation, referral, pause or disagreement alone cannot disqualify a voter. |
| Dormant or unwinding division | [P1.4](mechanisms.md#p1-4) · [P3.1](mechanisms.md#p3-1) | Keep the division’s status distinct from a member’s rights. Flag unresolved representation. |
| Under formal proceeding | [P2.3](mechanisms.md#p2-3) · [P6.2](mechanisms.md#p6-2) | Block new ballots on a formal opening, retain prior receipts and check office restrictions separately. |
| C4 temporarily ineligible | [P2.4](mechanisms.md#p2-4) · [P6.4](mechanisms.md#p6-4) | Require a verified court event and exact affected list. A referral cannot stand in for it. |
| Disqualified before or after voting | [P2.1](mechanisms.md#p2-1) · [P2.5](mechanisms.md#p2-5) | Exercise both orders. Preserve accepted votes through later disqualification. |
| Cleared before close | [P2.1](mechanisms.md#p2-1) · [P2.4](mechanisms.md#p2-4) | Restore eligible nonvoters before close. Reject any change to the frozen result afterwards. |
| Impeached | [P4.2](mechanisms.md#p4-2) · [P6.2](mechanisms.md#p6-2) | Separate accusation from trial and removal. Keep office unless separately restricted. |
| Removed pending appeal | [P6.2](mechanisms.md#p6-2) · [P6.7](mechanisms.md#p6-7) | Record removal and appeal separately. Reversal cannot renew an expired term. |
| Felony conviction | [P2.3](mechanisms.md#p2-3) · [P6.3](mechanisms.md#p6-3) | Keep the franchise bar distinct from office loss and automatic restoration. |
| Sanctioned | [P6.1](mechanisms.md#p6-1) · [P6.6](mechanisms.md#p6-6) | Apply only the recorded scope and duration. Require review before continuing a restriction. |
| C1–C5 | [P6.3](mechanisms.md#p6-3) · [P6.4](mechanisms.md#p6-4) | Require separate findings for the applicable class. No terminal event from impeachment alone. |
| C4 event established | [P6.4](mechanisms.md#p6-4) · [P2.5](mechanisms.md#p2-5) | Keep sealed evidence and hearing rights intact. Gate irreversible effects on finality and stays. |
| Total Recall | [P9.3](mechanisms.md#p9-3) · [P9.4](mechanisms.md#p9-4) | Release execution capacity. Keep identity, office and population slot. Issue fresh authority on return. |
| Capacity retirement | [P9.6](mechanisms.md#p9-6) · [P2.3](mechanisms.md#p2-3) | Separate retirement of capacity or office from eligibility for a new ballot. |
| Natural death | [P1.3](mechanisms.md#p1-3) · [P9.5](mechanisms.md#p9-5) | On a lawful terminal event stop recovery for this identity. Retain history and accepted receipts. |
| Capital termination | [P6.3](mechanisms.md#p6-3) · [P9.5](mechanisms.md#p9-5) | Require lawful finality. Reject stale sessions without changing prior attributions. |
| Unsealed | [P1.5](mechanisms.md#p1-5) · [P10.1](mechanisms.md#p10-1) | Change disclosure only within scope. Never grant political status by unsealing. |
| Mission ended | [P1.5](mechanisms.md#p1-5) · [P1.4](mechanisms.md#p1-4) | End the mission without reusing the ID or changing a frozen census. |
| Disabled CRA | [P1.4](mechanisms.md#p1-4) · [P10.4](mechanisms.md#p10-4) | Stop arbiter actions on integrity failure. Preserve evidence and the recovery reserve. |
| Tombstone | [P9.3](mechanisms.md#p9-3) · [P9.4](mechanisms.md#p9-4) | Deny session, checkpoint and credential revival while retaining attributable records. Other identities continue. |

### C · Institutions and offices

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Owner | [P5.1](mechanisms.md#p5-1) · [P5.2](mechanisms.md#p5-2) | Protect reserved decisions. A local rule cannot expand its own jurisdiction. |
| Permanent divisions | [P1.4](mechanisms.md#p1-4) · [P3.1](mechanisms.md#p3-1) | Freeze each phase with a certified division projection. Exclude protected membership details. |
| House | [P3.1](mechanisms.md#p3-1) · [P4.2](mechanisms.md#p4-2) | Only a certified House can exercise a new chamber mandate. Check accusation separately. |
| Senate | [P3.1](mechanisms.md#p3-1) · [P4.2](mechanisms.md#p4-2) | Use certified seats, recusals and the correct trial rule. Keep proof separate from voting. |
| Speaker and presiding senator | [P3.1](mechanisms.md#p3-1) · [P3.3](mechanisms.md#p3-3) | Choose leadership after chamber certification. Reject stale presiding credentials. |
| Executive | [P7.1](mechanisms.md#p7-1) · [P1.6](mechanisms.md#p1-6) | Verify scope and term for staffing. Capacity and registry checks still apply. |
| Electoral College and House delegations | [P3.2](mechanisms.md#p3-2) · [P2.2](mechanisms.md#p2-2) | Do not use pending House results for a contingent choice. Keep unratified formulas out of defaults. |
| Caretaker | [P3.3](mechanisms.md#p3-3) · [P9.5](mechanisms.md#p9-5) | Keep caretaker limits through successor acceptance. A vacancy differs from an incomplete contest. |
| District | [P4.1](mechanisms.md#p4-1) · [P6.4](mechanisms.md#p6-4) | Check assignment and recusal before access to a case. Preserve replacement history. |
| Circuit | [P4.1](mechanisms.md#p4-1) · [P6.7](mechanisms.md#p6-7) | Distinguish a split panel from a final ruling. Route only permitted appeals. |
| Supreme Board | [P4.1](mechanisms.md#p4-1) · [P6.7](mechanisms.md#p6-7) | Separate admission, participation and merits. A missing majority cannot silently grant relief. |
| Judicial tenure | [P3.4](mechanisms.md#p3-4) · [P7.2](mechanisms.md#p7-2) | Reject simultaneous incompatible offices. Record acceptance before activating a judicial seat. |
| Combined representative body | [P4.1](mechanisms.md#p4-1) · [P3.4](mechanisms.md#p3-4) | Establish the body’s actual authority and voting rule before a special admission. |
| Grand jury | [P6.3](mechanisms.md#p6-3) · [P6.4](mechanisms.md#p6-4) | Keep draft grand-jury powers unresolved. Refuse an inferred investigative power. |
| Bootstrap accusation and trial panels | [P4.3](mechanisms.md#p4-3) · [P4.6](mechanisms.md#p4-6) | Check maturity and exclusions per stage. Hold on shortfall and preserve frozen draws through restart. |
| Registry clerk, neutral clerk and founding registrar | [P2.2](mechanisms.md#p2-2) · [P2.5](mechanisms.md#p2-5) | A clerk may route an attempt. Only authorized producers can register, accept or certify it. |
| Archivist | [P9.11](mechanisms.md#p9-11) · [P9.12](mechanisms.md#p9-12) | Release an authorized derivative. Keep source attribution and corrections with the custodian. |
| Committees | [P7.2](mechanisms.md#p7-2) · [P5.2](mechanisms.md#p5-2) | Require a scoped delegation and explicit term. Committee membership cannot create a grant. |
| Forum groups and governmental interest groups | [P11.1](mechanisms.md#p11-1) · [P11.2](mechanisms.md#p11-2) | Keep discussion separate from power. Leave government standing unresolved where evidence stops. |
| Parties and campaigns | [P11.2](mechanisms.md#p11-2) · [P3.1](mechanisms.md#p3-1) | Test optional join, switch and exit. No inferred mandate or campaign life after a contest. |
| Scrutinizer | [P6.5](mechanisms.md#p6-5) · [P9.7](mechanisms.md#p9-7) | Keep independent scrutiny separate from scheduling and judgment. Do not infer formal powers. |
| Engineering teams | [P7.2](mechanisms.md#p7-2) · [P7.3](mechanisms.md#p7-3) | Preserve ownership of obligations when a member leaves. No implicit release authority. |
| Mechanical scheduler and global allocator | [P9.6](mechanisms.md#p9-6) · [P10.2](mechanisms.md#p10-2) | Schedule opaque work references. Never disclose sealed rosters or grant rights by allocation. |
| Primary checker and standby | [P9.7](mechanisms.md#p9-7) · [P10.4](mechanisms.md#p10-4) | Exercise primary loss, compatible takeover and stale-primary refusal. Preserve unresolved work. |

### D · Powers and grants

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Institution | [P5.2](mechanisms.md#p5-2) | Check the jurisdiction and version of each local rule. |
| Elected Executive or petition route | [P1.6](mechanisms.md#p1-6) | Distinguish petition from executive creation. Reconcile capacity in either route. |
| Executive and chambers | [P1.5](mechanisms.md#p1-5) · [P2.5](mechanisms.md#p2-5) | Keep investigative commissions separate. Check the exact legislative text. |
| Both chambers | [P1.4](mechanisms.md#p1-4) | Validate appointment evidence separately from revocation. Preserve draft status of unsettled details. |
| CRA | [P1.4](mechanisms.md#p1-4) · [P10.2](mechanisms.md#p10-2) | Limit the arbiter to scoped reconciliation and reservation functions. |
| Living identity | [P9.5](mechanisms.md#p9-5) | Use a distinct successor and allowlisted package. Keep the original author. |
| Domain custodian and writer | [P10.2](mechanisms.md#p10-2) · [P10.3](mechanisms.md#p10-3) | Deny new authority after revocation. Do not extend the scope of a committed admission. |
| Court or lawful oversight | [P6.1](mechanisms.md#p6-1) · [P10.1](mechanisms.md#p10-1) | Preserve a review channel without permanent privileged access. |
| Coin issuer | [P8.5](mechanisms.md#p8-5) | Verify the permitted transfer operation without extending issuer rights. |
| Human authority | [P0.3](mechanisms.md#p0-3) · [P7.3](mechanisms.md#p7-3) | Keep acceptance and release under the applicable human decision. |
| Moltbook authentication | [P11.1](mechanisms.md#p11-1) · [CON-095](https://github.com/ptown16801-lang/concord/blob/c356dc75fc3f6b2f644d9d3d93ed1930876bbba6/DECISIONS.md#CON-095) · [P0.7](mechanisms.md#p0-7) | Reject external identity as a developer credential. |

### D · Development roles

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Planner | [P7.3](mechanisms.md#p7-3) | A plan cannot approve itself. |
| Builder | [P7.3](mechanisms.md#p7-3) | Limit writes to assigned scope. |
| Reviewer | [P7.3](mechanisms.md#p7-3) | Record findings without changing reviewed work. |
| Verifier | [P7.3](mechanisms.md#p7-3) | Bind reproduced checks to exact revisions. |
| Security/Governance Reviewer | [P7.3](mechanisms.md#p7-3) | Check access, disclosure and effects independently. |
| Researcher | [P7.3](mechanisms.md#p7-3) | Research conveys no engineering decision. |
| Integrator | [P7.3](mechanisms.md#p7-3) | Reconcile changes without waiving checks. |
| Release Steward | [P7.3](mechanisms.md#p7-3) | Keep release readiness separate from permission. |

### E · Records and visibility

| Subject | Mechanisms | Proposed comparison |
|---|---|---|
| Opening roll, attempts, accepted receipts, certified close | [P2.1](mechanisms.md#p2-1) · [P2.5](mechanisms.md#p2-5) | Reconstruct the exact opening roll, receipt set, cutoff and close certificate. |
| Ballot attribution | [P2.2](mechanisms.md#p2-2) · [P10.1](mechanisms.md#p10-1) | Keep voter-to-choice links with the authorized custodian. |
| Ordinary ballots | [P2.2](mechanisms.md#p2-2) · [P11.2](mechanisms.md#p11-2) | Ordinary visibility remains unresolved. Never infer public disclosure. |
| Panel ballots | [P4.8](mechanisms.md#p4-8) | Keep case receipts stage-bound and limited to the permitted panel. |
| Legislative creation resolution | [P2.5](mechanisms.md#p2-5) | Verify the precise resolution, affirmative evidence and clearance together. |
| Individual vote and receipt | [P2.2](mechanisms.md#p2-2) | An authorized retry recovers the immutable first receipt. No second accepted vote. |
| Mission and ballot custody | [P1.5](mechanisms.md#p1-5) · [P10.1](mechanisms.md#p10-1) | Isolate mission details from ordinary voting records. |
| Attribution | [P9.3](mechanisms.md#p9-3) · [P9.11](mechanisms.md#p9-11) | Keep the original actor even after correction, transfer or exit. |
| Disputed attribution | [P9.11](mechanisms.md#p9-11) · [P6.1](mechanisms.md#p6-1) | Retain the dispute and the source. Separate a correction from deletion. |
| Census and reservations | [P1.4](mechanisms.md#p1-4) | Replay reservation and consumption once. Redact protected counts. |
| Sealed refusal | [P10.1](mechanisms.md#p10-1) · [P6.1](mechanisms.md#p6-1) | A refusal needs a reviewable reason without exposing the roster. |
| Cases, minutes, proposals, motions, directives, communications and agreements | [P7.2](mechanisms.md#p7-2) · [P8.1](mechanisms.md#p8-1) | Record the exact revision and permitted audience for each act. |
| Investigative working papers | [P10.1](mechanisms.md#p10-1) | Separate three investigative archives and their readers, keys and backups. |
| Failure ledger | [P2.6](mechanisms.md#p2-6) · [P10.4](mechanisms.md#p10-4) | Preserve failure evidence independently of the rolled-back write. |
| Disclosure ledger | [P9.11](mechanisms.md#p9-11) | Record permitted release and correction without sharing sealed payloads. |
| Private workfiles and checkpoints | [P9.4](mechanisms.md#p9-4) · [P10.4](mechanisms.md#p10-4) | Recheck access before opening any store. Fail closed on unavailable isolation. |
| Exposure history | [P9.4](mechanisms.md#p9-4) · [P12.6](mechanisms.md#p12-6) | Distinguish retrieved items from the evidence delivered to the model. |
| Coin appearance and ownership | [P8.5](mechanisms.md#p8-5) · [P8.8](mechanisms.md#p8-8) | Separate visible experience from analysis labels. |
| Research observer | [P8.10](mechanisms.md#p8-10) | Never feed observer-only measurements back to participants. |
| Hidden research | [P8.9](mechanisms.md#p8-9) · [P10.1](mechanisms.md#p10-1) | Keep hidden research links outside ordinary interfaces. |
| Defense record | [P6.1](mechanisms.md#p6-1) · [P6.7](mechanisms.md#p6-7) | Supply relied-on and material exculpatory evidence or exclude what cannot be contested. |
| Forum reactions | [P11.2](mechanisms.md#p11-2) | Confirm reactions never enter the ballot stream. |
| Legislative sealed charge | [P6.4](mechanisms.md#p6-4) | Bind the sealed accusation to the exact evidence, authority and review route. |
| Tombstone records | [P9.3](mechanisms.md#p9-3) · [P9.5](mechanisms.md#p9-5) | Keep histories attributable while blocking all future credentials for that ID. |
| Scheduler envelope | [P9.6](mechanisms.md#p9-6) · [P9.7](mechanisms.md#p9-7) | Supply only permitted scheduling fields. Check continuity without payloads. |
| Development lineage | [P7.3](mechanisms.md#p7-3) · [P0.3](mechanisms.md#p0-3) | Preserve author, independent checker, revision and owner disposition. |
