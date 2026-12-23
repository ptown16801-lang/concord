# P-GOV-367 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 367](../../../README.md#p-gov-367) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 1 | blocked | Missing historical 30-case IDs |
| 2 | blocked | Exact provider identifiers and serving snapshots missing |
| 3 | fixed | Direct method calls judge with facts alone. Synthetic response |
| 4 | blocked | All 100 selected cases contain judgement. Equation 1 supplies weights. Exact evaluator prompt and subscore rubric missing. |
| 5 | fixed | Constructor accepts no index and excludes facts at judgment. Five stages persisted. CLI still builds default index |
| 6 | blocked | Law names identify 1,260 Civil Code provisions. Civil-only filtering is possible. Regional priority mapping and filtering remain unresolved. |
| 7 | blocked | Missing original intervention prompts and permutations |
| 8 | fixed | New instance rebuilds vectors and ignores negative padding on top-3 request for one law |
| 9 | fixed | Unrecognized objection wording now stops the case without retry. This is a local failure policy (inference). |

## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-367. Completion — yes. Substitution — fixed chat, summary, judgment and embedding client. run.py 0 0 with full released law library and one released case. No upstream tests located.

court.py invokes the actual CLI under runpy and verifies output/*/config.json plus judgment in case_393.json. See runs/cli.log. Earlier work used a synthetic case and a one-law index. This checks actual file loading, FAISS building and court persistence. Constant vectors cannot establish retrieval quality or recover the original case selection.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

One staged hearing now includes an objection, a rebuttal, a focused interest dispute and a judgment.

The judgment refers to the loan, collateral and guarantee. The patched case record preserves that finding. Contrast the fixed no-objection path and mock judgment. Three actors requested retrieval. Constant embeddings are still synthetic and do not measure legal relevance. No parsing failure or new patch. This is a simulation of the public case, with no validation of the legal outcome.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 32. See runs/live/answers.jsonl and runs/live/pending.jsonl.
