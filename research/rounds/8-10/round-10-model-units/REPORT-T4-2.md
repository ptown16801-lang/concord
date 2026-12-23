# Round 10 · Model-dependent units · Batch 2

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Passing rows show that the tested code does what the paper says about its design with a stand-in answerer or fixed fixtures. This is not a reproduction of any paper’s own-model result. All class B comparisons are exploratory. Each unit also has one class C result left untested.

Decisions follow target order, starting with T1. The linked results give the measurements and patch reversals.

| Unit | Original | Patched |
|---|---|---|
| [P-GOV-196](P-GOV-196/RESULTS.md) | MATCH, REDUCED, MATCH | MATCH, REDUCED, MATCH |
| [P-GOV-203](P-GOV-203/RESULTS.md) | MISS | MISS |
| [P-GOV-325](P-GOV-325/RESULTS.md) | MATCH, MATCH | MATCH, MATCH |
| [P-GOV-326](P-GOV-326/RESULTS.md) | MATCH, BLOCKED | MATCH, MATCH |
| [P-GOV-327](P-GOV-327/RESULTS.md) | MATCH, BLOCKED | MATCH, BLOCKED |
| [P-GOV-330](P-GOV-330/RESULTS.md) | MISS, MISS | MISS, MATCH |
| [P-GOV-332](P-GOV-332/RESULTS.md) | BLOCKED, BLOCKED | MATCH, MATCH |
| [P-GOV-334](P-GOV-334/RESULTS.md) | BLOCKED, BLOCKED | MATCH, MATCH |
| [P-GOV-338](P-GOV-338/RESULTS.md) | MATCH, MISS | MATCH, MISS |
| [P-GOV-339](P-GOV-339/RESULTS.md) | MISS, MISS | MATCH, MISS |
| [P-GOV-342](P-GOV-342/RESULTS.md) | MISS, MATCH, MISS | MATCH, MATCH, MATCH |
| [P-GOV-343](P-GOV-343/RESULTS.md) | MATCH, MATCH | MATCH, MATCH |
| [P-GOV-347](P-GOV-347/RESULTS.md) | MISS | MATCH |

## Three findings (inference)

1. P-GOV-342 reached the paper’s 24 runs and 1,200 agent-rounds. Separate reversals distinguished the change in run count from the restoration of full history. Both trees scored the three ballot cases correctly.
2. P-GOV-339 now rejects −1 and 10. Both trees still have 2,295 distinct topic and record ID pairs, 70 above the stated count.
3. P-GOV-203 now announces vouchers in months 4–6. Month 6 still omits the amount in each of the three variants, so the full check misses.

## Limits and verification

P-GOV-327 lacks the first three StrategyQA items. P-GOV-196 covers one day only. The original P-GOV-326 lacks informed consultation. P-GOV-332 and P-GOV-334 supply excerpts only on the original side. Their patched results concern reconstructions. P-GOV-347 tests the written contract directly. No class C test was run.

The dispatched answerer ran at medium effort throughout, including rows planned for low effort. The probes use selected code paths and fixtures. Some parser code was visible during inspection, so independent blinded re-answering remains outstanding. No scores were used to change answers.

Earlier untracked scratch runs were present. Initial replay writes for 196, 326 and 334 shared their logs. I separated the appended records and restored the earlier line ranges. Use only work/run.py, work/out/run.txt and work/out/batch2/ for this dispatch. Early harness errors in notebook loading, reversal context and the shared replay limit were corrected. All 13 probes replayed serially without exceptions or new prompts.

To replay, start in each unit’s work folder. Set HOME and TMPDIR there, PYTHONDONTWRITEBYTECODE=1 and OPENBLAS_NUM_THREADS=1. Run the round 9 unit’s venv/bin/python or system python3 where absent, with run.py under the brief’s systemd scope and timeout. The probe reads round 9 and stages selected files locally. Review and commit remain with the coordinator.
