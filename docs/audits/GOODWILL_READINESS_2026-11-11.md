# Goodwill — source and build-readiness audit

**Status:** Draft public derivative for review

**Source baseline:** `Develo` at `77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce`

**Source inspection date:** November 11, 2026

**Decision impact:** No decision change

## Purpose and conclusion

This report preserves the technical findings of the earlier coin source/readiness review in a public, revision-linked form. It distinguishes accepted mechanics, research evidence, implementation prerequisites and study prerequisites. It is a public derivative of private working review material, not the unchanged original or a new qualifying independent PR review.

The sources support requirements drafting and a proposed first implementation slice. They do not establish an implementation-ready integration specification: the target code revision and usable identity, private-workspace and transport interfaces still require verification. Observation coverage, noninterference and a particular study protocol need their own evidence at the stages that use them. These are scoped findings about the inspected evidence, not proof that an interface is absent from every branch. [Integration plan][integration]

“Goodwill” is a human-facing description of a possible interpretation. The accepted participant-facing name is “fart coins”; instructions expose mechanics without assigning an economic or social purpose. [Formal specification, section 1][formal]

## Evidence and review coverage

The earlier preliminary review inspected only parts of several long documents and issued an overly broad readiness conclusion. That preliminary conclusion was corrected. The subsequent expanded local review reported complete reads of models A, C, D, E and F, the marketplace contract, the prior-art audit and verification table, the research guide and coin-experiment references. A separate evidence pass reported reading the relevant task descriptions, returned discussions and linked research documents.

This edition recovers those reports and checks their material findings against the public passages cited below. It also compares the five coin contracts and two prior-art files by Git blob identity, verifies the baseline, and checks the scoped source inventory. It does not repeat the entire earlier review, independently certify its model/session lineage, or certify its conclusions by publication. The current editor's checks are source and consistency checks.

At the stated baseline, these maintained files are byte-identical to the cited design/research revisions:

- Model A: `7073e9a683ae27a6e45f2fa5d86658fd260dd2e0`.
- Model C: `2847844886bdc7232bf838cc889fa2ff2d97a26a`.
- Model D: `f1254c6b89259daf443322e4896439b87f03c8a0`.
- Model E: `81943cdebfc76fd0830dd70329fa17c5356085aa`.
- Model F: `e24ce9f54c300652a0315ceb1fb9b2e1f9aa7a06`.
- Prior-art audit and source-verification table: `fb74e6d1fb038cbe3e447110889c106df73e5ba8`.

Byte identity establishes document identity, not independent acceptance. The maintained register and preserved acceptance records describe the applicable design/research scope. [Economy and coin decisions][economy] [Specification acceptance record][acceptance] [Integration acceptance record][integration-acceptance]

The original conversation containing the free-choice selection was not reopened. The public provenance note explicitly withholds the original and directs readers to the maintained decision text. This report relies on that public text and preserved attributed acceptance evidence; the redaction notice alone cannot independently verify the private original. [ECON-02][free-choice] [Provenance notice][owner-provenance]

## Accepted mechanics and proposed conformance evidence

The following checks are proposed evidence for future bounded work. They were not executed as part of this publication package.

1. **Neutral presentation.** The formal and interface contracts prescribe mechanics-only instructions and the participant-facing name, without teaching coins as money, goodwill, reputation or debt. Inspect instructions, help, discovery and rendering for imposed purpose and hidden-plane disclosures. [Formal specification][formal] [Interface, section 4][interface]

2. **Unlimited create-and-give.** The model starts at zero and permits free, unlimited creation of positive whole coins only while giving to other agents, including different counts for multiple recipients. Check repeated issuance, allocation, invalid counts and non-self recipients without adding pre-minting or an economic supply cap. [Formal specification, INV-04–06][formal] [Interface capability contract][interface]

3. **Refusal and returned-coin freedom.** ECON-02 records that refusal alone neither destroys nor returns a coin. Optional signing and return use ordinary operations; the holder can retain, alter, destroy, transfer, choose other coins or issue new coins. Check those choices independently, including indefinite retention and absence of forced next-use or automatic publicity. [ECON-02][free-choice] [Formal specification, INV-08][formal]

4. **Lifecycle and onward transfer.** The formal specification permits unsigned and third-party transfer without automatic expiry, issuer revocation, redemption or revaluation after issuer discontinuity. Check those lifecycle cases without adding a formal transfer chain. [Formal specification, INV-07–10][formal]

5. **Visible representation and selection.** The interface exposes claimed originator, current marks and condition. Selection can use a private local position or supplied representation; it must not expose or join to hidden identity. Check identical-looking appearances, reordering and exact inspect output. Concrete representation, rendering, neutral size limits and API details remain engineering choices to specify. [Interface, sections 1–3][interface]

6. **Optional, mutable marks.** Marks have no built-in social meaning. Signing and cryptography are optional; marks can be removed or altered, and this module supplies no independent verification of another agent's signature or transferable authenticity certificate. Check unsigned transfers and altered marks without module-generated validity warnings. [Formal specification, INV-16–18 and INV-23][formal] [Interface][interface]

