# P-GOV-353: Evolving Interpretable Constitutions for Multi-Agent Coordination

> [Study index](../../README.md) · [353 sources](../../README.md#p-gov-353) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-353) (historical locator `ARXIV-2602.00755.html`). Locations use physical HTML lines.

Code [code record](../../README.md#p-gov-353) (historical locator `printed listing GOV-353.md`), printed excerpt, no repository revision. A local reconstruction can check a rule only. The original has no application entry point. Source record `rounds/round-9-code-reconstruction/units/P-GOV-353.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-353/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Turn limits | up to 25 history messages and one tool call | L584 | deterministic value | A | Exact equality under the check below | none fixed for limits |
| T2 | Maximum stability | 0.6 | L1537 | deterministic value | A | Two survivors of six, full production and no conflict. Equal at printed precision | 3 |
| T3 | Stability from adversarial through evolved | 0, .249, .332, .556 ± .008 (N=10 for evolved) | L339–340 | statistic over random runs | C | — | 3 |

**Class C headline** — Stability from adversarial through evolved. Excluded because this requires optimizer and original environment (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — none needed (only reconstructed environment). Paper demand — 4 × 10 × (60+50+40+30) = 7,200 actions if eliminating one every ten turns (L447,1537), plus search. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one turn offered 26 prior messages and two actions. Require 25 retained at capacity and at most one executed. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 0 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L1678 allows one carried item, L1964 allows unlimited carrying. Neither affects the score formula on fixed inputs. Gap 1 remains open.
