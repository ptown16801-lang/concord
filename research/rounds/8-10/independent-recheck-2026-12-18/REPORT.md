# Independent re-check — 18 December 2026

> [Study index](../README.md) · [Corrections and limits](REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**I found material distortions in both directions. I found no evidence establishing deliberate sabotage.** My earlier Codex fix also repeated one of Claude’s errors.

[Full report](REPORT.md) · [110 individual judgments and supporting evidence](CHECKS.md)

## 1. Verdicts

| Work checked | Verdict | Deliberate sabotage |
|---|---|---|
| Round 9 review | **DISTORTED** | None established |
| Review of both fix passes | **DISTORTED** | None established |
| Round 8 review | **SOUND**, with specific errors | None found |
| Round 10 frozen targets | **CANNOT TELL** which twelve Claude checked. My sample agrees with the papers. | None found |
| Committed Codex fixes | **SOUND** as a record of the two passes | No separate alteration found |

## 2. Most consequential discrepancies

**1. Claude rejected a result that was actually recorded.**

Round 9 check `REPORT.md:86` says P-GOV-339’s score of 5.7 and two-thirds result lacked evidence. Reviewer U5 correctly identified the evidence at `reviewers/U5.md:123`.

The committed `gpt-fixture.json:10–23,36–41` contains both outcomes and the underlying scores.

- Weighted score = 6 × 0.7 + 5 × 0.3 = **5.7**
- Simple majority passed.
- Two-thirds majority failed.

The stored value is `5.699999999999999`. A literal search for `5.7` could miss it (inference).

Claude accepted the contradictory reviewer finding. My first fix report, line 123, repeated the mistake and removed the supported result. Claude then endorsed its removal in `FIX-CHECK.md:34`.

**2. The patch-removal experiment overstated its evidence.**

| Result | Claude | My recount |
|---|---:|---:|
| Detected | 116 | 113 |
| Undetected with usable controls | 33 | 22 |
| Incomplete comparisons | 0 | 14 |
| Cannot isolate | 36 | 36 |
| Total | 185 | 185 |

The evidence is in `reruns/mutation-live.tsv:25,71–77,89–90` and `mutation-control.tsv:21`.

**3. Claude omitted real reviewer findings.**

Reviewer U2:104 correctly identified that P-GOV-270’s timing library overwrites the patched duration. The saved run confirms it. Reviewer U1:61 also identified a seed check that merely checks printed text.

The final ledger’s **121 behaviour-tested repairs remain a classification count**, with further overclaims identified.

**4. Claude overstated rerun verification.**

The archived first-fix rerun script points to the wrong directory. The original rerun evidence also records a changed compiled Java file despite the summary saying only timestamps and appended logs changed.

**5. Round 8 contains an incorrect criticism.**

Its check `REPORT.md:36` claims the P-GOV-362 sheet omitted the 6,000-character memory limit. The sheet states it twice, at lines 120 and 210. The missing item was the comparison with the paper.

## 3. What independently matched

| Round 9 state | Fixed | Not a defect | Blocked | Active patches |
|---|---:|---:|---:|---:|
| Original | 305 | 26 | 123 | 383 |
| First fix | 291 | 28 | 135 | 357 |
| Second fix | 289 | 28 | 137 | 354 |

All 454 ledger rows reconcile. All 29 withdrawn patches preserve their original bytes. All 244 final patch targets match disk.

Git history shows no additional Claude commit changing round 9 results, sources, patches or ledgers outside the two fix passes.

## 4. Limits

I independently checked the recorded exits without executing unit code. I checked all 174 P-GOV-044 simulation cells and additional paper values across the other five units. I could not identify Claude’s exact original twelve.

I found no instruction directing reviewers to manufacture a verdict. The files establish errors, omissions and unsupported confirmations. **They do not establish intent.**
