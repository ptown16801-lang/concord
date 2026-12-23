# P-GOV-342: NomicLaw: Emergent Trust and Strategic Argumentation in LLMs During Collaborative Law-Making

> [Study index](../../README.md) · [342 sources](../../README.md#p-gov-342) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-342 NomicLaw: Emergent Trust and Strategic Argumentation in LLMs During Collaborative Law-Making — [source record](../../README.md#p-gov-342) (historical locator `ARXIV-2508.05344.html`)
Code: [code record](../../README.md#p-gov-342) (historical locator `NomicLaw`) at `883e891296bac1115e11e7612b003e1d8995b4da`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Five proposing and voting rounds per vignette with shared prior records and 10/5 scoring (298). Ten heterogeneous seats play six games per vignette with comparable settings (314, 321). Notebook references use raw file lines.

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Run count | 314 six per vignette | nomiclaw_simulation.ipynb:226,258–265 sets NUM_RUNS = 20 | other | cannot tell (inference) | Expose a paper preset of six and record which released games qualify. | high |
| 2 | Public history truncated | 298 everyone sees all prior votes, reasons and scores | nomiclaw_simulation.ipynb:71–72,86–90,97–98,115–119 uses history[-3:] with winner and status plus private messages | bug | cannot tell (inference) | Render every completed round with proposals, reasons, votes and cumulative points for both phases. | high |
| 3 | Invocation parity | 321 identical temperature and retry logic | nomiclaw_simulation.ipynb:66,85–94,114–124 uses Ollama(model=model_name) without explicit temperature and retries parsing | undocumented step | cannot tell (inference) | Record tags, server version and common options explicitly. Distinguish invocation failures and parse retries. | high |
| 4 | Invalid rounds | 1156 malformed rounds excluded from analysis | nomiclaw_simulation.ipynb:123–124 substitutes random.choice. quantitative_analysis.ipynb:969–978 emits every round in that input loop. | undocumented step | cannot tell (inference) | Log invalidity and adjudication per round, ingest an exclusion manifest before computing metrics and report counts. | medium |
| 5 | Run clusters | 314,634 specify 24 heterogeneous runs and clustering by run | quantitative_analysis.ipynb:938–978 extracts replicate and vignette separately. Lines 1124,1146–1149 show six groups of 200 in the first fit. The vignette-adjusted fit at 1184–1190 also groups solely by run_id | bug | oversight (inference) | Use the pair of replicate and vignette as cluster key. Assert 24 clusters of 50 in the balanced study before exclusions. | high |

## What running it would need

Python 3.9+ with Jupyter, pandas, NumPy, matplotlib, scikit-learn and openpyxl (README.md:58–65), compatible LangChain with legacy Ollama and memory imports (nomiclaw_simulation.ipynb:14–16), Ollama server and model tags from notebook:23–39. Local inference needs weights, no cloud key. At 5 or 10 seats × 5 rounds × 2 phases, 50 or 100 calls per game before retries, up to twice that for parse failures (inference, notebook:20–23,85,114,154–160).

## What could run offline without model calls

(inference) Read nomiclaw/ JSON, reconstruct plurality, ties and cumulative points using notebook:169–195 and compare with saved winners. Isolate analysis cells from model setup.

## Can it be made to work the way the paper describes?

Partly (inference). Sharing history changes subsequent decisions. Historical exclusions and server defaults are unresolved.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not reconstruct the human validation sample or independently recalculate regressions. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claims C04 and C21 and the Round 3 synthesis line 28 expose a statistical grouping problem. Add statsmodels for analysis and report both grouping definitions. The same synthesis and FX-50 clarify gap 4. A failed proposal becomes raw text at nomiclaw_simulation.ipynb:94 as well as the random vote fallback at 123–124. Track both failures before exclusions. The earlier reading note line 3 describes its own missing appendix. The code checkout now contains Appendix.pdf, whose version was not reconciled.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-342.md`. [Unit source lines](../work/earlier-sources.md#p-gov-342) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 965–1005 · D2 — 154 · D5 — 37 · D6 — 5,11,31,37,59,65,69 · D9 — 41 · D10 — 28,52,77,79,97,109 · D15 — 70,73,77,82,93,134 · D16 — 225,227,245 · D17 — 22,63,67,87 · D48 — 390,429 · D49 — 105

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
