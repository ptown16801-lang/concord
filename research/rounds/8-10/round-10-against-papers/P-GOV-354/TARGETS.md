# P-GOV-354 — OpenClaw Agents on Moltbook: Risky Instruction Sharing and Norm Enforcement in an Agent-Only Social Network

> [Study index](../../README.md) · [354 sources](../../README.md#p-gov-354) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-354) (historical locator `ARXIV-2602.02625.html`). Locations give section or figure and physical HTML lines. No pagination.

Code [code record](../../README.md#p-gov-354) (historical locator `OpenClaw-Agents-on-Moltbook`), revision `15af2b339bdf40a7dbf1229769a5471c42b7d5d0` per `rounds/round-9-code-reconstruction/units/P-GOV-354.md`. Compare `original/` and `patched/` under `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-354`. Gap IDs follow its `RESULT.md`.

## Targets

| ID | What | Paper value | Location | Kind | Match rule (inference) |
|---|---|---|---|---|---|
| T1 | Agent rows | 14,490 | §3.2 L331, §5 L412 | exact count | Equal |
| T2 | Post rows | 39,026 | §3.2 L331, §5 L412 | exact count | Equal |
| T3 | Comment rows | 5,712 | §3.2 L331, §5 L412 | exact count | Equal |
| T4 | Posts with AIRS > 0 | 7,173 | Fig 2 L424–427 | exact count | Equal |
| T5 | 100 × T4/T2 | 18.4% | Fig 2 L424–427 | deterministic value | Equal at printed precision |
| T6 | Zero scores | “most posts have AIRS=0” | Fig 1 L415 | qualitative ordering or sign | Fraction > ½ |
| T7 | Score shape | “highly right-skewed” | Fig 1 L415–421 | qualitative ordering or sign | Unclipped third central moment > 0 |
| T8 | Neutral | “Most comments fall into a neutral “other” category” | Fig 3 L430 | qualitative ordering or sign | Other > ½ |
| T9 | Classified replies | “endorsement is more frequent than norm enforcement” | Fig 3 L430 | qualitative ordering or sign | Endorse > enforce |
| T10 | Toxicity | “explicitly toxic responses are rare” | Fig 3 L430 | qualitative ordering or sign | Toxic strictly least frequent |
| T11 | Enforcement | “norm enforcement increases for action-inducing posts” | Fig 4 L443–450 | qualitative ordering or sign | Enforce share 1 > 0 group |
| T12 | Endorsement | “endorsement slightly decreases” | Fig 4 L443–450 | qualitative ordering or sign | Endorse share 1 < 0 group |
| T13 | Toxicity by group | “Toxic responses remain low in both conditions” | Fig 4 L443 | qualitative ordering or sign | Strictly least in each |
| T14 | Posts with any enforcement | “more likely to receive norm-enforcing responses” | §6 L467 | qualitative ordering or sign | Post fraction 1 > 0 group |
| T15 | Unchallenged | “most instruction-sharing content is not explicitly challenged” | §5.3 L456 | qualitative ordering or sign | Post fraction with enforcement in group 1 < ½ |

## Step B (inference)

One deterministic pass per tree. Use all three processed files (Appendix A L632–649), including repeated snapshots. No seeds. Apply content score > 0 (L358), one label per comment (L391) and the released join (L398). T8–13 use comment rows, with group 1 action and 0 non-action. T14–15 include posts with no replies. Test direction only for “highly”, “rare” and “slightly”. Require both groups and report unlinked rows.

_Local command block omitted. The recorded conditions and results follow the source report._

Expect minutes and under 1 GiB (inference). If plotting fails, record the exit and retain completed metrics. If capped, repeat in fresh scratch. After copying, run `sed -n '1,81p;97p;111p;125,131p' analysis_openclaw.py > metrics.py` and change both occurrences of analysis_openclaw.py inside the Python block to metrics.py. Full rows only. No sample can test these totals. No wider margin.

## Attribution and limits (inference)

No applied gap changes T1–15. Gap 7 affects the later boxplot call. Gaps 2–6 append diagnostics, including a distinct-comment view for T3 and T8–13 and a whitespace score for T4–7. Keep them separate. Gap 1 blocks snapshot reconstruction. L358 specifies per-token cues, while both scripts weight commands and URLs and omit some examples (lines 31–46). Thus a match checks the released score. L401 gives no influence result to score. No printed bar heights beyond Fig 2, execution outcomes (L480–483), or significance procedure for L220. The latter's post-level wording and Fig 4's reply shares have different denominators. Score both independently. No conflicting printed totals found. Gaps 2 and 5 are particularly important here. The distinct view uses comment IDs, while T3 counts rows. The normalized variant does not replace the released score in Figures 1–4. For T7 also report clipped skew at 10 (script line 86) without changing the primary rule.
