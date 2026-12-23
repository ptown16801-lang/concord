# Round 10 · Model-dependent units · Batch 1

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Passing rows show that the tested code does what the paper describes about its design with a stand-in answerer or fixed inputs. This is not a reproduction of any paper’s own-model result.

| Unit | Original | Patched | Main observation |
|---|---|---|---|
| [P-GOV-200](P-GOV-200/RESULTS.md) | 2 MATCH, 1 MISS | 3 MATCH | Scheduled samples rose from 20,000 to 35,000. |
| [P-GOV-202](P-GOV-202/RESULTS.md) | 3 MATCH | 3 MATCH | Only unanimous states qualified. Majority preference was exploratory. |
| [P-GOV-329](P-GOV-329/RESULTS.md) | 2 MISS | 2 MATCH | The older memory lost its advantage. |
| [P-GOV-331](P-GOV-331/RESULTS.md) | 2 MATCH, 1 MISS | 2 MATCH, 1 MISS | One top choice changed in three pairs. |
| [P-GOV-333](P-GOV-333/RESULTS.md) | 1 MISS | 1 MATCH | At the threshold, month 12 no longer counts. |
| [P-GOV-340](P-GOV-340/RESULTS.md) | 1 MATCH, 1 BLOCKED | 2 MATCH | Only the patched tree had the export. |
| [P-GOV-344](P-GOV-344/RESULTS.md) | 1 MISS | 1 MATCH | Trade 51 now warns and the next day starts clean. |
| [P-GOV-358](P-GOV-358/RESULTS.md) | 1 BLOCKED | 1 MATCH | Reconstruction only. All 128 cases agreed. |
| [P-GOV-362](P-GOV-362/RESULTS.md) | 2 MISS | 2 MATCH | Full context and numeric routing passed after repair. |
| [P-GOV-371](P-GOV-371/RESULTS.md) | 2 BLOCKED | 2 MATCH | Reconstruction only. The fixture enumerated the design. |

## Three findings (inference)

1. P-GOV-329 originally gave the older memory more weight. Patches 5 and 6 independently corrected decay and ranking weights.
2. P-GOV-333 counted a stock exactly at the threshold as survival. Patch 2 changed the endpoint from 12 months to 11 and reversed success.
3. P-GOV-331 scored all six rankings correctly. Its exploratory order comparison missed on both trees. One change fell short of two.

## Scope and limitations

Each table entry excludes one class C row per unit. All ten remain NOT TESTED for the reasons in the unit reports. No reduced runs. Original checks were blocked by missing vote data in 340 and missing implementations in 358 and 371. The latter two patched trees are reconstructions. The 371 design count tests the stated factors only.

I answered 20 opinion prompts and six ballots as Codex gpt-6.3-astra at the dispatched medium effort. The target plans suggested low. Both exploratory comparisons used one worker context. I saw parser excerpts while locating prompts before answering, so these were not blind trials. No independent re-answer or paper-model validation was done. The remaining checks used fixed inputs or dry recorders.

For replay, start in each work directory. Set W and HOME and TMPDIR to that directory, R to the absolute round 9 phase3-loop directory, U to its matching unit directory, PYTHONPATH to R and LIVE_DIR to W/out. Set PYTHONDONTWRITEBYTECODE, PYTHONHASHSEED and OPENBLAS_NUM_THREADS to 1. Run test.py with the unit venv Python or system Python where absent, under the scope and timeout in BRIEF-T4-1.md. Replay appends call logs.
