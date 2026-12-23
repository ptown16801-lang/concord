# P-GOV-357: TerraLingua: Emergence and Analysis of Open-endedness in LLM Ecologies

> [Study index](../../README.md) · [357 sources](../../README.md#p-gov-357) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-357 TerraLingua: Emergence and Analysis of Open-endedness in LLM Ecologies — [source record](../../README.md#p-gov-357) (historical locator `ARXIV-2603.16910.html`)
Code: [code record](../../README.md#p-gov-357) (historical locator `terralingua`) at `14728e826bcb79f1c93cc4422c85a312d3f70d8a`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Twenty agents start on a 50 × 50 grid for up to 3,000 steps, taking synchronous actions and manipulating artifacts. Extinction ends a run. Novelty uses five samples (1058, 1168, 1517–1519, 1535). T denotes terralingua/ below.

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Life limit | 1518 maximum 100 | scenarios/paper/paper_core.preset.yaml:26 sets 100. T/experiment/runner.py:341–364,706–708 samples ±20% around baseline. | bug | cannot tell (inference) | Add fixed-lifespan paper mode for founders and children. | high |
| 2 | Extinction delay | 1519 stop on extinction | T/config/models.py:619–622 defaults empty_countdown to 20. T/experiment/runner.py:2177,2242–2246 decrements on empty. | undocumented step | cannot tell (inference) | Set countdown to one for immediate break and log first empty step. | high |
| 3 | Batch order | 1058 random execution | T/experiment/runner.py:1398–1419,2199–2212 pairs results by task keys. T/environment/base_env.py:530 iterates actions.items() without local shuffle. | other | cannot tell (inference) | Verify incoming order, then shuffle once using world seed and record permutation. | medium |
| 4 | Memory limits | 1529 instruct 150, retain 250. Reply examples 3670,6070 say 600. | scenarios/paper/paper_core.preset.yaml:19 sets 150. T/agents/agent_mixin.py:213,245–253 uses internal_memory_size for prompt and truncation. | bug | cannot tell (inference) | Separate prompt and retention caps at 150 and 250. Preserve appendix 600 only as separately marked variant. | high |
| 5 | Rename unsupported | 1168 rename artifacts | T/environment/artifact.py:274–293 says “Do not change the name” to preserve uniqueness | other | cannot tell (inference) | Allow a mutable display label while keeping immutable unique ID, document lookup semantics. | high |
| 6 | Incomplete novelty samples | 1535,1898 five independent evaluations | T/anthropologist/analysts/artifact_analyst.py:1172–1198 logs errors and averages available novelties or stores −1 | bug | cannot tell (inference) | Track valid count per ID, retry missing samples then mark incomplete instead of scoring a sentinel. | high |

## What running it would need

Python ≥3.10 (pyproject.toml:11), requirements.txt includes OpenAI client, torch, transformers. README.md:23–29,59–69 specifies ffmpeg for videos, spaCy en_core_web_sm for analysis, local vLLM and the preset checkpoint, or provider key for alternative API models. Supply saved logs for analysis. At one decision per live agent-step, constant 20 across 3,000 would mean 60,000 generations (inference, not a bound). Births, deaths, retries and analyst calls vary.

## What could run offline without model calls

(inference) tests/test_agent_memory_limits.py:36–60 targets exact cap and checkpoint retention. Cache tokenizer data and provide local fixtures first. Isolated lifespan sampling and countdown logic need no inference.

## Can it be made to work the way the paper describes?

Partly (inference). A versioned preset plus small engine changes can recover the stated controls. Prompt limits conflict within the paper.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not check every ablation, historical release, external tool or analyst prompt. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

Claim C06 and Round 3 synthesis line 22 corroborate the hard-cap issue in gap 4 against HTML 1529. FY-30 adds a runtime qualification to the synchronous collection in HTML 1058. T/experiment/runner.py:1355–1418 exempts remote and human participants from the local semaphore, waits through the finite heartbeat and substitutes stay actions for failures. Record heartbeat, concurrency and timeout versus agent-error counts separately when checking action order (inference). No extra paper discrepancy established.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-357.md`. [Unit source lines](../work/earlier-sources.md#p-gov-357) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 1625–1684 · D2 — 59,99,165 · D8 — 11,13,15,17,23,45,53 · D9 — 45–46 · D10 — 22,33,58,71,73,75,77,81,83,85,95–97,99,101–102 · D11 — 67,121 · D12 — 56,77 · D13 — 17,40,42,57,59 · D15 — 24,32,38,49,81,83,138 · D16 — 27,35,45,63,87,103,119,128,136,144,152,160,192,201,233–235,238–239 · D17 — 28,51,53,55,59,80–84,87 · D48 — 11,14,17–18,65,89,132,167,180,189,223,234,278,312,362,368,418,430,434 · D49 — 59,124–125,160,183,231 · D50 — 40,45,68,75,85

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
