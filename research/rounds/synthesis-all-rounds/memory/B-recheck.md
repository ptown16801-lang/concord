# Check of B-concord-use (Memory)

Verdict: PASS

All five material findings are resolved. Two minor wording issues remain.

| # | Severity | Where | Problem | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | minor | Line 226, 2-LAMA | The wording can suggest that assistants submit proposals and then cast a second ballot. | Each assistant submits a value for each limit. The group determines the result by tallying those values. `GOV-025-C21` | Say that retrieved cases inform each assistant’s next proposal and that the submitted values are tallied for each limit. |
| 2 | minor | Line 238, context source records | “Both reflection turns” makes the ballot request sound like a second reflection. | The first turn elicits a reflection. The second presents the projects and requests a ballot. The export retains both prompts and responses. `R-GOV-331 A16`, `R-GOV-331 B9` | Say “the reflection turn and the subsequent ballot turn.” |

## Checked clean

- **Checker continuity, line 136.** The standby checks the pending proposal and leaves the completed valid result intact. The separate work-handoff test covers the domain-confirmed checkpoint, incoming participant’s authority, fresh proposal and checker result, and acceptance linked to both intervals. The ordinary-work freeze and consecutive donated intervals match CON-023 and the continuity contract §§7–9 on Develo at `318d4f6`.
- **CoALA, lines 19 and 44.** `GOV-198-C48` supports explicit working state across model calls. `GOV-198-C50` supports the distinction between writable experience and read-only reference knowledge.
- **Retrieval and reflection, lines 45–46.** E1 now requires ranked retrieval to beat both lexical and recency baselines while keeping protected content and metadata inaccessible. E3 follows a mistaken reflection through correction, retrieval and restart. The budgeting row traces the earlier reflection into the ballot request and accurately reports that neither model showed a statistically significant gain in individual similarity to human ballots. `GENERATIVE_AGENTS_ANALYSIS.md` §§9–10, `GOV-331-C14`, `R-GOV-331 A16`, `R-GOV-331 A28`
- **VoteSim, line 200.** The comparative JSON omits intermediate parliamentary drafts and MPs’ votes on those drafts. It retains voter-ID links to other ballots, opinions and scores. `R-GOV-379 A1.47`, `R-GOV-379 B6`
- **Voting history and reputation, line 226.** The corrected 2-LAMA account identifies the retained case as the adopted limit and its later performance, even when the assistant proposed a different limit. The proposed experiment separately varies personal experience, disclosed reputation and peers’ earlier votes. It measures participation separately from ballot choice, consistent with the limits of the human evidence. `GOV-025-C08`, `GOV-025-C42`, `GOV-095-C54`, `GOV-057-C19`
- **NomicLaw and context records, lines 227 and 238.** NomicLaw’s group sizes, run counts and target-seat switch measure match the cited claims and report rows. The context paragraph drops `R-GOV-381 B9` and labels the digest proposal as inference. Every trace in the changed evidence cells and context paragraph appears in accepted A.

## Could not be checked

No named correction was blocked by missing evidence. Narrower reads recovered the passages truncated in combined displays.