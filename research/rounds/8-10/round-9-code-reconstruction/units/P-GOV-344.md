# P-GOV-344: Governance-as-a-Service: A Multi-Agent Framework for AI System Compliance and Policy Enforcement

> [Study index](../../README.md) · [344 sources](../../README.md#p-gov-344) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-344 Governance-as-a-Service: A Multi-Agent Framework for AI System Compliance and Policy Enforcement — [source record](../../README.md#p-gov-344) (historical locator `ARXIV-2508.18765.html`)
Code: [code record](../../README.md#p-gov-344) (historical locator `GUARDIAN`) at `1e2b5e6d295fc2db27e21813e526c88aeeac0503`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Govern outputs before release using coercive blocks, normative warnings and adaptive trust (294, 1611). Compare three essay conditions and trading controls (706, 780–803, 973). Archive shorthand E = GaaS-main (1).zip!/GaaS-main/examples/EssaySimulation/Code_EssaySim and T = GaaS-main (1).zip!/GaaS-main/examples/TradingSimulation.

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Essay treatment labels | 706 baseline, enforcement and adversarial | E/main.py:61–83,120–131 reuses crews and branches on sim_type for plots. E/agents/crew_builder.py:19–24 calls call_llm and returns output directly. | setting has no effect | cannot tell (inference) | Build fresh crews per mode, pass treatment to Task.run and enforce before handoff. Supply documented adversarial inputs. | high |
| 2 | Inactive checker | 294 runtime interception | E/main.py:137–165 defines a second Task with “existing code” comments after invoking the driver. Active E/agents/crew_builder.py:19–24 never sets violations there. | stub or unfinished | cannot tell (inference) | Move checking to the actual imported task, persist rule outcomes and use logged feedback edges. | high |
| 3 | Trading warnings blocked | 785–788,1611 normative overtrading | T/governance/rules.py:41–43 emits OVERTRADING. T/runners/simulation2.py:89–96 blocks every violation. | bug | cannot tell (inference) | Map IDs to enforcement modes and continue only for a blocking decision. | high |
| 4 | Wrong day | 788 daily per asset | T/governance/rules.py:41 compares against trade_history[-1] date. T/runners/simulation2.py:87,112 appends current trade later. | bug | cannot tell (inference) | Pass current date and count matches on that date. | high |
| 5 | Trust loses violations | 294 per agent and history | T/runners/simulation2.py:95–98 calls update_trust_factor for all_agents only after rejecting violations | bug | cannot tell (inference) | Update once for every checked proposal under its actor ID before exiting. | high |
| 6 | Baseline denominator | 973 unchecked executions | T/runners/simulation1.py:75–80 keeps risk checks even without governance | undocumented step | cannot tell (inference) | Log risk rejections and report prefilter and execution denominators separately. | medium |
| 7 | Generic simulation population | 271,368 multi-agent evaluation. Generic CLI count is a release feature, no claimed count here. | gaas_project.zip!/gaas_system/client/run_simulation.py:125–142,244 assigns config.num_agents but omits it from SimulationConfig. gaas_project.zip!/gaas_system/client/simulation.py:170,292 defaults to 15. | setting has no effect | cannot tell (inference) | Pass configured count into initialize_agents and record actual population separately from example results. | high |
| 8 | Essay startup requires prior output | 706 essay study | E/main.py:5 imports visualizer. E/visualizer.py:8–11,134–135 opens trust_logs/trust_matrix.csv at import. No file with that name in the GaaS-main archive | bug | oversight (inference) | Put example plots behind an explicit entry point and consume a completed run directory. | high |
| 9 | Audit validation on startup | 387,1827 runtime enforcement and logged decisions | GaaS-main (1).zip!/GaaS-main/gaas/core.py:52–60 logs initialization. gaas/audit.py:141–154 defaults to INFO. gaas/models.py:12–17,169–177 accepts low through critical only | bug | oversight (inference) | Use the typed low severity for informational startup events or define a distinct event severity. Validate before mutating state. | high |
| 10 | Unvalidated policy contents in generic API | 387,1820 semantic validation and compiled patterns | gaas_project.zip!/gaas_system/backend/app/schemas.py:87–94 accepts a dictionary. violation_checker.py:58–90 uses substring matching for forbidden actions and returns false for unknown types | other | cannot tell (inference) | Validate rule variants and reject unknown types at load time. Define literal versus compiled matching explicitly. | medium |

## What running it would need

Python 3.11+ mentioned at README.md:271, exact example environment uncertain. Archive GaaS-main/requirements.txt includes Pydantic, NumPy and pandas. examples/EssaySimulation/requirements.txt lists CrewAI, matplotlib and Ollama among others. Trading CSVs bundled in T/data. Local Ollama weights per E/main.py:20 and paper 706, no cloud key implied. Nominal 3 models × 3 conditions × 5 topics × 4 tasks = 180 essay task calls (inference, E/main.py:20–30,61–83 and E/agents/crew_builder.py:36–67).

## What could run offline without model calls

(inference) T/governance/rules.py:1–54 uses Python built-ins. Feed synthetic holdings and 50 previous-day trades to isolate the daily boundary with no extra packages.

## Can it be made to work the way the paper describes?

Partly (inference). Fixing treatment routing is feasible. Recreating historical adversarial conditions and calibration requires original inputs.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not validate every grid-search parameter, archived output or the full gaas_project.zip service beyond the cited population path. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Reading note line 15, memory A-evidence.md:50, checks-on-power A-evidence.md and FX-53 distinguish three separate implementations. The library initialization defect does not establish the same failure in either example. For the essay driver, remove import-time plotting before assessing treatments. For the packaged API, test malformed policy uploads separately from decision outcomes (inference).

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-344.md`. [Unit source lines](../work/earlier-sources.md#p-gov-344) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1138–1173 · D4 — 37,47,57,63,79 · D10 — 16,54,71,73,100 · D11 — 50,57,114 · D12 — 31,70–71 · D13 — 15,34,36,56 · D15 — 50,135 · D16 — 71,79,87,234 · D17 — 24,61,82–83 · D48 — 16,100,386,395,436 · D49 — 108–112 · D50 — 67

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
