# Round 10 · T1 triage

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

68 A, 8 B, 40 C. 10 RUN, 25 RUN PARTLY, 5 NOT WORTH RUNNING. See [coverage and reasons](TARGETS-SUMMARY.md). No unit was run. No saved run outputs were consulted.

| Unit | A | B | C | Recommendation (inference) |
|---|---:|---:|---:|---|
| [P-GOV-196](P-GOV-196/TARGETS.md) | 2 | 1 | 1 | RUN PARTLY |
| [P-GOV-200](P-GOV-200/TARGETS.md) | 3 | 0 | 1 | RUN |
| [P-GOV-202](P-GOV-202/TARGETS.md) | 2 | 1 | 1 | RUN |
| [P-GOV-203](P-GOV-203/TARGETS.md) | 1 | 0 | 1 | RUN PARTLY |
| [P-GOV-325](P-GOV-325/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-326](P-GOV-326/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-327](P-GOV-327/TARGETS.md) | 1 | 1 | 1 | RUN PARTLY |
| [P-GOV-329](P-GOV-329/TARGETS.md) | 2 | 0 | 1 | RUN |
| [P-GOV-330](P-GOV-330/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-331](P-GOV-331/TARGETS.md) | 2 | 1 | 1 | RUN |
| [P-GOV-332](P-GOV-332/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-333](P-GOV-333/TARGETS.md) | 1 | 0 | 1 | RUN |
| [P-GOV-334](P-GOV-334/TARGETS.md) | 1 | 1 | 1 | RUN PARTLY |
| [P-GOV-335](P-GOV-335/TARGETS.md) | 1 | 0 | 1 | NOT WORTH RUNNING |
| [P-GOV-338](P-GOV-338/TARGETS.md) | 1 | 1 | 1 | RUN PARTLY |
| [P-GOV-339](P-GOV-339/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-340](P-GOV-340/TARGETS.md) | 2 | 0 | 1 | RUN |
| [P-GOV-342](P-GOV-342/TARGETS.md) | 3 | 0 | 1 | RUN PARTLY |
| [P-GOV-343](P-GOV-343/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-344](P-GOV-344/TARGETS.md) | 1 | 0 | 1 | RUN |
| [P-GOV-346](P-GOV-346/TARGETS.md) | 2 | 0 | 1 | NOT WORTH RUNNING |
| [P-GOV-347](P-GOV-347/TARGETS.md) | 1 | 0 | 1 | RUN PARTLY |
| [P-GOV-348](P-GOV-348/TARGETS.md) | 1 | 1 | 1 | RUN PARTLY |
| [P-GOV-349](P-GOV-349/TARGETS.md) | 1 | 0 | 1 | RUN PARTLY |
| [P-GOV-350](P-GOV-350/TARGETS.md) | 2 | 0 | 1 | NOT WORTH RUNNING |
| [P-GOV-352](P-GOV-352/TARGETS.md) | 1 | 0 | 1 | RUN PARTLY |
| [P-GOV-353](P-GOV-353/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-355](P-GOV-355/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-356](P-GOV-356/TARGETS.md) | 1 | 0 | 1 | NOT WORTH RUNNING |
| [P-GOV-357](P-GOV-357/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-358](P-GOV-358/TARGETS.md) | 1 | 0 | 1 | RUN |
| [P-GOV-361](P-GOV-361/TARGETS.md) | 2 | 0 | 1 | NOT WORTH RUNNING |
| [P-GOV-362](P-GOV-362/TARGETS.md) | 2 | 0 | 1 | RUN |
| [P-GOV-363](P-GOV-363/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-365](P-GOV-365/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-367](P-GOV-367/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-371](P-GOV-371/TARGETS.md) | 2 | 0 | 1 | RUN |
| [P-GOV-373](P-GOV-373/TARGETS.md) | 2 | 0 | 1 | RUN PARTLY |
| [P-GOV-375](P-GOV-375/TARGETS.md) | 2 | 1 | 1 | RUN PARTLY |
| [P-GOV-379](P-GOV-379/TARGETS.md) | 1 | 0 | 1 | RUN PARTLY |

## Five targets to check first (inference)

1. P-GOV-196 T2 measures one day. The paper discusses eventual non-convergence. Treat the one-day result as reduced even if both colours occur.
2. P-GOV-327 T2 compares two protocols on a small task slice. The paper pools protocol families. The fixed score of six for nondecision is a proxy.
3. P-GOV-334 T2 uses L230 party labels but relies on reconstructed policy profiles. Check whether the same action and object were endorsed.
4. P-GOV-348 T2 needs common gold questions. The printed pseudocode leaves round counting ambiguous and the harness lacks benchmark assignments.
5. P-GOV-375 T2 varies preview timing only. Missing replay variants prevent checking that the original treatment is identical.

## Limits and handoff

Paper and code paths were checked against the local files and round 8 index. Fifteen printed excerpts have no repository revision. Their reconstructed checks cannot validate an original application. PDF extraction for P-GOV-373 warned of a font mismatch. The cited text was legible. The round 8 index uses basenames for printed code, resolved through round 9. Local Python was available as python3 only.

Scale limits are planning estimates (inference). No timing or memory benchmark was permitted. Prompt totals are formulas or conditional estimates where horizons, branching or batching vary. Class C rows have no rule. Some rows group related endpoints. The register selects headline results and mechanism checks and does not transcribe all tables. No exhaustive conflict audit or executable coverage claim is made. Review and freeze remain with the coordinator.
