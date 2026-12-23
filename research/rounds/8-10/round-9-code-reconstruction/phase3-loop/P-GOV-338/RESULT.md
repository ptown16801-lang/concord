# P-GOV-338

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 338](../../../README.md#p-gov-338) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

Local synthetic configuration, seeds, gossip, isolated terminal command, persona save/restore with auxiliary stores simulated. No model. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | Local storage and synthetic defaults load |
| 2 | fixed | All three local step_0 paths found |
| 3 | fixed | Recent target gossip returned No normal caller identified. |
| 4 | fixed | fin invokes save exactly once. Check — test.py:20. |
| 5 | not a defect | Explicit single source of truth documented in resolve_llm and exercised |
| 6 | fixed | Both roles survive JSON reload. Check — test.py:27. |
| 7 | fixed | All four PD variants dropped the stage tuple after printing. Ten false failures in runs/pd8.log, ten completions without gossip in runs/pd.log. Only this variant exercised. |
| 8 | fixed | One failed game now stops the batch after retries. This is a local failure policy (inference). Check — entry.py:31–33. |

The manifest specifies Python 3.13+, while this CLI path completes on 3.12. No optional graph analyses run.

| 9 | fixed | Live self-update treated the new evaluation as prior reputation and showed an empty evaluation to the model. Corrected the two inputs in prompt construction. Compare Aisha’s first and revised self-update records in runs/live/answers.jsonl. |

## End-to-end run

scripts/run_simulation.py --scenario pd --steps 1 --reputation y --gossip n via entry.py. Real pairing, payoffs, reputation and saving now run together. runs/pd.log records ten completions and 20 saved scratch states under patched/sim_storage/<run>/step_0. A separate invalid pair exercises failure propagation. Earlier malformed synthetic output responses were corrected in the client (runs/pd1.log through pd7.log). The first pass tested storage and terminal fragments only.

Tests — No released suite. Additional invalid-player test raises after retries. Stubbed — OpenAI chat completions. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

13 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Completion — yes. One pair from the 20-person seed played PD and both cooperated. They chose to connect and gave differentiated reputation distributions instead of uniform scores. The copied output still includes 20 seed files. Only Aisha and Ahmed played. One superseded self-assessment remains in the audit trail. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.
