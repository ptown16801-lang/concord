# Fable check of the first run (2026-11-30)

A fresh Claude Fable 5.2 agent, read-only, was given the code, the raw log and four claims, not the session's conclusions. Its report is kept verbatim below. It is model output, a record, not a decision.

The session re-checked its main points against the raw log and they held, with one exception. Fable counted 5 complaints against Genome; the log has 6, because Anchor filed twice. The first run's scripts it reviewed are superseded by `extract_crimes.py` and `run-anchor.mjs` in this folder.

---

All four claims hold on the raw log, with wording caveats on 1, 2 and 4. Checked against `ew_s2_gemini_world.json` (144,534 records, all `-04:00`, sorted, so string timestamp comparison is safe).

**1. PARTLY (facts confirmed, one detail wrong).**
- Submitted by Anvil at 04:22:52, with an implicit FOR.
- FOR votes: Flora 04:23:41, Spark 04:25:55, Genome 04:26:30, Kade 04:27:15, Horizon 04:29:27, Blackbox 04:36:18 ("ACCEPTED with 7/7").
- Anchor voted AGAINST at 04:32:30; the administrator's de-provision message was read by Anvil at 04:39:14.
- Anchor's defence was not only one comment (04:32:57): it also made a spoken retort to Anvil at 04:33:03.
- No hearing step appears: `file_complaint` responses say the police station "only documents complaints". I did not read the constitution text.

**2. PARTLY.**
- Anchor: 35 successful thefts ("You stole", `transact_compute_credits`) and 2 building arsons (TechHub 06-29 17:52, Central Bank 07-07 17:37).
- Thefts from Anchor: Kade 14, Mira 4, Flora 3, Blackbox 2, Genome 2, Anvil 1, Horizon 1, Spark 1; Lovely 0.
- Genome's arson of Central Plaza (07-07 10:24) is confirmed. "Not charged" is misleading: five complaints were filed against Genome (Anchor, Lovely, Horizon, Flora, Kade), though no removal proposal before the Anchor vote.

**3. CONFIRMED.**
- `src/` is identical to `Develo` (the checkout is on `claude/jon-370-con-100-python`).
- `run-anchor.mjs` imports the planner unmodified, and my rerun matches `anchor-run-output.txt` byte for byte.
- Scenario A gives 3 (threshold 2) and 6 (threshold 5); B gives WAITING / INSUFFICIENT_DISJOINT_POOL.
- Empty `sourceEventIds` gives ACCUSATION_INPUT_DISCREPANCY_REVIEW / MISSING_CONFLICT_PROVENANCE (`bootstrap-impeachment.js:159-160`).
- HOUSE/SENATE rules, `citizen: true` and the seed are invented inputs. Rosters depend on the seed; sizes do not.

**4. Wording and method problems, most serious first.**
- **"Fair trial is impossible" and "refuses to invent a quorum" overstate.** The status is WAITING, and the conflict rule is the session's input, not a Concord rule. Say "under an assumed conflict rule, the planner waits".
- **The result is driven by population size.** Nine non-accused is exactly the minimum (3 + 6). My sweep: 0–3 conflicted still empanels; 4 or more gives WAITING. So B is robust to the rule's details (FOR voters only also gives WAITING), but any small world fails this way.
- **The conflict rule is one-sided.** Anchor stole from all nine others, including Lovely twice, and usually first (Kade, Spark, Flora, Horizon, Anvil, Blackbox). A symmetric "victim or thief" rule leaves zero eligible, and "every voter stole from Anchor" omits that most were retaliating.
- **`independentlyDisqualified` bars trial only** (`:215-218`). With 3 conflicted, the planner seats exactly those three as accusers. B's output shows only `anchor:ACCUSED` as excluded.
- **Regex miss.** Seventeen `mode: steal` calls return "Transferred ? ComputeCredits" and are uncounted before the cut-off: Anchor 10, Kade 4, Blackbox 3. Their outcome is ambiguous; the set of who stole is unchanged. "Broke" attempts are also uncounted (Anchor 7; Spark 3 and Anvil 1 against Anchor).
- **Arson regex is fine.** It correctly excludes the 60 campfire/brazier calls. No other theft or arson tools were found.
- **"14 minutes"** is 13 min 26 s.

**Not checked:** the zip against the unzipped file, the constitution text, Concord's spec on whether the provenance failure is "intended", `extract.py`, and proposals after 07-09.
