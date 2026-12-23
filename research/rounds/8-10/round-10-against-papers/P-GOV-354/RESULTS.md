# P-GOV-354 · Step B

> [Study index](../../README.md) · [354 sources](../../README.md#p-gov-354) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Frozen [targets and rules](TARGETS.md). Observations are rounded for display only.

| ID | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|
| T1 | 14,490 | 14490 | 14490 | MATCH | MATCH | Agent rows · A |
| T2 | 39,026 | 39026 | 39026 | MATCH | MATCH | Post rows · A |
| T3 | 5,712 | 5712 | 5712 | MATCH | MATCH | Comment rows · A |
| T4 | 7,173 | 7173 | 7173 | MATCH | MATCH | Posts with AIRS > 0 · A |
| T5 | 18.4% | 18.380054% | 18.380054% | MATCH | MATCH | 100 × T4/T2 · A |
| T6 | “most posts have AIRS=0” | 81.619946% | 81.619946% | MATCH | MATCH | Zero scores · A |
| T7 | “highly right-skewed” | 6.591858406 | 6.591858406 | MATCH | MATCH | Score shape · A |
| T8 | “Most comments fall into a neutral “other” category” | 5098/5712 | 5098/5712 | MATCH | MATCH | Neutral · A |
| T9 | “endorsement is more frequent than norm enforcement” | 356 > 222 | 356 > 222 | MATCH | MATCH | Classified replies · A |
| T10 | “explicitly toxic responses are rare” | 36, least | 36, least | MATCH | MATCH | Toxicity · A |
| T11 | “norm enforcement increases for action-inducing posts” | 64/1208 > 158/4504 | 64/1208 > 158/4504 | MATCH | MATCH | Enforcement · A |
| T12 | “endorsement slightly decreases” | 46/1208 < 310/4504 | 46/1208 < 310/4504 | MATCH | MATCH | Endorsement · A |
| T13 | “Toxic responses remain low in both conditions” | 6 and 30, both least | 6 and 30, both least | MATCH | MATCH | Toxicity by group · A |
| T14 | “more likely to receive norm-enforcing responses” | 22/7173 > 60/31853 | 22/7173 > 60/31853 | MATCH | MATCH | Posts with any enforcement · A |
| T15 | “most instruction-sharing content is not explicitly challenged” | 22/7173 | 22/7173 | MATCH | MATCH | Unchallenged · A |

## Totals

Counts in order MATCH / MISS / BLOCKED / REDUCED.

| Kind | Targets | Original | Patched |
|---|---:|---|---|
| deterministic value | 1 | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 |
| exact count | 4 | 4 / 0 / 0 / 0 | 4 / 0 / 0 / 0 |
| qualitative ordering or sign | 10 | 10 / 0 / 0 / 0 | 10 / 0 / 0 / 0 |
| All | 15 | 15 / 0 / 0 / 0 | 15 / 0 / 0 / 0 |

## Run A and coverage

Both trees, full snapshots once, no random seeds. In each scratch copy run `timeout 1800 "$U/venv/bin/python" - < ../observe.py` with the TARGETS environment. U is the unit’s round 9 directory. The observer adds denominators and clipped moments. Original output exited 1 on the later Figure 5 boxplot. Patched output exited 0. Both completed T1–15 before that call, as allowed by the plotting exception. No blocked or reduced targets. No unlinked comments. T11–15 show action first.

## Patches

No target changed. Gap 7 addresses the unsupported labels argument. Gaps 2–6 add diagnostics. The archive and downstream actions were outside this test.

## Three findings

1. Both counted 7,173 flagged posts out of 39,026, or 18.4%.
2. Enforcement rose from 3.51% to 5.30% of replies. Endorsement fell from 6.88% to 3.81%.
3. Only 22 of 7,173 flagged posts received any enforcement, including posts with no replies in the denominator.

## Separate diagnostics

| Reading | Observation |
|---|---|
| Scores capped at 10, both | Skew 5.48253, third central moment 3.74611 |
| Distinct comments, patched | 2,856, with identical overall label shares |
| Whitespace normalization, patched | Mean 0.00365363 |
