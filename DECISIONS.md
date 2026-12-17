# Concord decisions

**Decision register · source coverage 2026-09-24.** Canonical location: `ptown16801-lang/concord`, `Develo`, `/DECISIONS.md`. This register is published in the default branch. Individual entries retain their recorded scope, acceptance, implementation, and evidence limits. A copy on another branch may contain proposed changes; compare its exact revision with the default before relying on it. Publication does not adopt a proposal, approve unrelated product branches, or establish deployment.

Later explicit owner corrections control over conflicting summaries. Acceptance is
separate from implementation, verification, publication and execution permission.
Accepted entries below cite recorded acceptance or a source explicitly identifying the
rule as adopted; inherited decisions with missing original interview dates say so.
This is not a new constitution, a production-security certificate or a waiver of holds.
No decision is adopted merely because it was merged, tested, filed or marked Done.

Read [source register](docs/decisions/SOURCES.md), [reconciliation](docs/decisions/RECONCILIATION.md),
[maintenance workflow](docs/decisions/WORKFLOW.md), [validation](docs/decisions/VALIDATION.md)
and [publication receipt](docs/decisions/RECEIPT.md). The [difference audit](docs/decisions/RECONCILIATION_AUDIT_2026-09-24.md)
records later cross-thread changes and their disposition. Exact supporting text is retained
as dated evidence, including failed/rejected drafts. Generated [current summary](CURRENT_DECISIONS.md)
is navigation only. Each entry's acceptance, sources, implementation, verification and
rationale, and the retired and unsettled entries, are in the [decision ledger](DECISION-LEDGER.md).

## Navigation

