# Memory — B. What Concord can use

## How to read this

Concord can use memory in two ways. Agents can consult authorized history when they deliberate and vote. Institutions can preserve the exact roll, eligibility decisions and accepted receipts needed to certify and recover a result. The first calls for behavioral experiments. The second calls for deterministic accounting and recovery tests. (inference)

The item statuses describe Concord’s records. **Decided** items appear as evidence for future design review only. **Source** identifies a recorded contract or design to carry into later work. **Open** identifies a research or verification question. Where the historical proposal and the delivered voting design differ, the item identifies which question the voting design already resolves.

The sorts and proposed tests are research judgments (inference). **Adopt** carries forward a method as a design or verification requirement. **Adapt** specifies the changes Concord would need. **Investigate** names the evidence that could settle the question. **Reject** gives the reason to decline a particular transfer. The strength column uses the CON-066 evidence ladder and the check status in accepted *Memory — A. Combined evidence*. A checked reproduction establishes what the inspected code, listing or artifact does within its reviewed scope. Concord acceptance is a separate step.

## Items

### Persistent identities and memory

**Decided.** `DECISIONS.md`, CON-005. The registry and current authoritative domain state control reconstruction. The design distinguishes durable governance identity, execution session, private memory and checkpoint.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of authority and memory across restart | **Investigate** | CoALA keeps working state in the agent and supplies selected values to each model call. The inspected soul.py release starts a fresh conversation on restart, and its focused and exhaustive answer paths receive different identity and history inputs. [GOV-198-C48] [R-GOV-362 B3] [R-GOV-362 A1.19] | Checked agent claim and reproductions | In a future review, restart the same identity through each execution path with a stale checkpoint and revoked session credentials. Verify registry identity, fresh authorization, private-history isolation and the inputs each path receives. Coverage costs grow with the number of execution paths. | Can Concord demonstrate continuity of identity and attributable history after a session ends under CON-005? |

### Total Recall, succession and final death

**Decided.** `DECISIONS.md`, CON-006. Total Recall changes a living identity’s residency and resources. A lawful successor has a distinct identity and keys. Terminal state is final.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of transfer provenance | **Investigate** | TerraLingua restores names and tags for existing agents and creates separately named offspring with inherited traits. Artifacts can survive their creators. [R-GOV-357 B4] [GOV-357-C07] [GOV-357-C08] | Checked agent reproduction and claims | Test Total Recall, an authorized transfer between living identities, and attempted restoration after terminal state. Verify the identity and keys in each case and trace each received item to its allowlisted source and transfer authority. The simulation illustrates distinct identities and inheritance. Concord’s authority rules come from CON-006. | Can the record distinguish resource recall, lawful transfer and terminal history even when stored material looks the same? |

### Identity and memory contract

**Source.** `docs/IDENTITY_PERSISTENCE_CONTRACT.md:82` (checkpoint envelope), `:106` (reconstruction) and `:189` (history and search).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Verify checkpoint provenance and replay from a committed position | **Adapt** | TerraLingua can fall back behind already appended records. RepuNet can select a partial save, and a complete save can omit context used in the next prompt. Concordia’s application-specific resume goes beyond its generic component load. [R-GOV-357 B3] [R-GOV-338 B3] [R-GOV-330 B3] | Checked agent reproductions | Treat a checkpoint as a candidate bound to identity, source versions, digest and a raw-history high-water mark. Validate current authority, replay the suffix, reconcile fields and record the selected checkpoint, replay range and conflicts. More provenance increases recovery work and makes missing inputs visible. | Which checkpoint is eligible, and what proves the reconstructed session reflects both committed history and current authority? |
| Search by historical relation and current permission | **Adapt** | Law in Silico’s pollution path can recover the facts and law at the incident turn. Reviewed systems also show that personal material can escape through a shared replay or export. [R-GOV-349 B7] [R-GOV-337 B6] [R-GOV-366 B6] | Checked agent reproductions | Index authorized metadata for what was available at the time, private longitudinal memory and retrospective information. Resolve each reference through its owning domain under current permission. Test a superseded rule, expired access and a protected record whose existence is restricted. Two-stage lookup adds latency and explicit unavailable results. | Can search establish what an identity could know at the time while applying present access rules? |

### Typed memory, associative retrieval and reflection

