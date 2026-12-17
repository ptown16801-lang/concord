# Check of the round 3 synthesis by a non-OpenAI model

Date: 2026-11-24. Checker: Claude Opus 5.5 (`claude-opus-5-5`), in a fresh session with no part in round 3 or in the proposal. All helper agents ran on the same model.
Approved by the owner in chat on 2026-11-24 (Opus, full scope, "start now"), per `proposals/PROPOSAL-round3-synthesis-check-2026-11-24.md`.
Target: `rounds/code-review-round-3/SYNTHESIS-round3.md` (117 lines, corrected version).
Unit list with a verdict for each unit: `reviews/SYNTHESIS-CHECK-round3-units-2026-11-24.csv`.
This is research. It decides nothing. No round 3 file was changed and nothing was posted anywhere.

## 1. Result in short

- **554 units checked. 545 confirmed, 9 not confirmed. 3 of the 9 are material** (they change what a reader takes away).
- The synthesis is accurate on almost everything it states. The main problem is in section 1 ("code against paper"): some sentences state what the code does but leave out the paper's side, so the reader cannot see the discrepancy.
- **The OpenAI checks (VS-1 to VS-4, then XVS-1) end with every unit confirmed. All 9 of my non-confirmed units are disagreements with them.**

## 2. Counts per verdict

| Verdict | Units | Of which material |
|---|---:|---:|
| confirmed | 545 | – |
| missed (leaves out something the reader needs) | 5 | 2 |
| wrong | 1 | 1 |
| overstated | 2 | 0 |
| unsupported | 1 | 0 |
| **Total** | **554** | **3** |

Units by kind: 238 sentences, 243 table cells, 25 evidence cells and 48 option cells in section 3.

## 3. The 9 units that are not confirmed

Each one was flagged by a verifier (or the critic) and then survived two separate agents who tried to refute it.

### Material

1. **L27.3** (line 27, GovSim): "The fishery universalization prompt gives an equal share in the five-agent baseline." — **missed, material.**
   The report row this rests on says the code **differs** from the paper. The paper's formula f(t) is the total sustainable catch (50 fish at stock 100); the code gives each agent an equal share (10). The sentence only states the code's side, under the heading "Code against paper", so a reader would think code and paper agree.
   Evidence: `rounds/code-review-round-3/repos/R-GOV-333.md:26` (A1.14, verdict "differs"); `rounds/code-review-round-3/verify/XV-1.md:9`; `sources/third-party-code/round2-code/GOV-333__GovSim/simulation/scenarios/common/environment/concurrent_env.py:211-218, 434-444`.

2. **L28.3** (line 28, Law-in-Silico): "Law-in-Silico routes the labor court and legislator through a shared Game Master client." — **missed, material.**
   The only reason the report row says "differs" is the temperature: the paper uses temperature 1; the Game Master client defaults to 0 and the legal calls do not change it. The sentence keeps the routing and drops the difference.
   Evidence: `rounds/code-review-round-3/repos/R-GOV-349.md:21` (A1.11); GOV-349-C03 (`rounds/reading-round-2/notes/GOV-349.claims.jsonl:3`); `sources/third-party-code/round2-code/GOV-349__Law-in-Silico/legal_simulation/simulation.py:53, 60-78`; `verify/V-10.md:15`.

3. **T-GOV-373-B7** (line 64, Loop-back Authority, column B7 = "evidence") — **wrong, material.**
   The only pointer is a tool-call ID on a tool's reply. The logger drops the matching ID from the call itself, so the saved trace cannot link the two. The rest of the row is ordinary keys and file-name conventions, which line 81 classes as "other". If the cell is "other", the B7 count on line 81 becomes 10 evidence and 17 other instead of 11 and 16.
   Evidence: `rounds/code-review-round-3/repos/R-GOV-373.md:69`; `sources/third-party-code/round2-code/GOV-373__loop-back-authority-llm-agents/logger.py:28-34`.
   Note (inference): this is a judgment about how strictly to read line 81's definition. The OpenAI checks read it the other way (section 5).

