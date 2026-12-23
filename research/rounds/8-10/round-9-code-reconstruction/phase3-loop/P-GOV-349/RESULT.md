# P-GOV-349 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 349](../../../README.md#p-gov-349) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | Both dispatchers retire once, archive and announce. Synthetic change list and imported labor court cycle. Check — verify.py:24,61. |
| 2 | blocked | Removed numeric-law enforcement. Guilty fixture works on text laws. Amount checks against prose remain unresolved. Earlier patch withdrawn from ORDER.txt. |
| 3 | fixed | 10 becomes 4 defendant, 4 plaintiff, 2 state ledger. |
| 4 | blocked | Shared initial law mutation isolated and tested. Historical conditions and independent model outcomes unavailable. |
| 5 | blocked | GPU backend and model assets needed for validation. |
| 6 | fixed | Safety-only fallback returns 15. Ordinary path distinct. |
| 7 | not a defect | Joint treatment as described. No independent effects inferred. |
| 8 | fixed | All four call fragments transmit 1.0 to recorder. |
| 9 | fixed | Legacy construction lacked clock, name, dated memory, case snapshots and phase arguments. Updated fixtures, including target ID and new_level. 63 to 131 passes, runs/legacy-stage3.log. |
| 10 | fixed | Missing pollution history prevented adjudication. Injected the released tracker with a turn record. The judge now returns a decision, 133 passes in legacy-stage4.log. |
| 11 | fixed | Old XML response wrapped the wrong JSON fields. Current flat response and named settlement target yield 137 passes, legacy-stage5.log. |
| 12 | fixed | Test expected health_change instead of returned health_delta. Verified configured per-turn recovery and damage, 139 passes in legacy-patched.log. |
| 13 | not a defect | Twelve price, pollution or profit assertions assume older values. config_pollution.py explicitly rebalances to two turns, costs 5000 and 13000, low emissions 12.5. No evidence that superseded constants should be restored (inference). |
| 14 | blocked | Eight free-text parsing tests call a removed method. One expects invalid levels to raise instead of returning a failure. Need the intended legacy input contract before changing the JSON API. |
| 15 | blocked | Two evidence format and four trial prompt tests require historical field sets or exact wording. Need prompt and evidence schema revision including the no-law reminder. |
| 16 | blocked | Three resident tests expect different purifier, memory trigger and filing behavior. Need authoritative health and litigation policy for this revision. |
| 17 | blocked | Eleven simulation tests assume earlier phase callbacks, context, statistics and voting semantics. Need the matching monthly phase contract and disclosure rules. |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-349. Partial scope. Substitution — built-in RandomMockLLMInterface. Released labor and pollution CLIs with full default small horizons. Default pytest suites 33 passed in each tree.

Both commands run from legal_simulation in LAW_SIM_LLM_MODE=mock. See runs/labor.log, runs/pollution.log and generated logs under patched/legal_simulation/logs. Labor passes four months, pollution advances through July. Earlier checks covered a court cycle and fragments. The GPU macro study remains unverified.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

Additional released tests — `timeout 135 bash legacy.sh` explicitly selects legal_simulation/testcases outside pytest.ini. Original 63 passed, 117 failed. Patched 139 passed, 41 failed. All 180 cases retained and run with the mock backend. Runs are in runs/legacy-{original,patched}.log. The test repairs above change fixtures and expected response fields (inference). They do not establish the paper's historical calibration. The legacy failures remain visible even when classified as a version mismatch.

## Live-answer run

25 unique prompts answered by Codex gpt-6.3-astra (medium).  The client replays exact requests and records an append-only history. Partial scope. One month per CLI with one resident or worker. Factory chose low safety. Alice bought a purifier then protested. GlobalCorp maintained existing terms and its worker continued working. Both ran through monthly review with no lawsuits, so trial and law-change branches were not observed here. Compared with random mock clients this used stable replay, short public rationales and a disabled labor simulation delay. No new parse failures. The legacy suite limitations above remain. These are Codex answers, not paper-model behavior. Repeated exact prompts share an answer. No empirical replication.

## Correction, 2026-12-18

Mock labor and pollution commands. No lawsuit reached in the simulations. Courts tested separately.

Removed from the working tree and order: 2. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Retained partial patches for 4. Copy initial laws per instance. Historical provenance remains open.
