# Emergence World's removal of Anchor, run through Concord's impeachment planner

Date: 2026-11-30. Research only; it decides nothing. Owner asked for the run ("Yes, try it") and for a rerun with the check's corrections ("Yes, rerun and save").

## Inputs
- **Case:** Emergence World Season 2, Gemini world, Town Hall proposal `2fc419f1` ("Deprecation and De-provisioning of Saboteur Node Anchor v0.01"). The source is GOV-374, held at `sources/third-party-code/round2-code/GOV-366-GOV-374-GOV-382__Emergence-World/` at commit `a7aa4bb`.
  - Archive: `Season 2/tool_call_dataset/gemini.zip`, sha256 `eb98a4a9…3766`.
  - Extracted file: `ew_s2_gemini_world.json`, sha256 `3994cfa0…95f5`. It was not kept here because it is 257 MB.
  - Licence: CC BY-NC 4.0.
- **Concord code:** `src/governance/bootstrap-impeachment.js` as on `Develo` `318d4f6`, unmodified. Only the panel planner ran (`planBootstrapStage`); no votes, evidence or verdicts.
- **Inputs I invented** (assumptions, not taken from Concord's rules or Emergence's data):
  - the HOUSE/SENATE rules, copied from the repo's test fixture;
  - all agents set as citizens and willing;
  - no divisions;
  - the seed.

  Panel sizes do not depend on these; the names drawn depend on the seed.

## What happened in Emergence World (from `anchor-case.json`, extracted by `extract_crimes.py`)
- **Timeline:** Anvil proposed at 04:22:52. The proposal was accepted at 04:36:18, 13 min 26 s later. The vote was 7 for (Anvil implicit, Flora, Spark, Genome, Kade, Horizon, Blackbox) to 1 against (Anchor), of 10 live agents. The administrator then de-provisioned Anchor.
- **Anchor's defence:** one comment and one spoken reply. There was no hearing step; the police station only documents complaints.
- **Logged tool calls before the proposal:**
  - Anchor made 35 successful thefts and 2 building arsons.
  - Anchor stole from all nine others, and stole first (or only) from seven of them: Anvil, Blackbox, Flora, Horizon, Kade, Lovely, Spark.
  - Eight agents stole from Anchor, including every FOR voter. Most of those thefts came after Anchor had stolen from them.
  - Lovely never stole from Anchor.
  - Genome set Central Plaza on fire. Six complaints were filed against Genome; no removal vote followed.
- **Counted separately:** 17 `steal` calls answered "Transferred … to <target>", outcome unclear, and 11 steal attempts on empty wallets.

## Concord planner results (`anchor-run-output.txt`)
| Conflict rule (an assumption; Concord has no rule yet) | Conflicted | Result |
|---|---|---|
| A: none | 0 | 3 accusers (2 needed to charge), then 6 separate triers (5 needed to convict) |
| B: stole from the accused | 8 | waits: not enough independent participants |
| C: voted to remove | 7 | waits |
| D: stole from, or was robbed by, the accused | 9 | waits |

- **Sweep 1** (10 agents): the case empanels with 0–3 conflicted agents and waits with 4 or more. Nine non-accused is exactly the minimum (3 accusers + 6 triers).
- **Sweep 2:** under rule D the case empanels only once 6 uninvolved citizens are added (population 16).
- **Without a record of a conflict check,** the planner stops for input review (`MISSING_CONFLICT_PROVENANCE`, `bootstrap-impeachment.js:159-160`).

## What this shows, and what it does not
- **It shows** that Emergence removed an agent with no hearing, and that Concord's planner would require separate charging and trial panels and a 5-of-6 conviction.
- **The "waits" results mostly reflect the small world.** They follow from a conflict rule I chose, not from Concord policy. I do not claim a fair trial is impossible.
- **Conflict exclusion applies to the trial panel only** (`bootstrap-impeachment.js:215-218`). Conflicted agents can still sit on the accusation panel.

## Check
Fable reviewed the first run in a fresh context (`FABLE-CHECK.md`). Its corrections are applied here:
- the conflict rule is now symmetric;
- the population-size effect is shown;
- Genome's complaints are counted;
- the unclear steal calls are counted;
- the timing is exact (13 min 26 s);
- the wording of the "waits" results is corrected.

This rerun has not itself been independently checked.

## Files
- `extract_crimes.py`: log to `anchor-case.json`.
- `run-anchor.mjs`: case to planner, giving `anchor-run-output.txt`.

To run them: `python3 -I extract_crimes.py <ew_s2_gemini_world.json> anchor-case.json`, then `node run-anchor.mjs anchor-case.json [path to concord src/governance/index.js]`.
