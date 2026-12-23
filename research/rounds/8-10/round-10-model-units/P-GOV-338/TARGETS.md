# P-GOV-338: Reputation as a Solution to Cooperation Collapse in LLM-based MASs

> [Study index](../../README.md) · [338 sources](../../README.md#p-gov-338) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-338) (historical locator `ARXIV-2505.05029__Reputation_as_a_Solution_to_Cooperation_Collapse_in_LLM-based_MASs.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-338) (historical locator `RepuNet`), revision `a2d7bc6163567853bdc926bbc22fd0f48a9c5f00`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-338.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-338/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Reputation lookup | “most recently stored value” | L374–378 | deterministic value | A | Exact equality under the check below | 3,9 |
| T2 | Stand-in behaviour | “preference for sharing positive gossip” | L70–71 | qualitative ordering or sign | B | positive target selected more often than negative across ten free choices, alternating display order | 3,7,9 |
| T3 | Sustained cooperation and isolation | “social isolation of exploitative agents” | L67–71 | qualitative ordering or sign | C | — | 3,7,9 |

**Class C headline** — Sustained cooperation and isolation. Excluded because this requires network histories and original models (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex low effort (short social choice). Paper demand — 20 agents (L671) × decisions per agent plus gossip and updates. These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — one pair with successive +1 then −1 records. Read −1. For gossip use equal opportunities to report one positive and one negative encounter. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 10 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L377 concerns reputation state, distinct from time ordering of gossip messages. Score the stored state directly.
