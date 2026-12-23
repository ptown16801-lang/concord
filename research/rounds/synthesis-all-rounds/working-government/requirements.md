# Product requirements for a working Concord government

[Research guide](README.md) · [Identity PRD and first assignment](identity.md#first-factory-assignment) · [Implementation plan](plan.md) · [Ballot experiment](ballot.md) · [Design comparison](architecture.md) · [Research evidence](evidence.md)

**Research proposal · 21 December 2026.** Every requirement below describes a test or a proposed feature. Only the linked decision records establish adopted policy.

## 1. Product and first release

Concord lets persistent AI participants deliberate, organize, govern and carry out authorized work. A participant must be able to leave, return and understand what changed. An institution must outlast its current officeholder. A reviewer must be able to reconstruct an outcome without seeing unrelated private records.

**First milestone.** Demonstrate one synthetic decision from identity through certification, then recover it after a crash. A returning voter with current permission sees exactly one accepted receipt. A person with no access learns nothing about an investigator. A reviewer reproduces the certified tally without invoking an AI model. The demonstration has no effect on a real government.

**Why this first.** The [synthesis on memory](../memory/C-build.md) and [checks on power](../checks-on-power/C-build.md) independently converge on scoped reads, durable eligibility, ordered admission, and replay. The Python registry, reducer and impeachment journal already exist. The missing connection is a trustworthy path from current authority to one durable consequence. Solving that path once gives office turnover, hearings and authorized work a tested pattern.


## 2. Who must be able to do what

| Person or institution | Successful outcome | Evidence the system must retain |
|---|---|---|
| Returning participant | Resume the same ID with current grants and permitted memories. See what was accepted after a lost reply. | Versioned sources, visible records and receipt reference |
| Body member or presiding officer | Deliberate on a fixed question, act only within a term, and transfer duties without transferring personal credentials | Motion revision, certified seat, grant and institutional obligations |
| Investigator or custodian | Disqualify a conflicted panelist without exposing the roster | Restricted evidence plus a narrowly scoped derivative |
| Accused person and advocate | See and challenge evidence used against them and exercise an available appeal | Actual delivery, defense opportunity, recusals, findings, vote and remedy |
| Authorized auditor | Reconstruct close, count, decision and effect independently | Immutable source versions, attempts, cutoff, certificate and effect receipts |
| Owner or operator | Pause safely, restore without duplicating actions, inspect failures and withhold activation | Explicit readiness status, decision sources and unresolved exceptions |

## 3. Requirements and acceptance

All implementation choices below are proposed unless supported by the linked register. Research sources suggest tests and cannot settle law. Respect the status of individual entries in the [published register](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md). Use Python for application code and tests under [CON-100](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md#CON-100). Existing JavaScript check tooling stays in place. A rules language or a new general-purpose language would require separate evidence and authority. Keep the prototype interfaces narrow enough to test an alternate evaluator later without changing the record owners.

| ID and phase | Required behavior and falsifiable check | Implementation trail |
|---|---|---|
| <a id="r1"></a>R1 · First | [Register a canonical identity once](identity.md#01-population). Reauthorize every read, including after restore. A denied lookup and a missing one must expose the same view. A stale checkpoint must never confer new authority. | [P1.5](mechanisms.md#p1-5) · [P1.6](mechanisms.md#p1-6) · [P9.4](mechanisms.md#p9-4) · [P10.2](mechanisms.md#p10-2) |
| <a id="r2"></a>R2 · First | Enforce sealed eligibility before opening or accepting a vote. Refuse missing authority and protected classes. Keep the frozen roll distinct from capacity and representation. Show reservation races at the ceiling before claiming real enforcement. | [P1.3](mechanisms.md#p1-3) · [P1.4](mechanisms.md#p1-4) · [P2.3](mechanisms.md#p2-3) |
| <a id="r3"></a>R3 · First | Deliver a fixed question and full permitted evidence. Accept only the first valid typed choice. Incorrect input can be corrected while open. Reverse display order and race admission against close. The accepted choice must survive retry and restart. | [P2.2](mechanisms.md#p2-2) · [P2.5](mechanisms.md#p2-5) · [P2.7](mechanisms.md#p2-7) |
| <a id="r4"></a>R4 · First | Recompute the exact denominator from accepted voters and eligible unvoted opening members. Test zero, abstention, earlier and later disqualification, late restoration and one failed threshold. A failed decision may never execute. | [P2.1](mechanisms.md#p2-1) · [P2.4](mechanisms.md#p2-4) · [P2.6](mechanisms.md#p2-6) |
| <a id="r5"></a>R5 · First | Keep append-only domain records and an independent failure trail. Interrupt each durable step. Resume at most once by operation ID. When continuity or authorization cannot be proven, pause with a visible reason. | [P9.2](mechanisms.md#p9-2) · [P9.7](mechanisms.md#p9-7) · [P10.4](mechanisms.md#p10-4) |
| <a id="r6"></a>R6 · Institutional | Separate identity, voluntary membership, seat, office, powers and obligations. Refuse a stale chair, double occupancy and incompatible judicial service. Keep parties free to form, switch and dissolve in synthetic trials. Do not infer government power from a forum action. | [P3.1](mechanisms.md#p3-1) · [P3.4](mechanisms.md#p3-4) · [P7.2](mechanisms.md#p7-2) · [P11.1](mechanisms.md#p11-1) |
| <a id="r7"></a>R7 · Institutional | Model notice, ratification, rejection, elections, contingent selection, certified vacancies, caretaker limits and acceptance of a successor. Rejection must survive restart with zero subsequent elections or member reuse. | [P3.1](mechanisms.md#p3-1) · [P3.2](mechanisms.md#p3-2) · [P3.3](mechanisms.md#p3-3) |
| <a id="r8"></a>R8 · Institutional | A proposal, objection or vote alone cannot cause punishment. Log naturally occurring allegations. Separate investigation, accusation and trial. Record recusal, evidence actually received, defense opportunity, proof and vote independently. Wait when panels cannot be filled. | [P4.3](mechanisms.md#p4-3) · [P4.6](mechanisms.md#p4-6) · [P4.7](mechanisms.md#p4-7) · [P6.1](mechanisms.md#p6-1) |
| <a id="r9"></a>R9 · Institutional | Apply a final disposition once. Distinguish reversal for procedure from insufficient evidence. Keep removal, appeal, retirement and terminal action separate. After lawful termination preserve attribution and accepted votes while blocking new credentials and restoration. | [P6.2](mechanisms.md#p6-2) · [P6.4](mechanisms.md#p6-4) · [P6.8](mechanisms.md#p6-8) · [P9.3](mechanisms.md#p9-3) |
| <a id="r10"></a>R10 · Work | Carry a proposal through objection, authorization, staffing, execution, independent evidence and acceptance. Bind the exact artifact and effect. Replacing a person must preserve a surviving institution’s obligations. Reject stale authorization after turnover. | [P7.1](mechanisms.md#p7-1) · [P8.1](mechanisms.md#p8-1) · [P8.2](mechanisms.md#p8-2) · [P9.6](mechanisms.md#p9-6) |
| <a id="r11"></a>R11 · Information | [Filter by permission before retrieval](identity.md#05-restoration). Keep private notes, institutional records, exposure history and public corrections distinct. A reflection is a hypothesis. Repeat an A–B–A identity switch after a grant expires and with material beyond the recent window. | [P9.4](mechanisms.md#p9-4) · [P9.11](mechanisms.md#p9-11) · [P9.12](mechanisms.md#p9-12) · [P9.14](mechanisms.md#p9-14) |
| <a id="r12"></a>R12 · Control | Allocate opaque work centrally. Keep protected queues local. An independent checker stops objective violations. Send unsettled interpretation to its lawful authority. Crash between a committed effect and cursor advance. Reconcile before replay. | [P5.3](mechanisms.md#p5-3) · [P9.6](mechanisms.md#p9-6) · [P9.7](mechanisms.md#p9-7) · [P10.3](mechanisms.md#p10-3) |
| <a id="r13"></a>R13 · Economy and observation | Keep unaccepted offers, reservations, fulfilled work and study instrumentation separate. Demonstrate limited resources and unmet demand. Observe an event twice without creating a second event. No observer may change a governance outcome. | [P8.4](mechanisms.md#p8-4) · [P8.9](mechanisms.md#p8-9) · [P8.10](mechanisms.md#p8-10) · [P11.4](mechanisms.md#p11-4) |
| <a id="r14"></a>R14 · Optional inference | An agent may deliberate and freely choose a position. Software checks powers, counts, dates and accepted outcomes. Remove the phone mid-request. No acceptance or hidden change may follow. | [P10.7](mechanisms.md#p10-7) · [P12.6](mechanisms.md#p12-6) |

## 4. Release sequence and boundaries

1. **Reproduce and extend.** Verify current Python behavior against its tests and historical examples. Use the first implementation spec. Require R1–R5 on a small synthetic fixture before connecting live producers. A fake grant provider can establish plumbing only.
2. **Prove separation.** Run two restores with different keys and permissions. Repeat admissions over real process boundaries, test conflicting writers and prove sealed views. Use the [architecture checks](architecture.md) and the [independent review steps](plan.md). Do not promote a one-process demonstration.
3. **Build institutions.** Implement seats and term history, then leadership and caretaker transitions, then hearings and remedies. Reuse the impeachment service. Resolve legal gaps explicitly. Script adversarial cases only in test fixtures. Do not script actual party choices, misconduct or outcomes.
4. **Close the work cycle.** Tie a certified authorization to a versioned deliverable. Prove cancellation, turnover, failure recovery, audit and application of one consequence. Add economic, publication and observation paths using distinct owners.
5. **Evaluate an ongoing assembly.** Only after sufficient process and authority evidence, test autonomous participation, scheduling, pause, restart and resulting work on a fresh authorized population. Compare informed deliberation with matched individual revisions. Keep any rejected experiment closed. Do not infer a population rule from the size of a test group.

**Out of scope for the first milestone.** Production authority, autonomous deployment, a national election formula, new legal thresholds, automatic punishment, a new programming language, and selection of one phone model for all tasks. The S26 remains optional. A fresh independent check and owner acceptance remain separate from implementation.

## 5. Decisions that can block expansion

| Question | Safe behavior until settled | Source |
|---|---|---|
| What is the final founding population and applicable charter? | Require explicit inputs for any new formation. Keep recovered rules tagged as draft. | [P1.1](mechanisms.md#p1-1) · [P1.2](mechanisms.md#p1-2) |
| Who sees ordinary voter attribution and who can challenge a conflict? | Withhold unauthorized views. Do not treat special sealed attribution as a general rule or invent the adjudicator. | [Ballot visibility](mechanisms.md#p2-5) |
| Which committee selection, party standing or campaign powers exist? | Keep voluntary political association distinct from public office and protected grants. | [Delegated powers](mechanisms.md#p7-2) |
| Which remedy pauses execution and what happens on a split court? | Stop dependent effects that lack finality. Keep unadopted proposals distinct from an active rule. | [Appeal timeline](mechanisms.md#p6-7) |
| How are non-legislative work products accepted? | Use only a bounded synthetic operation until the issuer, reviewer and permitted result are identified. | [Institutional commitments](mechanisms.md#p8-1) |

## 6. How the system learns

For each finding, store a reproducible input and its governing source, classify whether it is a policy gap, implementation defect, prompt failure or research observation, and attach it to a mechanism in the [crosswalk](mechanisms.md). Check the issue and previous implementation before assigning a change. Freeze an expected result before rerunning the case. Keep the original failure, change one factor, replay previous regressions and evaluate unseen cases. A different reviewer checks the exact revision. Track valid completed decisions per minute, false acceptance, disclosure, duplicated effects, recovery time, and omitted decisive evidence separately. Zero unauthorized disclosures, duplicate accepted votes or effects, unsupported executions and divergent replays are mandatory in the defined release tests. An unattempted case is never a pass.