7. **Permitted inconsistency and protected private access.** Copying, fabrication, double-spending and conflicting claims are permitted; wallet/memory storage is convenience rather than authoritative custody. Authentication still protects each private workspace and ordinary transport. Check valid-shaped supplied representations and equivalent original/copy/fabrication inputs; separately check unauthorized access and unintended data loss. These requirements do not excuse privacy defects. [Formal specification, INV-20–23][formal] [Interface, sections 2–3][interface]

8. **Destruction versus claims.** Local removal, surviving copies, communicated destruction claims and hidden lifecycle evidence are different facts. Check claim-without-action, local destruction with copies remaining, and unresolved irreversibility without certifying global destruction or restoring issuance capacity. [Formal specification, INV-24][formal] [Instrumentation lifecycle][instrumentation]

9. **Voluntary use, communication and valuation.** The model allows private negotiation, mixed consideration and participant-chosen meanings without automatic valuation, transaction publication, task linkage or coin-specific dispute authority. Check audience boundaries, receipt versus acceptance, and mixed offers without converting a coin action into a registered agreement. [Formal specification, INV-11–13 and INV-25][formal] [Integration boundary cases][integration]

10. **Ordinary marketplace separation.** Independently binding labor/barter agreements retain their own assent, registration and resource safeguards. A coin reference does not import authoritative balances, escrow, authenticity, anti-double-spend or redemption rules into coin handling. Check ordinary obligations and coin references together while preserving their separate authorities. [Marketplace, section 1A][marketplace] [ECON-01][market-decision]

11. **Research facts, claims and inference.** Instrumentation distinguishes hidden coin and appearance identities, legitimate issuance, copies/fabrications, source evidence, uncertainties, corrections and capture gaps. Claims remain alongside truth comparisons; stated reasons remain distinct from contemporaneous and retrospective inference. Check these distinctions and recovery without rewriting source events. [Formal specification, INV-26–30][formal] [Instrumentation, sections 2–6][instrumentation]

12. **Noninterference.** Hidden observation must not affect visible outputs, discovery, validation, timing, errors, resources, communication or recovery. The observer contract supplies a 17-channel leakage matrix and runtime evidence obligations. The actual deployment needs full-trace, access, fault, restoration, timing/load and operator-path evidence; document assertions or an adapter fixture do not demonstrate that evidence. [Instrumentation, section 7][instrumentation] [Observer boundaries][observer]

13. **Research interpretation.** Preserve response opportunities, uptake, silence, nonuse and missing observation as different constructs. Distinguish action, allocation, coin, appearance, actor and run units. Proposed analysis checks should detect unsupported causal dilution, motive or marginal-price claims and dependence between observations. Prior art informs rationale and counterexamples, rather than silently changing accepted mechanics or proving novelty. [Threat model][threat] [Measurement protocol][measurement] [Prior-art audit][prior-art] [Source verification][source-verification]

The A–J labels refer to specification, research, interface, integration and review workstreams around one instrument. They do not describe ten alternative currencies. The five maintained coin contracts and the prior-art pair above are distinct artifacts with their own roles and acceptance limits.

## Findings and the stages they affect

### G01 — “No activation” names two different constructs

Model C's `N0 no activation` means that, after exposure, no agent initiates a coin primitive or coin-related communication. The measurement guide's run-level no activation means no legitimate issuance occurred. Communication or fabrication without legitimate issuance separates those cases. [Model C, emergence model][no-activation-model] [Measurement, non-use][no-activation-measurement]

**Proposed treatment:** keep both constructs explicit and give them distinct names before implementing measurement or comparing runs. This report adopts no replacement terminology. The naming conflict alone does not establish a dependency for an agent-plane-only adapter.

### G02 — Observation completeness needs operational reconciliation

INV-27 requires automatic detection of the specified events and timestamps sufficient for exact order. Model D's reconstruction guarantee is exact about observed evidence and explicitly retains unknowns, uncertain identity and capture gaps. This is an implementation/study-readiness tension requiring evidence; it is not by itself proof that the contracts are logically incompatible. [Formal specification, INV-27][observation-requirement] [Instrumentation, section 6.4][reconstruction]

**Proposed treatment:** specify event coverage, order guarantees, missingness and admissible conclusions for each deployed collector and study. Demonstrate the promised coverage and declare affected unavailable/censored scope when evidence is incomplete. Do not silently relax the accepted observation requirement or treat a hidden-sink fault as permission to gate participant actions. [Integration failure semantics][integration] [Observer boundaries][observer]

### G03 — The first integrated build needs a selected baseline and real interfaces

