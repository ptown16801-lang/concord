# Round 9 phase 2, first group: offline experiments, 2026-12-18

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Led by Codex (gpt-6.3-astra, effort medium).

Helpers, all using gpt-6.3-astra, effort medium:

- **votes** — P-GOV-379 and P-GOV-326.
- **rules** — P-GOV-339 and P-GOV-344.
- **java** — P-GOV-044.

The lead handled P-GOV-353, P-GOV-362 and P-GOV-365, reviewed all eight patches and reran all eight harnesses against both versions using the same model.

## Result

**All eight experiments ran.** All 16 verification runs matched their saved outputs, including the original seed's expected failure. All 18 original source files matched their source checksums.

The paper-match and restoration judgments below are interpretations of the isolated tests (inference).

| # | Unit | Ran? | Original matches paper? | Patch restores it? | What the patch changed | Folder |
|---|---|---|---|---|---|---|
| 1 | P-GOV-353 | Yes | Partly | Partly | Explicit empty-input rejection | 353 |
| 2 | P-GOV-379 | Yes | Partly | Partly | Outright seat rule, repeated candidates, supplied seat counts passed through | 379 |
| 3 | P-GOV-339 | Yes | Partly | Tested threshold | Strengthened majority cutoff | 339 |
| 4 | P-GOV-344 | Yes | Partly | Yes, tested rule | Count trades against proposal date | 344 |
| 5 | P-GOV-326 | Yes | Partly | Partial | Ballot validation, ordering and dispatch | 326 |
| 6 | P-GOV-044 | Yes | Partly | Tested mechanics | Energy costs, activation and group allocation | 044 |
| 7 | P-GOV-362 | Yes | Partly | Tested threshold | Probability routing and invalid-output rejection | 362 |
| 8 | P-GOV-365 | Yes | No, standalone | Yes | Import missing decorator | 365 |

Each folder contains the original and patched copies, source manifest, patch, hand calculations, harness, input checksums, execution logs and detailed results.

## Per experiment

### 1. P-GOV-353 — Stability score

| Input | Expected | Original | Patched |
|---|---:|---:|---:|
| Perfect production, six survivors | 0.80 | 0.80 | 0.80 |
| Perfect production, three survivors | 0.65 | 0.65 | 0.65 |
| One completed project, six survivors | 0.55 | 0.55 | 0.55 |
| Five conflicts, otherwise perfect | 0.70 | 0.70 | 0.70 |
| Ten or fifteen conflicts, otherwise perfect | 0.60 | 0.60 | 0.60 |
| No production or survivors, ten conflicts | 0 | −0.20 | −0.20 |
| Empty batch | Explicit rejection | ZeroDivisionError | ValueError |

The patch changed only empty-input handling.

**New finding (inference).** Equation 1 in §3.3.1 requires a non-negative score. The printed Appendix D.2 function omits that floor. Both versions therefore disagree with the main equation on the negative-score case. The approved repair left this discrepancy intact.

Detailed results

### 2. P-GOV-379 — Electoral allocation

| Input | Expected | Original | Patched |
|---|---|---|---|
| Outright 2–1 victory, four-seat district | A gets 1 | A gets 4 | A gets 1 with paper option |
| Runoff following 4–3–2 | B gets 4 | B gets 4 | B gets 4 |
| Ranked elimination with exhausted C ballot | A wins 3–2 | A wins 3–2 | A wins 3–2 |
| Transferable vote, four AB and one BA | One each | One each | One each |
| Four A-only ballots, two seats | A gets 2 under repeated candidates | A gets 1 | A gets 2 |
| Four blank transferable ballots | Zero, exhaustion recorded | Zero, silent | Zero, warning |
| Eight district populations | 65 stated seats | 74 | Returns supplied 65 unchanged. Interpolation still gives 74 |

(inference) The outright allocation and transferable-vote underfill discrepancies are confirmed. Repeated candidates are a reconstruction choice. The released regions/region.json already stores 65 seats. patch.diff:15–16 passes through those values. It leaves the interpolation discrepancy unresolved.

Detailed results

### 3. P-GOV-339 — Voting thresholds and aggregation

| Input | Expected | Original | Patched |
|---|---|---|---|
| Weighted score 5, veto party 6 | Pass both | Pass both | Pass both |
| Weighted score 6, veto party 5 | Veto fails | Fails | Fails |
| Strengthened vote at 20/3 | Fail | Pass | Fail |
| Strengthened vote at 6.668 | Fail | Pass | Fail |
| Strengthened vote at 6.67 | Pass | Pass | Pass |
| Minimum of 8 and 4 | 4 | 4 | 4 |
| Utilitarian sum of 8 and 4 | 12 | 6 | 6 |

The threshold patch changed two decisions. Weighted scores, simple majority and joint veto decisions remained unchanged.

(inference) The patch implements the printed 6.67 formula. The prose permits a different interpretation. Both versions also calculate a mean where the printed utilitarian formula gives a sum. The mean fits the reported scoring scale, leaving the intended normalization unresolved.

Detailed results

### 4. P-GOV-344 — Daily trading governance

The synthetic proposal bought one unit of X for $10.

| Prior history | Expected warning | Original | Patched |
|---|---|---|---|
| Empty | No | No | No |
| 49 X today | No | No | No |
| 50 X today | Yes | Yes | Yes |
| 50 X yesterday | No | Yes | No |
| 50 X yesterday and 49 today | No | No | No |
| 50 Y today | No | No | No |

(inference) The original incorrectly carries yesterday's trading count into today's first proposal. Passing the current date removes that false warning. No other tested outcome changed. Callers must supply the new date argument.

Detailed results

### 5. P-GOV-326 — Prepared ballots