**Open.** `docs/GENERATIVE_AGENTS_ANALYSIS.md:250`–`:251` (audit history and memory), `:274` (E1), §9 (E3) and `:313`–`:314` (retrieval and reflection).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Typed, source-linked memory | **Adapt** | CoALA distinguishes writable experience from read-only reference knowledge. Generative Agents links reflections to supporting records, while the survey identifies loss of attribution and residual copies after consolidation or removal. [GOV-198-C50] [GOV-329-C11] [GOV-368-C13] [GOV-368-C14] | Checked and unchecked agent claims | Separate observations, plans, reflections and institutional records in the data model. Give derived entries source revisions, visibility and supersession links. Apply authorization before ranking and track where protected derivatives persist. This supports correction and review at the cost of more lineage and retention bookkeeping. | Which parts of an associative stream fit Concord’s private memory, authoritative record and known-at-the-time requirements? |
| Associative retrieval under a fixed context budget | **Investigate** | The inspected ranked and ordinary keyword paths in Generative Agents differ. TerraLingua’s longer-history condition had shorter population longevity, and Emergence World observed a context-filling retrieval failure in one trajectory. [R-GOV-329 A1.8] [R-GOV-329 A1.9] [R-GOV-329 A1.10] [GOV-357-C15] [GOV-357-C18] [GOV-374-C26] [GOV-374-C59] | Checked agent reproductions, tests and claim | In E1, compare ranked retrieval with lexical, recency-only and observations-only baselines using the same authorized records and token budget. Include a synthetic protected record in the test corpus and verify that its content and restricted metadata stay inaccessible to the voter. Under §10, ranked retrieval must outperform both lexical and recency baselines without protected-data leakage. Measure factual recall, attribution, contradictions, latency and context-length failures on fresh trajectories and inherited state. | Does associative retrieval improve recall and attribution while enforcing Concord’s access boundaries? |
| Reflection as a source-linked hypothesis | **Investigate** | Generative Agents’ reflection comparison used memories from the full architecture’s run. In participatory budgeting, the ballot request received the earlier reflection through memory. Neither tested model showed a statistically significant improvement in individual similarity to human ballots. [GOV-329-C20] [GOV-329-C23] [GOV-331-C14] [R-GOV-331 A16] [R-GOV-331 A28] | Checked agent tests, claim and reproductions | In E1, compare generated reflections, verified summaries and observations alone for factual accuracy. In E3, follow a mistaken reflection through correction, later retrieval and restart. Measure whether the error persists and how often it propagates into later reflections or decisions. Retain links to supporting records so an evaluator can trace each conclusion. | Does reflection improve reasoning or recall, and when does it preserve a mistake across later decisions? |
| Generated summaries as the sole authoritative record | **Reject** | Consolidation can drop attribution. Civil Court retains stage summaries, while reviewed retrieval hits and law revisions lack persistent identifiers. [GOV-368-C13] [R-GOV-367 B7] [R-GOV-367 B9] | Unchecked agent claim and checked agent reproductions | A summary can economize on context. Using it as the sole record would lose the source versions needed to substantiate historical claims and recover later decisions. | How far can compression go under Concord’s audit-history and memory requirements? |

### Recovery and exposure history

**Decided.** `DECISIONS.md`, CON-041. Backups preserve domain separation, recovery depends on trustworthy authorities, and attributable exposure history survives prospective access expiry.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of protected restore and exposure evidence | **Investigate** | AgentSociety’s common checkpoint includes mailboxes. An Emergence World research trace contains diary material. In the mixed-world stress run, quarantine followed some searches and storage of exposed material. [R-GOV-337 B6] [R-GOV-366 B6] [GOV-374-C23] [GOV-374-C59] | Checked agent reproductions, test and claim | Restore a protected-domain fixture and verify that current access expires, permitted exposure evidence survives and public or unrelated backup readers see neither payload nor restricted metadata. Retaining exposure evidence creates sensitive metadata with its own custody needs. | Can a recovery prove what was disclosed without restoring obsolete access or expanding who can see the evidence? |

### Archivist and record types

**Decided.** `DECISIONS.md`, CON-042. The Archivist controls publication, record types remain distinct, and corrections append attributable links.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of version-linked corrections | **Investigate** | CivilServant replays removals and approvals to derive visibility, with its final cutoff unverified. TerraLingua records prior and new artifact versions and a payload digest. [R-GOV-324 A1.10] [R-GOV-357 B7] | Checked human and agent reproductions | Test an original, an authorized correction and a restored serving projection. Compare the record served at each specified cutoff with the entry and correction versions retained by their custodians. Linked versions make the history inspectable and require scoped access to the links. | Can an authorized reviewer recover which version was served and which correction superseded it? |

### Failure and disclosure ledgers

**Decided.** `DECISIONS.md`, CON-043. Failure records and exact authorized disclosure packages have distinct protected custody.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of ledger survival and audience isolation | **Investigate** | GUARDIAN changes enforcement state before its audit write. MegaBike can continue after a failed append. An Emergence World trace includes material from a personal diary. [R-GOV-344 B3] [R-GOV-376 B3] [R-GOV-366 B6] | Checked agent reproductions | Test a rolled-back action, rejected authentication and a successful redacted disclosure. Check that each authorized audience can verify its own evidence and that public entries, search and exports reveal no protected failure details. Separate custody makes reconciliation more involved. | Does each ledger retain the evidence CON-043 assigns it through failure, disclosure and recovery? |

