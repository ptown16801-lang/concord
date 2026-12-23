# P-GOV-200: Emergent social conventions and collective bias in LLM populations

> [Study index](../../README.md) · [200 sources](../../README.md#p-gov-200) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-200) (historical locator `Emergent_social_conventions_and_collective_bias_in_LLM_populations.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-200) (historical locator `AI-norms`), revision `e57aeef151a46108fd1521c66e345e557e57dbf6`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-200.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-200/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Players per interaction | 2 | L142–149 | exact count | A | Exact equality under the check below | 4,6,7 |
| T2 | Initial memory | empty | L151–155 | exact count | A | Zero prior interactions at each player’s first appearance | 5 |
| T3 | Empty-history sample schedule | 10,000 per model except 5,000 for Llama-3-70B-Instruct | L324 | exact count | A | Count scheduled requests in a dry recorder with no model answers | 1 |
| T4 | Collective amplification and individual bias tests | P = .068, .116, .757, .849 | L321–325 | statistic over random runs | C | — | 1,4,6,7 |

**Class C headline** — Collective amplification and individual bias tests. Excluded because this requires model-specific samples and 40 consensus runs (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN** for the checks above. Answerer — Codex low effort (binary convention). Paper demand — 35,000 empty-memory choices in Fig 2B plus two per ordinary pair. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — 10 successive pairs from N=24, W=2. Check both score changes equal and positive on agreement, negative otherwise. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 20 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

No conflicting readings found for these selected targets.