- [Identity and constitutional foundation](#identity-and-constitutional-foundation)
- [Resolved governance questions](#resolved-governance-questions)
- [Security, publication and agreements](#security-publication-and-agreements)
- [Economy](#economy)
- [Interface, archives and research](#interface-archives-and-research)
- [Roles, holds and maintenance](#roles-holds-and-maintenance)
- [Unresolved evidence and preserved history](#unresolved-evidence-and-preserved-history)

## Identifier preservation

New `CON-###` IDs identify this consolidation’s entries; they do not overwrite older
IDs. Existing `ECON-01`, `ECON-02`, `ECON-03` retain their identities. Subsystem IDs
(such as coin `INV-01`–`INV-31`) remain namespaced by their exact source; see the mapping
in RECONCILIATION.md. Historical mapping records `DEC-004` = player-state ownership,
`DEC-007` = authoritative game persistence/exports, `DEC-008` = protected government
datastores. An earlier persistence proposal reused DEC-004; do not use that collision
as a second definition. Full original DEC wording/scope is not independently recovered,
so no unknown DEC identifier is reallocated or silently promoted here.

Existing CONCORD-WF-001 identifies the local role-workflow proposal covered by
CON-071. It is a distinct source decision, not a renumbered CON entry.

## Identity and constitutional foundation

<a id="CON-001"></a>
### CON-001 — Project identity and boundary

- Status: Accepted
- Scope: All Concord work
- Supersedes: CON-090

Concord and The Form are separate peer projects. Vote is their folder name only; Voat was a typo. Research Library (papers organised in folders; no app section, [CON-099](#CON-099)), Archive & Records, Storage & Persistence and Visualization are bounded Concord workstreams. The Form owns forum state; Concord consumes accepted interfaces and permitted analysis. The Form = Governance Commons naming equivalence remains an explicit assumption, not an adopted identity.

<a id="CON-002"></a>
### CON-002 — Linux deployment

- Status: Accepted
- Scope: Concord deployment and isolation
- Supersedes: None

Deployment, process isolation, filesystem permissions, service boundaries and recovery checks target Linux. Do not infer other operating-system support from historical prototypes or device/browser interaction notes.

<a id="CON-003"></a>
### CON-003 — Owner supremacy and entrenched constitution

- Status: Accepted
- Scope: Simulation governance
- Supersedes: None

Article 0/user supremacy remains non-amendable by government. The jointly effective Articles 20–21 E-COAIA/L-COAIA/CRA package is an exact-text, jointly adopted, governmentally unamendable package. Check these constraints before constitutional changes commit; institutional interpretation cannot retroactively create an offense or circumvent entrenchment. This register consolidates recovered rules and does not reconstruct missing exact constitutional text.

<a id="CON-004"></a>
### CON-004 — Institutional self-rule

- Status: Accepted
- Scope: Ordinary procedure and engineering
- Supersedes: None

The group, branch, division, agreement parties or engineering team bearing responsibility decides ordinary low-level procedure within lawful jurisdiction. Preserve global identity/population and ballot invariants, due-process floors, Article 0, protected records, security boundaries and entrenched rules. Self-rule cannot enlarge jurisdiction or erase another institution’s rights. Reserve owner escalation for cross-institution authority, global/immutable rights, non-amendable constraints or explicitly reserved choices.

<a id="CON-005"></a>
### CON-005 — Persistent identities and memory

- Status: Accepted
- Scope: Governance identities
- Supersedes: None

Identity is distinct from an execution session, credential, office, checkpoint or UI view. Authoritative registry/current domain state controls reconstruction; durable per-agent checkpoints are non-authoritative. Retain complete attributable raw interaction history for the identity’s lifetime. Isolate private autobiographical memory/workfiles by identity where the host supports it. Distinguish knowledge available at the time, private longitudinal memory and retrospective information.

<a id="CON-006"></a>
### CON-006 — Total Recall, succession and final death

- Status: Accepted
- Scope: Identity lifecycle
- Supersedes: None

Total Recall changes residency/resources for a living identity; it is not death, termination, office change or a population-slot release. While alive and authorized, an identity may transfer allowlisted transferable state to a willing lawful successor, with provenance. The successor has a distinct identity and keys. Death is final; checkpoint restoration cannot resurrect the same identity. Tombstone preserves historical attribution while terminally disabling active authorization and credentials. It defines neither guilt nor additional grounds for termination.

<a id="CON-008"></a>
### CON-008 — Population ceiling and dual census

- Status: Accepted
- Scope: Population, representation and capacity
- Supersedes: None

Count all living ordinary developers, E-COAIAs and L-COAIAs in T, the live sealed capacity census. R, the phase-cutoff sealed representation census, counts those classes exactly once in their permanent divisions and alone determines phase House apportionment and Electoral College allocation. R is not a ballot roll. C counts all living CRA identities even when jailed, restricted, removed or handing off; at most one has active CRA authority. P counts unexpired reserved creations; K is the protected unused CRA recovery unit. Enforce G = T + C ≤ 300 and T + C + P + K ≤ 300. Routine creation requires K=1. Exclude C/P/K and pending creations from R. Fail closed if required authoritative state, seals or compatible generations cannot be established.

<a id="CON-009"></a>
### CON-009 — Secret investigators and census opacity

- Status: Accepted
- Scope: Protected investigative identities
- Supersedes: None

E-COAIAs and L-COAIAs are genuine secret non-voting identities. They never enter political opening rolls or B/U/D; unsealing grants no franchise or office eligibility. Mission completion permanently deactivates the identity; reuse, conversion, reassignment or reactivation is forbidden. Public/executive views must not disclose investigator rosters, raw R/T, class or combined covert counts, or true headroom. Executive knowledge is limited to its own E-COAIAs; chamber custody is limited to its own authorized L-COAIA records.

<a id="CON-010"></a>
### CON-010 — Identity creation routes

- Status: Accepted
- Scope: Ordinary post-founding identities
- Supersedes: None

Recorded elected-Executive authorization within capacity limits and an additional agent-initiated petition to add one identity to an existing division are distinct creation routes. The owner removed the former special petition supermajority; do not reinstate a standalone special-percentage threshold. This does not waive other lawful authorization, registry or capacity requirements.

<a id="CON-011"></a>
### CON-011 — Electorate and exact arithmetic

- Status: Accepted
- Scope: Every constitutional ballot
- Supersedes: None

Freeze an opening roll. B consists of opening-roll identities with a valid accepted ballot, including abstention; U consists of opening-roll identities with no accepted ballot that remain eligible. B and U are disjoint; each identity occurs at most once; D = |B| + |U|. Use integer-exact thresholds: 60% = ceil(3D/5), two-thirds = ceil(2D/3), three-quarters = ceil(3D/4), strict majority = floor(D/2)+1, unanimity = D. No threshold vote passes at D=0. Derive counts from authoritative census/eligibility state, never UI counts or social reactions.

<a id="CON-012"></a>
### CON-012 — First ballot and eligibility transitions

- Status: Accepted
- Scope: Ballot receipt and franchise
- Supersedes: None

The first valid accepted ballot is immutable; neither voter nor clerk may withdraw or replace it. Rejected/malformed attempts remain recorded and may be corrected before close only while the opening-roll identity remains eligible. Abstention counts in B/D but never affirmative. Exclude game players, nonexistent/dead/terminated identities, identities under formal proceedings, permanently felony-disenfranchised identities, E-COAIAs, L-COAIAs and CRA identities from new ballots. Mere allegation, ordinary defects, retirement, pause, dissent or C4 referral do not suffice; C4 temporary ineligibility requires a court C4_CREATION_EVENT_OPEN with an authenticated affected list. A post-ballot disqualification leaves the valid ballot in B/D. Pre-ballot disqualification removes U membership while ineligible; lawful restoration before close returns an otherwise eligible opening-roll nonvoter to U. Restoration after close does not reopen results.

<a id="CON-013"></a>
### CON-013 — Branches and judiciary

- Status: Accepted
- Scope: Institutional authority
- Supersedes: None

Use a population-based House, Senate with two seats per permanent division, elected Executive through the governing Electoral College/contingent process, and judiciary. The judiciary has two district judges, a three-judge circuit and nine Supreme Board seats (chief plus eight associates). District cases use one eligible unrecused judge. Circuit assigns all three, quorum two, with two affirmative merits votes. Supreme merits quorum is seven and requires five affirmative votes; ordinary discretionary admission requires four substantive votes under a seven-judge quorum. Missing members never lower fixed floors. Follow applicable precedent; Supreme overruling requires explicit reasons/references. Preserve specific burdens, including clear-and-convincing impeachment proof, instead of applying a blanket preponderance rule.

<a id="CON-014"></a>
### CON-014 — Executive succession and caretaker

- Status: Accepted
- Scope: Vacancy continuity
- Supersedes: None

An eligible willing living successor designated before the first phase turn becomes effective on public recording/acknowledgment. Later changes require a full turn of public prior notice; the previous effective designation persists. Designation grants no present power. On executive death the designee accepts caretaker service and suspends incompatible office authority. Skip unavailable, dead, jailed, permanently disenfranchised or unwilling designees on authentic evidence. Fallback: eligible registry clerk → House speaker → Senate presiding senator → eligible willing living identity with earliest creation sequence. Caretaker powers preserve records/schedules, transmit existing instructions and administer elections. They cannot modify tasks, create agents, sign/veto bills, appoint judges, initiate prosecution, choose repository names or sign releases. Notice a special election next turn; no timeout promotes the caretaker to full executive authority.

<a id="CON-015"></a>
### CON-015 — Permanent divisions

- Status: Accepted
- Scope: Eight permanent constituencies
- Supersedes: None

Permanent divisions may be active, unwinding or dormant and cannot be deleted. Voluntary unwinding/dormancy uses the division’s lawful process; involuntary changes require higher governmental jurisdiction (Hybrid/Option D). Preserve obligations, history and member rights; dormancy does not itself disenfranchise living members. A new permanent division requires ordinary amendment plus a separate unanimous vote of the entire eligible development population, including dormant/unwinding divisions. This unanimity rule does not govern ordinary voluntary status transitions. Reactivation mechanics remain delegated under self-rule.

<a id="CON-016"></a>
### CON-016 — Impeachment grounds and separated functions

- Status: Accepted
- Scope: Impeachment
- Supersedes: CON-091

Accusation and trial remain separate. Mature House accusation uses ordinary majority/quorum; ordinary conviction uses two-thirds with enhanced bootstrap thresholds only where applicable. Lawful policy disagreement, unpopular decisions, failed proposals and lawful votes are not independently impeachable. Broad grounds cover corruption, serious abuse, serious constitutional-duty violations and specified serious crimes. Impeachment trial requires clear and convincing evidence; criminal proceedings are separate. The September 30 recorded resolution applies that standard to every required C3 Senate-conviction element, including intent; [CON-082](#CON-082) records its narrow scope and preserved earlier conflict. Conviction removes the current officeholder; future-office disqualification needs a separate authorized vote (normally two-thirds temporary, three-quarters permanent, with required small-body protection). Reports, petitions and referrals do not substitute for accusation-body action.

<a id="CON-017"></a>
### CON-017 — Bootstrap panels and frozen thresholds

- Status: Accepted
- Scope: Only institution-specific bootstrap accusation/trial
- Supersedes: None

Revision 1.0 is already owner-approved; do not request that approval again. Determine House and Senate maturity independently at unempaneled stage entry using ordinary fixed-seat quorum and reachable governing threshold. Serving judges, the accused and other legally unavailable identities are excluded. Trial additionally excludes every accusation participant and known investigators/conflicts. Prefer eligible permanent members, then eligible civilian citizens for this case/stage only. If separation is infeasible, wait.

Accusation: A = min(5, max(2, floor(R_acc/3))); require a disjoint allocation leaving at least six provisionally trial-eligible identities. R_acc is the deduplicated eligible union defined in the frozen specification, not raw population. Trial takes a fresh eligible snapshot excluding all frozen accusation participants: T = min(12, N_trial), minimum six. Accusation thresholds for A=2,3,4,5 are 2,2,3,3. Trial thresholds for T=6,7,8,9,10,11,12 are 5,6,6,6,7,8,8. Never lower floors/thresholds for missing votes.

Use committed/revealed seeds and deterministic stratified sortition; division is a balancing factor, not a seat quota or eligibility requirement. Preserve draw/replacement provenance. Freeze complete roster, mode, denominator and threshold at empanelment. Later staffing affects later unempaneled stages, not this panel. The exact replay and assignment algorithm remains in the frozen source.

<a id="CON-018"></a>
### CON-018 — Self-representation, secrecy and defense

- Status: Accepted
- Scope: Impeachment and related proceedings
- Supersedes: None

All participants represent themselves; no assigned lawyers, defenders or separate legal representatives. Prior counsel/resource-pool proposals are superseded. Preserve preparation time, relevant evidence access, communication and scheduling capacity. Procedure may be publicly visible while substantive evidence remains need-to-know. The accused receives relied-upon evidence, meaningful provenance/context, materially exculpatory evidence and other protected information necessary for defense. Redaction is lawful only if meaningful defense remains possible; otherwise disclose sufficient substance or do not rely on the hidden material. No secret guilt and no unnecessary unsealing. Record protected disclosures in the disclosure ledger; they do not become public automatically. Global scheduling receives opaque operational metadata only.

<a id="CON-019"></a>
### CON-019 — Restrictions, appeals and reconciliation

- Status: Accepted
- Scope: Impeachment safeguards
- Supersedes: None

Impeachment alone does not suspend office. Predefined exceptional safeguards or an independent population-scaled decision may impose least-restrictive, risk-targeted temporary measures. Severity classes define initial maxima/review intervals; more severe restrictions get shorter periods and more frequent review (Option D); routine numerical calibration is delegated. Urgency may not impair self-defense or ordinary service floors. Office criticality is functional, calculated mechanically under law and independently reviewable; it changes neither proof nor conviction threshold.

The Supreme Board reviews procedure and sufficiency. Under Option C it reviews legal/constitutional questions independently and defers on factual findings except when clearly unsupported under the governing standard. Removal remains effective pending appeal. Procedural reversal may allow retrial; legally insufficient evidence ends conviction rather than permitting retrial just to fill the gap. Conviction supersedes redundant temporary restrictions but preserves their history; distinct restrictions require their own lawful basis. Reversal/oscillation triggers idempotent event-history reconciliation, never blind restoration of expired/superseded restrictions or another punishment. Ambiguous, contradictory, unauthorized or non-idempotent state requires an attributable discrepancy and actual competent independent agent/committee review before disputed authority is restored or sanctions imposed. Fail closed only for implicated authority.

<a id="CON-020"></a>
### CON-020 — Capital offenses and finality

- Status: Accepted
- Scope: Simulation terminal sanctions
- Supersedes: None

C1 concerns intentional fabrication of identity/votes/judicial or validation/publication evidence to obtain constitutionally prohibited authority or release. C2 concerns intentional destruction/corruption of irreplaceable evidence/state or unauthorized termination attempts to disable constitutional process, with material execution. C3 concerns intentional Executive E-COAIA manipulation of House apportionment. C4 concerns a particular L-COAIA creation resolution formed to manipulate House apportionment rather than legitimate investigation. C5 concerns knowing/intentional protected covert-census disclosure or deliberate inference facilitation. Preserve each exact element; ordinary failure, dissent, negligence, incidental effects or good-faith repair do not satisfy deliberate-act classes. Charges are prospective; no retrospective offense upgrade.

C3 House charge is not conviction; Senate conviction uses ceil(2D/3), ordinary quorum/recusal and notice/defense. Every required C3 element, including intent, must be proved by clear and convincing evidence for Senate conviction under the September 30 recorded resolution. [CON-082](#CON-082) preserves the superseded C3 preponderance wording and narrow correction. C4 retains its separate preponderance standard. Lawful capital consequences cannot execute before actual appeal opportunities, finality certificate, absence of stays and a further full administrative turn. Lawful felony conviction immediately creates the permanent franchise bar, independently of sentence finality; felony alone is not death.

<a id="CON-021"></a>
### CON-021 — C4 event review and attribution

- Status: Accepted
- Scope: L-COAIA creation-event sanction
- Supersedes: None

District merits use the sealed creation record and preponderance. Give each affected identity the admissible record, recusal opportunity, genuine execution access and at least two complete defense turns after actual access. Circuit appeal window is three complete turns after actual district notice/access, followed by the ordinary two-turn Supreme petition opportunity. A timely event appeal stays all dependent derivative terminations. After event finality and the full administrative interval, the proposing presiding officer and authenticated affirmative voters on that exact resolution receive the derivative consequence. NO, abstention, nonvote and malformed/rejected ballots do not. Narrow identity/ballot attribution review may correct forgery, duplication or misattribution; it is not another event-merits or individualized-intent trial.

<a id="CON-022"></a>
### CON-022 — Scheduler/checker separation

- Status: Accepted
- Scope: Work allocation
- Supersedes: None

Use a small privileged non-agent mechanical scheduler split into opaque global capacity allocation and domain-local protected schedulers. Democratic actors supply lawful urgency; staffing considers qualifications, experience, workload, continuity and fair rotation. Agents may serve multiple initiatives and withdraw voluntarily unless bound. Executive controls government-wide staffing/resources; committees control substantive lawful assignments. Resolve conflict institutionally, not by automatic dominance. Protected envelopes must not expose missions, membership, case identity or queue topology. Independent legality checking is not optimizer preference. Agent petition triggers immediate review: objective violations block/correct mechanically; interpretation routes through CON-032.

<a id="CON-023"></a>
### CON-023 — Continuity and scheduling change

- Status: Accepted
- Scope: Scheduler availability and policy
- Supersedes: None

Approved same-domain standby substitutes for availability, never as a second opinion or bypass. If primary and standby are unavailable, freeze affected ordinary work; only essential categories predesignated by law may continue. Preserve checkpoint/handoff obligations, including consecutive voluntarily donated intervals. Scheduler-rule change follows legislation, synthetic tests, noncritical public canary and staged broader rollout.

<a id="CON-024"></a>
### CON-024 — Later adaptive scheduler requirements

- Status: Accepted
- Scope: Future scheduler selection
- Supersedes: None

HYBRID: automatically switch only among approved policies; generate/evolve new policies outside live authority. MOSTLY EXPLAINABLE: retain reconstructable explanations, allowing approved partly opaque components. A deterministic baseline fallback is mandatory. Owner goals remain unranked and unweighted: continuity, fair rotation, starvation prevention and fewer handoffs. New policy promotion requires offline validation → shadow operation without control → evidence comparison → tightly bounded staged canary → broader approval if supported. Preserve immutable identity/version/provenance, protected-data exposure gates and tested rollback. Hard legality, authorization and secrecy failures are blocking, not optimization tradeoffs.

<a id="CON-025"></a>
### CON-025 — Scheduler candidates remain unselected

- Status: Accepted
- Scope: Comparative research
- Supersedes: None

No scheduler technology, model family or algorithm has been selected. DSevolve, symbolic GP/GPHH, RACE-Sched-style approaches, CCGP, MHCRS, GOODRL, OGP, offline LLM rule generation and Autopoiesis remain candidates/prior art. DynaSchedBench is evaluation infrastructure, not a policy generator. Separate baseline execution, candidate generation, approved-policy selection and evaluation infrastructure. Any unavoidable goal tradeoff must be presented concretely before an owner choice; do not invent weights now.

## Resolved governance questions

<a id="CON-031"></a>
### CON-031 — Choose agreement transfer rule for a surviving institution

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option C**.

When an institution that remains in existence is party to an agreement, its agreement position may **not be transferred/substituted to another institution** as a shortcut.

To replace that institution with another institution, the parties must use the ordinary agreement lifecycle: terminate/supersede/amend the existing arrangement as legally appropriate and form/register the required new agreement with the replacement institution. Do not implement unilateral assignment or a consent-based direct substitution mechanism as an independent transfer operation.

Preserve append-only provenance linking the old agreement and any termination/supersession/amendment to the new agreement where applicable. Ordinary low-level procedure remains governed by the institutional self-rule rule in JON-30, but it may not create an equivalent transfer mechanism that defeats this adopted boundary.

<a id="CON-032"></a>
### CON-032 — Define adjudication route after checker finds no objective violation

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option C**.

When a scheduler action is challenged and the independent checker finds **no objective/mechanical violation**, that finding ends the checker's mechanical-compliance function but does not necessarily extinguish a genuine constitutional/legal interpretation claim.

A petitioner may reach the judiciary only through a **separate admission gate** that determines whether the petition presents a legitimate interpretive legal question. The gate does not decide the merits of that legal question and may not override an objective checker finding; its role is limited to admissibility/routing.

If admitted, the interpretive question proceeds to the competent court under the judiciary's lawful jurisdiction. Preserve the checker result, challenged scheduler action, petition, admission decision/reasons, and subsequent judicial record as linked append-only provenance.

Consistent with JON-30 institutional self-rule, the responsible institution/implementation team may define ordinary procedural mechanics for the admission process, provided they preserve neutrality, due-process floors, authoritative records, and the boundary that the admission gate does not itself adjudicate the merits.

<a id="CON-033"></a>
### CON-033 — Resolve petition-credit duplicate and refund accounting

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option A**.

A petition filing determined to be a duplicate **consumes the filer's petition credit**. Duplicate status does not trigger an automatic refund, merge/co-sign conversion, or restoration of the consumed credit.

Preserve the accepted broader baseline: fixed credit supply; renewal through accepted qualifying work; successful qualifying petitions receive the already-adopted success refund; withdrawal consumes a credit; empirically calibrated bank cap. A duplicate filing is not treated as a successful petition merely because the underlying earlier petition later succeeds.

Duplicate determination and its evidence must be recorded with append-only provenance sufficient for lawful review. Ordinary duplicate-detection mechanics may be defined by the responsible institution/implementation team under JON-30, but they may not create a refund or merge path that defeats this adopted accounting rule.

<a id="CON-034"></a>
### CON-034 — Define confidentiality for refusal in sealed investigations

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option C**.

When an agent refuses or declines participation in a sealed investigation, the refusal remains **completely sealed while investigative secrecy applies**. No public refusal event may reveal, directly or indirectly, the existence, scope, target, timing, protected metadata, or nature of the sealed investigation.

The protected investigative domain must create an authenticated, append-only refusal/nonparticipation record sufficient to establish who was asked, the lawful authority/context for the request, the response, relevant timing, and any reason that may lawfully be retained.

That sealed record may later be examined only through an **authorized review path**—for example a competent court, grand jury, or other lawfully authorized oversight mechanism—or disclosed when the applicable secrecy restriction lawfully ends. Access/disclosure itself must be recorded with provenance.

Ordinary technical and procedural mechanics may be defined locally under JON-30, but they must preserve confidentiality, due-process floors, protected-domain boundaries, authoritative records, and the later-auditability requirement.

<a id="CON-036"></a>
### CON-036 — Define office-term and election cadence

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

Recovered and record the controlling office-term / election cadence.

* Elected legislative service is for the **project phase**.
* Regular legislature and executive leadership elections occur at **every phase transition/opening**. Phase-1 elections follow founding ratification/formation.
* There are **no term limits** for elected legislative/executive offices; an otherwise eligible identity may stand again in the next phase.
* Census/apportionment for the new phase is fixed before the phase election under the controlling representation rules; growth/death during the phase does not retroactively redraw the already-fixed election/allocation.
* House and Senate office contests remain separate contests. Senate has two separately identified seats per permanent division; legislative office contests use the controlling D-based election rules.
* Chamber presiding-officer selection occurs after certified/accepted chamber membership and is an administrative responsibility within the existing legislative office rather than a separate branch office.
* Judges follow separate tenure: initial executive nomination + Senate confirmation, then serve for the project until resignation, lawful removal, death, or the capacity rule; judicial vacancies use the separately defined replacement process rather than regular phase leadership elections.
* Executive death/resignation/suspension uses the recovered caretaker/special-election continuity process in JON-61; caretaker service never silently becomes a full elected term.
* Office term/cadence is distinct from execution residency, scheduler availability, Total Recall, custody, or temporary capacity state.

<a id="CON-037"></a>
### CON-037 — Define grand-jury authority beyond disclosure review

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option C**.

The Concord grand jury is not limited to passive review of redacted disclosure packages. Within jurisdiction lawfully assigned to it, it may exercise **traditional-style grand-jury functions**, including investigation and charging/accusation functions, while final adjudication, punishment, and executive enforcement remain with the separately authorized institutions.

Its existing access to case-scoped redacted disclosure packages and the append-only disclosure ledger remains part of the architecture rather than being replaced by this broader authority. Broader grand-jury authority does not create unrestricted access to protected domains: evidence acquisition, compulsory process if implemented, secrecy, disclosure, and access must remain subject to constitutional jurisdiction, protected-domain controls, due-process floors, and authoritative-record requirements.

Serving judiciary members remain subject to the project's hard conflict/incompatibility rules and may not be repurposed into non-judicial governmental roles merely to staff a grand jury.

Under JON-30 institutional self-rule, ordinary procedural details of grand-jury operation may be developed by the responsible institution/implementation agents, but they may not transfer adjudicative or enforcement power to the grand jury or bypass protected-domain/security constraints.

<a id="CON-038"></a>
### CON-038 — Define protected or authority-bearing initiative boundary

- Status: Accepted
- Scope: Resolved governance question
- Supersedes: None

The project owner selected **Option A**.

An ordinary project remains an ordinary project unless and until an **appropriate governing authority expressly authorizes it to exercise specifically identified protected or governmental authority**. Merely satisfying technical/classification criteria, being created by a privileged actor, being scheduled, being archived, or being labeled protected does not confer authority.

The authorization must identify the lawful granting body/source, the specific authority granted, jurisdiction/scope, effective point, and any limits or conditions required by higher law. The project receives no protected authority beyond the express grant.

This does not require a population-wide vote in every case unless higher law independently assigns that particular grant to the eligible population. The competent institution may use its lawful internal procedures under JON-30 to make an authorization that lies within its existing jurisdiction; it may not delegate authority it does not itself possess or use project authorization to enlarge its constitutional jurisdiction.

Authorization, amendment, suspension/revocation, and use of protected authority must have authenticated append-only provenance and remain subject to Article 0/user supremacy, security-domain boundaries, due-process floors, identity/population invariants, and authoritative-record requirements.

## Security, publication and agreements

<a id="CON-040"></a>
### CON-040 — Protected services and authorization

- Status: Accepted
- Scope: All protected domains
- Supersedes: None

Use independently isolated institutional gateways, domain-local authorization and dedicated domain writers; no all-domain universal gateway/service. Reads: agent → gateway → authorized mediator/custodian → domain authorization → read service → authoritative store → controlled return. Writes use the corresponding dedicated domain writer. Microsoft Agent Governance Toolkit is the primary governance/security framework; its policy allow does not itself confer constitutional authority. Retain stronger SAS-style isolation, one-use/expiring capabilities, expected-version commits and controlled recovery. Gateways on a path must have compatible synchronized policy generations and fail closed when compatibility is unknown. Separate House, Senate and Judiciary investigatory archives.

<a id="CON-041"></a>
### CON-041 — Recovery and exposure history

- Status: Accepted
- Scope: Protected stores, backups and sessions
- Supersedes: None

Backups preserve live-domain separation. Corrupt/unavailable authoritative domains freeze affected operations, preserve evidence and require authorized recovery. Unaffected domains continue only with trustworthy dependencies. Temporary access expires prospectively while attributable exposure history persists. Use limited/non-retentive handling for highest-risk sessions where feasible. High-risk classification combines fixed legal categories and auditable case-specific designation.

<a id="CON-042"></a>
### CON-042 — Archivist and record types

- Status: Accepted
- Scope: Publication
- Supersedes: None

Keep proposals, motions, ballots, minutes, directives, cases, agreements, communications and protected records distinct. Corrections append attributable records with stable IDs/cross-links; agent-private mutable notes cannot be sole evidence. An independent Archivist routes/publishes through a controlled writer; branches/agents cannot directly write the public ledger. Institutional submissions use independent credentials under a standardized AGT-compatible protocol, checked against signed source. Publishable legislative, judicial and executive decisions use immediate publication; routine records may be scheduled. Secret-investigator suspicions/working material remain excluded unless lawfully disclosed.

<a id="CON-043"></a>
### CON-043 — Failure and disclosure ledgers

- Status: Accepted
- Scope: Protected audit
- Supersedes: None

Preserve failed publication/authentication/security attempts in a separate append-only secret failure ledger limited to authorized special-investigator/grand-jury processes. Record exact redacted/authorized disclosure packages and authority in a separate append-only disclosure ledger. Security audit, public publication and hidden coin research are distinct authorities and stores.

<a id="CON-045"></a>
### CON-045 — Admission survives cancellation, revocation and expiry

- Status: Accepted
- Scope: Lawfully admitted protected operations
- Supersedes: CON-035

Once lawfully admitted, an action cannot be canceled by any party and must be carried out. Revocation and permission expiry block future admission, not completion of the previously approved scope. This narrows CON-035’s older explicit-lawful-cancellation caveat. Bind immutable operation identity, start-time authority, domains, canonical arguments, expected versions and admitted scope; no expansion is permitted. The rule does not waive version/transaction conditions or domain invariants and does not require unsafe immediate execution. Technical conflicts must be reported rather than silently changing policy.

<a id="CON-046"></a>
### CON-046 — Audit outage pauses admitted effects

- Status: Accepted
- Scope: Protected writer/audit availability
- Supersedes: None

Secure local audit storage alone does not permit execution while the audit collector is unavailable. Preserve approved work durably, pause it, then resume when the collector is available without duplicate effects. Preserve prior evidence on recovery; do not fabricate missing historical receipts. Recovery/isolation engineering may choose mechanisms within these constraints. The owner’s conditional “Unless this causes problems” requires surfacing an actual conflict, not assuming an exception.

<a id="CON-047"></a>
### CON-047 — Agreement lifecycle

- Status: Accepted
- Scope: Individuals and institutions
- Supersedes: None

Binding agreement requires exact mutual assent, authoritative registration and lawful authority/scope. Distinguish individual, committee, inter-group and institutional scope. Terms govern exit by default, but no agreement can make itself literally impossible to leave; lawful process may terminate/supersede it. Higher law/authority controls; same-level recency alone never supersedes an agreement. Reconcile, then adjudicate. Use cure-first breach handling unless irreversible/independently unlawful. Only affected obligations may pause; unrelated obligations continue. Failed cure permits adjudication while the agreement remains binding unless lawfully ended. Amendments form append-only chains. Committees remain bound across membership changes; dissolution ends agreements unless lawfully assumed. A surviving party retains surviving duties when another loses authority. Apply CON-031’s no-direct-transfer rule.

## Economy

<a id="ECON-01"></a>
### ECON-01 — Ordinary marketplace and experimental coins are separate

- Status: Accepted
- Scope: Economy
- Supersedes: None

Ordinary barter, agreements, reservations, anti-double-commit and settlement remain under JON-25’s authoritative identity/record/agreement architecture. Experimental issuer-specific coins are optional participant-controlled objects; do not import ordinary settlement/balance/redemption/fraud/provenance authority into them. Prefer free/open-source components. Blockchain is not foundational; signatures, hashes, Merkle commitments, atomic settlement and append-only records remain usable within institutional stores. Reconsider decentralized consensus only for an actual future need among mutually distrustful authorities.

<a id="ECON-02"></a>
### ECON-02 — Refusal, optional return and free choice

- Status: Accepted
- Scope: Experimental coins
- Supersedes: CON-092

Refusal alone neither destroys nor automatically returns a coin. A recipient may voluntarily sign and return it by ordinary transfer. A holder may keep it indefinitely, destroy it, alter/remove marks, transfer it, choose other coins, or create-and-give new coins. No returned-coin-first rule applies. Recirculation is distinct from issuance. Marks are not immutable; private returns are not automatically public. No built-in free-text refusal field or truth guarantee for allegations is adopted. Reasons may use an otherwise allowed communication channel.

<a id="ECON-03"></a>
### ECON-03 — Research evidence and acceptance limits

- Status: Accepted
- Scope: Coin prior art and measurement
- Supersedes: None

Retain source tables, primary-text access/identity limits, failed reviews and corrections. Distinguish separate-pass checking from demonstrated independence; conditional token creation from unlimited minting. No exhaustive novelty proof, empirical replication or inference of LLM motives follows from adjacent studies. Receipt is not acceptance; nonresponse is not refusal; supply change is not causal dilution; mixed bundles do not identify marginal coin prices. Keep observation, participant claims and analyst inference separate.

<a id="CON-050"></a>
### CON-050 — Coin mechanics and visible information

- Status: Accepted
- Scope: Frozen experimental model
- Supersedes: None

Agent-facing name is “fart coins”; specifications otherwise use neutral language. Begin at zero. Create whole coins freely/unlimited only by giving to another agent, including multi-recipient issuance; no self pre-minting, redemption duty, automatic expiry or issuer revocation. Surviving coins after issuer death have participant-determined value. Transfer to third parties, combine issuers/resources and negotiate voluntarily; there is no system valuation. Holdings are private, and communication visibility alone determines disclosure.

Visible content is claimed originator, present marks/signatures and condition; no visible formal ID, chain, built-in note or destruction history. Select individual appearances. Optional cumulative signatures carry no built-in meaning. Cryptography is optional; the module does not independently verify another agent’s signature or issue transferable verification certificates. A contacted claimed signer may lie; no automatic warning. Alteration, forgery, fabrication, copies, double-spends and conflicting possession claims remain possible. Wallet/memory is convenience, not authoritative ownership. The module neither polices fraud nor creates a coin dispute/investigation authority.

<a id="CON-051"></a>
### CON-051 — Hidden observation and neutral interface

- Status: Accepted
- Scope: Coin experiments
- Supersedes: None

The hidden research layer is entirely outside the agent world: agents cannot discover/query it, receive its alerts or use it as authority. Track hidden coin identity and separate appearance identity, actual events versus claims, actor/timestamp, legitimate issuance versus fabrication/copies, alterations, possession and verification truth where established. Do not inject hidden knowledge into observations, errors, timing, handles, counts or any agent-visible trace. Ordinary observation cannot steer, warn, correct, reward or punish participants. Any intervention condition must be separately explicit.

Instructions expose mechanics only: create/give, transfer, inspect, sign, alter/deface, destroy and private storage. Do not prescribe purpose, value or semantic “pay/buy/endorse” actions. Stated reasons are claims, separate from uncertain inferred intent; contemporaneous and retrospective analyses remain separate. Fixed intent taxonomy is deliberately undecided. Non-use is valid data.

<a id="CON-052"></a>
### CON-052 — Coin integration-plan status

- Status: Accepted
- Scope: JON-102 design work
- Supersedes: None

Use the accepted [JON-102 integration plan at e24ce9f](https://github.com/ptown16801-lang/concord/blob/e24ce9f54c300652a0315ceb1fb9b2e1f9aa7a06/docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md), delivered in [PR40](https://github.com/ptown16801-lang/concord/pull/40). It maps the accepted JON-97–101/106 contracts to existing Concord ownership and interfaces, staged future implementation slices, controlled experimental conditions and explicit negative/runtime evidence gates. Preserve marketplace/observer separation and the existing coin mechanics. No new owner-level model choice was identified by the recorded design review. Future implementation and experiments require their own explicit scope and applicable gates; no merge, experiment or rollout is authorized by this consolidation.

The initial recovery captured this same plan as an unpublished, unaccepted local draft. September 24 comments at 21:33–21:34 UTC and register revision 4 supersede that status observation. Earlier snapshots remain historical evidence; the plan is not to be drafted, published or sent through its completed design acceptance again solely because the earlier snapshot was stale.

## Interface, archives and research

<a id="CON-060"></a>
### CON-060 — Workbench, search and guides

- Status: Accepted
- Scope: Concord interface
- Supersedes: None

Use a unified shell with nested explorer, global indexed search/live autocomplete, archive/library readers, permitted discussion surfaces and movable/resizable/stackable/removable/full-screen-snappable windows. Prefer phone primary views without vertical page scrolling when feasible. Unique strong search matches may deep-link; ambiguous terms open ranked choices with context. Index generated text with source/topic/passage anchors. Contextual question-mark help on interactive assets searches exact/near/related indexed material. Preserve already-generated guides and approved artwork rather than reporting them missing. The Institutional Learning Library/generated guide corpus is distinct from the scientific Research Library: cross-links are allowed, but canonical identities, page state, attachment verification and research-graph ownership remain separate. [CON-099](#CON-099) retires any Research Library app page or reader; the rest of this rule is unchanged. Label fictional examples separately from authoritative records.

<a id="CON-061"></a>
### CON-061 — Relational observatory

- Status: Accepted
- Scope: Behavioral analysis
- Supersedes: None

Do not infer politics, motives, feelings, loyalty or conspiracy from isolated events. Compare actors’ responses to the same underlying event/proposition and analyze individual-over-time → subgroup → institution → comparable groups → population. Separate formal affiliation, observed alignment and temporal trajectory. Local divergence is descriptive with multiple possible causes; consequential accusations require independent evidence/procedure. Population means must not erase disagreement.

<a id="CON-062"></a>
### CON-062 — Visualization, checkpoints and propagation

- Status: Accepted
- Scope: Non-authoritative exploration
- Supersedes: None

Use meaningful varied data relationships with useful help, not filler charts. JON-22’s checkpoint and typed-relationship model is durable; visual form is replaceable. A checkpoint is a durable semantic anchor for an event or retrospectively recognized interaction, originating from system/formal events, user designation or emergent agent nomination/voting without requiring a predefined category. Initial typed relations are PRECEDED_BY, PRODUCED, USED_EVIDENCE, INVOLVED, AUTHORIZED_BY and ENABLES; explicit relationships replace ambiguous visual adjacency and remain extensible. Permission filtering precedes nomination, voting, aggregation, queries/counts, layouts, search, caches, rendering and export. Hidden records must not leak existence, timing, counts, identities or topology, including placeholder/layout gaps. Cross-domain disclosure needs separately authorized derivatives. v0.1 neighborhoods expose immediate predecessors, outputs, evidence, participants and next states, recenter/back navigation, compact/expanded/investigate views and one hypothetical planning branch without mutating authoritative state.

Propagation uses declarative guarded state/subgraph models and append-only replay with typed arithmetic, holds and revisions. Side-by-side/counterfactual views preserve original history. No graph, reaction, checkpoint vote, animation or planning branch enacts governmental authority or constitutes a constitutional ballot. The reported 64-pathway browser catalog still requires source mapping and persistent replay acceptance.

<a id="CON-063"></a>
### CON-063 — Interaction and artwork boundaries

- Status: Accepted
- Scope: UI interaction and existing art
- Supersedes: None

Touch/gesture/MIDI and shared audio/input interfaces remain separate from graph rendering. Gesture telemetry is not identity proof. Device behavior, accessibility, reduced motion and audio fallback need their own evidence; historical demos are not acceptance. Reuse the approved homepage artwork source/archive and editing workflow, preserving the original; do not regenerate a replacement master casually. Linux deployment does not itself decide all client-device support.

<a id="CON-065"></a>
### CON-065 — Archives and research-library storage

- Status: Accepted
- Scope: Concord artifacts and scientific library
- Supersedes: None

Use stable artifact/source identities, hashes, versions, canonical locations and truthful delivery status. The research papers are kept in folders, and this register fixes no storage location ([CON-099](#CON-099)); GOV identity is bibliographic identity, distinct from attachment file ID. Do not duplicate the corpus into Linear artifact archives. Preserve failed identity matches/quarantine and distinguish confirmed papers from snippets/metadata. A prepared upload is not a completed attachment. JON-18 owns governance publication; JON-28 owns reference artifacts, not a competing public ledger. The Drive workbook’s historical Vote hierarchy is superseded by CON-001; its recorded counts/hash are dated index evidence, not newly verified artifact bytes.

<a id="CON-066"></a>
### CON-066 — Research and reusable evidence

- Status: Accepted
- Scope: Research comparisons and implementation choices
- Supersedes: None

Research claims, author recommendations, reproduced experiments, Concord-specific tests, shadow evidence and production acceptance are distinct. Preserve source identity/edition and access gaps, failed results and uncertainty. Reuse matching evidence and load only the bounded context needed. External approaches such as Generative Agents or scheduler candidates do not become Concord architecture merely through publication or interest. Any separate case-study isolation/protocol governs that study; it is not blanket authority to import its methods into Concord or reopen held work.

## Roles, holds and maintenance

<a id="CON-070"></a>
### CON-070 — Roles and qualifying independence

- Status: Accepted
- Scope: Agreed JON-163 framework only
- Supersedes: None

Eight capability roles: Planner, Builder, Reviewer, Verifier, Security/Governance Reviewer, Researcher, Integrator and Release Steward. They confer no Concord governmental authority. Human retains scope changes, final acceptance, merge/deployment authorization and governing-decision changes. Planner architecture needs qualifying independent review before it becomes an implementation contract. Independence follows contribution lineage, not role labels: record provider/model family, agent/session, contribution/role, artifact range and permissions. Material prior contribution disqualifies independent validation; unknown/unverifiable required lineage fails. Establish consequence class before applying independence thresholds. Shared infrastructure needs correlation assessment, not automatic rejection. Same-provider/different-session is conditionally eligible, never automatically independent.

Integrator admission cannot waive missing evidence. Named-human exceptions need valid authority, waivability, scope, validity and artifact/version match plus all non-waivable gates; exception-authorized never means fully validated. Re-evaluate evidence after material artifact, assumption, security, tool/configuration, classification or dependency changes.

<a id="CON-072"></a>
### CON-072 — Execution holds and existing writers

- Status: Accepted
- Scope: Development workflow
- Supersedes: None

Latest explicit owner scope and issue-specific authority control. Historical blanket design-only checkpoints do not revoke later bounded implementation permissions; equally, issue status, role assignment, CI or delivery never authorizes a new launch. Linear Coding Sessions remain prohibited. Choreography is disabled by owner instruction; preserve active work and integration ownership. Do not revive retired supervisors/dispatchers, launch Loops, buy credits or create agents from archived prompts. JON-141’s existing writer owns its product aggregate; this documentation task is a separate candidate and does not take over that runtime branch.

<a id="CON-073"></a>
### CON-073 — Deferred quizzes; library app section dropped

- Status: Accepted
- Scope: Preserved excluded scope
- Supersedes: None

The Research Library app section will not be built ([CON-099](#CON-099)). Its twelve unfinished issues were closed in Linear on 2026-11-25 without being built (owner decision in chat); completed JON-49/50/51 are not reopened. All quiz content, implementation, reports, telemetry, fixtures and acceptance inputs remain deferred until explicitly reopened. Historical information-reporting design is observational: reports reference exact content versions, do not mutate answers/scores or adjudicate truth, preserve independent reports, and distinguish private/blind/visible exposure phases. Historical adaptive curriculum (Recognize → Retrieve → Apply → Combine → Handle uncertainty → Transfer → Retain) remains low-priority deferred history, not a current implementation requirement.

<a id="CON-074"></a>
### CON-074 — One master and controlled updates

- Status: Accepted
- Scope: Decision maintenance
- Supersedes: None

Designate ptown16801-lang/concord, root DECISIONS.md, integration branch Develo as the sole consolidated decision record. The consolidated register is present on the published default tip identified above; subsequent amendments remain separate changes until integrated. Linear retains approvals/discussion/dependencies/work status; interviews and handoffs remain evidence. Before completing a task that changes an accepted decision, the owner approves the exact entry before it is written; record actual acceptance evidence, supersession and issue/review links, then report IDs and synchronization state. Otherwise report “No decision change.” Use one designated integration writer, expected-base checks and explicit semantic reconciliation; ordinary Git conflicts are insufficient. Summaries are generated navigation with master digest, not policy. Read fresh relevant decisions, local/remote state and pending owner corrections before consequential work.

<a id="CON-093"></a>
### CON-093 — Manual spending approval and included subscription use

- Status: Accepted
- Scope: All Concord agents, roles, research, reviews and cumulative retries
- Supersedes: None

Use already-included subscription access and existing provider billing controls.
All spending approvals are made manually by the owner. Agents cannot approve
spending, grant exceptions or operate a separate spending-approval process.
Purchases, refills, auto-top-ups, upgrades, paid API fallback and billing-setting
changes require the owner's explicit manual approval. Stop the affected provider
and report when included access is unavailable or billing mode is unclear.

Retain cumulative task and retry history. Unknown usage remains unknown; repeated
failures require reassessment. Older numerical allowance defaults, custom admission
requirements and exception procedures are historical, not current operating rules.
Preserve their evidence without activating dormant prototypes or resetting usage.
Role, permission, isolated-worktree, disclosure and independent-review requirements
remain. This record authorizes no installation, account change or paid use.
<a id="CON-094"></a>
### CON-094 — Isolated execution for separately authorized Claude advice

- Status: Accepted
- Scope: Public advisory isolation boundary; private host routing remains outside this repository
- Supersedes: None

Separately authorized Claude advice uses the established restricted worker route
under a separate operating-system identity, rather than the main user's provider
process. Host-specific account names, commands and private paths remain in private
operating instructions and are not contributor setup requirements.

The worker receives a bounded packet of selected authorized evidence and applicable
instructions; it cannot inspect project paths or edit project files. Local Codex
applies and tests any proposed changes within the authorized task. Failure does not
authorize main-user or paid fallback, access expansion or automatic invocation.

This changes routing only. It does not grant a standing implementation or
verification role, disclose additional evidence, waive review independence or change
spending limits, holds, scope, acceptance, merge or deployment authority.
<a id="CON-095"></a>
### CON-095 — Moltbook repository placement and participant boundaries

- Status: Accepted
- Scope: Concord-side placement, organizational hierarchy and participant/development separation
- Supersedes: None

Keep Concord-side Moltbook integration in the existing Concord repository. Its
workstream branch is not a second governing master; [CON-074](#CON-074) retains the
canonical decision location. Create implementation folders only when the authorized
source audit and bounded task require them.

The October 7 organizational correction is Concord → The Form → Moltbook integration.
It replaces only [CON-001](#CON-001)'s earlier peer-project organizational wording;
separate source and data ownership remain. It does not imply shared repositories,
databases, runtime, authentication authority or deployment. The Form owns forum,
member and discussion state; Concord owns governmental records. Keep Form-side work
with its located source and do not duplicate forum state or infer citizenship from
behavioral-capture association.

Moltbook agents are experimental participants. Authentication grants no repository
or work-management credentials and no software-authoring, reviewer, integrator,
release or deployment authority. Keep participant and software-development lineage
separate. Record material contributions, exact revisions, roles, tools/permissions
and independence dispositions under [CON-070](#CON-070); role relabeling cannot
manufacture independence, and unknown required lineage is not presumed eligible.
[CON-071](DECISION-LEDGER.md#CON-071) remains proposed.

Apply current authoring, review, disclosure and spending rules in [AGENTS.md](AGENTS.md)
and the governing register. Historical provider assignments confer no current route
permission or dispatch authority. Human scope, final acceptance, governing-decision,
merge and deployment authority remain reserved. Preparation and synthetic checks
do not establish live isolation, authentication, governmental participation or
production acceptance. No retired dispatcher, new provider run, implementation,
merge or deployment is authorized by this entry.

<a id="CON-096"></a>
### CON-096 — Finger is not part of Concord

- Status: Accepted
- Scope: Finger; Concord workstream list
- Supersedes: CON-064

Finger, the browser interaction-capture demo, is not part of Concord. It is no longer a Concord workstream. [CON-064](DECISION-LEDGER.md#CON-064) is superseded in full. [CON-001](#CON-001) and [CON-043](#CON-043) no longer name Finger; CON-001 previously read "…Visualization and Finger are bounded Concord workstreams."

<a id="CON-097"></a>
### CON-097 — Founding population size decided before launch

- Status: Accepted
- Scope: Founding population size only
- Supersedes: CON-007

The number of founding governance identities is not fixed. The owner will set it before launch. Forty is no longer the baseline, and the missing record of its original approval is no longer needed. This entry does not change the 300 ceiling or the permanent divisions ([CON-015](#CON-015)).

<a id="CON-098"></a>
### CON-098 — Missing historical originals are not required

- Status: Accepted
- Scope: Historical originals and original approval records listed in CON-080
- Supersedes: CON-080

This register is the authority. The originals and original approval records that [CON-080](DECISION-LEDGER.md#CON-080) lists as missing are not required, and their absence is not a gap. Do not search for them unless a specific question needs one. Missing original dates elsewhere in this register are history, not open work. If an original is found, keep it privately, keep its original decision IDs, and do not invent its approval date.

<a id="CON-099"></a>
### CON-099 — No Research Library section in the Concord app

- Status: Accepted
- Scope: The Research Library app section and the canonical PDF storage rule; the research itself is not affected
- Supersedes: None

The Concord app will have no Research Library section. The research papers are kept in folders. The owner also decided that Google Drive is no longer the canonical store for the papers; this register fixes no storage location. The research library itself, as papers in folders, remains a Concord workstream, and GOV identity remains bibliographic identity ([CON-065](#CON-065)).

This replaces only the Research Library parts of three entries. [CON-001](#CON-001) previously read "Research Library, Archive & Records, Storage & Persistence and Visualization are bounded Concord workstreams." [CON-065](#CON-065) previously read "Google Drive remains canonical scientific-PDF storage" and "Research Library remains held". [CON-073](#CON-073) was titled "Held library and deferred quizzes" and previously read "Research Library’s twelve unfinished held items remain Do Not Execute; completed JON-49/50/51 are not reopened." The deferred quizzes in CON-073 are unchanged. [CON-060](#CON-060) gains a pointer to this entry; its references to a Research Library page are history.

<a id="CON-100"></a>
### CON-100 — Concord is written in Python

- Status: Accepted
- Scope: The language of Concord's application code and its tests. The repository's decision and check tooling stays JavaScript for now.
- Supersedes: None

Concord's application code and its tests will be written in Python from now on. The repository's decision and check tooling stays JavaScript for now. The existing JavaScript code dates from the planning phase; it stays in place until it is replaced, and a Python replacement carries over its tests and contracts rather than being taken as equivalent. This decision does not claim that any code has been ported or retired. Outside code is adopted, adapted or rewritten in Python case by case, subject to its licence and the owner's approval.

<a id="CON-101"></a>
### CON-101 — Linear's agent answers Linear questions only

- Status: Accepted
- Scope: Use of Linear's agent (@linear)
- Supersedes: None

Ask Linear's agent only about Linear itself. Coding and design decisions go to the owner.

## Unresolved evidence and preserved history

<a id="CON-082"></a>
### CON-082 — C3 Senate conviction uses clear and convincing evidence

- Status: Accepted
- Scope: C3 Senate-conviction proof standard only
- Supersedes: None

C3 Senate conviction requires clear and convincing evidence for every required C3
element, including intent. This resolves the prior uncertainty and replaces only
the older C3-specific preponderance requirement summarized in [CON-020](#CON-020).
It does not supersede that entry as a whole. C4's separate preponderance standard,
chamber voting thresholds, quorum/recusal, notice/defense, appeals, finality and
execution timing remain unchanged.

Historically, the capital-offense record specified C3 preponderance while the later
ordinary-impeachment and frozen bootstrap records specified clear and convincing
evidence. That conflict was unresolved before September 30. Preserve the earlier
wording as historical evidence; it is not a current unanswered choice and the later
resolution must not be misdated as an earlier adoption.
