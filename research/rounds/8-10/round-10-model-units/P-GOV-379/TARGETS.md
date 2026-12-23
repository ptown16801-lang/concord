# P-GOV-379: Simulating Democratic Deliberation: Representing Pluralistic Preferences through Electoral Systems in Multi-Agent LLMs

> [Study index](../../README.md) · [379 sources](../../README.md#p-gov-379) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-379) (historical locator `UNLISTED__VoteSim_Simulating_Democratic_Deliberation_Faulkner_et_al_2026.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-379) (historical locator `VoteSim`), revision `c389c9af5579`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-379.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-379/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | District allocation | 4–15 seats per district, 65 total | L260–265 | deterministic value | A | Exact equality under the check below | 379-1 open for inputs, 379-2 and 379-3 for awards only |
| T2 | Pluralistic preference | “best achieved through proportional electoral representation” | L34–39 | qualitative ordering or sign | C | — | 379-2–8,379-10,379-14,379-16 |

**Class C headline** — Pluralistic preference. Excluded because this requires full persona and issue panel (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — none needed (seat accounting). Paper demand — 120 or 635 voter decisions per issue per ballot pass (Fig 4 L886–888) plus deliberation. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one complete district map with valid deterministic ballots for each of seven systems. Compare assigned magnitudes before voting and awarded totals separately. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 0 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L260–262 gives assigned magnitudes. Appendix A p.14 allows a single seat on outright victory versus all on runoff. Do not impose 65 awarded seats there. Harm is holistic on p.22 versus averaged on p.27 (gap 379-9). Neither enters the assignment check.
