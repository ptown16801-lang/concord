# Concord documentation

Start with the [project overview](OVERVIEW.md), which explains Concord's design. The table below says where each kind of fact is recorded. There is no separate status page; each source below is the only place its facts are kept.

| Reader need | Guide |
| --- | --- |
| Understand the system | [Project overview](OVERVIEW.md) |
| What was decided | [Decision register](../DECISIONS.md) |
| What landed, when, and by which pull request | [Changelog](../CHANGELOG.md) |
| What is on the default branch | The tree itself: [source README](../src/README.md) and [test README](../test/README.md) |
| What is on a branch and not merged | The [pull request list](https://github.com/ptown16801-lang/concord/pulls) |
| Inspect or run available code | [Development guide](DEVELOPMENT.md) |
| Understand experiments and evidence | [Research guide](RESEARCH.md) |
| Understand negotiated work | [Marketplace and collaboration contract](ECONOMY_MARKETPLACE_CONTRACT.md) |
| Contribute a change | [Contribution guide](../CONTRIBUTING.md) |

## Accepted design specifications

These links identify the source revisions with recorded design acceptance. Maintained copies are included here with their exact source revisions and current qualifications. They document accepted designs, not runtime completion. The security contract explicitly identifies later admission requirements that supersede its older cancellation language.

- [Identity, memory, and succession](IDENTITY_PERSISTENCE_CONTRACT.md)
- [Agreement lifecycle](AGREEMENT_LIFECYCLE.md)
- [Protected domains and authoritative stores](SECURITY_DOMAIN_CONTRACT.md)
- [Scheduling, legality checking, and continuity](SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md)

## Implementation and research candidates

Read each candidate's scope, then check the [changelog](../CHANGELOG.md) and the [pull request list](https://github.com/ptown16801-lang/concord/pulls) before treating it as an integrated capability.

- [Governance sandbox and bootstrap components](GOVERNANCE_SANDBOX.md) — on the default branch under `src/governance/` and `src/population/`; synthetic, with no production authority. The closed [PR #37](https://github.com/ptown16801-lang/concord/pull/37) holds the rest of the earlier integration candidate.
- [Synthetic scheduler evaluation](../test/scheduler/README.md) — evaluation harness kept as research on the default branch, not a selected production scheduler.
- [Decision propagation pilot](https://github.com/ptown16801-lang/concord/blob/d72b8c1db1daa465e3f8e462f504918219be4e1a/docs/design/JON-24-LOCAL-PILOT.md) — bounded local synthetic implementation.
- [Coin integration design](COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md) — implementation plan and study requirements.
- Coin model documents: [formal specification](COIN_MODEL_A_V0.1.md), [prior-art audit](JON-98_EXACT_MODEL_PRIOR_ART_AUDIT.md) with its [source verification](JON-98_SOURCE_VERIFICATION.md), [threat and emergence model](COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md), [hidden research instrumentation](COIN_MODEL_D_HIDDEN_INSTRUMENTATION_V0.1.md), and [agent-facing interface](COIN_MODEL_E_INTERFACE_V0.1.md).
- [Generative Agents analysis](GENERATIVE_AGENTS_ANALYSIS.md) — literature analysis and recommendations.
- [Adversarial governance fixtures](../qa/jon58/README.md) — fixture pack and validator; not yet connected to the governance implementation.

## Decisions and provenance

The [decision register](../DECISIONS.md), [project record](../PROJECT_RECORD.md), and [source register](decisions/SOURCES.md) preserve detailed requirements and origins. Historical snapshots include superseded descriptions and dated review results. They support traceability; they are not the primary introduction to Concord.

## Detailed engineering and research documents

These documents identify their accepted boundaries, proposed details, and implementation limits individually.

- [Archivist publication](design/ARCHIVIST_PUBLICATION.md) — publication records, authority boundaries, and unexecuted acceptance scenarios.
- [Checkpoint neighborhoods](design/CHECKPOINT_NEIGHBORHOOD.md) — typed relationships and authorized exploration.
- [Population and voting](architecture/POPULATION_AND_VOTING.md) and [cross-component boundaries](design/POPULATION_VOTING_BOUNDARIES.md) — identity, eligibility, electorate, and integration responsibilities.
- [Sealed census](design/SEALED_CENSUS.md) — population accounting and protected visibility.
- [Relational observatory](design/RELATIONAL_OBSERVATORY.md) — temporal comparisons and interpretation limits.
- [Political system representation audit](POLITICAL_SYSTEM_AUDIT_2026-11-11.md) — existing models, candidate implementations, map notation, and source-qualified integration limits.
- [Search and records](design/SEARCH_AND_RECORDS.md) — authorized discovery, record identity, and guide navigation.
- [Scheduler selection research](research/SCHEDULER_SELECTION.md) — evaluation requirements; candidates remain unselected.
- [Simulation and resilience study](research/SIMULATION_AND_RESILIENCE.md) — reproducible synthetic queue model, results, and limits.
- [Coin experiment references](research/coin-experiment/README.md), [observer boundaries](research/coin-experiment/OBSERVER_BOUNDARIES.md), and [measurement protocol requirements](research/coin-experiment/MEASUREMENT_PROTOCOL.md) — mechanisms, isolation requirements, measurements, and unresolved study choices.
- [Research Library](research/RESEARCH_LIBRARY.md) — design boundaries. Status 2026-11-25: the library page design is superseded by [CON-099](../DECISIONS.md#CON-099); the app will have no Research Library section, and the papers are kept in folders.

## Reviewed proposals and repair plans

The following are documented proposals, not newly adopted production procedures or authorization to implement them:

- [Temporary restrictions](proposals/TEMPORARY_RESTRICTIONS.md)
- [Impeachment appeals](proposals/IMPEACHMENT_APPEALS.md)
- [Eligibility-boundary repair](proposals/ELIGIBILITY_BOUNDARY_REPAIR.md)
- [Government records database](proposals/GOVERNMENT_RECORDS.md) — domain map and SQL alternatives with dated comparison limits.
