# P-GOV-203 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 203](../../../README.md#p-gov-203) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

## First pass and gap review

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 203-1 | blocked | Kept 500 instead of 10 because the paper specifies a random sample of 500 (p. 9). The CGSS extraction and sampled IDs are unverified. |
| 203-2 | blocked | Kept index 0 for both pools because config_exp1.yaml defines one client. llm_load_balancer.py:46–62 already skips absent indices 1–3. This removes invalid references without selecting a different client. GLM-4-9B remains unavailable. |
| 203-3 | fixed | All three voucher amounts reach the policy lookup at months 4, 5 and 6 of 0–11. Table 1 supplies the announcement, second batch and final reminder. |
| 203-4 | blocked | Synthetic subsidy grid generated. Exact historical levels missing. |
| 203-5 | fixed | Original time mutation leaves prior snapshot at epoch 2. |
| 203-6 | fixed | Creation-time decay .99 at one hour, importance removed. Hour unit retained (inference). |
| 203-7 | fixed | Example now returns typed post array from config. No guarantee of model compliance. |
| 203-8 | not a defect | Empty posts are an initial condition. Paper does not supply five seed texts. |
| 203-9 | fixed | Executed persistence call with stale prior record and fallback decision, defaults include failure reasoning. |
| 203-10 | blocked | Section 6.9 reorders four prompt modules. repeat.py varies seeds only. Kept as a separate offline driver, with no prompt-order comparison. |
| 203-11 | blocked | Removed the consumer-type proxy. Historical interest measure unresolved. Released lookup misses consumer_type. Earlier patch withdrawn from ORDER.txt. |
| 203-12 | fixed | Eight selected posts rendered in prompt. |
| 203-13 | fixed | Missing NetworkX in second2.txt stopped vehicle initialization. Installed 3.7 and reran the vehicle simulation in second5.txt. |
| 203-14 | fixed | main.py now propagates exceptions after database cleanup. Both negative tests in second5.txt exit nonzero. |
| 203-15 | fixed | Zero median income caused division by zero in second3.txt. Treat affordability as zero for nonpositive income (inference). Five repeats in second5.txt without those errors. |
| 203-16 | fixed | Missing module directory led to incomplete output in runs/error-case.txt. Invalid group now raises ValueError in runs/subsystem_directory_group.log. |
| 203-17 | fixed | Missing data yielded an empty simulation in runs/error-case2.txt. Now returns FileNotFoundError in runs/agent_data_path.log. |
| 203-18 | fixed | A test export now omits sensitive configuration fields. No external remediation is inferred. |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in this unit. See `runs/second5.txt`. Stubs used — typed chat responses and deterministic embeddings. sim.py runs src/main.py with a sanitized exp1 fixture and NumPy 1.26.4 for Python 3.12. Checked results.db for 2 static profiles, 4 agent rows and 14 subsystem rows. This exercises the simulation beyond isolated helpers. The exp2 vehicle driver repeats five times and verifies persisted prompts and purchase decisions. Two negative tests exercise the real main script with missing inputs. The evaluator remains a placeholder.

Project checks — no released tests found. The table reflects the wider download permission. Any remaining blocked rows still require the listed inputs or decisions. This verifies mechanics only.

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 9 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

One voucher agent and two vehicle agents made two decisions each. Changing spending and purchase intentions and a shift toward electric replaced constant scores. SQLite retained six agent rows across two runs, consistent with pp. 6–7. Vehicle seed 2 only. Embeddings remain synthetic.

| id | status | evidence |
|---|---|---|
| 203-19 | fixed | A one-agent vehicle network failed with k greater than n (4.log). Use the minimum two agents for this network and verify all four rows. This is a small-run configuration repair. |

## Correction, 2026-12-18

The saved two-epoch replay cannot reach voucher month four. The schedule check uses the economic subsystem lookup.

Removed from the working tree and order: 203-11. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.

Retained partial patches for 203-1, 203-2, 203-10. Paper sample size, single configured index and standalone seed driver. No claim of cohort or prompt equivalence.

Reversal and reapplication checks in runs/ — fix-203-3.log.
