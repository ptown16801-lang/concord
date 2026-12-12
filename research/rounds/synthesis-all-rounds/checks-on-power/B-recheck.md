# Check of B-concord-use (Checks on power)

Verdict: PASS

| # | Severity | Where | Problem | Evidence | Fix |
|---|---|---|---|---|---|

## Checked clean

All four material findings and all four minor findings in `B-check.md` are resolved. I compared the full correction with the earlier draft and checked all 30 distinct research traces in the changed passages against accepted A and the underlying claims or review rows.

- **1. Election close.** B line 75 gives both outcomes. A ballot lawfully admitted first may complete under its bound authority despite later revocation. If close commits first, the attempt yields no accepted receipt. The proposed test holds client timestamps equal in both orders. This matches `POPULATION_VOTING_BOUNDARIES.md:59–76`.
- **2. CRA reserve.** B lines 60, 64 and 76 assign reservation policy to JON-59 and the atomic capacity change to the population authority. The turnover test preserves `K=1` during routine creation, permits at most one living holder with active CRA authority, and checks that a retry consumes the reserve only once. B leaves the acronym, holder selection, exceptional-recovery grant and physical storage open. This matches the political-system audit’s G8 and `POPULATION_VOTING_BOUNDARIES.md:95–103`.
- **3. C4 attribution.** B lines 21 and 73 bind the proposing act and authenticated affirmative ballots separately to the exact resolution. The proposed tests cover a proposer who cast no affirmative ballot and one who voted yes. Both require one effect per affected identity after finality, including on replay. This matches `DECISIONS.md:379` and `GOVERNMENT_RECORDS.md:349–360`.
- **4. AgentCity.** B line 22 grounds **Reject** in the proposed single-adjudicator fallback, retrospective audit and absence of external judicial review. It limits the listing evidence to ordinary signer checks and the absence of a roster minimum in the reviewed listings. `GOV-361-C25`, `GOV-361-C69` and `R-GOV-361 A1.68–A1.69` support those distinctions.
- **5–8. Minor findings.** B line 20 correctly scopes the score comparison to Kimi and identifies the missing ruling-structure check. Line 40 cites `GOV-093-C19` for who bears oversight costs. Line 48 limits the appointment finding to the reviewed example agenda, consistent with `R-GOV-350 A1.26` and its XV-11 recheck. Lines 7 and 68 both carry the requested `(inference)` marker.

## Could not be checked

No named correction was blocked. `rg` was unavailable and some broad reads were truncated. Targeted reads recovered the relevant passages. This was a source check at Concord commit `55014f9`. Runtime behavior and production acceptance remain unverified.