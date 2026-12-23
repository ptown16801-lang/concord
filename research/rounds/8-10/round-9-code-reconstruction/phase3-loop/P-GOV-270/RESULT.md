# P-GOV-270

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 270](../../../README.md#p-gov-270) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

Store and nested treatment callbacks exercised in isolation with synthetic messages, fake clock and queue. No agents or sockets started. Git dependencies preclude full suite. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 270-1 | fixed | Reject missing or wrong second input |
| 270-2 | fixed | Reject absent output |
| 270-3 | fixed | Known nil prevents send |
| 270-4 | fixed | Missing context key permitted |
| 270-5 | fixed | No stop after .1 seconds, stop after 1.1 |
| 270-6 | fixed | Empty counters and final queue after process exit tested. Check — test.py:23–24. |
| 270-7 | fixed | Elapsed 1.1 emitted |
| 270-8 | fixed | GitLab protocheck and spearmint installed locally. Logistics tests pass in runs/tests-patched.log. |
| 270-9 | fixed | Three invalid Python escapes in LaTeX strings (runs/escape-first.txt). Escaped source parses with SyntaxWarning fatal (runs/lead.txt). No TeX compilation. Apply last. |
| 270-10 | fixed | Loopback only. Experiment defaults remain 1,000 complaints and 30 seconds. second.sh limits the smoke run to five and three seconds. |
| 270-11 | fixed | Port obsolete history imports and fixtures to current modules See runs/second9.txt |
| 270-12 | fixed | Support cgroup v2 and warn on process peak RSS fallback when no memory controller exists See runs/second9.txt |
| 270-13 | fixed | Port reminder tests and parser handling to installed TatSu See runs/second9.txt |

None for the loopback treatment. Accurate aggregate memory needs a host memory controller.

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second9.txt`. Stubs used — none. The actual treatment_experiment.py driver writes JSON under scenarios/treatment/logs. Verified five completions, emissions and packets with no loss. This extends the predicate checks. It does not establish recovery under packet loss.

Project checks — original 3 pass, 2 fail, 5 collection errors. Patched 22 pass, one memory warning. See runs/tests-*.log. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Not applicable. The treatment used local interprocess messaging. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

Reversal and reapplication checks in runs/ — fix-270-10.log.