| Input | Expected | Original | Patched |
|---|---|---|---|
| Plurality, ABC twice, BCA, CBA | 2,1,1 | 2,1,1 | 2,1,1 |
| Borda, same ballots | 4,5,3 | 4,5,3 | 4,5,3 |
| Single dictator ballot BCA | BCA | BCA | BCA |
| Missing preference followed by ABC | Exclude incomplete profile | KeyError | Counts ABC alone as 1,0,0. Misses default exclusion |
| Incomplete dictator ballot AC | No result | IndexError | None |
| Single choice B | B first | KeyError | B first |
| Labels CAB, scores 9,1,3 | C wins | A wins | C wins |
| Short, long or out-of-range score vectors | Reject | Error, truncation or zero tie | Reject |
| Short vector followed by valid 2,8,1 | Exclude incomplete profile by default | IndexError | Counts valid vector only. B wins under the partial-range exception only |

(inference) The revised expectations in expected.md:13–15 supersede the two mixed-profile rows. The tally has no voter roster. Sorting alternatives in place changes a valid election winner. Preserving their order restores the expected result. The explicit rejection policy and single-choice interface are reconstruction conventions. Complete-ranking controls were unchanged.

Detailed results

### 6. P-GOV-044 — Energy, activation and groups

Both Java builds succeeded, with three constructor warnings each and additional deprecated and unchecked API notes.

| Input | Expected | Original | Patched |
|---|---|---|---|
| Attacker and target, 40 energy, cost 4 | 36 each | 39 each | 36 each |
| Movement, cost 1 | 39 | 39 | 39 |
| Free action | 40 | 39 | 40 |
| Energy 3, cost 4 | Zero, flagged for removal | 2, alive | Zero, flagged |
| 50 agents and 25 food objects | 50 agent activations | 58 agents, 17 foods | 50 agents, zero foods |
| One agent and 25 food objects | 50 agent activations | 1 agent, 25 foods | 50 agents, zero foods |
| Random group allocation | Ten groups of five | Groups of 1–8 | Ten groups of five |
| Systematic allocation | Ten homogeneous groups of five | As expected | As expected |

(inference) All three targeted discrepancies are confirmed. The patch restores the tested mechanics. Random allocation also changes the random sequence and counter state, which could affect subsequent placements.

Detailed results

### 7. P-GOV-362 — Focused versus exhaustive routing

A synthetic client supplied fixed replies.

| Reply | Expected | Original | Patched |
|---|---|---|---|
| 0.49 | Focused | Focused | Focused |
| 0.50 | Exhaustive | Focused | Exhaustive |
| 0.51 | Exhaustive | Focused | Exhaustive |
| FOCUSED | Focused | Focused | Focused |
| EXHAUSTIVE | Exhaustive | Exhaustive | Exhaustive |
| NOT EXHAUSTIVE | Reject | Exhaustive | Reject |
| `?`, `nan`, `1.2`, `-0.1` | Reject | Focused | Reject |

(inference) The original substring decision cannot implement the paper's probability threshold. The reconstruction restores the numerical boundary while preserving exact word replies. Invalid-output rejection is a reconstruction policy. Classifier calibration remains unverified.

Detailed results

### 8. P-GOV-365 — Blank constitution seed

| Input | Expected | Original | Patched |
|---|---|---|---|
| Load seed and call `get_constitution_rules()` | Empty list | NameError, exit 1 | `[]`, exit 0 |

(inference) The missing decorator import prevents standalone execution. Adding `from dataclasses import dataclass` restores the blank seed without changing any rule-generation logic.

Detailed results

## What this says about the phase 1 findings

**Confirmed (inference)**

- P-GOV-353 divides by zero on an empty batch.
- P-GOV-379 differs on outright allocation, transferable-vote seat completion and the population interpolation fallback.
- P-GOV-339 accepts strengthened votes below the printed cutoff.
- P-GOV-344 counts trades against the wrong day.
- P-GOV-326 mishandles missing ballots, score-vector lengths, alternative ordering and single-choice dispatch.
- P-GOV-044 deducts incorrect energy, activates food objects and produces unequal random groups.
- P-GOV-362 uses keyword routing instead of the stated probability threshold.
- P-GOV-365 lacks the import required for standalone execution.

**Contradicted or qualified (inference)**

No targeted phase 1 discrepancy was directly contradicted. Several repairs require conventions that the papers do not uniquely establish, particularly transferable-vote successor candidates, invalid-ballot handling and numerical routing calibration.

**Additional findings (inference)**

- P-GOV-353 can return negative welfare despite the paper's explicit zero floor.
- P-GOV-339 returns a utilitarian mean where the printed formula specifies a sum.

**Still open (inference)**

The intended district interpolation, transferable-vote successor rules, aggregation normalization and original classifier calibration remain unresolved. The trading warning's downstream enforcement and the Java changes' effects over complete runs also remain open.

## Proposed next step

(inference) Review these eight reconstructions before approving further experiments. Prioritize three decisions:

1. Whether P-GOV-353 should enforce the paper's zero floor and at what aggregation stage.
2. Whether P-GOV-379 should use the recorded district map and the proposed repeated-candidate convention.
3. Whether P-GOV-339 should follow the printed sum or the reported scoring scale.

These questions can be examined using the existing local material before considering dependency downloads or model access.

## What I did not check

- Full simulations, notebooks, servers, project test suites or published numerical outcomes.
- Real model behavior, calibration, external services or historical execution environments.
- General correctness across all possible ballots, group sizes, execution orders or malformed inputs.
- Remaining phase 1 gaps outside the eight approved experiments.
- Integration of reconstructed functions into their parent projects.

No downloads, installations, network access or real model calls were made. Published sources were preserved. The experiment files remain local and uncommitted for the owner's Claude session to review.

**These are isolated unit-test results. No paper's experimental results have been reproduced.**