### Not material

4. **L28.2** (NomicLaw GEE clustering) — missed. Accurate about the code, but does not say the paper clusters by run (24 runs), which is the point of the row. `repos/R-GOV-342.md:38`; GOV-342-C21 (`rounds/reading-round-2/notes/GOV-342.claims.jsonl:21`); `verify/XV-5.md:5`.
5. **L28.4** (Law-in-Silico law dispatcher) — missed. Does not say the paper also includes removing laws. `repos/R-GOV-349.md:36`; GOV-349-C05; `sources/third-party-code/round2-code/GOV-349__Law-in-Silico/legal_simulation/legal/LLM_system.py:322-343`.
6. **L28.6** (Civil Court defaults) — missed. Names the judge and litigant defaults but not that the summary model default also differs from the study. `repos/R-GOV-367.md:33` (A1.23); `sources/third-party-code/round2-code/GOV-367__Civil-Court/run.py:58`.
7. **L37.2** ("Each cell cites the corresponding B row of the report named at left") — overstated. Two "append" cells in column B2 rest on other rows of the same report (B1, B9), and the B2 rows themselves describe rewritten files. `repos/R-GOV-333.md:57-58, 65`; `repos/R-GOV-338.md:62-63`; synthesis line 71.
8. **L106.1** ("Each table cell is a reading of one promoted B row") — overstated, for the same reason as L37.2.
9. **L101.e4** (section 3, names and tags) — unsupported. "District" and "source" labels are not in any of the four rows it cites. They are supported by other rows it does not cite (`repos/R-GOV-331.md:70`, `repos/R-GOV-325.md:65`). A citation gap, not a false claim.

### Flags that did not survive refutation (now confirmed)

- Refuted by both refuters: L23.5, L112.1, L112.4, L113.1 (flagged by verifiers); L20.5, L27.6, T-GOV-373-B9 (flagged by the critic).
  - L112.1, L112.4 and L113.1 looked wrong because the corrections list names units by their old IDs; the corrected text does what the list says.
  - L20.5: the release's own changelog dates the checkpoint feature to 2025, after the 2023 paper (`sources/third-party-code/round2-code/GOV-330__concordia/CHANGELOG.md:193-218`). My first verifier missed this; VS-1 had found it.
- Refuted by one of two (so they do not stand under the rule, but the split is worth knowing): L79.12 (one refuter found the Critic role can also read spec and review text, `.../GOV-373__loop-back-authority-llm-agents/tools.py:150-195`); L3.5, L11.5, L23.1 (framing sentences without an "(inference)" label).

## 4. Other observations

- **The table counts match the table.** Each count sentence (lines 69–85) agrees with its column. I counted these myself with a script.
- **Lines 111–117 (the corrections list) had never been checked by anyone.** I checked them (22 units). After refutation, all are confirmed.
- **32 units are new or split since VS** (for example L11.6, L11.7, L20.9). XVS-1 checked their text under the old ID. No OpenAI check covers them as separate units.
- **Speed of the OpenAI correction round (fact, then inference).** FS-REPORT says the correction took 1 min 51 s and XVS-1 took 2 min 40 s for 26 units (`rounds/code-review-round-3/FS-REPORT.md:7-8`). (inference) That is fast for opening code behind each unit.

## 5. Disagreements with the OpenAI checks

For each unit, the latest OpenAI verdict is XVS-1 where it re-checked the unit, otherwise VS-1 to VS-4. All latest OpenAI verdicts are "confirmed". My verdict differs on 9 units.

