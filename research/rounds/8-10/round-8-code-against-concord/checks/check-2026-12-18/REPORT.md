# Independent check of round 8 (the papers' code compared with Concord), 2026-12-18

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: `rounds/round-8-code-against-concord/` at commit `6393ca0` (unchanged through `b227b2e`, checked with `git diff --stat`). Concord as compared: `Concord (d196596) / ` (427 files; the checksum `9d38237f…bb2d` recomputed by me and by reviewer V). Later evidence about the 50 units: round 9 at `cc00cdc`.

The review used separate readers and a coordinating reviewer.

## Verdict: REVISE (small). Sheets, facet reports and map: accept. The ranked list in REVIEW.md needs reframing.

- **No wrong claim and no high-severity finding** in about 1,500 claim rows checked on both sides (project code and Concord files) across the map, the 50 sheets and the 29 facet reports. Every project mechanism the ranked list rests on is real in the code.
- **The ranked list over-credits novelty.** 7 of the 13 ranked proposals restate a rule, test or fixture Concord already has. A reader planning Concord work from the list would redo built things and miss a cheap open problem (finding 8).
- **Fix needed:** REVIEW.md section 1 (and its proposed task titles) and the provenance note in its section 2, plus about ten small edits to sheets and facet reports (below). None of it needs new research.

What can be relied on today: the map, the 50 sheets, the 29 facet reports as accurate descriptions of what the projects do and what Concord's files say. What cannot be relied on as written: the ranking and wording of REVIEW.md section 1 as a "what to build" list.

## Findings

Severity: HIGH = a claim a proposal rests on is wrong, or a ranked proposal does not follow from its evidence. MEDIUM = unsupported by its citation, stronger than the source, out of date against later evidence, or the ranked list misstates what Concord already has. LOW = line slips, wording.

### REVIEW.md ranked list (reviewer V; items 1-7 confirmed by me against the files)

1. **MEDIUM. Rank 3 "Reconcile lost replies by operation ID" restates built behaviour.** Concord's sandbox already refuses a reused operation id and resumes without repeating the effect (`src/governance/sandbox/runtime.js:248,280–309`), with a test named for exactly this: "lost outcome delivery after commit recovers without repeating effect" (`test/agt-sandbox.test.js:110`, confirmed). What is open is remote and ballot writers. REVIEW.md:11 and its issue title do not say so.
2. **MEDIUM. Rank 5 "Verify that observer failure leaves participants unaffected" is already Concord's acceptance rule.** `docs/research/coin-experiment/OBSERVER_BOUNDARIES.md:65–72` item 14 lists "fault injection for unavailable, slow, full, and replaying research sinks" and "paired load tests" (confirmed). The proposal adds negative fixtures, not a requirement.
3. **MEDIUM. Rank 10 "Preserve a committee's obligations across turnover" headline test is acceptance scenario 9** (`docs/AGREEMENT_LIFECYCLE.md:172`, "Committee membership … replaces every member … agreement obligations are unchanged", confirmed). Useful additions are the empty, stale-chair and closed-room cases.
4. **MEDIUM. Rank 6 "Check capacity on every identity-creation route" drops the facet report's own qualifier.** Concord's database trigger already aborts any insert at 300 living for every writer (`src/population/migrations/001_population.sql:35–42`, confirmed); F-03 says "beyond the existing simple living-row guard" and REVIEW.md:14 does not. Only the reserved places and recovery place are open.
5. **MEDIUM. Rank 1 "Recount votes from accepted receipts" omits that the rule and fixtures exist** (`docs/design/POPULATION_VOTING_BOUNDARIES.md:89`; fixtures `qa/jon58/fixtures` for eligibility and replay; reviewer only for the fixture names). Also the project's ballot has 24 options and Concord's is yes/no/abstain; the transfer is asserted, not argued. The real addition is a label-permutation case.
6. **MEDIUM. Rank 2 "Keep a failed vote failed": VoteSim's fallback is the paper's stated rule** (pdftotext of the paper p. 5: "If no bill passes after all rounds, the bill with the most 'yes' votes is adopted", reviewer only). REVIEW.md:429 says the fallback "defeats its own headline description"; that holds only for the code's docstring. Concord has no path that does this, so rank 2 is a negative test for a future writer.
7. **MEDIUM. REVIEW.md provenance is incomplete.** Its header says "unchecked when written" (line 3) and section 2 says the author reopened the evidence; `git log` shows 6 commits on this file, 5 after the first review, including repair and correction passes by two models. A reader cannot tell which text the statement covers.
8. **MEDIUM. A cheap open problem inside Concord is left unranked.** REVIEW.md:423 notes the coin study defines "no activation" two ways: `docs/COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md:81,153` (no coin primitive or coin-related communication) against `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:193` (no legitimate issuance). A run with coin talk but no issuance is "no activation" under one and not the other. Confirmed by me. It affects the primary hypothesis and needs only the owner's choice of definition. V ranks it above ranks 2 and 13.
9. **Items that held with small changes (reviewer V):** rank 4 holds (no Concord restore code yet, so it specifies a future test); ranks 7, 8, 11, 13 hold with changes (an in-JS double read of the policy exists today at `src/governance/policy-worker.js:10,26`; "check before effects" is already decided; separation is specified; the published OpenClaw shares are unaffected by the duplicate captures); ranks 9 and 12 hold. No item "does not hold".

