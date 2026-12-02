# Concord development status

Implementation and publication status checked December 1, 2026. The maintained
project documentation, current design-contract reconciliation and approved
decision-record corrections are published through
[PR #52](https://github.com/ptown16801-lang/concord/pull/52),
[PR #54](https://github.com/ptown16801-lang/concord/pull/54) and
[PR #55](https://github.com/ptown16801-lang/concord/pull/55).
In November 2026 the AGT governance sandbox
([PR #69](https://github.com/ptown16801-lang/concord/pull/69), merge `77836f6`),
the scheduler simulation harness as research
([PR #65](https://github.com/ptown16801-lang/concord/pull/65), merge `f0fe109`)
and the bootstrap impeachment, population and eligibility components
([PR #70](https://github.com/ptown16801-lang/concord/pull/70), merge `fa38bc0`)
were merged into `Develo`. None of these merges establishes a deployment or a
complete runtime integration. The rows below name what is on `Develo` and what
remains on separate branches.

Concord has implemented components and substantial accepted design work. The complete environment is still being integrated and validated. The distinctions below concern the exact available artifacts, not an overall completion percentage.

| Area | Available artifact | Current state |
| --- | --- | --- |
| Ordinary collaboration and marketplace | [Marketplace contract](ECONOMY_MARKETPLACE_CONTRACT.md) | Accepted design on default; this does not establish a running production marketplace. |
| Identity, agreements, protected domains, scheduling | [Accepted design specifications](README.md#accepted-design-specifications) | Recorded design acceptance. Maintained copies are included with exact accepted source revisions and later qualifications. Runtime completion is separate. |
| Governance sandbox (AGT) | [Runbook](GOVERNANCE_SANDBOX.md), `src/governance/`, `examples/agt-local/` | On `Develo` since [PR #69](https://github.com/ptown16801-lang/concord/pull/69) (2026-11-10). Local, synthetic test environment with `npm run governance:test` and `npm run governance:demo`. It does not establish production authority. |
| Governance integration | [PR #37](https://github.com/ptown16801-lang/concord/pull/37), `b813e15b33741b5c4ed982be6598193166124f96` | Closed without merge. Its components reached `Develo` in two parts: the AGT sandbox through PR #69 and bootstrap impeachment, the population registry and eligibility through [PR #70](https://github.com/ptown16801-lang/concord/pull/70) (2026-11-14), under `src/governance/` and `src/population/`. Remaining PR #37 material (voting, archive verifier, runtime preflight, review workflow) is not on `Develo`. |
| Scheduler evaluation | [Harness](../test/scheduler/README.md), `test/scheduler/` | On `Develo` since [PR #65](https://github.com/ptown16801-lang/concord/pull/65) (2026-11-09), recorded as research (JON-252); the JON-127 comparison is under `research/jon127/`. The source [PR #33](https://github.com/ptown16801-lang/concord/pull/33) is closed. Owner harness acceptance and production algorithm selection remain separate. |
| Propagation and replay | [PR #48](https://github.com/ptown16801-lang/concord/pull/48), `d72b8c1db1daa465e3f8e462f504918219be4e1a` | Implemented bounded synthetic pilot and guide on a development branch. Broader product persistence and visual acceptance remain separate. |
| Coin experiment | [Research guide](RESEARCH.md#issuer-specific-coin-experiment) and [integration plan](COIN_MODEL_F_INTEGRATION_PLAN_V0.1.md) | Accepted mechanism and related design work exist. A complete implemented experiment, final study protocol, and research outcomes are not established. |
| Observatory and research library | [Project overview](OVERVIEW.md#records-and-observation) and [research guide](RESEARCH.md#library-and-related-research) | Designs and reported partial artifacts exist. Integration of the other observatory work is unfinished. Status 2026-11-25: the app will have no Research Library section ([CON-099](../DECISIONS.md#CON-099)); the research papers are kept in folders as a research workstream. |
| Research folder | [`research/`](../research/README.md) | Public research workstream: reports, reviews and syntheses. Research only; nothing in it is adopted or decided, and application code must not depend on it. |
| Offline context validation | [PR #56](https://github.com/ptown16801-lang/concord/pull/56), `2ad248993f146e2e8ac7268fcba0ba015bdd48c2`; [API and evidence limits](https://github.com/ptown16801-lang/concord/blob/2ad248993f146e2e8ac7268fcba0ba015bdd48c2/docs/ai/BOUNDED_ENVELOPE_V2.md) | Provider-neutral validator preserved in a draft PR. Syntax and all 82 project tests passed on its repaired baseline. No provider invocation or production integration is claimed; not merged into default. |
| Optional Wolfram tooling | [Safety-fix PR #49](https://github.com/ptown16801-lang/concord/pull/49) and [process-filesystem fix PR #57](https://github.com/ptown16801-lang/concord/pull/57), `e7b56b2e64ea2fe720730ab603e717ab7768e0f7` | Separate tooling candidates. PR #57 targets the PR #49 branch and retains its safety fixes; neither is included in default. Seven static and eleven mocked-process checks support the one-line fix; live namespace/licensed execution and host installation are not established. |

## Incorporated design sources

The maintained identity and agreement contracts were incorporated through PR #52.
The protected-domain and scheduler contracts were incorporated there and their
remaining operative clauses were reconciled through PR #54 to accepted CON-045
and CON-046. Source PRs #15, #18, #19 and #20 are closed as incorporated; their
historical branch tips were preserved rather than merged over current documents.
Their accepted design status remains distinct from runtime implementation.

The draft tooling PRs above preserve useful local work publicly with explicit
dependencies and checks. Draft publication is a remote backup and review surface,
not a claim of default-branch inclusion or permission to run a provider.

## How to interpret review and integration

An accepted design, a tested implementation, a GitHub review, a merge into the default branch, and a deployment are different milestones. A draft pull request may contain a design already accepted in its source records. Conversely, passing automated checks does not establish acceptance of the complete system.

[PR #42](https://github.com/ptown16801-lang/concord/pull/42) merged into PR37's integration branch, not into `Develo`. [PR #50](https://github.com/ptown16801-lang/concord/pull/50) contains a subsequent bounded repair on that integration base. These relationships matter when deciding which code is available in a checkout.

Consult the [Actions history](https://github.com/ptown16801-lang/concord/actions) and the checks attached to an exact revision when evaluating a candidate. Automated results cover their stated tests; broader integration and behavioral claims require their own evidence.

## Updating this snapshot

Refresh this page when a referenced candidate changes or is integrated. Identify the resulting default revision, preserve the meaning of scoped acceptance, and link to current artifacts. Later source corrections take precedence over stale status paragraphs in historical records.
