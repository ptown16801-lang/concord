# P-GOV-356 — printed material

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 356](../../../README.md#p-gov-356) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.
Local reconstruction only.  See runs/lead.txt for assertions and output. Each patch applies in numeric order with patch -p0 from this folder. Source and line references are in expected.md and the phase 1 table. All model responses and private records are synthetic. Added policies, choices of constants and tie rules are (inference). Fixed means the named mechanism on the fixture only. No paper result replicated.

| id | status | evidence and limits |
|---|---|---|
| 1 | blocked | Five 50-post Moltbook samples now have IDs. The original matched Reddit records and concordance remain missing. |
| 2 | blocked | JSON and count/case checks run. Human curation cannot be simulated as evidence. |
| 3 | blocked | Union, smoothed term weighting and distinct-author support run. Minimum two and alphabetical ties are illustrative. Equal counts cannot test relative weights or union. |
| 4 | fixed | New sampling failure. Filtering by ID first left seven offmychest posts (runs/sample.log). Sample independently, then exclude missing identities from author counts. See runs/sample.json. |

Hugging Face giordano-dm/moltbook-crawl and author-mediated Reddit sample, reviewer edits, support and tie policy for final anchor selection.
## End-to-end run

The source is a Markdown transcription with no supplied project entry point or test suite. No original application could start. The second pass runs `timeout 135 bash second.sh` from this unit, entering patched/ and executing pipeline.py. It imports the full local mechanics module and writes and rereads runs/pipeline.json. See runs/pipeline.log. This extends the first pass's isolated checks with a connected reconstruction (inference).

Five real 50-post samples with support checks for the 75 Appendix A.2 anchors, plus separate synthetic paired ranking. Simulated inputs or decisions include Reddit-side inputs and synthetic extraction for the separate ranking test. The gap table still limits what can be inferred about the authors' actual experiment.

## Live-answer run

Appendix A.2 produced a different list of 15 anchors, with the same final ranking.

Reconstructed paired sample, 50 synthetic posts per side, from mechanics.py. The answer includes justice instead of idea. The shared vocabulary and support filter produced the same 15 terms after merging and sorting. No new defect. See runs/live/selection.json. This does not supply the missing real Reddit comparison or human curation.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 1. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Correction, 2026-12-18

Gap 3 remains blocked. Equal word counts leave alphabetical ties. The fixture cannot distinguish weighting or union rules.

Retained partial patches for 1, 2, 3. Isolated reconstruction or demonstration only. No released experiment is changed.