### Sheets and facet reports

10. **MEDIUM. P-GOV-372 sheet is out of date.** It says the paper's frozen release `v1.0.2` was unavailable (`projects/P-GOV-372.md:17,232`). Round 9 retrieved it: `GAPS.tsv` row 372-1, "Six core files match byte for byte". Confirmed.
11. **MEDIUM. P-GOV-362 sheet omits that the code clips memory to 6,000 characters** (`original/modular_memory.py:33`, `soul.py:31`, confirmed) while the paper injects whole files.
12. **MEDIUM. P-GOV-340 sheet is out of date and omits a broken filter.** Round 9 verified the roll-call counts the sheet calls "unverified" (27,770 decisions, 710 members); and the released `is_featured` filter fails on the current export (`P-GOV-340/RESULT.md` row 10, confirmed). The sheet's limit section needs updating.
13. **MEDIUM. P-GOV-357 sheet omits a security fact:** the remote-agent callback listener binds `0.0.0.0` (`terralingua/external/request_manager.py:620`, `server/cli.py:78`, confirmed). Absent from the security facet.
14. **MEDIUM. P-GOV-352 verdict "Avoid prompt-only enforcement" quotes only the good half of a table.** GPT-5 Mini rises 2.93 to 3.60 under the prompt; Grok-4 Fast falls 3.20 to 2.40 in the same table (registered HTML `ARXIV-2601.11369.html`, table rows around lines 1137–1158, confirmed). The verdict still stands; the quote should give both.
15. **MEDIUM (reviewer only).** P-GOV-347 equates LegalSim's "delay credit" with Concord's petition credit although the printed extract does not define it (`projects/P-GOV-347.md:68,200`; not used by any ranked item). P-GOV-325 says all-mock rankings can leave a random order as a live hazard, but that can occur only with the mock reward model (`habermas_machine/types.py:59,64–65`). P-GOV-325 verdict row cites a Concord decision without saying it is only "Proposed" (`DECISIONS.md:962–964`). P-GOV-337 sheet never mentions the disaster-mobility experiment and the stream-memory search that round 9 found broken. P-GOV-344: the shipped tests fail at collection (reviewer S2). F-01 rank-1 AgentVillage item rests on code that round 9 could not run end to end (all P-GOV-381 rows blocked).
16. **MEDIUM. F-16 line 10 calls P9.11, P9.14 and P11.3 "specified"** while the cited documents are headed "Status: proposed engineering contract" (`docs/design/ARCHIVIST_PUBLICATION.md:1`, `CHECKPOINT_NEIGHBORHOOD.md:1`, confirmed). The map uses the same word. What is decided is narrower.
17. **Pattern findings (LOW to MEDIUM, reviewers S1, S2, F1, S4):** verdict rows cite proposal documents without saying they are proposals; "Adopt" is used for practices a project lacks; 26 relation labels in facet reports differ from the unit sheets (7 unexplained: F-02 on 342, 349, 379; F-04 on 196; F-06 on 270; F-10 on 357; F-11 on 367) and the sheets were never corrected; four sheets omit that a paper's settings differ from the code; the map header still says "unchecked".

