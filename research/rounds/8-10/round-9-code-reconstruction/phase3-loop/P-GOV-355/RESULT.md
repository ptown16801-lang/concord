# P-GOV-355 component checks

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 355](../../../README.md#p-gov-355) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See verify.py and runs/check*.log. Only selected components exercised, no full study. Any model output is synthetic. Repair choices are (inference). See expected.md for paper locations.

| id | status | evidence and limits |
|---|---|---|
| 1 | fixed | All four Parquet tables downloaded from the linked dataset and checked by revision, row counts and hashes. See runs/local.json and INSTALL-LOG.txt. |
| 2 | fixed | New priority merge exercised on overlapping records and duplicate IDs. Requires source order as input. |
| 3 | fixed | New cosine routine exercised with synthetic encoder. Second pass ran the real local MiniLM encoder on 16 matched contributions. |
| 4 | blocked | Synthetic annotation, invalid log and conditional rates run. No original classifications or complete statistical pipeline. |
| 5 | not a defect | Teaser is inside HTML comment. Active markup checked. |
| 6 | fixed | Figure 6c conditional pairs distinguished from initial rates in active page. Raw rates unverified. |
| 7 | fixed | New reconstruction environment failure. tokenizers 1.0.0 lacks enable_truncation. Pinning 0.22.2 restored the local ONNX workflow (runs/initial2, runs/pin2). |

## End-to-end run

`timeout 130 bash second.sh` runs the new patched/analyze.py. The only upstream entry is a static index.html with no analysis scripts or tests. The parser reads its nine images without fetching web resources. Real Hugging Face Parquet metadata gives 149,574 agents, 1,044,455 posts, 3,161,324 comments and 18,244 submolts. This snapshot differs from the rounded paper population. Eight posts and eight comments were matched by author with a latest profile of at least 50 characters (sampling convention, inference). Local Apache-2.0 MiniLM performed tokenization, ONNX inference and masked mean pooling. Self-similarity and cosine bounds passed. See runs/local.json. Unlike the first run, the embeddings and data are genuine. Only the sentiment, emotion and conflict labels are fixed synthetic answers. Gap 4 still requires author labels or authorized annotation and a matching thread selection protocol.

## Live-answer run

One real post and one comment yielded concern and curiosity instead of uniform neutral labels.

The published page has no annotation program. This is the local reconstruction, with a descriptive classification prompt (inference). It retains genuine MiniLM vectors. Both labels parsed, neither expressed direct conflict. No new defect. See runs/live/local.json. The pair does not test population rates.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 2. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Correction, 2026-12-18

Retained partial patches for 4. Isolated reconstruction or demonstration only. No released experiment is changed.

The correction replay used synthetic vectors. The MiniLM description above concerns the earlier run only. See ../../fix-2026-12-18/VERIFY.txt.
