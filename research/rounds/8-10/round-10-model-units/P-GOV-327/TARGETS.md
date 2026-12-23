# P-GOV-327: Voting or Consensus? Decision-Making in Multi-Agent Debate

> [Study index](../../README.md) · [327 sources](../../README.md#p-gov-327) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-327) (historical locator `ACL-2025.findings-acl.606__Voting_or_Consensus_Decision-Making_in_Multi-Agent_Debate.pdf`). Locations use default pdftotext output (count blanks, keep form feeds within lines) lines.

Code [code record](../../README.md#p-gov-327) (historical locator `decision-protocols`), revision `fd6f7c4146c29c620dc2fc56a9305e353262ce2a`. Source record `rounds/round-9-code-reconstruction/units/P-GOV-327.md`. Compare `original/` and `patched/` in `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-327/`.

## Targets

| ID | What | Paper value or words | Where | Kind | Class | Match rule (inference) | Possible gaps (inference) |
|---|---|---|---|---|---|---|---|
| T1 | Turn ceiling | 5 | L563–564 | exact count | A | Exact equality under the check below | 1,4,5 |
| T2 | Stand-in behaviour | “consensus is more suitable for applications that require quick decision-making” | L558–561 | qualitative ordering or sign | B | mean decision turn for unanimity < majority vote over three paired items, undecided at cap counts as 6 | 1,4,5 |
| T3 | Reasoning voting gain, knowledge consensus gain and mean rounds | 13.2%, 2.8%, 3.38 vs 1.42 | L23–28,558–559 | statistic over random runs | C | — | 1,4,5 |

**Class C headline** — Reasoning voting gain, knowledge consensus gain and mean rounds. Excluded because this requires original models and task mix (inference). No stand-in numerical reproduction or margin is authorized. No round 9 patch can establish this result here.

## Stand-in plan (inference)

**RUN PARTLY** for the checks above. Answerer — Codex medium effort (multi-turn reasoning). Paper demand — up to 15 speeches per three-agent item plus ballots (L46,564). These are prompt estimates or decision slots for the named comparison. Retries and unreported batching can change totals.

Maximum planned scale per tree under 2 GB and 30 minutes per run — three three-agent items per protocol, majority vote vs unanimity. Force continuing disagreement only for the separate ceiling fixture. Run each additional A fixture once at the sizes in its row. A uses exact equality throughout, including counts, sequences and boundary cases. Use fixed inputs for independent mechanism checks. Never force answers for B.

Budget per run — 45 fresh prompts at most. Use one process at a time, short responses and no local model weights. Split independent repetitions into separate runs. This is an unmeasured ceiling. Stop at either resource limit. Missing inputs, missing implementation or crashes are BLOCKED. Smaller completed comparisons are REDUCED and cannot count as full matches. Use identical inputs on both trees and record seeds starting at 1, prompt authorship and replay identity. Answer from prompts alone. A strict inequality excludes ties.

## Attribution and paper disagreements (inference)

Bare gap numbers use the unit prefix where required. The gap numbers refer to this unit’s round 9 RESULT.md. They identify possible effects, including input and scheduling changes. C lists upstream candidates only. Isolate a patch before attributing a difference.

L563–566 qualifies early termination with approval failures. The comparison is one protocol pair only. Use first three common StrategyQA items in dataset order.
