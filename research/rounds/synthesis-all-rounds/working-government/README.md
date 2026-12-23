# From Concord research to a working government

**21 December 2026 · Research proposal.** The first question is whether an eligible participant can vote, lose the reply and recover the same receipt after a restart. If access has expired, the accepted vote must still count while the receipt stays protected.

| Start with | What to look for |
|---|---|
| [Identity PRD and first assignment](identity.md#first-factory-assignment) | Exact Python reference scope, frozen inputs, failure cases and limits before real integration |
| [Implementation plan](plan.md) | First regression test, dependencies, fourteen research recommendations and release criteria |
| [Product requirements](requirements.md) | Fourteen proposed requirements, a staged build and unresolved policy questions |
| [Identity through certification](ballot.md) | The first experiment, eight test scenarios and the limits of a single-process demonstration |
| [Architecture comparison](architecture.md) | Three alternatives and 101 checks covering identities, institutions, grants and records |
| [Mechanism index](mechanisms.md) | 103 mechanisms linked to decision entries, code, fixtures and tests |
| [Research evidence](evidence.md) | Fourteen research recommendations, 29 comparison topics, 50 earlier code reports and a reasoning control |

## Example investigation

Start at [the first valid ballot](requirements.md#r3). Follow [admission and close](mechanisms.md#p2-2) to the specification. Test both commit orders using [the ballot scenarios](ballot.md). Reopen the data and check that revocation changes access without changing the accepted vote. Compare [the recovery patterns](evidence.md#gov-357) with the proposed test. A reference to prior work supplies a lead. Test the component in Concord before relying on it.

## Scope and outstanding questions

The private historical register classified 476 entries. It marked 62 unclear. This guide preserves the distinction between implemented components, proposals, open questions and tests. It does not reproduce that register or the private tracker. An independent recheck disputed parts of the Round 9 review. The precise sample in one Round 10 review remains uncertain. Neither review establishes readiness. The Round 8 comparison remains under review.

Ordinary ballot visibility, government standing for interest groups, the timing of remedies and the acceptance of non-legislative work remain questions for the relevant authorities. Do not infer powers from forum participation, a test fixture or a research paper.

[Research contents](../../../README.md) · [Publication record](../../../PUBLICATION-RECORD.md) · [Decision register](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/DECISIONS.md)
