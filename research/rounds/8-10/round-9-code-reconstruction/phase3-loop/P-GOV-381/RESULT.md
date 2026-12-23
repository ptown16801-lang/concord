# P-GOV-381 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 381](../../../README.md#p-gov-381) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 381-1 | not a defect | package.json names India. Source mismatch with California, no code defect established (inference) |
| 381-2 | blocked | Missing historical personal runtime. Mock resident callback runs |
| 381-3 | blocked | Need persistent June state |
| 381-4 | blocked | Released referendum callback handles valid and invalid taps. Missing opinion mapping and assembly implementation |
| 381-5 | blocked | Missing consent and surveys |

| 381-6 | blocked | runs/install-run.log stops at missing Hermes CLI. Completing enrollment requires resident credentials. |
| 381-7 | blocked | runs/conformance.txt lacks Dizko fixtures, service and comparison revision. |
| 381-8 | not a defect | runs/cli.log and cli2.log show file mode tests sensitive to umask. Normal 022 passes in cli3.log. |
## End-to-end run

Run `timeout 180 bash second.sh` in P-GOV-381. Completion — partial. Substitution — no live resident or service. Bun manifest conformance and real Python vote, rate and approval plugins. Both copies pass 491 Python and 21 Bun tests, 12 and 1 skipped respectively.

runs/cli3.log, runs/tests-*.log and runs/bun-*.log cover selected suites. Full discovery exceeded 60 seconds (runs/all-*). Unlike callback checks this runs the installer preflight and the published conformance CLI. runs/conformance.txt passes pin, schema and skill digests but reports passed=false. No historical resident sessions or external services were run.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

Not applicable. The released plugin tests and installer preflight used no fixed language client. No resident enrollment was attempted. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.
