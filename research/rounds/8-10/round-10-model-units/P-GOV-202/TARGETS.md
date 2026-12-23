# P-GOV-202: AI agents can coordinate via majority-following beyond human scale

> [Study index](../../README.md) · [202 sources](../../README.md#p-gov-202) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-202) (historical locator `AI_agents_can_coordinate_via_majority-following_beyond_human_scale__arXiv_preprint.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-202) (historical locator `LLMs-Opinion-Dynamics`), revision `889567cc50ca708e976bbf8a3ca5c010743f40c3`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-202.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-202/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Absolute magnetization for complete coordination | 1 | L399 | deterministic value | A | Exact equality under the check below | 4 |
| T2 | Stand-in behaviour | “an increasing function of m” | L153–157 | qualitative ordering or sign | B | k choices more frequent on k-majority lists across 10 paired draws | 1,2,3 |
| T3 | Update budget at N=50 and t=10 | 10 per agent on average | L111–118 | exact count | A | Exactly 500 single-agent update slots in one recorded schedule | 3,6 |
| T4 | Final coordination across five models | “Some models always fully coordinate, while the others never do so” | L101–103 | qualitative ordering or sign | C | — | 1–4,6,7 |

**Class C headline** — Final coordination across five models. Excluded because this requires 20 trajectories per model (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN** for the checks above. Answerer — Codex low effort (binary majority response). Paper demand — 100 × 50 × 10 = 50,000 updates for Fig 2 (L111–118,142–144), Fig 6 uses 200 trials per setting L615–618. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — N=50, score states with 25, 49 and 50 identical votes. Only last qualifies. For adoption use shuffled k/z lists with 39 vs 10 and 10 vs 39 peers (exclude focal agent per L112), T=.2. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 20 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L395–399 distinguishes nonzero equilibrium from unanimity. Score only unanimity. The adoption probe uses peer lists per L112 rather than the full N for display.