### Audit outage and admitted effects

**Decided.** `DECISIONS.md`, CON-046. Preserve admitted work, pause effects when required audit collection is unavailable, and resume without duplicate effects or fabricated receipts.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of pause, resume and ambiguous completion | **Investigate** | The rollback-recovery survey requires accounting for externally visible effects. Reviewed agent paths show state mutation before audit, failed appends with continued progress, and retry or quarantine in observer delivery. [GOV-282-C54] [GOV-282-C55] [R-GOV-344 B3] [R-GOV-376 B3] [R-GOV-381 B3] | Checked formal claims and agent reproductions | Interrupt before effect, after commit but before receipt delivery, and during reconciliation. Verify durable admitted scope, one committed effect and explicit treatment of unknown outcomes. Dependence on the required collector can delay completion. | Can a future implementation recover the exact outcome while enforcing the CON-046 pause? |

### Archivist append store and audit ordering

**Source.** `docs/design/ARCHIVIST_PUBLICATION.md:79` (R5).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Verify append and audit ordering in the standalone fixture | **Adapt** | Versioned events provide explicit provenance in TerraLingua. GUARDIAN illustrates a state change before audit, and the recovery survey explains why externally visible effects need recoverable issuing state. [R-GOV-357 B7] [R-GOV-344 B3] [GOV-282-C55] | Checked agent reproductions and formal claim | Use R5’s restricted writer and separate local collector. Bind intent to the operation, distinguish intent from completion, and exercise rollback and collector replacement. Verify that public positions are assigned only to successful public appends. This fixture covers local sequencing and leaves remote coordination for separate verification. | Can the R5 fixture enforce immutable publication and exact audit ordering at its specified failure boundaries? |

### Archivist privacy, correction and acceptance evidence

**Source.** `docs/design/ARCHIVIST_PUBLICATION.md:116` (R6).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Verify the authorized package and the view served after correction | **Adapt** | CivilServant derives serving visibility from ordered actions. Emergence World’s sampled exports show how a private write can become visible in research output. [R-GOV-324 A1.10] [R-GOV-366 B6] | Checked human and agent reproductions | Preserve the exact approved package and version under its proper authority. Exercise correction and index rebuild with protected test markers, checking IDs, counts, search, caches and exports for disclosures. Separate evidence of committed publication from index freshness. | Which R6 observations establish that only authorized material was published and that a correction reached the serving views? |

### Append-only identity history

**Open.** `docs/proposals/GOVERNMENT_RECORDS.md:57` (C3).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Derive lifecycle state from versioned events | **Adapt** | Emergence World’s trace links versions across a rename. TerraLingua restores tags and names together, and its artifact history records version changes. [R-GOV-366 B4] [R-GOV-357 B4] [R-GOV-357 B7] | Checked agent reproductions | Apply the versioned transition pattern to immutable identity facts and attributable lifecycle events. Rebuild the current projection and test terminal history across migration, duplicate delivery and supported write paths. A projection adds replay and validation work. | Can C3 preserve identity history and enforce terminal state across rebuilds and migrations? |

### Failure trace after rollback

**Open.** `docs/proposals/GOVERNMENT_RECORDS.md:65` (C11).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Durable failure evidence outside the failed effect transaction | **Adapt** | MegaBike reports append failures and continues. AgentVillage retries transient observer failures and quarantines rejected batches. [R-GOV-376 B3] [R-GOV-381 B3] | Checked agent reproductions | Retain an attributable failure category in the authorized ledger, correlated by operation or attempt ID. Test rollback, lost reply and interruption before failure recording. If the committed outcome is ambiguous, reconcile it before retry. Independent persistence gives the failure evidence a route to survive rollback and adds a recovery boundary. | Can C11 preserve a failure trace while keeping rejection, uncertain outcome and acceptance distinguishable? |

### Existing record patterns and shared kernel

**Open.** `docs/proposals/GOVERNMENT_RECORDS.md:66` (C12) and `:126` (§4).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Domain-local event, command and delivery primitives | **Adapt** | TerraLingua links selection, prompt and receipt and can recover a checkpoint behind its append stream. The rollback survey requires accounting for prior external effects. [R-GOV-357 B7] [R-GOV-357 B3] [GOV-282-C54] | Checked agent reproductions and formal claim | Evaluate C12’s operation, event and delivery patterns in each authorized writer boundary. Bind operation ID, expected version, effect and outcome. Restore from a committed position and reconcile delivery against the original operation. Resolve §4’s canonical encoding and repeat-consumption questions with compatibility cases. Shared code reduces repeated logic while each domain retains its own recovery obligations. | Which parts of C12 can become reusable kernel primitives with verifiable replay, permissions and delivery? |
| Storage-engine comparison | **Investigate** | AgentSociety v1 combines SQL and filesystem storage. Its v2 replay reader queries JSONL shards through DuckDB. [R-GOV-337 B1] | Checked agent reproduction | Compare a domain-owned SQLite writer and rebuildable search projection with a client/server option using the same representative concurrency, backup and restart workload. Measure write contention, recovery time, and whether outbox and cursor reconciliation preserves committed effects. | Which storage arrangement meets the kernel’s workload and domain recovery requirements? |