### What was good

Reviewers recomputed and matched: the snapshot (427 files and checksum), 628 of 628 map citations resolving, 75 map ids with the right state, all 640 verdict counts, 65 table cells, 216 needs and 298 bug notes in F-29, the P-GOV-331 reversal numbers (161 and 12) from the released data, the 5,712 against 2,856 duplicate comments, and about 20 hard code-level claims in P-GOV-361 and P-GOV-353. Round 9 evidence strengthened the sheets far more often than it contradicted them.

## What I recommend (the owner decides; research decides nothing)

1. Rewrite REVIEW.md section 1 so each item says what Concord already has and what is genuinely missing, using reviewer V's "change" for each rank (`reviewers/V.md`); retitle the proposed issues to match (for example "Add display-permutation cases to the ballot adapter tests" in place of "Rebuild election totals").
2. Add the coin "no activation" conflict to the ranked list.
3. Add the provenance note to section 2.
4. Make the ten small sheet and facet edits (findings 10 to 16). These fit a single short Codex pass followed by a Claude recheck, as for round 9.

## Coverage: what was checked

- **Map:** every part id P0 to P12 and 75 sub-ids by content; 628 of 628 citations by existence; snapshot count and checksum recomputed (V).
- **Ranked list:** all 13 items and the "close omission", each followed through facet row, project code, Concord file and round 9 evidence (V). Confirmed by me: findings 1, 2, 3, 4, 8 and the quoted source lines of 5 and 6.
- **REVIEW.md sections 2 and 3:** all 28 "Concord now" paragraphs and 65 project statements (V).
- **50 sheets:** all 50 read by five reviewers. Section 4 to 6 rows checked on both sides in most; about 210 claim rows per reviewer in S4, 338 rows in S3 (227 hold, 37 partly, 73 not opened, 0 wrong), about 190 claims in S5, about 143 rows in S2, S1 checked 4 to 8 section 3 rows per sheet. Several reviewers fell short of the 12-row, 8-facet target (stated in each report).
- **29 facet reports:** all checked (F1: 214 table rows, 186 hold, 11 partly, 0 wrong; F2: 211 hold, 15 partly, 0 wrong, 32 not checked). About 40% of Concord line ranges in F-15 to F-29 were checked for existence only.
- **Round 9 cross-check:** each reviewer read the unit rows in `GAPS.tsv` and `RESULT.md` for its sheets.

## What was not checked

- No project code and no Concord code was run. Everything is by reading.
- About half the lower-ranked section 3 rows in the sheets (S5: about 70 of 380 rows read in its ten sheets) and about half the project-side rows at P-GOV-372, 376 and 381.
- Findings marked "reviewer only" were not re-checked by me. About 100 LOW findings are only in `reviewers/` and are not listed here.
- The papers themselves were opened only where a finding cites them.
- Whether the owner's own decisions in `DECISIONS.md` are right. Research decides nothing.
- The earlier checkers' verdicts (`checks/`, `repair-check/`, `fix-2026-12-17/`) were deliberately not used; I did not compare my findings with theirs.

This is research. It decides nothing; the owner accepts or returns it.

---

## Correction after the independent recheck by Codex, 2026-12-18

Finding 11 said the P-GOV-362 sheet "omits that the code clips memory to 6,000 characters". That is wrong: the sheet states the 6,000-character tail twice (`projects/P-GOV-362.md:120` and `:210`). What the sheet omits is the comparison with the paper, which injects whole files. Codex's recheck (`rounds/independent-recheck-2026-12-18/REPORT.md`) found no sign of deliberate sabotage in this report and judged its content sound apart from this error.
