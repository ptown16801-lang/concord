# P-GOV-379 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 379](../../../README.md#p-gov-379) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 379-1 | not a defect | Stored district map totals 65. Phase 2 identifies 74 as fallback |
| 379-2 | fixed | Phase 2 repeated slate rule yields two A seats from four A ballots (inference). Check — check.py:15. |
| 379-3 | fixed | Optional paper_rule exercised directly. No release caller selects it. |
| 379-4 | fixed | Actual party labels three places apart. Check — check.py:21. |
| 379-5 | fixed | Second stays outside in 2-2 minority case (inference). Check — check.py:22. |
| 379-6 | fixed | 301 entries retained. Context capacity unknown. check.py:25 omits the old limit definition. The released slice would raise a name error in this fragment. |
| 379-7 | fixed | Prompt argument includes prior example. check.py:31 looks up the patched expression by its spelling and cannot evaluate the old argument. |
| 379-8 | fixed | Reversed insertion order yields identical seeded display. Check — check.py:29. |
| 379-9 | blocked | Appendix G requires holistic judgment. mode_judge.py:136–139 averages dimensions. No separate holistic response. |
| 379-10 | fixed | Invalid preference and missing dimension rejected. Check — check.py:35–37,51–52. |
| 379-11 | fixed | History round-trips through released JSON saver. Both pipeline callers edited |
| 379-12 | not a defect | Twelve issues each contain 120 Grok STV scores. 1,440 is complete. 10,080 corresponds to seven models pooled (inference). |
| 379-13 | fixed | Missing pair inputs now stop comparison before common-voter filtering. No exclusion counts. This is a local failure policy (inference). |

| 379-14 | fixed | Survey labeled 120 cached voters as five. runs/uncapped.log checks effective metadata 120, runs/issue3.log checks opt-in VOTESIM_LIMIT_CACHE=1 five-voter slice. |
| 379-15 | blocked | Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. |
| 379-16 | fixed | Unseeded host randomness exposed different district contexts between runs. Seed 11 now pins both survey and issue drivers. Repeated execution uses the existing 37 answers with no new requests. |
## Reduced run (historical)

Run `timeout 180 bash second.sh` in P-GOV-379. Completion — yes. Substitution — Pathfinder chat client. Hydra survey and issue pipelines, cached electorate, ballots, SNTV and FPTP policy votes, comparative ranking. See the corrected fixture diagnosis below.

runs/issue3.log covers two parties on one issue, with voter deliberation disabled. Five ballots, five rankings and four policies including two baselines were checked in patched/results_fixture/*.json. The first issue fixture returned invalid bill and vote JSON. After correcting the client the two bills passed 36–0 and 4–0. Prior isolated tests covered individual electoral rules.

The blocked rows above remain blocked for their listed reasons unless explicitly revised. No live model or behavioral reproduction.

## Live-answer run

Two respondents ranked four policies differently, both favored the liberal party.

One issue, two parties, two voters. SNTV and FPTP requested 17 and two parliamentary votes respectively. The $375 informed baseline and the $400 baseline each led one final ranking. See patched/results_live/divisive-12.issue.fixture.json. The survey and issue paths generated distinct district contexts. Python and NumPy seeds stabilize replay. No new defect in ballots or rankings. The released Pathfinder fixture still passes two extra arguments.

Each attempt writes a timestamped trace under runs/live/. Answers came from Codex gpt-6.3-astra, medium effort, responding to pending prompts without consulting the parser to choose replies. Runs test mechanics only. No paper replication or original model inference is claimed.

Unique prompts answered across attempts — 37. See runs/live/answers.jsonl and runs/live/pending.jsonl.

## Pathfinder tests with a substitute model

Run record. Released Pathfinder fixture tests/conftest.py:42 passes two arguments to LlamaChat. pathfinder/chat.py:8–9 accepts none. Changing weights cannot repair this. The adapted CPU fixture ran six library tests per tree. 8 passed and 4 failed. The tag test has no content assertion and selection accepts either option. These counts do not test the study models.