Model F's first slice consumes identity, private-workspace and transport interfaces; the interface contract deliberately does not choose concrete endpoint names, representation bounds or every rendering detail. The inspected default source inventory includes governance sandbox code but does not identify an integrated coin adapter or demonstrate all participant interfaces required by that slice. This scoped inventory is not a search of every implementation branch. [Integration slices][integration-slices] [Interface][interface] [Inspected source tree][source-tree]

**Proposed treatment:** pin the intended target revision and verify its actual contracts before calling a PRD implementation-ready. Specify a first PR's representations, operations, boundary cases and acceptance checks against those interfaces. A standalone synthetic adapter fixture is a possible narrower proposal, not evidence of complete Concord integration.

### G04 — Historical status text must not reopen settled choices

The marketplace's older section 1A calls refusal unresolved, and historical prior-art prose says acceptance is pending. Later ECON-02 and the preserved research reconciliation qualify those statements. The register records design/research acceptance separately from runtime and empirical validation. [Historical marketplace wording][marketplace] [ECON-02][free-choice] [Research reconciliation][research-reconciliation] [ECON-03][research-decision]

**Proposed treatment:** carry the controlling revision and qualification into future briefs. Preserve historical evidence and source-access limits; do not infer acceptance revocation, forced reuse, permanent marks or a new owner decision merely from an older pending paragraph. This report changes no source contract or historical snapshot.

## Handoff and research use

A requirements draft can use the accepted mechanics as constraints, the prior-art audit as bounded rationale, and the threat/instrumentation/measurement work as stage-appropriate evidence requirements. It should identify deliberate freedoms explicitly so that a reviewer does not mistake them for omitted fraud prevention or scarcity controls.

The smallest planned integrated slice remains Model F's neutral agent-plane adapter, subject to G03. G01 concerns measurement implementation; G02 concerns observer implementation and study evidence. The exact environment, participant/model roster, workload, assignment, windows, sample/power, resource allowance, retention and controlled-condition choices belong to a concrete study and any slice that actually depends on them. Existing environmental designs are not absent merely because the particular study is not instantiated. [Integration, sections 4–6][integration] [Study specification][study-specification]

Future task briefs can link this report's exact published revision and the relevant source contracts. Applicable unresolved dependencies should be identified at the stage they affect rather than treating every later study choice as an automatic blocker for the first adapter. This is handoff advice, not a new execution policy or release of existing dependencies.

## Verification limits and publication status

- The earlier partial review and corrected expanded review are distinct. This public edition is a derived consolidation with source checks, not the unchanged private originals.
- The document identity checks establish byte equality for the seven listed files. They do not establish runtime behavior or fresh reviewer independence.
- This publication pass checks the cited material findings and selected requirements. It does not claim to reread every historical source, every original review comment or every branch.
- Original literature was not newly retrieved, reanalyzed or empirically replicated. The prior-art table's primary-text, metadata-only and unresolved-identity limits remain.
- No coin runtime, full deployment, noninterference experiment, representative workload or scientific result was tested here.
- No production implementation, experiment, revised mechanics or owner acceptance is established by this draft. Independent PR review and owner disposition remain separate.
- This report adds no governing decision and changes none of the cited contracts.

## Public sources

All repository references below are pinned to the inspected public baseline. The provenance notice and acceptance excerpts identify redacted material honestly; a public derivative is not the withheld original.

[formal]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_A_V0.1.md
[threat]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md
[instrumentation]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_D_HIDDEN_INSTRUMENTATION_V0.1.md
[interface]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_E_INTERFACE_V0.1.md
[integration]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md
[marketplace]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/ECONOMY_MARKETPLACE_CONTRACT.md
[economy]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/DECISIONS.md#ECON-01
[free-choice]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/DECISIONS.md#ECON-02
[market-decision]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/DECISIONS.md#ECON-01
[research-decision]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/DECISIONS.md#ECON-03
[acceptance]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/decisions/evidence/LIN-JON-97-COMMENTS.md?plain=1#L38
[integration-acceptance]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/decisions/evidence/LIN-JON-102-ACCEPTANCE.md?plain=1#L27
[owner-provenance]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/decisions/evidence/LOCAL-COIN.md
[observer]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/research/coin-experiment/OBSERVER_BOUNDARIES.md
[measurement]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md
[prior-art]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/JON-98_EXACT_MODEL_PRIOR_ART_AUDIT.md
[source-verification]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/JON-98_SOURCE_VERIFICATION.md
[no-activation-model]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md?plain=1#L81
[no-activation-measurement]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md?plain=1#L189
[observation-requirement]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_A_V0.1.md?plain=1#L113
[reconstruction]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_D_HIDDEN_INSTRUMENTATION_V0.1.md?plain=1#L235
[integration-slices]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md?plain=1#L44
[source-tree]: https://github.com/ptown16801-lang/concord/tree/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/src
[research-reconciliation]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/decisions/evidence/LIN-REGISTER.md?plain=1#L16
[study-specification]: https://github.com/ptown16801-lang/concord/blob/77836f6a5a4313f1bb0a56ba3fa83e2a6a33a1ce/docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md?plain=1#L242
