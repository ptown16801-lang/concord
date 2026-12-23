# P-GOV-330 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 330](../../../README.md#p-gov-330) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | not a defect | Version drift. Current Simulation imports. Paper-era paths require old revision. |
| 2 | fixed | Both creation orders retain first prefab with shared name. Synthetic builds. Check — verify.py:27. |
| 3 | not a defect | Pluggable model dependency. Bundled empty backend runs. |
| 4 | fixed | Missing YAML runtime and pytest-xdist for example and tests. Installed both and reran with explicit local output path. See runs/first.log, config.log, deep-time.log. |
Also ran 11 released simulation checkpoint tests against the no-model backend. See runs/regression.txt.

## End-to-end run

The documented examples.deep_time.run mock CLI now executes two ticks and writes summary.json, CSV, event log and reports in an isolated output directory. See runs/deep-time.log. Previous coverage was registration and checkpoint checks. Missing PyYAML and pytest-xdist resolved via PyPI. After a first timeout and a 12-test subset, fulltest.sh completed 32 tests in each tree (runs/full-{original,patched}.log), limited to checkpoint and Deep Time. An earlier run wrote outside the intended output directory. Explicit output selection corrected this. No historical version parity.

Tests — 32 passed per tree (checkpoint and Deep Time E2E). Stubbed — bundled mock minds. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 3 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

Gaia saved omega, white daisies spread and black daisies held steady. The game master resolved all three actions in one tick (Fig. 1). The CLI retains the mock label and its internal call counter excludes the replay adapter. See calls.jsonl instead.

| id | status | evidence |
|---|---|---|
| 5 | fixed | The initial CLI exited zero despite three pending prompts (0.log). Stop the process on the first uncaught replay miss before fallback can run. |