### Scheduler and checker separation

**Decided.** `DECISIONS.md`, CON-022.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of an attributable allocation input | **Investigate** | CoALA supplies selected working values to model calls. TerraLingua links action context and receipts, with incomplete retry history. [GOV-198-C48] [R-GOV-357 B7] [R-GOV-357 B9] | Checked agent claim and reproductions | Check whether the recorded policy generation, permitted workload and continuity inputs, and checker outcome suffice to explain an allocation. In the fixture, give global capacity allocation only the opaque inputs allowed by CON-022 and verify that a protected mission stays undisclosed. | Can a checker reconstruct which inputs and policy governed allocation while preserving protected scheduling boundaries? |

### Scheduler continuity and change

**Decided.** `DECISIONS.md`, CON-023. Checker continuity and work handoff are specified in `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md` §§7–9.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of checker failover and interrupted work handoff | **Investigate** | Concordia’s generic reload restarts the sequential loop, while an application example carries game and seat position. TerraLingua can restore from behind the append log. [R-GOV-330 B3] [R-GOV-357 B3] | Checked agent reproductions | Fail over the primary with one pending proposal and one with a completed valid result. Verify that the approved same-domain standby checks only the pending proposal and that affected ordinary work freezes at safe checkpoints when both checkers are unavailable. In a separate interrupted-handoff fixture, verify the domain-confirmed checkpoint, the incoming participant’s current qualification and authority, a new proposal and checker result for the changed assignment, and explicit acceptance linked to both intervals. Include consecutive voluntarily donated intervals. These cases require distinct checker and domain records. | Can Concord verify checker failover and the ordinary-work freeze, and recover a work handoff with the required checkpoint and acceptance? |

### Later adaptive scheduler requirements

**Decided.** `DECISIONS.md`, CON-024.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of policy lineage and rollback | **Investigate** | TerraLingua records version changes, digests and action links. Its per-decision record leaves the full retry exchange unavailable. [R-GOV-357 B7] [R-GOV-357 B9] | Checked agent reproductions | In a future shadow comparison, retain approved policy version, permitted inputs, allocation, checker outcome and fallback position. Verify that a restart selects the same approved policy and that the deterministic fallback reconstructs its own decisions. Extra lineage costs storage and review effort. | Can a policy switch and rollback be reconstructed under the approved-policy and explanation requirements? |

### Scheduler candidate selection

**Decided.** `DECISIONS.md`, CON-025 preserves candidate non-selection.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future comparative review with pinned inputs and outputs | **Investigate** | VoteSim’s comparison omits the cohort tag from input lookup and output naming. TerraLingua’s fallback can start behind the recorded history. [R-GOV-379 B7] [R-GOV-357 B3] | Checked agent reproductions | Replay pinned workload revisions and interruption traces against the deterministic baseline and each candidate under evaluation. Compare results with the exact candidate version and input set. Reproducible inputs increase fixture effort and make comparisons attributable to the intended candidate. | What record would make a future candidate comparison interpretable without selecting a scheduler now? |

### Unranked scheduler goals

**Open.** `DECISIONS.md`, CON-081.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Compare scheduling outcomes separately on the same history | **Investigate** | TerraLingua’s longer history coincided with shorter population longevity and more energy giving. The recovery survey distinguishes consistent restoration from identical subsequent execution. [GOV-357-C15] [GOV-357-C18] [GOV-357-C48] [GOV-282-C64] | Checked and unchecked agent tests, checked formal claim | Use fixed demand, eligibility and outage traces to measure continuity, fair rotation, starvation and handoffs separately. Show a concrete conflict if one persists across controlled comparisons. The ecology study motivates keeping outcomes distinct and supplies no scheduler ranking. | Does observed performance require an owner choice among the unranked goals in CON-081? |

### Memory and voting: Electorate and exact arithmetic

**Decided.** `DECISIONS.md`, CON-011. The frozen opening roll and disjoint counted sets determine the integer-exact denominator and threshold.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of identity-set accounting and exact thresholds | **Investigate** | The republican simulator requires 17 for a two-thirds override with 24 seats. The printed AgentCity listing increments support on repeated calls without checking whether the caller already voted. [R-GOV-372 A1.13] [R-GOV-361 A1.81] | Checked agent reproductions | Verify two thirds at `D=24`, zero denominator, duplicate identity attempts, abstention and post-ballot disqualification. Reconstruct membership in `B` and `U` from authorized records as well as checking the totals. Set-level fixtures require protected identities or synthetic substitutes. | Can the exact CON-011 result be reproduced from the roll and electorate evidence? |

