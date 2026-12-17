# Round 3 run report

The full run completed on November 19, 2026 Eastern time. It reviewed all 25 remaining folders, applied the approved pilot and full-run corrections, and promoted the synthesis covering all 27 folders. Every task reached promoted status. Three material findings remain unresolved after re-verification. [Synthesis](SYNTHESIS-round3.md) · [Task status](STATUS.csv)

## Stages and checks

Times are elapsed wall time from dispatch through the last promotion in each stage, rounded where dispatch times are approximate. The three layout repairs occurred during verification.

| Stage | Output and check results | Elapsed |
| --- | --- | --- |
| Pilot corrections and re-verification | F-GOV-333, F-GOV-366 and XV-1 passed on their first coordinator checks. XV-1 confirmed all 17 revised or added rows. | About 5m 09s. Re-verification took 2m 10s. |
| Repository reviews | All 25 new reports passed their first checks. Three layout-only repairs were later checked and promoted. | 47m 10s for the initial reports. The repair window ran for about 1m 15s during verification. |
| Verification | V-2 through V-10 passed. V-3 passed on its single retry after the table repair. A separate inventory matched all 1,050 reviewed rows to the 25 assigned reports. | 22m 06s |
| Corrections | All 22 full-run corrections passed on their first checks. They addressed 49 material and 31 overstated rows. | 6m 31s |
| Re-verification | XV-2 through XV-9 passed on their first checks. Each of the 80 changed rows appeared exactly once across its assigned verification report. | 6m 05s |
| Synthesis | S passed on its first check. The record-keeping table covers each of the 27 folders once, with 27 entries per area. | 6m 06s |

The full run promoted 68 tasks beyond the three previously completed pilot tasks. The prescribed checker recorded one failed check and a successful retry. No task exhausted its retry. Review stayed offline and used static reads. The repository code was left unexecuted. The promoted repository reports are in `repos/` and the verification reports are in `verify/`. Superseded copies were preserved. [Task status](STATUS.csv)

## Unresolved material findings

| Report row | Finding after re-verification |
| --- | --- |
| Concordia A1.13 | The release includes an Island configuration with sequential daytime turns and a shared clock that advances after the roster acts. The corrected comparison covers the simultaneous engine and omits this supported alternative. [XV-3](verify/XV-3.md) |
| VoteSim B7 | Comparison paths omit the persona tag used for the 635-person cohort. The reader can select the untagged cohort's input and reuse an untagged output path. The corrected row captures a separate cross-dataset fallback but omits the cohort condition. [XV-8](verify/XV-8.md) |
| AgentVillage B7 | The corrected row describes the welcome marker's successful-creation fields. The marker can also retain run metadata, refused resident text, feedback, refusal codes, timestamps and keys. [XV-9](verify/XV-9.md) |

Of the other 77 re-verified rows, 75 were confirmed. The debate-or-vote row A1.34 has a nonmaterial page error. Page 15 is the correct reference for the sampled 30-item test subset and dataset version. Soul.py A1.7 still overstates what a persistence test proves, although the verifier confirmed the implementation's append and reload paths. Initial verification also recorded ten nonmaterial wrong or missed rows outside the correction criteria. [XV-5](verify/XV-5.md) · [XV-7](verify/XV-7.md) · [Task status](STATUS.csv)

## Problems and evidence limits

- V-3 initially rejected Generative Agents rows A1.22–A1.25. A blank line had split the Markdown table and the checker stopped at the gap. A scan found the same issue in AgentSociety and Soul.py. The original readers removed only the breaks, and the coordinator preserved the preceding versions in `archive/superseded/`. V-3 passed on retry with all original verification rows included. [Task status](STATUS.csv) · [V-3](verify/V-3.md)
- Six initial material markers appeared in evidence cells. The coordinator included them in the correction scope and checked the changed row IDs against the re-verification assignments. An initial coverage count also missed row IDs that used backticks or letter suffixes. The corrected count matched every original assignment. [V-8](verify/V-8.md) · [V-10](verify/V-10.md)
- GUARDIAN and MegaBike stored substantive source in ZIP files. The readers used archive-member paths with line numbers and read selected text directly from the archives. The prescribed checker supports line references to ordinary files. Reviewers checked archive member references separately. [GUARDIAN](repos/R-GOV-344.md) · [MegaBike](repos/R-GOV-376.md) · [V-6](verify/V-6.md) · [V-9](verify/V-9.md)
- Shallow histories, unavailable runtimes, missing run artifacts and incomplete paper copies limited exact historical comparisons. The Habermas Machine supplement and original research rows were unavailable. The local NomicLaw appendix filled a paper-copy gap. AgentSociety Git status reported three files affected by line-ending differences. Its report records that comparison separately. [Habermas Machine](repos/R-GOV-325.md#problems) · [AgentSociety](repos/R-GOV-337.md#problems) · [NomicLaw](repos/R-GOV-342.md#problems) · [Synthesis limits](SYNTHESIS-round3.md#4-limits-and-gaps)
- Helpers recorded credential-like values by path and treated instruction-like source content as evidence. Their coverage and problem sections record missing inputs, unavailable search and OCR tools, a sandboxed temporary-file failure, PDF extraction warnings, guessed paths, and capped or interrupted terminal reads. Narrower local reads recovered the affected evidence where available. [Repository reports](repos/) · [Verification reports](verify/)

## Owner decisions

The synthesis records the three remaining material findings as unresolved wherever it uses them. The owner can decide whether any require a later evidence review before the associated comparison is cited in design work. The Concord section presents speculative options for the owner's review. This research run records no Concord design decision. [Synthesis](SYNTHESIS-round3.md)

The run stops here.