| Unit | OpenAI (latest) | Mine | Which I think is right, and why |
|---|---|---|---|
| L27.3 | confirmed (XVS-1; VS-1 had said overstated for another reason) | missed, material | **Mine.** XVS-1 checked only that the divisor issue was fixed. Its own earlier row check says the paper's f(t) is the joint catch of 50 (`verify/XV-1.md:9`), and the sentence still hides that. |
| L28.3 | confirmed (VS-1) | missed, material | **Mine.** VS-1 checked the routing only. The row's "differs" rests on the temperature (`repos/R-GOV-349.md:21`). |
| T-GOV-373-B7 | confirmed (XVS-1; VS-3 had changed it to "evidence") | wrong, material | **Open; a judgment on line 81's definition.** OpenAI counts any explicit pointer. I count only a pointer that can be followed in the saved record. Both my refuters agreed it cannot be followed (`logger.py:28-34`). The owner may want to settle the rule. |
| L28.2 | confirmed (VS-1) | missed | Mine, minor. VS-1 restated the code side only. |
| L28.4 | confirmed (VS-1) | missed | Mine, minor. Same pattern. |
| L28.6 | confirmed (VS-1) | missed | Mine, minor. Same pattern. |
| L37.2 | confirmed (VS-2) | overstated | Mine, minor. VS-2 checked the table layout, not which rows the cells actually rest on. |
| L106.1 | confirmed (VS-4) | overstated | Mine, minor. Same reason as L37.2. |
| L101.e4 | confirmed (VS-4) | unsupported | **Theirs is fair.** VS-4 found support in other rows on line 75. My point is only that the cell's own citations do not carry it. |

(inference) The pattern: the OpenAI checks confirmed "code against paper" sentences that state the code side correctly but drop the paper side. My verifiers read each cited row's verdict ("differs") and asked whether the sentence shows the difference.

There is one place where OpenAI did better: on L20.5, VS-1 found the changelog date and my first verifier did not (section 3).

## 6. What I could not check

- **Paper PDFs were not opened.** Paper-side facts rest on round-2 claims and the V/XV reports. This includes the GOV-325 p. 8 main text, which the report itself marks unverified.
- **Some code inside zip archives** (GUARDIAN, MegaBike) was opened only for table cells, not for the section 1 sentences.
- **External material is not here:** missing Parquets, Hugging Face datasets, W&B traces, and the Emergence World JSON exports behind some rows.
- **Lines 111–117** describe changes from the earlier version. I could check that the current text does what they say, but not what the earlier text said.
- **Round-2 claim IDs:** the critic says verifiers checked several claim IDs only through report rows (for example GOV-329-C08–C10 and GOV-343-C26). A spot lookup found no contradiction.
- **Runtime behaviour.** No code was run, by design. Everything is a static reading.

## 7. Method

1. **Units.** A script split the current synthesis into 554 units. 522 reuse the IDs in `inputs/VS-units.csv`; that file was used only for IDs and line numbers. The other 32 are new: sentences added by the correction, and lines 111–117. Coverage check: every content line from 3 to 117 rebuilds exactly from its units, with no duplicates and no line missing. Headings, table headers and line 1 are excluded.
2. **Verify.** 11 verifier agents, split by section, used the rules of handoff §7 and §7c (`process/CODEX-HANDOFF-code-review-round-3.md:138-188`).
3. **Refute.** Each flag went to 2 refuters, one arguing the unit is right and one re-deriving the facts. A flag stands only if neither refutes it. There were 12 verifier flags, plus 8 critic flags that got the same treatment.
4. **Critic.** One completeness critic.
5. **Compare.** Only after all verdicts were fixed did I read VS-1 to VS-4, XVS-1 and FS-REPORT. I did not read the v1 synthesis, the 2026-11-20 audit or the gaps note.
6. **Own checks.** I re-read the three material findings against the report rows and code myself (`R-GOV-333.md:26`, `R-GOV-349.md:21`, `simulation.py:53-78`, `R-GOV-373.md:69`, `logger.py:20-34`).

Agents: 16 in total (11 verifiers, 2 refuters for the verifier flags, 1 critic, 2 refuters for the critic flags). Helper agents used about 2.32 million tokens (2,109,322 in the main workflow and 211,679 in the second refute pass), not counting this coordinating session, whose own count I cannot see. Workflow time was about 16 min plus 2 min, and about 45 minutes in all (estimate).