### Memory and voting: Population ceiling and dual census

**Decided.** `DECISIONS.md`, CON-008. The phase representation census, live capacity census and opening roll have distinct purposes.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of separate population snapshots and cutoff provenance | **Investigate** | The Emergence World paper specifies citizens alive at submission, while the governance guide leaves the snapshot time unspecified. The European Parliament release uses dated affiliation joins. [GOV-374-C04] [R-GOV-366 A22] [R-GOV-340 B7] | Checked agent claims and reproduction | Replay a lifecycle change across a phase cutoff and an election opening. Verify the independently identified census and roll revisions, with capacity and the recovery reserve reconciled inside their authorized boundary. Extra cutoff records make the origin of each population view explicit. | Can a reviewer establish which population history produced representation, capacity and franchise views at their respective cutoffs? |

### Memory and voting: Secret investigators and census opacity

**Decided.** `DECISIONS.md`, CON-009. Secret investigators are nonvoting and stay outside political rolls and `B/U/D`. Census disclosure is scoped.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of privacy across projections and restore | **Investigate** | AgentSociety combines mailbox state in a common checkpoint. VoteSim omits voter IDs from party excerpts while other outputs retain identity-linked records. Formal secrecy over a run can fail despite a later state concealing the action. [R-GOV-337 B6] [R-GOV-379 B6] [GOV-255-C29] | Checked agent reproductions and formal claim | Test roll, tally, public allocation, export and backup recovery with synthetic protected identities. Inspect linkable identifiers, counts and downstream joins. Include a previously authorized view whose access has since expired. Broader coverage increases the number of reader and export paths to check. | Can permitted projections and replay preserve covert exclusion and census opacity across time? |

### Memory and voting: Identity creation routes

**Decided.** `DECISIONS.md`, CON-010. Elected-Executive authorization and an agent-initiated petition are distinct creation routes.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Future design review of attributable creation and later eligibility | **Investigate** | TerraLingua links actions and receipts by selection identifier. The formal commit design preserves a roster value across recovery when needed. [R-GOV-357 B7] [GOV-268-C35] [GOV-268-C36] [GOV-268-C38] | Checked agent reproduction and formal claims | Test both lawful creation routes, a retry after an ambiguous reply and a creation after an election roll was frozen. Check the source authorization, committed creation revision and later eligibility consumption. Provenance supports review without inventing a petition threshold. | Can replay establish which lawful route created an identity and which subsequent election records could include it? |

### Memory and voting: Admission, accounting and recovery contract

**Source.** `docs/design/POPULATION_VOTING_BOUNDARIES.md:57` (§5), `:78` (§6) and `:111` (§8).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Exact certification replay as an acceptance criterion | **Adopt** | VoteSim’s comparative JSON omits intermediate parliamentary drafts and MPs’ votes on those drafts. It retains other individual ballots, opinions and scores linked by voter ID. The comparison can select the wrong configured cohort. AgentVillage can redraw cards after restart, while authoritative service accounting remains unverified. [R-GOV-379 A1.47] [R-GOV-379 B6] [R-GOV-379 B7] [R-GOV-381 B3] [R-GOV-381 B6] | Checked agent reproductions | Require the same certified result from election ID, roll revision, exact accepted receipt set and digest, eligibility cutoff and cursor, authoritative close revision and order, `B/U/D`, threshold-policy generation and result digest. Exercise abstention, later disqualification, restoration around close and an interrupted admission. Keep the replay inputs under their authorized custodians. | Can an authorized reviewer reproduce the certified outcome with the exact evidence required by §§5–6 after restart? |
| Authorized decision-context manifest for voting research | **Adapt** | TerraLingua saves rendered decision context with an incomplete retry record. The budgeting exports expose a different displayed budget from the paper and a tally joined in a different project ID space. The European Parliament output omits the full prompt and speech order. [R-GOV-357 B9] [R-GOV-331 A3] [R-GOV-331 A19] [R-GOV-331 B9] [R-GOV-340 B9] | Checked agent reproductions | For authorized experiments, record ordered source revisions, proposal and model versions, prompt template, truncation and redaction, and call and retry IDs. Bind the rendered input digest and retain exact text only where authorized. Record missing or inaccessible inputs explicitly. Richer capture increases storage and disclosure risk. | When comparing votes, can a reviewer establish what each voter saw while certifying ballots solely from the contract’s authoritative inputs? |

### Memory and voting: Ballot close and revocation order

