# Reviewer V: round 8 ranked list, REVIEW.md sections 2–3, Concord map

> [Study index](../../../../README.md) · [Corrections and limits](../../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Subject: Round 8 comparison at the cited study revision.
I did not open R8/checks, repair, repair-check, repair-facets, fix-2026-12-17 or rounds/HANDOFF-*.md. Evidence labels: READ (file:line), CHECKED (read-only command), GUESS.

## Summary

| Rank | Verdict | Weakest link (one line) |
|---:|---|---|
| 1 | HOLDS WITH CHANGE | Recount rule and eligibility/replay fixtures already exist in Concord; transfer from a 24-option budget ballot to yes/no/abstain not argued |
| 2 | HOLDS WITH CHANGE | VoteSim's fallback is the paper's stated rule; no Concord path carries the risk |
| 3 | HOLDS WITH CHANGE | Lost-reply reconciliation is already built and tested in the sandbox (test/agt-sandbox.test.js:110) |
| 4 | HOLDS | No Concord restore code to test yet |
| 5 | HOLDS WITH CHANGE | Same test is already Concord's R14 acceptance obligation |
| 6 | HOLDS WITH CHANGE | Ceiling already guarded for every writer by a DB trigger; only P/K open |
| 7 | HOLDS WITH CHANGE | No second-language admission reader yet; an in-JS double read exists today |
| 8 | HOLDS WITH CHANGE | "Check before effects" already decided/built; no general rule-enactment path for previews |
| 9 | HOLDS | Scheduler-level duplicate-effect risk smaller than stated (effects stay in domains) |
| 10 | HOLDS WITH CHANGE | Headline test is AGREEMENT_LIFECYCLE scenario 9 |
| 11 | HOLDS WITH CHANGE | Separation already specified; no accounting code |
| 12 | HOLDS | Research control with no current consumer |
| 13 | HOLDS WITH CHANGE | Published OpenClaw shares are unaffected by the duplication |
| omission | HOLDS | Whether incident-time law is undecided needs a register check |

No item is DOES NOT HOLD: every project mechanism is in the code as described. The main pattern is that 7 of 13 items restate rules, tests or fixtures Concord already has, so the ranking over-weights project failures and under-weights what is still open in Concord. Omitted and arguably more important than ranks 2 and 13: reconcile the coin study's two "no activation" definitions. Sections 2–3: 1 provenance gap (MEDIUM), small citation slips. Map: checksum and count reproduce; 628/628 citations resolve; 75 sub-ids checked, no wrong state found. Findings are numbered in B.4.

## A. The ranked list (REVIEW.md:9–25)

### Rank 1 — "Recount votes from accepted receipts using stable IDs" (REVIEW.md:9)

Chain followed
- REVIEW.md:9 cites F-04 §§4, 8 and F-29 §2; projects P-GOV-331, P-GOV-366; map P2.1–P2.7.
- F-29.md:41 (row 2, "Reconstruct votes from canonical receipts…", Adopt). F-04.md:93–94 (§4 rows 2–3: P-GOV-366 Adapt, P-GOV-331 Adapt). F-04.md:138, 141 (§8 corrections). REVIEW.md:76 says F-04 rates it Adapt and the Adopt comes from F-29 §2 — true (READ).
- P-GOV-331 code: `scripts/pb_voting_basic.py:222,227,232` add the displayed ID into `vote_counts`, then `:235–236` remap only the saved `votes` with `25 - p`; same at `:307–321`. READ. Data: `outcome/gpt_vote/votes_reversed_id.json` has 180 records; counting saved (remapped) votes gives #24 = 161, #1 = 12 (CHECKED, python count). `outcome/gpt_vote/outcome_reversed_id.csv:2` lists 161 for "#1 Planting Workshops", `:16` lists 12 for "#24 Car-free Langstrasse" (READ). REVIEW.md:76's numbers are exact.
- P-GOV-366: `grok.zip!/grok/ew_s2_grok_world.json:15289` "Needs 70% of live agents … (8/11…)"; `:560047` "ACCEPTED with 3/3 'for' votes" (CHECKED with unzip -p | sed). Holds.
- Concord: CON-011 `DECISIONS.md:221` (B/U/D, derive counts from authoritative census/eligibility); CON-012 `DECISIONS.md:236` (first ballot immutable). `docs/design/POPULATION_VOTING_BOUNDARIES.md:72` (first valid receipt immutable, binds roll/eligibility revisions), `:89` (certified close "deterministically reconstructable from … the exact accepted-receipt set/digest … Replay after restart must reproduce it exactly"), `:130` (combined checks must cover close/revocation ordering, duplicates, ambiguous replies, replay, post-ballot disqualification, restoration). `qa/jon58/fixtures/` already holds cases ELIG-PREBALLOT-DISQUALIFICATION, ELIG-POST-BALLOT-RETENTION, ELIG-RESTORE-BEFORE-CLOSE, ELIG-NO-REOPEN-AFTER-CLOSE, REPLAY-RESTART-DETERMINISM, BALLOT-RETRY-DUPLICATE-LATE (CHECKED, grep of ids); `qa/jon58/validate-fixtures.mjs:82` prints "ADAPTER_PENDING / PRODUCTION_INTEGRATION_NOT_RUN". `src/governance/eligibility.js:108–127` `electionStatus` takes caller-supplied `acceptedBallotAt`.
- R9: GAPS.tsv P-GOV-331 row 7 "Reversed results agree with ballots", fixed, kind authors-code-behaviour; `units/P-GOV-331.md:22` gap 7 "counts displayed IDs before applying 25 - p … bug … high"; `phase3-loop/P-GOV-331/patches/7.patch` also shows the cumulative/rank branches lost point values under reversal (dict iterated as list). P-GOV-366 row 2 blocked "Reconstructed both denominators, historical one unknown". check-2026-12-18/REPORT.md and FIX-CHECK.md raise nothing against 331 gap 7 or 366 gap 2 (REPORT.md:76, :99 mention other 331 items only).

Answers
1. Gap exists, but narrower than the row implies. The rule "rebuild the close from accepted receipts" is already Concord's specified requirement (POPULATION_VOTING_BOUNDARIES.md:89), and the changing-eligibility and replay cases already exist as ballot integration fixtures awaiting an adapter. What is missing is the writer/adapter, not the rule or the cases. Not decided another way; decided the same way. The only new test content is the display/ID permutation case.
2. Yes for both projects (above). Caveat: P-GOV-331 is a 24-project participatory-budget ballot; Concord's constitutional ballot is yes/no/abstain on one proposition (DECISIONS.md:221–236). The transferable risk is "a display label is counted instead of the canonical choice", which for Concord means choice-label or proposal-version permutation, not project-ID reversal. REVIEW does not say this.
3. Supports. R9 independently found and fixed the same reversal bug, rated high, and found a second loss of points in the same lines. 366's historical denominator stays unknown, as round 8 says.
4. Effort cell is labelled inference in the header (REVIEW.md:7); "Low for fixtures" is reasonable since the fixtures pack exists. proposed title "Rebuild election totals from accepted receipts" is fair but restates an existing requirement; a fairer title: "Add display-permutation and eligibility-change cases to the ballot integration adapter tests".
5. **HOLDS WITH CHANGE.** Change: say the recount rule and eligibility/replay fixtures already exist in Concord (POPULATION_VOTING_BOUNDARIES.md:89, qa/jon58/fixtures); the proposal adds a label-permutation case and pushes the adapter. Weakest link: the transfer from a 24-option budget ballot to a yes/no/abstain ballot is asserted, not argued.

### Rank 2 — "Keep a failed vote failed" (REVIEW.md:10)

Chain followed
- REVIEW.md:10 cites F-11 §4 and F-29 §3; project P-GOV-379; map P2.1–P2.2. Detail at REVIEW.md:77, :156, :390, :429.
- F-11.md:81 (§4 row 8, Reject, "Treat a bill as adopted after all scheduled votes fail", `simulation/deliberate.py:1273–1289,1429–1461`). F-29.md:61 (§3 row "Manufactured authorization after a failed threshold", cites `deliberate.py:1450–1453`). F-11.md:132 (§8: "contrary to its module docstring").
- Code: `simulation/deliberate.py:8–9` docstring "If no bill achieves a majority, the result records adopted_bill = None"; `:1449–1453` "Fall back to the bill with the most yes votes across all rounds … result.adopted_bill = best_round.bill" (READ). Mechanism exists.
- Paper: VoteSim PDF p. 5 (pdftotext line 332–334): "If no bill passes after all rounds, the bill with the most "yes" votes is adopted" (CHECKED). The fallback is the paper's stated rule, not a hidden defect.
- Concord: CON-011 `DECISIONS.md:221` (thresholds; "No threshold vote passes at D=0"); `docs/design/POPULATION_VOTING_BOUNDARIES.md:78–89`. No Concord code or design has a re-draft-then-fallback path; Concord's general enactment process is itself open (REVIEW.md:57 says so).
- R9: GAPS.tsv has 16 P-GOV-379 rows; none is the fallback. `units/P-GOV-379.md:42` calls the fallback "a distinct rule". check-2026-12-18 REPORT.md and FIX-CHECK.md: nothing on it.

Answers
1. The risk is hypothetical for Concord: no snapshot file has a fallback that could acquire authority. The decided rule (CON-011) already makes a failed threshold fail. So this is a negative regression test for a future writer, not a gap in a decision. Not decided another way.
2. Yes, the code does it (deliberate.py:1449–1453). But it is the paper's documented rule (p. 5), so "failure" is Concord's framing; REVIEW.md:429 "defeats its own headline description of the close" is true only of the module docstring, not of the paper.
3. Neutral. R9 treats it as a design rule, not a gap; nothing contradicts the code reading.
4. "Low, high consequence" is inference (header). "High consequence" is conditional on someone importing the rule; nothing in Concord does. Title "Preserve failed outcomes at ballot close" is fair.
5. **HOLDS WITH CHANGE.** Change: state that VoteSim's fallback is the paper's declared rule (PDF p. 5) and that Concord has no path that does this; fold it into the ballot integration accounting fixtures as one negative case (failed threshold → no adopted result) rather than a separate rank-2 item. Weakest link: rank 2 for a risk with no Concord carrier (see ranking discussion).

### Rank 3 — "Reconcile lost replies by operation ID" (REVIEW.md:11)

Chain followed
- REVIEW.md:11 cites F-22 §4, F-29 §2; P-GOV-270, P-GOV-357, P-GOV-381; map P9.12, P10.3, P10.8. Detail REVIEW.md:43, :278, :281, :362.
- F-29.md:40 (§2 row 1, "Trace an operation from request through delivery…", Adopt/Adapt) itself says "The local sandbox already separates commit from delivery. Remote collector readiness, cross-domain coordination and external effect evidence remain gaps."
- Mandrake `mandrake/store.py:266–281` `is_duplicate`: equal message under same key → duplicate; same key, different parameters → raises (READ). Holds.
- TerraLingua `terralingua/experiment/execution_receipts.py:141–143,156–159` joins by `message_id` and treats missing `response_complete` as True; `:166–173` comment "A transport error leaves the world effect unresolved; a late, correlated reply may still resolve the same request" (READ). Holds.
- AgentVillage `plugins/av-events/_intent_approval.py:206–213` hashes the held payload; `:627–669` publish → published / index_rejected / ambiguous / index_failed; `:690–696` stale publishing becomes "ambiguous … Never sent again" (READ). Holds; note it freezes ambiguity, it does not reconcile it with the remote.
- Concord built: `src/governance/sandbox/runtime.js:248` refuses a reused operation ID (`OPERATION_REPLAY`); `:280–309` `resume()` "Delivery failure after commit must never cause the database mutation to run again", returns the committed outcome. Tests already in the snapshot: `test/agt-sandbox.test.js:110` "lost outcome delivery after commit recovers without repeating effect"; `:147` "real process kill before ${phase} preserves approved work and one effect on recovery"; `:88` "fresh nonce cannot reuse operation ID"; `test/agt-audit-regressions.test.js:367` "matching preexisting outcome receipt is reconciled without duplicate effects" (CHECKED, grep of test names). Specified: `docs/design/ARCHIVIST_PUBLICATION.md:106–114` crash-window table incl. "After audit confirmation, before caller receives response"; `docs/design/POPULATION_VOTING_BOUNDARIES.md:74` "Recovery reconciles by operation/attempt ID before a client retries".
- R9: P-GOV-270 rows 270-1…13 concern inputs/timers/tests, none the duplicate-key path. P-GOV-357 row 11 (third) "verify action receipts" in a live harness. P-GOV-381 rows 381-2…7 all blocked ("Missing historical personal runtime", "stops at missing Hermes CLI"): AgentVillage never ran. REPORT.md/FIX-CHECK.md: nothing on these mechanisms.

Answers
1. The gap, as the row words it, is already closed at the one scope Concord has built: the local sandbox reconciles by operation ID and has a named regression test for exactly "lost reply after commit". Design documents require the same for ballots and publication. What is open is the remote/cross-domain writer and ballot/eligibility producers. REVIEW.md:11 and its proposed title do not say this (§3.22 at REVIEW.md:274 does). Not decided another way; decided the same way.
2. Yes for all three, by static reading. AgentVillage freezes ambiguity rather than reconciling; only TerraLingua joins a late reply by ID.
3. Weakens the AgentVillage leg: R9 could not run it (381-6 "stops at missing Hermes CLI"), so its states are unexercised. Nothing contradicts Mandrake or TerraLingua.
4. "Medium fixture, high integration risk" is inference (header) and reasonable for remote writers. Title "Reconcile effects before retrying a write" reads as new work that already exists (test/agt-sandbox.test.js:110). Fairer: "Extend lost-reply reconciliation tests from the local sandbox to remote and ballot writers".
5. **HOLDS WITH CHANGE.** Change: credit the built sandbox behaviour and tests; scope the item to remote/cross-domain writers and the ballot/eligibility producers. Weakest link: the row's stated risk ("a lost reply can conceal a committed effect") is already tested in Concord at sandbox scope.

### Rank 4 — "Restore twice and recheck access before delivery" (REVIEW.md:12)

Chain followed
- REVIEW.md:12 cites F-17 §4, F-21 §4, F-22 §4; P-GOV-330, P-GOV-381; map P9.4, P9.14, P10.4. Detail REVIEW.md:221–222, :267, :366–368. F-29.md:42 (§2 row 3, P-GOV-330/P-GOV-337, "Restore independently … recheck permission at delivery").
- Concordia `concordia/prefabs/simulation/checkpoint_test.py:268–293` (two restores; branch memory isolated; `assertEqual(checkpoint, before)`) and `:295–311` (nested raw logs owned per restore) (READ). Holds.
- Concordia delivery: `concordia/utils/simulation_server.py:872–876` subscribes `notifications_only=True` when the operation service is set; `:888–896` "Re-resolve the principal at delivery"; `concordia/utils/operation_service_test.py:105–153` changes the role to visitor before release, asserts `{'lobby': True}`, `'NEVER_DELIVER' not in line`, and `revision == 40` (READ). Holds, including REVIEW.md:267's note that the revision number is still exposed.
- AgentVillage `install/restore-state.ts:837–858` renames targets one by one; a later failure removes only the remaining temp files and returns `write_failed`, so earlier renames stay in effect (READ). Holds.
- Concord (all specified, none built): `docs/IDENTITY_PERSISTENCE_CONTRACT.md:113–114` "Read current authorization … Historical access does not satisfy this step", `:127–128` "Re-check lifecycle and authorization immediately before admission"; `docs/design/CHECKPOINT_NEIGHBORHOOD.md:62` "Revalidate authorization freshness before returning the response"; `docs/SECURITY_DOMAIN_CONTRACT.md:316–325` restore into quarantine, promotion "atomically designates one recovered lineage". No restore code in the snapshot (GUESS from map P9.4 "Specified"; I found no restore module under src/).
- R9: P-GOV-330 rows 1–5; row 4 installed YAML/xdist and ran the tests. `phase3-loop/P-GOV-330/runs/full-patched.log` shows `test_two_restores_isolate_pending_memory_and_input_{existing,new}_entities PASSED` and `test_nested_raw_logs_are_owned_by_each_restore PASSED` (CHECKED, grep). The operation-service delivery test was not in the run. P-GOV-381 never ran (rows 381-2…7 blocked).

Answers
1. The gap is "no implementation and no test", not a missing rule: Concord already specifies both halves (recheck at admission/response; quarantined restore with single-lineage promotion). Not decided another way.
2. Yes, all three mechanisms are in the code as described.
3. Supports for the Concordia double-restore half (the authors' test passes when run). The delivery-recheck test and AgentVillage's partial promotion are unexercised by R9.
4. "Medium, high privacy consequence" is inference (header); fair. Title "Test isolated restore and current access" is fair. Note: these tests can only run once a Concord restore path exists.
5. **HOLDS.** Weakest link: there is no Concord restore implementation for the fixture to exercise, so this is a specification of future acceptance tests; the row should say so.

### Rank 5 — "Verify that observer failure leaves participants unaffected" (REVIEW.md:13)

Chain followed
- REVIEW.md:13 cites F-29 §§2–3; P-GOV-329, P-GOV-337, P-GOV-381; map P8.10–P8.11. Detail REVIEW.md:394. F-29.md:43 (§2 row 4, "Keep the observation sink passive and make its loss measurable") and F-29 §3 row at F-29.md:68 ("Observer participates in the world…").
- Smallville `reverie/backend_server/reverie.py:311–327`: backend waits for the frontend to write `environment/{step}.json` (READ). Holds, with a caveat: Smallville's frontend moves the personas, so it is a required driver, not a passive observer; the analogy is loose.
- AgentSociety `packages/agentsociety2/agentsociety2/contrib/env/simple_social_space.py:272–312`: a tool declared `readonly=True, kind="observe"` clears the mailbox (`:311–312` "Clear personal mailbox") (READ). Holds; the best of the three examples.
- AgentVillage `plugins/av-events/_collector.py:673–712` `recover_on_load` starts backlog flushing (READ). Holds as backlog evidence only, as REVIEW.md:394 says.
- Concord: CON-051 `DECISIONS.md:797–812` hidden observation; Implementation line: "Design acceptance does not demonstrate noninterference at runtime." `docs/research/coin-experiment/OBSERVER_BOUNDARIES.md:13` defines equivalence of agent-observable traces; `:35` channel "Failure and recovery … Induce sink/network pressure and compare outcomes"; `:47` R5 non-gating capture; `:49` R6 failure-domain isolation; `:65–72` R14 "Before a design is accepted, demonstrate: … 3. fault injection for unavailable, slow, full, and replaying research sinks; 4. paired load tests checking response/ordering/availability equivalence" (READ).
- R9: P-GOV-329 rows 1–12 and P-GOV-337 rows 1–11: none concerns the frontend wait or the mailbox clear. P-GOV-381 never ran. REPORT.md/FIX-CHECK.md: nothing on these mechanisms.

Answers
1. The test the row proposes is already a stated acceptance obligation in Concord (OBSERVER_BOUNDARIES.md:65–72, R14 items 3–4). The gap is that no observer or coin runtime exists to test; CON-051 says runtime noninterference is undemonstrated. REVIEW.md:13 and :394 cite OBSERVER_BOUNDARIES.md:9–40 but do not say R14 already requires the same comparison.
2. Yes for AgentSociety (clear example); Smallville is a weaker analogy; AgentVillage gives backlog handling only.
3. Neutral: R9 did not exercise these paths.
4. "Medium fixture, high isolation risk" is inference (header); fair. Title "Compare participant traces during observer outages" is a fair summary, but it duplicates R14.
5. **HOLDS WITH CHANGE.** Change: present it as "implement Concord's R14 checks 3–4 when a coin runtime exists, using the AgentSociety read-that-clears case as a negative fixture", not as a new proposal. Weakest link: novelty; Concord already requires it.

### Rank 6 — "Check capacity on every identity-creation route" (REVIEW.md:14)

Chain followed
- REVIEW.md:14 cites F-03 §4; P-GOV-357; map P1.3–P1.6. Detail REVIEW.md:65.
- F-03 §4 row 2 (Adapt): "Test the full commitment invariant and the protection of the recovery unit across routes, beyond the existing simple living-row guard" (READ, F-03.md §4). F-03 is careful; REVIEW.md:14 drops "beyond the existing guard".
- TerraLingua `terralingua/environment/base_env.py:282–290` `_reproduction_error` checks `max_agents`; `:293–329` `add_agent` checks duplicate tag and placement only; `terralingua/experiment/runner.py:463–505` `register_remote_agent` calls `self.env.add_agent` (READ). Holds.
- Concord built: `src/population/migrations/001_population.sql:35–42` trigger `population_living_cap_insert` "a last line of defence for every identity class and every writer" aborts any insert at 300 living; `src/concord/population/registry.py:243–247` early check plus "the schema trigger enforces the ceiling independently"; tests `tests/population/test_registry.py:46–52` (299→300), `:121–125` (all classes share ceiling), `:163–164` (raw INSERT refused at 300); `test/population-registry.test.js:33,140` (READ/CHECKED). Not built: `src/concord/population/registry.py:50–52` "Not yet built: … reserved places, the protected recovery place, sealed views". Specified: `docs/design/SEALED_CENSUS.md:15–17` `T + C + P + K <= 300`, "Routine creation requires K = 1".
- R9: P-GOV-357 rows 1–12 do not concern the remote registration path. REPORT.md/FIX-CHECK.md: nothing on it.

Answers
1. Partly. The TerraLingua failure shape (one route skips the cap) cannot happen for the 300 ceiling in Concord's built registry, because a database trigger guards every writer and a test inserts raw rows at 300. The real gap is P and K, which are specified and not built, so there is no route to test yet. Not decided another way.
2. Yes (runner.py:463–505 → base_env.py:293–329 without the max_agents check).
3. Neutral; R9 did not exercise the remote route.
4. "Medium, high consequence" is inference (header). Title "Check all population creation routes at capacity" overstates: the ceiling part is already enforced and tested. Fairer: "Enforce reservations and the recovery unit on every creation route when P/K are built".
5. **HOLDS WITH CHANGE.** Change: restore F-03's qualifier and name the existing trigger and tests; scope to P/K integration. Weakest link: for the only built invariant, Concord already has a stronger guard than the proposal.

### Rank 7 — "Compare both parsers at signed boundaries" (REVIEW.md:15)

Chain followed
- REVIEW.md:15 cites F-24 §4; P-GOV-381; map P0.1–P0.2, P10.5–P10.6. Detail REVIEW.md:296, :300.
- AgentVillage `install/tests/config.test.ts:545–560` (YAML 1.1 word list; `:559–560` CI throws if PyYAML is absent), `:579–590` (dumpConfig quotes ambiguous words, reread with 1.1 and 1.2), `:615–630` (`test.skipIf(!PYYAML)` PyYAML read-back); `.github/workflows/test.yml:105` installs `PyYAML==6.0.2` (READ). Holds; REVIEW.md:300's line ranges are within ±2 lines.
- Concord: `contracts/admission.js:11–36` narrow canonical JSON; `src/governance/agt-adapter.js:83–98` seals, checks YAML digest and manifest signature; `src/governance/policy-worker.js:7,10` reads the policy with js-yaml `JSON_SCHEMA`, then `:26` `engine.loadYaml(workerData.yaml)` reads it again with the SDK's own loader (READ). CON-100 `DECISIONS.md:1197–1207`: "a Python replacement carries over its tests and contracts rather than being taken as equivalent"; Implementation "Not started". `pyproject.toml:1–6` no dependencies. `tests/PORT_MAP.csv` lists population and impeachment tests only; no admission row (CHECKED, read in full lines 1–37).
- R9: P-GOV-381 rows 381-2…7 blocked; 381-8 "file mode tests sensitive to umask … Normal 022 passes in cli3.log". `phase3-loop/P-GOV-381/runs/cli3.log` "491 passed, 12 skipped"; `runs/bun-patched.log` "21 pass, 1 skip"; I could not tell from the logs whether config.test.ts was among them (GUESS: not shown). REPORT.md/FIX-CHECK.md: nothing on it.

Answers
1. The risk exists but there is no Python admission code yet, so "during migration" is future. CON-100 already requires carrying contracts and tests across, so the parity fixture implements an existing decision rather than adding one. The row misses a present-day target: Concord's own policy path already reads the same YAML with two readers (policy-worker.js:10 and :26); a parity case could run today.
2. Yes, AgentVillage tests YAML 1.1/1.2 and PyYAML read-back, and CI enforces PyYAML.
3. Neutral: R9 ran some AgentVillage tests; whether this file ran is not shown.
4. "Medium, bounded in fixtures" is inference (header); fair. Title "Add cross-language admission parity fixtures" is fair.
5. **HOLDS WITH CHANGE.** Change: tie it to CON-100's carry-over rule and add the existing in-JS double read (policy-worker.js:10 vs :26) as the first target. Weakest link: no second-language admission reader exists in the snapshot.

### Rank 8 — "Check proposals before effects and forecast delayed writes" (REVIEW.md:16)

Chain followed
- REVIEW.md:16 cites F-07 §4, F-29 §2; P-GOV-344, P-GOV-375; map P5.3, P10.8. Detail REVIEW.md:100, :110–111, :386, :395. F-29.md:48 (§2 row 9 "Forecast conditional writes and preserve the incident-time rule", P-GOV-375/349/347) and F-29.md:49 (row 10 "Bind an independent check to the proposed effect", P-GOV-344/352/361).
- GUARDIAN `GaaS-main (1).zip!/GaaS-main/examples/TradingSimulation/runners/simulation2.py:87–98`: violations → `blocked_trades.append … continue` before `execute_trade`; `…/EssaySimulation/Code_EssaySim/simulation_2_runner.py:16–21`: essay written to file, then `evaluate_essay` (CHECKED, unzip -p | sed). Holds.
- Fishery law `in-paper-code/GOV-375.md:360–386` ("No effects block") sets `active = False` for newest agents when `stock < 0.6 * capacity`; `:388–405` ("Effects block without removal") assigns `agent.active` from the cap (READ). Holds.
- Concord: `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:226–244` scheduler-rule rollout with a SYNTHETIC stage that "replays versioned fabricated and de-identified edge cases without affecting live allocations"; `contracts/ADMISSION_KERNEL.md:3–10` (eligible ≠ lawful admission); `src/governance/sandbox/runtime.js:242–266` checks policy, authority, versions before approval; `DECISIONS.md:90` "Check these constraints before constitutional changes commit". No general law-preview mechanism; REVIEW.md:57 itself says Concord's general enactment process is not supplied.
- R9: GAPS.tsv 344-3 fixed "Both runners allow an overtrading warning and block an excessive position" (pre-effect block confirmed when run); 344-2 now blocked "Neither main.py:83 nor agents/crew_builder.py:67 passes a checker" (the crew path has no pre-effect check); 375-5 blocked "Two synthetic thresholds crossed with removal vs cap increase at two stocks" (R9 executed the conditional removal); 375-2 blocked "Validator excerpt incomplete". FIX-CHECK.md:43–44, :83–84 corrected 344-3's output format and 344-2's label; neither changes the mechanism.
- REVIEW.md:16 names two projects; F-29 rows 9–10 name five (344, 352, 361, 375, 349, 347). The narrowing is not explained.

Answers
1. "Check before effects" is already decided and built at sandbox scope (DECISIONS.md:90; runtime.js:242–266). "Forecast delayed writes" is partly covered for scheduler rules (SYNTHETIC stage) and absent for general rules, whose enactment process is itself open. The gap is real only for that second half.
2. Yes for both.
3. Supports: R9 confirmed the trading pre-block (344-3) and the conditional removal (375-5), and found the crew path passes no checker (344-2).
4. "Medium, high authority risk" is inference (header); fair. Title "Test pre-commit checks and delayed effects" is fair.
5. **HOLDS WITH CHANGE.** Change: drop the "check before effects" half as already decided/built; keep "preview conditional future effects of a rule against present, boundary and future states", linked to the scheduler SYNTHETIC stage. Weakest link: Concord has no general rule-enactment path to attach the preview to.

### Rank 9 — "Recover work saved during a failed turn" (REVIEW.md:17)

Chain followed
- REVIEW.md:17 cites F-18 §§4–5; P-GOV-337, P-GOV-357; map P9.7, P9.9, P9.13. Detail REVIEW.md:233–234, :279. F-18 §4 row 2 (Adapt, P-GOV-337, "Medium. A frozen global clock can hide a partially advanced worker").
- AgentSociety `packages/agentsociety2/agentsociety2/agent/runner.py:131–165`: on step exception, best-effort `to_workspace` then return `ok: False, state_persisted`; `society/society.py:954–971`: failures recorded, then `raise RuntimeError` before env step, clock advance and `to_workspace` checkpoint; `society/society.py:750–769` cursor advances only over the contiguous completed prefix (READ). Holds.
- TerraLingua `terralingua/experiment/runner.py:1397–1420`: timeout or error becomes a default "stay" action with `default_reason` (READ). Shows timeout labelling, not saved partial work; it supports only the queue/timeout half (REVIEW.md:234).
- Concord: `docs/SCHEDULER_CHECKER_CONTINUITY_CONTRACT.md:178–185` restore preserves admitted operations, "No outage result is silently backfilled"; `:194–206` handoff needs an immutable domain checkpoint and domain confirmation, else `HANDOFF_PENDING`. Built only as a synthetic harness: `test/scheduler/scheduler-simulation.test.js:42` "eligible incumbents continue unfinished work", `:47` "authoritative unavailability forces a recorded legal handoff" (CHECKED, test names). Sandbox `runtime.js:280–309` gives at-most-once effects per operation.
- R9: P-GOV-337 rows 1–11 do not touch runner.py/society.py step failure; P-GOV-357 rows do not touch the timeout window. REPORT.md/FIX-CHECK.md: nothing.

Answers
1. Concord specifies the handoff rule that would catch this (domain-confirmed checkpoint, else pending) and builds at-most-once effects in the sandbox; there is no production scheduler. The gap is a missing fixture for "worker saved, shared tick failed", which the harness does not have. Not decided another way.
2. Yes for AgentSociety. TerraLingua supports only the timeout-labelling part.
3. Neutral: not exercised by R9.
4. "Medium, duplicate-effect risk" is inference (header); fair. Title "Resume partial turns without repeating effects" is fair.
5. **HOLDS.** Weakest link: the "duplicate effect" consequence assumes a Concord scheduler that applies effects; Concord's design keeps effects in domains (contract :194–206), so the scheduler-level risk is smaller than stated.

### Rank 10 — "Preserve a committee's obligations across turnover" (REVIEW.md:18)

Chain followed
- REVIEW.md:18 cites F-09 §4, F-13 §§4–5; P-GOV-357, P-GOV-372, P-GOV-337; map P7.1–P7.2, P8.2. Detail REVIEW.md:132, :173, :177–180.
- Institutional Representation `agents/committee.py:64–66` shrinks `self.size` to the available count (permanent); `:79–80` resets members but not `chair`, so an empty reassignment keeps the old chair; `:131` `support_count / len(self.members)` divides by zero for an empty committee; `institutions/parliamentary.py:276–285` first matching committee, approve when none matches (READ). Holds.
- AgentSociety `…/contrib/env/simple_social_space.py:376–403` `leave_group` deletes the group when the last member leaves (READ). Holds.
- TerraLingua roles (P-GOV-357 `terralingua/environment/roles.py:214–272`): not opened by me for this item; F-09 §4 and REVIEW.md:132 cite it (not checked here; see rank 6 for 357 generally).
- Concord: `docs/AGREEMENT_LIFECYCLE.md:108–110` "A committee agreement binds the committee's stable institutional position. Adding, removing, or replacing members or officers … leaves the agreement party and obligations unchanged"; `:172` acceptance scenario 9 "Given a committee replaces every member while the institution survives, its party ID and agreement obligations are unchanged"; `:173` scenario 10 dissolution. `DECISIONS.md:394` committees control substantive assignments; `DECISIONS.md:618–624` project authorization (Option A). Lawful committee selection is open (REVIEW.md:406).
- R9: GAPS.tsv 372-6 fixed "Empty committee refers a covered bill" (kind authors-code-behaviour) — R9 hit the empty-committee failure and patched it. P-GOV-337 rows do not touch leave_group. REPORT.md/FIX-CHECK.md: nothing against 372-6.

Answers
1. The core proposal ("test committee continuity after full turnover") is already Concord's own acceptance scenario 9 (AGREEMENT_LIFECYCLE.md:172), and continuity is specified at :110. REVIEW.md:173 cites these lines in "Concord now" but the ranked row still presents it as new. New content: empty/underfilled roster, stale chair, no-match routing default, room closure vs obligation.
2. Yes for 372 and 337.
3. Supports: R9 confirmed the empty-committee failure (372-6).
4. "Medium, grant-binding risk" is inference (header); fair. Title "Test committee continuity after full turnover" duplicates scenario 9; fairer: "Add empty-roster, stale-chair and closed-room cases to agreement scenarios 9–10".
5. **HOLDS WITH CHANGE.** Change: say it implements existing scenarios 9–10 and add the edge cases. Weakest link: novelty of the headline test.

### Rank 11 — "Log demand, award and performance separately" (REVIEW.md:19)

Chain followed
- REVIEW.md:19 cites F-10 §4, F-29 §2; P-GOV-333, P-GOV-381; map P8.4, P8.8. Detail REVIEW.md:143–144, :396, :432. F-29.md:45 (§2 row 6, P-GOV-333/P-GOV-363, "Adopt the accounting check").
- GovSim `simulation/scenarios/fishing/agents/persona_v3/persona.py:93–98` stats `{agent}_collected_resource: num_resource` set from the requested number before allocation; `simulation/scenarios/common/environment/concurrent_env.py:330–350` `_assign_resource` allocates, logs, adds `res` to `collected_resource`; `:461–483` log keeps `resource_collected` and `wanted_resource` separately (READ). Holds.
- AgentVillage `plugins/village-bridge/_forkicks_grant.py:714–747`: not opened for this item (cited by REVIEW.md:144, :432); not checked here.
- Concord: `docs/ECONOMY_MARKETPLACE_CONTRACT.md:151` capacity invariant `registered quantity + live reserved quantity <= authoritative capacity`; `:177–181` settlement records "quantities"; "External delivery/payment instructions remain pending until independently evidenced; compensation is never marked complete merely because an instruction was sent"; `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:96–112` separates acceptance, uptake, no response and inferred outcomes.
- R9: GAPS.tsv P-GOV-333 rows 1–13: none on the requested-versus-collected label. REPORT.md/FIX-CHECK.md: nothing.

Answers
1. The separation the row asks for is already specified for agreements (reservation, registration, settlement with independent evidence) and for coin-study outcomes. No marketplace or settlement code exists. The new content is a scarce-resource workload fixture that checks attribution when a bottleneck binds. Not decided another way.
2. Yes for GovSim. AgentVillage not checked by me here.
3. Neutral.
4. "Low for accounting, medium for workload" is inference (header); fair. Title "Reconcile requested and delivered quantities" is fair for the fixture but restates a specified rule.
5. **HOLDS WITH CHANGE.** Change: present it as a workload fixture for the already specified settlement and capacity rules (ECONOMY_MARKETPLACE_CONTRACT.md:151, :177–181). Weakest link: no Concord accounting code to test.

### Rank 12 — "Compare discussion against independent answers and solo revision" (REVIEW.md:20)

Chain followed
- REVIEW.md:20 cites F-27 §4, F-28 §4, F-29 §2; P-GOV-343, P-GOV-324; map P12.6–P12.7. Detail REVIEW.md:333, :344. F-29.md:46 (§2 row 7, P-GOV-196/200/324/343, "Adopt independent and solo controls").
- Debate or Vote? `src/main.py:72–134` `get_new_message`: decentralized peers, centralized (agent 0 hub), and single-agent self-refinement branch; `src/main.py:183–248` keeps round 0 before debate rounds (READ, lines 72–134 in full, 183–248 sampled). Holds.
- CivilServant (P-GOV-324) role here is assignment-aware inference (REVIEW.md:333); its code was not opened for this item.
- Concord: `docs/GENERATIVE_AGENTS_ANALYSIS.md:265–268` "no runtime implements them"; `:270–303` E1–E5 (E2 includes "communication on/off" among crossed factors); `historical design evidence:16–42` HS-1 hidden-profile pilot, which records group accuracy against a "solo ceiling" baseline from the source article (READ).
- R9: P-GOV-343 row 7 "Independent rounds yield 1 then 0" and row 3 "Initial centralized evaluation now selects 2 against first response 1" (both authors-code-behaviour), row 1 "Fixed responses cannot establish variability". REPORT.md:81 (reviewer only) "343 patch 9 puts a fixed-answer fake model in the authors' main.py" — later withdrawn to a fixture runner (GAPS row 9). P-GOV-324 rows 1–12: R analysis partly run (runs/second5.txt), H3 label unresolved.

Answers
1. Concord has no deliberation experiment runner; E1–E5 are designs. An explicit independent-answer and solo-revision control is not in E1–E5 (E2 has communication on/off), and the HS-1 pilot already shows why a solo baseline matters. The gap exists as stated. Not decided another way.
2. Yes for Debate or Vote?.
3. Mildly supports: R9 exercised round-0 independence and the centralized selection; no real-model variability was shown (row 1).
4. "Medium, measurement risk" is inference (header); fair. Title "Add independent and solo deliberation controls" is fair.
5. **HOLDS.** Weakest link: it is a research-design control with no current Concord consumer; its rank below governance items is appropriate.

### Rank 13 — "Count source events separately from captures" (REVIEW.md:21)

Chain followed
- REVIEW.md:21 cites F-22 §4, F-26 §4, F-29 §2; P-GOV-354, P-GOV-193; map P11.4, P9.13. Detail REVIEW.md:322, :346, :396, :435. F-29.md:44 (§2 row 5, P-GOV-193/354/044).
- OpenClaw data: `comments.csv` has 5,712 rows, 2,856 distinct `id`, every id exactly twice, 470 distinct `post_id`, 66 rows / 33 ids with a `parent_id` (CHECKED, python csv count). `analysis_openclaw.py:71–78` merges comments to posts by post id; `:125–129` crosstab `normalize="columns"` (READ). REVIEW.md:435's figures are exact, and REVIEW.md:435 itself says the duplication "leav[es] the displayed column-normalized shares unchanged".
- P-GOV-193 diffusion: `Exp1_SE.ipynb:295–299` (raw JSON) comments out the RECEIVED count and sets `received_agents_count = spreader + disinterested`; `state.py:5–10` has RECEIVED, NOT_RECEIVED, SPREADER, DISINTERESTED; `Agent.py:91–103` RECEIVED becomes SPREADER or DISINTERESTED on its next step (READ). Holds: pending RECEIVED agents are dropped from "received".
- Concord: `docs/design/RELATIONAL_OBSERVATORY.md:3` "analytical design requirements … do not establish a production pipeline"; `:11` "Every computed relationship must retain the raw permitted evidence and show how it was derived"; `:19` "Each output needs the event/proposition identity, observation context and exposure…"; `:23` persisted matched-event pipeline still required (READ).
- R9: P-GOV-354 row 2 fixed "Dropping dump_date collapses 5712 observations to 2856 unique IDs. Both distributions printed. Diagnostic output only."; check-2026-12-18/REPORT.md:34 confirms "5,712 comment rows with 2,856 distinct ids". P-GOV-193 row 8 "Neutral receipt and author excluded".

Answers
1. Concord specifies event identity and raw-evidence retention but has no pipeline; a capture-versus-event fixture is a reasonable first check. Not decided another way.
2. Yes for both. But the row's "why" ("one reply can appear twice and inflate the evidence base") is weaker for P-GOV-354 than it reads: the published figure is column-normalized and REVIEW.md:435 itself says the shares are unchanged. Raw counts double; any test treating rows as independent would be affected (inference).
3. Supports: R9 and its independent check both recount the duplication.
4. "Low for fixtures, access risk in use" is inference (header); fair. Title "Distinguish source events from observations" is fair.
5. **HOLDS WITH CHANGE.** Change: state that the OpenClaw figure's shares are unaffected; the risk is to raw counts and independence assumptions. Weakest link: the illustrative harm did not occur in the published result.

### Close omission — "contested-hearing fixture with incident-time law, item-level objections and a separate consequence receipt" (REVIEW.md:25)

Chain followed
- REVIEW.md:25 cites P-GOV-367, P-GOV-349, F-08 §§4–5. Detail REVIEW.md:121–122, :386, :392, :431.
- Civil Court `civil_court.py:204–275`: per exhibit, the defendant's reply is checked with `response.startswith('有')`; anything else is logged as "没有异议" (no objection) at `:273–275`; the plaintiff's reply likewise falls to "我没有要回复的" (nothing to reply) at `:268–270` (READ). Holds: a malformed reply becomes "no objection".
- Law in Silico `legal_simulation/core/pollution_history_tracker.py:57–82` deep-copies the laws per turn ("prevents retroactive enforcement") but `self.records[turn_number] = …` overwrites any earlier record for that turn; `legal_simulation/simulation_pollution.py:788–825` adjudicates and immediately moves money on a guilty verdict (READ). Holds.
- Concord: CON-018 area `DECISIONS.md:330` (self-representation, evidence access); `docs/proposals/IMPEACHMENT_APPEALS.md:103–154,173–188` (proposals). I found no general register rule that an offence is judged under the law in force at the incident: grep of DECISIONS.md for retroactiv/incident/in force at finds only `:552` (revocation does not retroactively invalidate admitted work) and `:573` (census not redrawn) (CHECKED). So the incident-time-law part points at an open question, which strengthens the omission.
- R9: P-GOV-367 row 9 fixed "Unrecognized objection wording now stops the case without retry" (R9 treated the prefix fallback as a defect); P-GOV-349 row 10 "Missing pollution history prevented adjudication. Injected the released tracker with a turn record"; check-2026-12-18/REPORT.md:66 (F4) "P-GOV-349 gap 2 … make a guilty verdict raise an error unless its amounts equal a number stored in the law" (a harmful R9 patch — the patched tree is not a reliable reference); REPORT.md:87 (reviewer only) 349 "no lawsuit ever reached" end to end.

Answers
1. Concord has no hearing runtime; due-process rules are decided (DECISIONS.md:330) and appeals are proposals. The incident-time law question looks open in the register (GUESS from grep, not a full read).
2. Yes for both.
3. Mixed: R9 confirms the Civil Court fallback; Law in Silico's verdict path was not reached end to end, and one R9 patch there is harmful (REPORT.md:66), so later evidence adds little.
4. Labelled inference; no effort cell or title given.
5. **HOLDS** as a near-miss. Weakest link: whether incident-time law is truly undecided needs an owner/register check.

### Is the ranking defensible?

- REVIEW.md:23 states the rule (authority/effect/disclosure failures first, then cheap checks, then research controls) and labels it inference. The order follows that rule at the level of project failures.
- It does not weigh what Concord already has. Ranks 1, 3, 5, 6 and 10 restate tests or rules already in Concord's own files (POPULATION_VOTING_BOUNDARIES.md:89 and qa/jon58 fixtures; test/agt-sandbox.test.js:110; OBSERVER_BOUNDARIES.md:65–72; 001_population.sql:35–42; AGREEMENT_LIFECYCLE.md:172). Rank 2 has no Concord carrier at all. If "gap still open in Concord" were weighed, ranks 2 and 3 would drop below 4, 6 (P/K part) and 8 (rule-preview part).
- The list narrows F-29 §2's 14 rows without saying which were dropped and why (e.g. F-29.md:47 row 8 "Record the treatment that actually reached the live entry point"; F-29.md:51 row 12 election quantities; F-29.md:53 row 14).

### Omitted proposal that looks more important than a listed one

- **Reconcile the two "no activation" definitions in the coin study.** REVIEW.md:423 (§7, not ranked) reports it; I confirmed it: `docs/COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md:81` N0 = "no agent initiates a coin primitive or coin-related communication", H1 at `:153` "zero coin primitives and coin-related communications", versus `docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md:193` "Run-level no activation: no legitimate issuance occurred". A run with coin talk but no issuance is N0-false and run-level-true. This is an inconsistency inside Concord's own accepted research design, it affects the primary H1 outcome, and it is cheap to resolve (owner choice of definition). It is more actionable for Concord than rank 13 (whose illustrative harm did not occur, see above) and rank 2 (no Concord carrier).

## B. REVIEW.md sections 2 and 3

### B.1 Section 2 "How this review was made" (REVIEW.md:27–33)

| # | Claim (REVIEW.md line) | Source checked | Result |
|---|---|---|---|
| 1 | Baseline is the local snapshot at Develo d196596 (:29) | R8/inputs/CONCORD-SNAPSHOT.md; recomputed count and checksum (see C.1) | Holds |
| 2 | "Three read-only Codex helpers assisted" (:29) | R8/logs/review.log (17,748 lines): 0 matches for spawn/collab/wait_agent/send_input; 250 `exec` entries, all by the main session as far as shown (CHECKED, grep) | Not supported by the log (may be a log-format limit) |
| 3 | "I reopened the project and Concord evidence used for the ranked items" (:29) | review.log:6433–6557 `nl -ba … | sed -n` on deliberate.py, execution_receipts.py, pb_voting_basic.py, _intent_approval.py, checkpoint_test.py, society.py, reverie.py, runtime.js, concurrent_env.py | Holds |
| 4 | "I also recounted two held datasets as data" (:29) | review.log:13310 (python3 over GOV-354), :15998 (python3 over GOV-331) | Holds; I reproduced both counts (A, ranks 1 and 13) |
| 5 | Ran no project code, Concord code, tests or simulations (:33) | review.log `exec` lines: python3 only with its own inline scripts over data files (sampled) | Holds in what I sampled |
| 6 | Register has authority; reuse follows licence and CON-100 case-by-case rule (:31, :33) | DECISIONS.md:3–17; :1197–1207 ("Outside code is adopted, adapted or rewritten in Python case by case") | Holds |
| 7 | Header: "Written by Codex (gpt-6.2-sol, effort ultra), unchecked when written" (:3) | `git log -- REVIEW.md`: 6da6c56 (original), then cdb3104 (gpt-6.2-sol repair), c33b1f2, 107c12e, c6e23d8, 6393ca0 (gpt-6.3-astra passes); `git diff --stat 6da6c56 6393ca0 -- REVIEW.md` 86 insertions, 86 deletions | Incomplete: five later editing passes by a second model are not recorded in the file; section 2 (first person, "the original read-only review") describes only the first pass. Section 1's 13 rows are unchanged since 6da6c56 except the evidence column (CHECKED, git show) |

### B.2 Section 3 "Concord now" statements (all 28 subsections)

Each subsection's "Concord now" paragraph was checked against the snapshot lines it cites (or the nearest lines). Verdict per subsection:

| § | Main Concord statements | Lines read | Verdict |
|---|---|---|---|
| 3.1 | Pop./bootstrap/journal JS+Py; eligibility, services, admission, sandbox JS only; scheduler and ballot tools research/fixture | `find src` (Py: bootstrap_impeachment.py, impeachment_store.py, registry.py); index.js:1–21; PORT_MAP.csv:1–37 | Holds |
| 3.2 | Art. 0 and Arts 20–21 entrenched; delegated procedure inside jurisdiction; closed policy profile, allow/deny precedence | DECISIONS.md:90, :105; policy-worker.js:9–31 (`default_action === 'deny'`, DenyOverrides) | Holds |
| 3.3 | Owner sets founding count; 8 divisions, 300 ceiling; registry records creation/terminal; R/T/C/P/K | DECISIONS.md:1160, :272; registry.py:216–247; SEALED_CENSUS.md:5–17 | Holds |
| 3.4 | B, U, D; zero D fails; durable order; status helper consumes supplied acceptance; validator checks arithmetic | POPULATION_VOTING_BOUNDARIES.md:57–89; eligibility.js:108–127; validate-fixtures.mjs:55–121 | Holds |
| 3.5 | Census input; House/Senate; College; judges; caretaker limited until certification | SEALED_CENSUS.md:5–19; DECISIONS.md:251, :576–577; historical design evidence:216–222 | Holds |
| 3.6 | Accusation/trial separate; JS service binds close receipts to case, stage, panel; checks proof before conviction handoff | impeachment-service.js:113–141 (receipt.caseId/stage/panelDigest; proof.standard CLEAR_AND_CONVINCING) | Holds |
| 3.7 | Entrenchment, self-rule; scheduler promotion stages, rollback, attributable event | DECISIONS.md:90–105; SCHEDULER_…:226–244 | Holds |
| 3.8 | Due-process requirements decided; bounded verdict handoff; restriction/appeal timing are proposals | DECISIONS.md:330, :379, :1256–1267; TEMPORARY_RESTRICTIONS.md:3 and IMPEACHMENT_APPEALS.md:3 ("reviewed proposal, not adopted policy") | Holds |
| 3.9 | Staffing/committee/grant scopes; development review with final human acceptance; planner consumes office/eligibility data | bootstrap-impeachment.js:140–155; DECISIONS.md:394, :618–624, CON-070 lines near :944–957 ("Human retains … final acceptance") | Holds ("actual contribution history" not located in the lines I read: partly checked) |
| 3.10 | Agreement records; settlement needs evidence; optional coins; hidden one-way observer | ECONOMY_…:145–185; DECISIONS.md:793–812 | Holds |
| 3.11 | Separate bodies; census for allocation; independent publication | DECISIONS.md:251, :671–686 ("An independent Archivist routes/publishes") | Holds |
| 3.12 | The Form owns groups; observatory separates affiliation from observed alignment | DECISIONS.md:1108; RELATIONAL_OBSERVATORY.md:5 | Holds |
| 3.13 | Committee as enduring party across turnover; case panels frozen | AGREEMENT_LIFECYCLE.md:108–110, :172; DECISIONS.md:311–315 | Holds |
| 3.14 | Enduring identity, many sessions; reconstruction rechecks grants; no production agent loop | IDENTITY_…:16–40 ("execution session is a temporary process"), :113–128; docs/GENERATIVE_AGENTS_ANALYSIS.md:265–267 | Holds |
| 3.15 | Immutable identity across keys/sessions/offices | DECISIONS.md:120; IDENTITY_…:16–40 | Holds |
| 3.16 | Journals; memory classes; "design requires fresh authorization from the owning domain when opening a search result" | SEARCH_AND_RECORDS.md:9 says "Indexing must respect source authorization … an index does not grant access to a protected source"; no "owning domain … when opening" text | Partly (finding 9) |
| 3.17 | Reconstruction via checkpoint, replay, fresh lease; Total Recall keeps slot; succession is another identity; death final | IDENTITY_…:32, :36, :69, :106–131; DECISIONS.md:135 | Holds |
| 3.18 | Allocator/checker split; incumbent-first baseline; ranking of continuity/fairness left open | baseline.js:16–34 (incumbent first); harness.js; DECISIONS.md:1241 ("intentionally unranked") | Holds |
| 3.19 | Node/Python local; SQLite; sandbox and collector DBs; hosting/provider/remote collector open | SECURITY_…:33–52; GOVERNANCE_SANDBOX.md:31–66 | Holds |
| 3.20 | Scoped control; separate duties; revocation blocks new admission only; pause on collector outage | DECISIONS.md:701–716 | Holds |
| 3.21 | Dedicated domains, one writer per effect; signed admission and recovery path in sandbox | SECURITY_…:33–52 ("Only the domain Writer Service identity may mutate"); runtime.js:242–309 | Holds |
| 3.22 | Journals; sandbox reconciles and redelivers; records/Archivist designs separate source, audit, publication, delivery | runtime.js:280–309; ARCHIVIST_…:106–114; GOVERNMENT_RECORDS.md:214–220 (outbox tables) | Holds |
| 3.23 | The Form owns discussion; observatory compares responses; connector open | DECISIONS.md:1108; historical design evidence:22–28 | Holds |
| 3.24 | Moving to Python (CON-100); Python ≥3.12, no deps; JS adapter checks YAML digest and signature | DECISIONS.md:1197–1207; pyproject.toml:1–6; agt-adapter.js:83–98 | Holds |
| 3.25 | Typed ballot choices, exact assent, versioned scheduling envelopes; sandbox verifies signed requests; no universal message language | POPULATION_VOTING_BOUNDARIES.md:59–68; DECISIONS.md:731; runtime.js (signature checks) | Holds (COIN_MODEL_E:33–47 is about coin responses, a loose citation) |
| 3.26 | Windows and voting specified; appeal windows proposed; Form owns topics; signals carry no ballot authority | DECISIONS.md:379; IMPEACHMENT_APPEALS.md:17–27 ("Candidate calibration"); replay.json:28–38 | Holds |
| 3.27 | Research plan proposes component studies; Research Library route retired | docs/GENERATIVE_AGENTS_ANALYSIS.md:265–303; DECISIONS.md:1188–1192, :1006 | Holds |
| 3.28 | Bounded scheduler pairs, synthetic queue, Smallville comparison, E1–E5 proposals; hidden-profile is a source extraction | research/jon127/REPORT.md:5–12; docs/GENERATIVE_AGENTS_ANALYSIS.md:270–303; [relational observatory](https://github.com/ptown16801-lang/concord/blob/d1965965e82f10d6b6bb5c8d1423717e381ae028/docs/design/RELATIONAL_OBSERVATORY.md) | Holds |

Result: 28 of 28 "Concord now" paragraphs checked; 27 hold; 1 partly (3.16). 3.9 partly checked.

### B.3 Section 3 project statements (at least 3 per subsection where the subsection has 3)

Checked by me in section A (READ): 3.1 AgentVillage payload hash, Mandrake same-key; 3.3 TerraLingua cap; 3.4 LLM Voting recount, VoteSim fallback, Emergence 8/11→3/3; 3.6 Mandrake, GUARDIAN trade vs essay; 3.7 fishery law; 3.8 Civil Court, Law in Silico; 3.10 GovSim requested vs collected; 3.11 VoteSim; 3.13 committee.py size/chair, parliamentary no-match approve, AgentSociety group delete; 3.17 Concordia double restore, AgentVillage partial rename; 3.18 AgentSociety partial save, TerraLingua timeout window; 3.21 Concordia delivery-time audience; 3.22 TerraLingua `response_complete` default, AgentSociety contiguous cursor; 3.23 Debate or Vote? routes; 3.24 AgentVillage YAML test; 3.25 TerraLingua late callback; 3.26 OpenClaw duplication; 3.28 Debate or Vote?, GOV-193 received count.
Checked by two read-only helpers (haiku), with my own re-reads where they disagreed (marked *): 43 further statements, listed by §: 3.1 (372 test_semi_presidential.py:159–170), 3.2 (Mandrake store.py:182–191 first-match return; 372 hung_parliament.py:72–76), 3.3 (GovSim perturbation_env.py:146–148), 3.5 (VoteSim region.json/pipeline.py:76–79/voting.py:91–129; TerraLingua roles.py:244–271), 3.7 (Concordia actors.py:939–942, automation.py:206–211, polity.py:201–206), 3.9 (373 flat_graph.py:154–158*, hierarchical_graph.py:137–139; AgentVillage bridge :152–155,339–346), 3.10 (AgentVillage _forkicks_grant.py:658–743; GOV-371.md:14*), 3.11 (372 semi_presidential.py:130–142,367–368), 3.12 (340 main.py:110–120*; TerraLingua graph_utils.py:312,417–427), 3.13 (372 paper3 route_jurisdiction.py:158, README.md:2996–2997), 3.14 (Concordia basic.py:81–83,234–237; TerraLingua llm_agent.py:227–276; AI-norms simulation_module.py:175–191), 3.15 (AgentSociety runner.py:111, agent.py:489–492; Concordia generic.py:172–228), 3.16 (Smallville reflect.py:51–55; soul.py rag_memory.py:15,233,270), 3.17 (TerraLingua checkpoint.py:57–65), 3.18 (AgentVillage zzz_autonomy_job.ts:149–150*; Concordia interrupt test :132), 3.19 (Concordia LM __init__.py:84–96; AgentSociety database.py:49–151*; LLM Voting api.py:16–22,68), 3.20 (AgentVillage install_approval.ts:1220–1507; Concordia step_controller.py:123–188), 3.21 (CivilServant civilservant.py:275–287), 3.22 (AgentSociety test_codegen_execution.py:103–105), 3.23 (GPLab config :101, opinion_system :451–452, template :35; Habermas machine.py:108–249), 3.24 (372 test_paper3…:34; AgentSociety uv.lock, ci.yml:87), 3.25 (Mandrake treatment.bspl:2–12), 3.26 (CivilServant R :33 vs `.toptime` file; Concordia pubsub topics.py:132–140), 3.27 (CivilServant assignments R :11,:21, revision log :2–3; GovSim subskills run.py:75–107; Habermas length model :28–60), 3.28 (372 multiseed_comparison.py*).
Result: 65 project statements checked across all 28 subsections (≥3 in every subsection that has ≥3). All hold in substance; 6 have citation or wording slips (findings 10–14).

### B.4 Numbered findings for sections 1–3

1. **MEDIUM — rank 3 restates built behaviour.** REVIEW.md:11 "Reconcile lost replies by operation ID … A lost reply can conceal a committed effect" / title "Reconcile effects before retrying a write". Source: `src/governance/sandbox/runtime.js:248,280–309`; `test/agt-sandbox.test.js:110` "lost outcome delivery after commit recovers without repeating effect"; `docs/design/POPULATION_VOTING_BOUNDARIES.md:74`. Why it matters: an issue filed from this row would duplicate existing work; the open gap is remote/cross-domain writers.
2. **MEDIUM — rank 5 restates Concord's own acceptance obligation.** REVIEW.md:13. Source: `docs/research/coin-experiment/OBSERVER_BOUNDARIES.md:65–72` (R14: "fault injection for unavailable, slow, full, and replaying research sinks; paired load tests…"), `:35`. Why: the proposal adds negative fixtures, not a new requirement.
3. **MEDIUM — rank 10's headline test is acceptance scenario 9.** REVIEW.md:18. Source: `docs/AGREEMENT_LIFECYCLE.md:110`, `:172`. Why: novelty overstated; the useful additions are empty/stale-chair/closed-room cases.
4. **MEDIUM — rank 1 omits that the rule and eligibility fixtures exist.** REVIEW.md:9. Source: `docs/design/POPULATION_VOTING_BOUNDARIES.md:89`; `qa/jon58/fixtures` ids ELIG-* and REPLAY-*; also the 24-option budget ballot (P-GOV-331) differs from Concord's yes/no/abstain ballot (DECISIONS.md:221–236). Why: the real addition is a label-permutation case; the transfer is asserted, not argued.
5. **MEDIUM — rank 6 drops F-03's qualifier.** REVIEW.md:14 vs F-03 §4 row 2 ("beyond the existing simple living-row guard"). Source: `src/population/migrations/001_population.sql:35–42` trigger guards every writer; `tests/population/test_registry.py:163–164`. Why: the ceiling half is already enforced; only P/K remain.
6. **MEDIUM — VoteSim fallback is the paper's stated rule.** REVIEW.md:429 "P-GOV-379's failed-bill fallback defeats its own headline description of the close"; REVIEW.md:10. Source: VoteSim PDF p. 5 "If no bill passes after all rounds, the bill with the most "yes" votes is adopted" (pdftotext line 332–334); only `simulation/deliberate.py:8–9` docstring says otherwise. Why: rank 2 is a "don't import" rule with no Concord carrier; it should not be ranked as a Concord risk at 2.
7. **MEDIUM — provenance of REVIEW.md incomplete.** REVIEW.md:3 and §2 (:27–33). Source: `git log -- rounds/round-8-code-against-concord/REVIEW.md` (6 commits; 86 lines changed after 6da6c56 by gpt-6.2-sol repair and gpt-6.3-astra passes). Why: a reader cannot tell which text the "I reopened the evidence" statement covers.
8. **LOW — "Three read-only Codex helpers" not traceable.** REVIEW.md:29. Source: `logs/review.log` has no helper/spawn entries (grep count 0). Why: unverifiable process claim; may be a log-format limit.
9. **LOW — 3.16 overstates the search design.** REVIEW.md:206 "requires fresh authorization from the owning domain when opening a search result". Source: `docs/design/SEARCH_AND_RECORDS.md:9` "an index does not grant access to a protected source". Why: stronger than the source; CHECKPOINT_NEIGHBORHOOD.md:62 has the revalidation rule for neighborhoods, not search.
10. **LOW — 3.14 timeout citation.** REVIEW.md:189 cites `terralingua/agents/llm_agent.py:219–275` for "worker failure or timeout"; that file has parse fallback only (`:257–276`); timeout/error is at `terralingua/experiment/runner.py:1397–1420` (also cited). Why: wording.
11. **LOW — 3.28 citation.** REVIEW.md:345 cites `experiments/multiseed_comparison.py:135–165,225–253` for the unused hung-parliament switch; that file never mentions it (grep: 0 hits); the evidence is `experiments/hung_parliament.py:52–60`.
12. **LOW — 3.12 extra ranges.** REVIEW.md:166 cites `src/main.py:157–178,297–318`; the dated filter and inner join are at `:110–120` (READ). The other ranges hold group text and result building.
13. **LOW — 3.10 "printed market".** REVIEW.md:145; `in-paper-code/GOV-371.md:7` says "full prompt templates are NOT printed"; `:14` is a table summary returning `target_id`. Substance holds.
14. **LOW — 3.24 "CI matrix covers v2 environments".** REVIEW.md:301; `.github/workflows/ci.yml:87` is a Python-version matrix (3.11–3.13) for package agentsociety2 (helper READ). Wording.
15. **MEDIUM — omitted proposal (see A).** REVIEW.md:423 records the coin "no activation" conflict (`COIN_MODEL_C_THREAT_EMERGENCE_V0.1.md:81,153` vs `MEASUREMENT_PROTOCOL.md:193`) but does not rank it; it is a cheap, Concord-internal fix affecting H1.

## C. The Concord map

### C.1 Snapshot recomputation

- `find . -type f | wc -l` inside `Concord (d196596) / `: **427** (CHECKED). Matches CONCORD-SNAPSHOT.md.
- Recipe `find . -type f | LC_ALL=C sort | xargs -d '\n' sha256sum | sha256sum`: **9d38237fbf1fcf2919dfa6f2bfb6f003b070dbdc5322270b1dee83eb77bdcc2d** (CHECKED). Matches.

### C.2 Mechanical citation check (all ids)

Script `out/vtools/mapcites.py` (mine; reads only) parsed every backticked `file:line` in CONCORD-MAP.md: 103 sub-ids found (P1.1–P12.9, P0.1–P0.10); **628 citations, 628 resolve to an existing snapshot file with the line range inside the file, 0 bad** (CHECKED).

### C.3 Content and state checks

Parts: all 13 (P0–P12) checked. Sub-ids checked for content and state: 75.

| Sub-ids | Lines read | Map says | Result |
|---|---|---|---|
| P1.1, P1.2(no), P1.3, P1.4, P1.6 | DECISIONS.md:272,1160; registry.py:50–52,216–247; 001_population.sql:35–42; registry.js:7–11 | Decided/Built both/Specified/registry built | Correct |
| P2.1, P2.2, P2.3, P2.4, P2.5, P2.6, P2.7 | DECISIONS.md:221–236; POPULATION_…:13–18,57–89; eligibility.js:3–13 (9 event types),108–127; ELIGIBILITY_BOUNDARY_REPAIR.md:3; validate-fixtures.mjs:17–121; 6 case files + manifest | Specified / Built JS / Proposed / Built validator | Correct |
| P3.1, P3.3, P3.4 | DECISIONS.md:251,266,576–577; INSTITUTION_MAP:83–86 (presiding officer "I"); historical design evidence:216–222 | Specified; MISMATCH notice wording | Correct (the "recording/acknowledgment" vs "recorded and acknowledged" difference is real) |
| P4.1, P4.3, P4.4, P4.7, P4.8 | bootstrap-impeachment.js:33–45,49,195–197; approved-v1.md:8–12; spec :71 (Ed25519); impeachment-service.js:113–141 | Core built both; MISMATCH helper clamp; JS service built | Correct (clamp `Math.max(0, …)` at :37; thresholds 2/2/3/3 and 5–8 match) |
| P5.1, P5.2, P5.3 | DECISIONS.md:90,105,1175; SCHEDULER_…:226–244 | Decided/Specified | Correct |
| P6.1, P6.3, P6.5, P6.6, P6.7, P6.8 | DECISIONS.md:330,379,479–482; eligibility.js:159–163; TEMPORARY_RESTRICTIONS.md:3; IMPEACHMENT_APPEALS.md:3,17–27 | Specified/Proposed | Correct |
| P7.1, P7.2, P7.3, P7.4 | bootstrap-impeachment.js:140–152; DECISIONS.md:394,616–624,943–964 (CON-071 "Status: Proposed") | Specified/Decided/Proposed | Correct |
| P8.1, P8.2, P8.4, P8.5, P8.8, P8.10 | DECISIONS.md:731,789–795; AGREEMENT_LIFECYCLE.md:106–114,170–175; ECONOMY_…:145–185; MEASUREMENT_PROTOCOL.md:3; OBSERVER_BOUNDARIES.md:1–80 | Specified/Researched; runtime proof not found | Correct |
| P9.1, P9.2, P9.3, P9.4, P9.5, P9.6, P9.7, P9.8, P9.9, P9.10, P9.11, P9.12, P9.13, P9.14 | registry.py:37–48; impeachment_store.py exists; DECISIONS.md:120,135,394,671–686,716,866,1241; IDENTITY_…:16–40,106–131; SCHEDULER_…:178–206; baseline.js:16–34; audit-regressions.test.js:11; ARCHIVIST_….md:3 ("proposed engineering contract"); runtime.js:269–309; CHECKPOINT_…:54–108 | Built both / Specified / Built harness / Engineering proposed | Correct |
| P10.1, P10.3, P10.4, P10.5, P10.6, P10.8, P10.9 | runtime.js:55–60,125–132,170–309; admission.js:1–40; agt-adapter.js:83–98; policy-worker.js:1–35; SECURITY_…:312–325; DECISIONS.md:696–716 | Built JS / Specified | Correct |
| P11.1, P11.2, P11.3, P11.4 | DECISIONS.md:60 vs :1108 (MISMATCH real), :1188–1192; replay.json:28–38; SEARCH_AND_RECORDS.md:7–12; RELATIONAL_OBSERVATORY.md:3–23 | Decided boundary/MISMATCH/Specified | Correct |
| P12.1, P12.3, P12.6, P12.7 | research/jon127/comparison.mjs:1–4, REPORT.md:5–12; docs/research/synthetic-queue/simulate.py:9–12; docs/GENERATIVE_AGENTS_ANALYSIS.md:265–303; [relational observatory](https://github.com/ptown16801-lang/concord/blob/d1965965e82f10d6b6bb5c8d1423717e381ae028/docs/design/RELATIONAL_OBSERVATORY.md) | Research code built / Proposed / Researched | Correct |
| P0.1, P0.4, P0.5, P0.6, P0.8, P0.10 | pyproject.toml; PORT_MAP.csv (86 lines); branch-name.yml:15–20; README.md:7 and src/README.md:3 ("no runtime source") vs src/ present (MISMATCH real); approved-v1.md:279; DECISIONS.md:923,1006,1214 | Built/MISMATCH/Superseded | Correct |
| Sections A–D | D.md:48 D-16 "specified, not built" vs bootstrap-impeachment.js:33–45 built; C.md:57 C-23 "built (both)" vs PORT_MAP.csv "not yet ported (needs the impeachment service)" | Map records both as MISMATCH | Correct |

Most-used map ids in sheets and facet reports (CHECKED, `grep -oE 'P[0-9]+\.[0-9]+'` over projects/*.md and facets/*.md; ranges like P9.3–P9.5 count once): P12.6 (1321), P11.4 (796), P9.4 (408), P9.3 (356), P11.2 (318), P2.2 (296), P9.6 (280), P10.8 (258), P8.1 (250), P11.1 (238), P10.1 (196), P4.8 (192), P9.2 (189), P3.1 (187), P2.7 (182), P7.1 (180), P9.13 (165), P7.2 (163), P9.10 (161), P9.11 (148). All 20 are among the 75 I checked.

Map findings: none of severity MEDIUM or above. The state labels I checked match the snapshot, the declared MISMATCH rows are real, and every citation resolves. One observation (LOW): the map header (CONCORD-MAP.md:3, A.md:3) still says "Unchecked at merge"/"unchecked"; whether later passes edited the map was not checked by me.

## Coverage

- Ranked list: 13 of 13 items and the close omission followed through facet row → project code → Concord files → R9 ledger/RESULT/REPORT/FIX-CHECK. Project code READ for every item except: TerraLingua roles (rank 10) and AgentVillage _forkicks_grant (rank 11), which a helper checked under B.3 (both hold). CivilServant code for rank 12 not opened for that item (helper checked other CivilServant lines).
- Facet reports: F-29 §2 (all 14 rows' first four columns, rows 1–7 and 9 in full), §3 (rows cited by ranks 2, 5, 13); F-04 §§4, 8 (P-GOV-331/366 lines); F-11 §4 rows; F-03 §4 row 2; F-18 §4 row 2. Others not read in full.
- Project sheets (R8/projects/): first rows of six sections behind ranked items read (P-GOV-331.md:39–45 §3.4, P-GOV-379.md:83 §3.11, P-GOV-357.md:30 §3.3, P-GOV-381.md:166 §3.24, P-GOV-372.md:98 §3.13, P-GOV-337.md:124 §3.18). They match the facet rows; P-GOV-357.md:30 itself cites the ceiling trigger `001_population.sql:35–42` ("Shared ceiling of 300 built"), which supports finding 5. Other sheet sections not read; for the rest of the chain I went from facet rows to code.
- R9: GAPS.tsv rows for 193, 270, 329, 330, 331, 333, 337, 343, 344, 349, 354, 357, 366, 367, 372, 375, 379, 381, 324; RESULT.md for 330, 331 (and grep of 366, 379); units/ gap reports for 331 and 379 (sampled); check-2026-12-18/REPORT.md and FIX-CHECK.md searched for every named unit and read in part (REPORT.md:1–40).
- REVIEW.md: read in full (446 lines). §2: 7 claims checked. §3: 28/28 "Concord now" paragraphs; 65 project statements (my own ≈22, helpers 43 with 6 re-read by me). §§4–8: only claims used by section A (REVIEW.md:356–368 sampled, :420–437 sampled).
- Map: all 103 sub-id citations resolved mechanically (628/628); 75 sub-ids checked for content and state across all 13 parts; A–D: D-16, C-23, A-65, A-66, D-53, D-55, C-22 rows read.
- Searches: names-only `find -name GOV-375.md` from the research root once (excluded venv/.venv/node_modules; did not exclude pip-cache/model-cache/wheels: names only, no content read). All other greps were on named files or named folders (concord-map/, facets/, projects/, snapshot src/test/tests/docs, phase3-loop/P-GOV-330 and P-GOV-381 runs/*.log top level only).
- Not opened: R8/checks, repair, repair-check, repair-facets, fix-2026-12-17, rounds/HANDOFF-*.md (HANDOFF line 11 appears only as quoted inside REPORT.md:3).
- Tools: two read-only haiku Explore helpers (B.3); their 43 results were checked against the files where they disagreed with the claim (6 re-reads); they reported no edits.
