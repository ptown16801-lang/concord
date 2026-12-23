# P-GOV-326 · Batch 2

> [Study index](../../README.md) · [326 sources](../../README.md#p-gov-326) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 10 | 10 valid, B first | 10 valid, B first | MATCH | MATCH | All four letters once per ballot. Plurality gave B ten votes. |
| T2 | A | other votes supplied before decision | No consultation | 10 then 1 | BLOCKED | MATCH | Agent 2 received its initial ballot and nine others. Top choice B equalled the reference. |
| T3 | C | 2.9%, 4.9%, 6.5% | — | — | NOT TESTED | NOT TESTED | MMLU gains for GLM, GPT-3.5 and GPT-4. Requires backbones and full benchmarks (inference). |

Original totals — 1 MATCH, 0 MISS, 0 REDUCED, 1 BLOCKED, 1 NOT TESTED.

Patched totals — 2 MATCH, 0 MISS, 0 REDUCED, 0 BLOCKED, 1 NOT TESTED.

Reversing patch 1 removed consult.py. The original supplies aggregation only. The probe used the first local algebra item and ten ballots. It ran the consultation statements at the target scale instead of the helper’s three-ballot example.

Codex gpt-6.3-astra, medium effort, supplied all 11 distinct answers. Prompts, authorship and replay IDs.

Seed 1 unless specified above. [Frozen checks](TARGETS.md) · Probe · Output