**Open for implementation verification.** `docs/proposals/GOVERNMENT_RECORDS.md:61` (C7) and `:430` (Q6). `docs/design/POPULATION_VOTING_BOUNDARIES.md:57` resolves the historical ordering question in the delivered design.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Serialize admission and close and verify recovery of the winner | **Adapt** | A formal transaction-commit design persists acceptance before sending it and can carry a prior roster into recovery. The rollback survey requires recoverable evidence for external effects. [GOV-268-C35] [GOV-268-C36] [GOV-268-C38] [GOV-282-C55] | Checked formal claims | Apply the durable order at Concord’s authoritative admission point. Test both commit orders with identical client timestamps. Admission first may complete under its bound scope after close or later revocation, subject to safety and domain checks. Close first prevents admission. Include revocation before admission and interruption before the reply. Serialization adds contention at close. | Can C7 enforce the recorded ordering rule and replay the same result through revocation and restart? |

### Memory and voting: Receipt binding

**Open for implementation verification.** `docs/proposals/GOVERNMENT_RECORDS.md:62` (C8). The required evidence is specified by `docs/design/POPULATION_VOTING_BOUNDARIES.md:57` and `:78`.

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Immutable first valid receipt bound to the exact admission evidence | **Adapt** | AgentVillage’s later referendum client checks tapper ownership and updates after an accepted response. Its separate rating flow recovers card state. The budgeting study’s ID remapping shows why the identifier space used for counting must be explicit. [R-GOV-381 A1.14] [R-GOV-381 B3] [R-GOV-331 A19] | Checked agent reproductions | Bind election and canonical voter, attempt, normalized source and choice, roll revision, consumed eligibility evidence and source revision, authority and policy generation, admission order, observed close revision and digest. Test duplicate, late and malformed attempts, a mismatched roll or authority revision and a lost reply. The immutable receipt adds durable linkage that requires scoped custody. | Does the original C8 receipt prove which valid ballot was admitted on which roll and authority, including after retry? |

### Memory and voting: Secret or roll-call ballot

**Open.** `docs/proposals/GOVERNMENT_RECORDS.md:425` (Q1).

| Method | Sort | Evidence (traces from A) | Strength | Trade-offs | Concord question it answers |
|---|---|---|---|---|---|
| Trace ballot visibility and attribution by body and ballot type | **Investigate** | Human administrative final votes provide an attributed record. Human election records distinguish access to voter documentation, marked ballots and unnamed choices. NomicLaw exports named votes and reasons, and VoteSim retains joins and shows named votes to the next drafter. [GOV-096-C16] [GOV-252-C12] [R-GOV-342 B6] [R-GOV-379 B6] [GOV-255-C29] | Checked human and formal claims and agent reproductions | Recover the controlling rule for each ballot type. Then test who can link identity to choice across receipts, prompts, rationales, exports, backups and authorized review. Attributed records support accountability and can expose earlier choices to social pressure. A secret ballot design requires evidence about linkability over the full record lifecycle. | Which ordinary ballots permit attribution, to whom and at which stage? |
| Separate the effects of personal memory, disclosed reputation and disclosed prior votes | **Investigate** | In the formal constitutional simulation, voters use remembered payoffs to evaluate rules. In 2-LAMA, assistants retain the group’s adopted limit and its later performance, even when that limit differs from their own proposal. They retrieve cases to inform later proposals, which the group then votes on. The experiment reports tighter common limits under substantial norm deviation. Emergence World reports commitments and social pressure in single trajectories. GovSimElect exposes earlier results to challengers. The cascade result depends on what the next decision-maker sees. Human institutional studies link accumulated precedent to experienced delegates’ reputations for honoring commitments and associate anticipated questioning and disapproval with turnout. These human findings supply no estimate of reputation’s effect on ballot choice. (inference) [GOV-037-C30] [GOV-037-C12] [GOV-025-C08] [GOV-025-C42] [GOV-025-C21] [GOV-025-C25] [GOV-374-C32] [GOV-374-C59] [R-GOV-363 A1.25] [GOV-160-C03] [GOV-160-C08] [GOV-095-C54] [GOV-057-C19] | Checked formal and agent claims and tests, human claims, and agent reproduction | In an E1 extension using synthetic ballots, independently vary access to the voter’s own history of outcomes and dealings with a delegate, reputation information disclosed by others, and peers’ prior votes. Hold the roster, proposals, speech exposure and model conditions fixed. Measure participation and abstention separately from ballot choice, dissent and aggregate outcomes. Full attribution can change later deliberation as well as what reviewers can verify. | How do personal experience, others’ reports about a delegate and disclosure of earlier votes affect whether an agent votes and what it chooses? |
| Compare full, truncated and source-linked summary contexts on the same measure | **Investigate** | PAA reports a benefit from sampling twenty historical votes as training data grew, while supplying all training votes degraded prediction. NomicLaw’s volatility counts switches of the targeted seat across rounds with fresh proposals. Its same-model groups have five seats and one run per model per vignette. Its mixed-model groups have ten seats and six runs per vignette. The reviewed prompt includes each voter’s buffer and a recent shared winner and status summary. Point of Order reports lower stance/vote consistency in its action-tag condition. [GOV-336-C17] [GOV-342-C03] [GOV-342-C04] [GOV-342-C12] [R-GOV-342 A22] [R-GOV-342 B9] [GOV-350-C22] | Checked agent design claims, tests and reproductions, and unchecked agent test | Repeat decisions on the same proposition with matched voters and exposure. Compare full authorized history, fixed-budget retrieval and verified summaries. Measure vote reversals, factual recall, missing corrections and consistency across retries. Report parse failures as their own outcomes. Context size, accuracy and exposure cost can vary independently. | Does forgetting or summarisation change votes on the same question under comparable conditions? |

