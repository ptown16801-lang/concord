# P-GOV-202 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 202](../../../README.md#p-gov-202) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Driver supplies T=.2 to all 20 synthetic calls. Check — verify.py:30–31. |
| 2 | fixed | All start with 25. |
| 3 | fixed | Single simulated k completes 4/4 at limit. |
| 4 | fixed | Partial .5 excluded from both counts. |
| 5 | fixed | Inset input filenames resolve on disk. |
| 6 | fixed | Figure preset sends 1500 budget for 150. |
| 7 | fixed | Split children stop after two successive cohesive decisions. Near-half restart retained. Seven-iteration cap cannot cover Figure 1’s ten. |

## End-to-end run

Run `timeout 180 bash second.sh` in this unit. See `runs/second.txt`. Stubs used — replicate.stream returns k. The opinion_dynamics_chatgpt.py driver now runs with smaller constants including N=10, two repeats and two split phases. Verified transition, magnetization, timing and letter-count outputs under patched/tmp*. The earlier checks used individual calls.

Project checks — no suite found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 28 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Both z and k were chosen. The four-node example reached absolute magnetization one and the final five-letter majority check was correct (p. 8). Includes 21 prompts from the initial larger run. The final pass uses one initial fraction and one split level.

| id | status | evidence |
|---|---|---|
| 8 | fixed | Worker swallowed the missing-answer exit and retried on None until timeout (0.log). Stop at the process boundary after persisting each pending request. |

## Correction, 2026-12-18

Figure 1 spans ten iterations. opinion_dynamics_chatgpt.py:381 caps splits at seven. The streak check does not reproduce the figure.
