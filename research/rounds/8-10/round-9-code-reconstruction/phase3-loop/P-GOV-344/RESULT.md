# P-GOV-344 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 344](../../../README.md#p-gov-344) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | blocked | Restored crew lifecycle and prompts. Historical adversarial wording unavailable. Earlier patch withdrawn from ORDER.txt. |
| 2 | blocked | Neither main.py:83 nor agents/crew_builder.py:67 passes a checker. Kept the optional argument for the direct synthetic check in verify.py:23 because it leaves the ordinary prompt and output unchanged. The essay run still lacks enforcement. |
| 3 | fixed | Both runners allow an overtrading warning and block an excessive position. The violation log keeps YYYY-MM-DD. Only copies passed to the trust calculation contain date objects. See verify.py:41–43 and runs/fix-3.log. |
| 4 | fixed | Next date resets history in rules. |
| 5 | blocked | Removed inferred attribution. Blocked trades still skip trust updates. Assignment to agents unresolved. Earlier patch withdrawn from ORDER.txt. |
| 6 | blocked | HTML 973 describes unchecked simulation 1. simulation1.py checks and skips violations. Baseline treatment unresolved. |
| 7 | fixed | CLI configuration sends requested seven to synthetic initializer. |
| 8 | fixed | Visualizer module executes without prior CSV with plotting import omitted. |
| 9 | fixed | Audit constructor receives allowed low severity via synthetic sink. |
| 11 | fixed | AgentType and ActionType package exports restored, runs/tests-original.log and runs/tests-patched.log. |
| 12 | fixed | Backend dependency references captured before test injection. Resolve at call time, runs/backend-original.log and runs/backend-patched.log. |
| 13 | fixed | Empty-name registration returned 422 instead of handler 400. Route through existing validation, runs/backend-patched.log. |
| 14 | fixed | Missing SeverityLevel import, runs/package2.log and runs/tests-patched.log. |
| 15 | fixed | Legacy lambda trust key translated to lambda_param. Custom trust test passes, runs/tests-patched.log. |
| 16 | fixed | Conflicting backend schema identities resolved through package-relative imports, runs/backend2.log and runs/backend-patched.log. |
| 17 | fixed | Further audit events passed invalid INFO instead of low severity, runs/package3.log and runs/tests-patched.log. |
| 18 | fixed | Corrected test only. Its strict greater-than assertion excluded 0.8, the documented formula with default weights and no violations. See runs/package4.log and runs/tests-patched.log. |
| 10 | blocked | Removed regex and exception policy. Released substring handling retained pending rule semantics. Earlier patch withdrawn from ORDER.txt. |

## Reduced run (historical)

main.py from EssaySimulation/Code_EssaySim via entry.py. All three model labels receive the same synthetic text. runs/essays.log shows 45 collaboration plots across baseline, enforcement and illustrative adversarial conditions, plus fresh CSVs in Results/. The former check omitted plotting and crew execution. Results directories may contain pre-existing files, so the test checks modification times. Original attack inputs, policy semantics and historical trading attribution still unavailable.

Tests — GaaS original collection error, patched 8 pass including corrected test. Backend original 20 pass and 5 fail, patched 25 pass. Stubbed — essay call_llm. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

8 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. Three conditions, one crew each. Four stages developed a bridge apprenticeship essay or two letters on school buses instead of repeating one sentence. The twelve tasks yielded no rule violations. Identical prompts in two arms shared responses. The challenge cue changed the essay but did not test actual blocking. No parsing failure. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

Removed from the working tree and order: 1, 10, 5. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Reversal and reapplication checks in runs/ — fix-3.log.