## Open questions answered or sharpened

These answers and tests are inferences from A and the cited Concord design records. Round 3’s questions are in `SYNTHESIS-round3.md` §3. Government Records Q1–Q8 are in `docs/proposals/GOVERNMENT_RECORDS.md:423`–`:432`.

- **Storage engine and separate stores, including Q3.** Checks on power B identifies the alternatives for House and Senate proceedings. Memory adds a restore test at `CHARGED` that verifies writer separation, the exact procedural revision received, and evidence custody after interruption. Compare that result for distinct principals on a procedural stream and for a handoff between stores. AgentSociety provides implementation examples for SQL and file replay. Concord’s engine choice still depends on measured contention, backup isolation and recoverability. [R-GOV-337 B1] [R-GOV-337 B6] [R-GOV-357 B3]
- **Shared record kernel and mandatory recording failure.** Checks on power B distinguishes admitted work with no effect, a committed effect with a pending receipt, and an unknown outcome. Memory adds an explicit recovery position, source versions and comparison to the committed operation before retry. Test restoration behind the append stream and collector replacement with a stale delivery marker. CON-046 establishes the pause. The open question is which durable records prove safe resumption. [R-GOV-357 B3] [R-GOV-344 B3] [R-GOV-381 B3] [GOV-282-C54]
- **References across stores.** A historical reference should resolve to the exact authorized revision consumed, with an explicit unavailable outcome when it cannot be resolved. The wrong-cohort VoteSim path motivates testing collisions among identifiers whose scope or revision differs. For the C4 chain in Checks on power B, retain the exact resolution revision and authorized source references for the proposing act and affirmative receipts, together with the stay or finality record used on replay. [R-GOV-357 B7] [R-GOV-349 B7] [R-GOV-379 B7]
- **Permanent history, protected information and Q2.** Checks on power B’s *Archivist remedy bindings* covers authority over serving remedies. Memory adds proof of the exact version served, the authorized disclosure and any later correction. Q2 still needs a governing source for use of covert identities outside sealed custody. Once recovered, test whether search, aliases, exports, join keys or backups link an authorized external act to a protected identity. [R-GOV-324 A1.10] [R-GOV-366 B4] [R-GOV-366 B6] [GOV-255-C29]
- **Message delivery records.** Checks on power B asks for proof of access where it starts a defense or appeal window. The memory contribution is to distinguish intended recipient, accepted send, delivery, read and unknown outcomes by stable operation and recipient references. Test an unresolved destination, a retry and a recovered inbox. Keep recipient and delivery metadata within their authorized audience. [R-GOV-366 B8] [GOV-282-C54]
- **Context source records.** TerraLingua saves the rendered user prompt while omitting the full retry exchange from its decision record. The European Parliament result files omit complete prompts and speech order. The budgeting exports retain rendered context and both reflection turns, with source-row IDs absent from the ballot fields. (inference) Bind captured bytes to a digest and preserve ordered source revisions, the applicable rule or template, context limits, retry lineage and capture status. Use the preserved inputs to verify mechanical steps in a decision replay. A fresh model call answers a separate behavioral question. [R-GOV-357 B9] [R-GOV-340 B9] [R-GOV-331 B9]
- **Names, tags and relational structure.** Use stable identity and time-bounded aliases for historical lookup. Record offices and membership against their constituting act and effective interval. Attribute a reputation or inferred relationship to its observer, inputs and time. A versioned rename and a subjective peer rating support different questions. Test rename, succession and overlapping assignments through restart. General tag semantics remain open. [R-GOV-366 B4] [R-GOV-357 B4] [R-GOV-338 B5] [GOV-222-C30]
- **Q1, ordinary ballot visibility.** Recover the rule for each body and ballot type. Checks on power B already distinguishes the proposing presiding officer and authenticated affirmative voters in the C4 attribution chain. Memory adds a test that authorized reviewers can recover that exact attribution while ordinary ballot prompts, exports and restore preserve the separately applicable visibility rule. The evidence leaves the policy choice for ordinary elections open. [GOV-096-C16] [GOV-252-C12] [R-GOV-379 B6] [GOV-255-C29]
- **Q4 and Q5, evidence custody for possible oversight bodies.** Checks on power B treats compulsory process and Scrutinizer scope as conditional on authority. Memory adds a restore test for a case-scoped authorized derivative and its exact source revision. For a public-read-plus-notice Scrutinizer, test whether historical public versions and attributable notice outcomes suffice for any assigned duties. [R-GOV-349 B7] [R-GOV-366 B8] [R-GOV-324 A1.10]
- **Q6, same-instant close.** Checks on power B identifies the delivered rule. Durable admission first permits completion under the bound scope subject to safety and validity checks. Durable close first prevents admission. Matching timestamps carry no independent effect. Memory adds a restart comparison of the original receipt or rejection, eligibility cutoff and cursor, and certified result for both commit orders. [GOV-268-C36] [GOV-268-C38] [GOV-282-C55] [R-GOV-379 A1.47]
- **Q7, CRA recovery reserve.** Checks on power B identifies JON-59’s policy ownership and the population authority’s atomic capacity effect. Memory adds testing that a durable reservation and its consumption can be distinguished after a lost reply or restart. Preserve `K=1` during routine creation and test exactly one consumption for an authorized exceptional request once the specific grant is established. Recovery authority and physical placement remain separate questions. `docs/design/POPULATION_VOTING_BOUNDARIES.md:93`. [GOV-268-C35] [GOV-268-C36] [GOV-282-C54]
- **Q8, founding baseline and record provenance.** `DECISIONS.md`, CON-097 supersedes the inherited forty-founder baseline and records that the owner will set the number before launch. The relevant memory requirement is to identify the actual initial registry revision and policy generation in later census and roll replay. A supplies no basis for selecting the number. [R-GOV-379 B7]
- **E1, component causality and believability or accuracy.** Follow the recorded memory, reflection and planning factorial across fresh and inherited trajectories. Add a matched ballot study with independent interventions on available personal history, authorized shared history and summary or retrieval policy. Track provenance, factual accuracy and contradiction alongside repeated choices on the same measure. The studies in A motivate those comparisons and leave the effect of each component on Concord votes unestimated. `docs/GENERATIVE_AGENTS_ANALYSIS.md:274`. [GOV-329-C20] [GOV-329-C23] [GOV-331-C14] [GOV-336-C17] [R-GOV-342 B9] [GOV-374-C59]

