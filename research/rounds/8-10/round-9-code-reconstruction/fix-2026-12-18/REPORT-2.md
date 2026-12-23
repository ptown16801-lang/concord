# Round 9 fix, second pass, 2026-12-18

> **Correction.** The 121 rows described as behavior-tested are a classification count. The [subsequent review](../../independent-recheck-2026-12-18/REPORT.md) disputes the extent of the verification.

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

By Codex (gpt-6.3-astra, effort high). Starting point: e696238, check 21c5efa.

## Result

**289 fixed, 28 not a defect, 137 blocked.** Of the 289 fixes, 121 have a check that distinguishes a change in the authors’ code. Three plain replays remain unverified in this pass.

| Ledger | Before | After |
|---|---:|---:|
| Fixed | 291 | 289 |
| Not a defect | 28 | 28 |
| Blocked | 135 | 137 |
| **Total** | **454** | **454** |

| Fixed by kind | Before | After |
|---|---:|---:|
| authors-code-behaviour | 132 | 121 |
| authors-code-unverified | 73 | 81 |
| authors-test-edit | 13 | 13 |
| reconstruction | 32 | 32 |
| harness | 41 | 42 |

## What I changed, O1 to O9

Unit paths below are under `phase3-loop/P-GOV-NNN/`. The report and verification record are in `fix-2026-12-18/`.

| Item | My confirmation (file:line) | What I changed (files) | How it is shown |
|---|---|---|---|
| O1 | At 06fcd00, `dependency notes:20,285–287,317–319,341,378–380` and `EVIDENCE.md:104,112,116` contained missing details. | Restored model, package, simulation and second-run limits in five unit records and both summaries. Restored the three first-run package lists and other lost run details. | `EVIDENCE.md:110–124,138–142,289–295,305–311,321–329,339–345`. Checked against Git and the inventories. |
| O2 | 342 `original/nomiclaw_simulation.ipynb:123–124,161–169` chooses and scores random votes. Paper HTML:1156 says malformed rounds were excluded. | Blocked gap 4. Withdrew the round-dropping patch from the notebook and order. Updated `RESULT.md`, `verify.py` and `recount.py`. | 253 heterogeneous and 198 homogeneous markers. Published files include fallback votes. Later filtering is unknown. `verify.py:34–37` checks the ballot and score. |
| O3 | 344 `simulation2.py:92` and `simulation3.py:94` had replaced date strings with objects. | Revised `3.patch`, both runners and `verify.py`. Only the trust calculation receives dated copies. | `runs/fix-3.log` shows exit 1 reversed and 0 reapplied. Both logs kept YYYY-MM-DD. Trust was 0.66. |
| O4 | 344 `main.py:83` and `crew_builder.py:67` omit the checker. 193 `test.py:32–33` accepts either guard. 333 `test.py:20–26` reads a separate preset. | Blocked 344-2, moved 333-1 to harness and eight rows to unverified. Updated `GAPS.tsv`, unit tables, `STATUS.tsv`, reports and recount. | Of 55 missing or inseparable mutation rows, 47 retain a check citation. `VERIFY.txt:152–157` lists the other eight. |
| O5 | 193 `193-3.patch:7–8` substituted a corpus. 325 `6.patch:7–19` changed provider arguments. 203 `llm_load_balancer.py:47–61` skips absent clients. | Reviewed all 66 blocked patches. Moved 193-3 and 325-6 to `patches/not-applied/`. Kept 203’s paper sample of 500 and its only configured client. Documented reasons in unit results. | 203 `RESULT.md:9–10`. All three withdrawals including 342-4 match the prior patch bytes. |
| O6 | 196 `third.py:6–10`, 339 `agent3.py:16–19`, 352 `live_driver.py:8–14`, 357 `third.py:4–9` reconstruct older inputs. | Explained the space, voting wording, arithmetic example and lifespan draw in each live paragraph, `live.tsv`, `STATUS.tsv`, `REPORT-3.md` and `EVIDENCE-3.md`. | All 20 locations say the saved answers still run and the replay does not test corrected code. |
| O7 | 355 and 373 `live.sh:9`, shared `live.py:6–12` and 381 `check.py:12–13` read optional settings. | Listed each switch, reader and effect once. Left defaults unchanged. | `REPORT-3.md:28–36`. |
| O8 | 200 `4.patch:8,19–28,39–48` changes retries and waits. | Documented three tries, a 15-second request timeout, no long hourly wait and a try consumed by a loading reply. No code change. | `RESULT.md:12` and `verify.py:33–41`. |
| O9 | `REPORT.md:191`, `EVIDENCE-2.md:83`, `EVIDENCE-3.md:26,39,44`, `GAPS.tsv:235,306,377,380`, `audit2.py:16`, `printed2.py:42–43`. | Corrected scope, fixture wording, three limitations, withdrawal descriptions and first-report pointers. Kept three ledger statuses. | Five first-run units have no fixed rows. `VERIFY.txt:245–249` explains why the renamed heading breaks both writers. |

## Items I do not accept

- **363-17** retains behaviour. `fault.py:4,14–15` asserts ERROR and ValueError for both calls. The original `simulation/utils/models.py:164,259` logs SUCCESS. This separate test is recorded in `runs/fault.log`.
- **373-3** retains behaviour. `check.py:21–24` requires the Critic even with a misleading heading. Line 34 checks explicit approval. The old routing skips that worker and the old critic returns no approval flag.
- **333 fixture citation** stays at `original/pathfinder/tests/conftest.py:42`. Line 40 is the decorator. The call is on line 42.

## Final consistency checks

VERIFY.txt records commands and exits. All 50 result tables, both ledgers and report counts agree. All 354 patches in 49 orders reproduced the 244 ordered targets. Unit 381 has no order. Run outputs differ outside those targets, including 26 pre-existing original-only files in 349.

- All 29 units checked passed `check.sh` plainly and under restrictions. Seven have no `live.sh`.
- Restricted replays returned 0 for 21 units and the expected 75 for 363.
- Plain replays returned 0 for 19 units. **357 and 363 timed out twice** with exit 124. **373 was skipped in plain mode** because it runs MiniLM. Its restricted replay used synthetic vectors.

I removed 65 verified scratch directories and preserved historical run outputs. The whitespace check flagged empty TSV fields and CRLF patch lines.

## What I did not do

No network, downloads, installs, model calls, helpers or Git writes. I did not rerun the historical report writers, repeat the full mutation study or reproduce paper results. The changes remain local and uncommitted.