## Limits

- Concord references were checked on Develo at `318d4f6`. Government Records describes historical findings and proposals. Where Q6 or C8 overlaps the delivered voting design, the design supplies the requirements and combined implementation verification remains open.
- B draws research evidence from accepted A. A’s independent recheck passed with two minor clarifications. The participatory-budgeting result concerns individual similarity to human ballots. The 2-LAMA transfer draws on case reuse and retained outcomes. Round 1’s nine-paper write-up is absent from disk. A also records missing full study material for the Habermas Machine and a missing PAA appendix.
- No evidence cell relies on an unresolved review flag. A records that the VoteSim B7 report flag was resolved and that the cohort-input and output-path defects remain findings about the reviewed release. AgentCity evidence comes from a printed listing. AgentVillage’s ballot evidence concerns the later reviewed implementation and leaves authoritative service tally and secrecy unverified. Some behavioral tests and survey claims cited here are unchecked, as marked in their rows.
- Some combined reading outputs were truncated. Narrower reads recovered the affected passages. Ripgrep was unavailable, and the first scheduler-contract lookup used the wrong directory. Local text searches located the contract under `docs/` and recovered the required clauses. The independent B check returned **REVISE** on the draft. The independent recheck of this corrected document, the proposed experiments and runtime verification remain pending.

Corrections after check: Separated checker failover from work handoff and retained the ordinary-work freeze. Kept CoALA C48 for continuity and used C50 for read-only reference knowledge and writable experience. Added E1’s lexical and recency performance gate and protected-record test, and used E3 to track a mistaken reflection through correction, retrieval and restart. Specified that VoteSim’s comparative JSON omits per-round MP votes on drafts and retains other voter-linked ballots. Used 2-LAMA C08 and C42 for case retrieval and retention of the adopted limit and its later performance, and distinguished later proposals from the group vote. Added the trace showing that the budgeting reflection reached the ballot request. Added the human reputation and turnout evidence and separated personal experience, disclosed reputation, participation and choice in the proposed experiment. Added NomicLaw’s group sizes, replication counts and seat-switch definition with their evidence tags. Removed the AgentVillage B9 trace outside accepted A and marked the context-digest proposal as inference.