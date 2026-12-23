# Round 8 fix-and-check, second pass, 2026-12-17

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. This stage precedes the later comparison and its review.

Done by Codex, starting at research commit `c33b1f2`. The requested model designation and reasoning effort could not be independently verified.

## Result

**NOT FINISHED.** All 81 documents passed structural checks, but exhaustive factual verification and a subsequent error-free semantic pass remain incomplete.

The working tree contains 83 changed lines across 41 documents. All changes remain uncommitted.

## Passes

| Pass | Coverage | Result | Helpers |
|---|---|---|---:|
| Initial verification | 81 documents, inherited edits, source inventories and selected factual comparisons | Additional errors identified and corrected | 3 |
| Follow-up verification | 12,057 nonblank lines, 22,528 citation occurrences across 6,068 lines | Citation ranges and map references passed. Semantic verification incomplete | 3 |

Additional checks completed:

- Recomputed all 50 registered project checksums.
- Reproduced the Concord snapshot checksum.
- Reproduced all 640 verdicts and 1,122 Concord-part assignments.
- Recomputed the voting discrepancies, rank correlations and duplicated-comment counts.
- `git diff --check` passed.

The initial inventory contained 33 changed documents. Three additional GEDI edits appeared during the run. I verified those edits against the source.

## Changes

Paths below use `R` for `rounds/round-8-code-against-concord/`. Project evidence is relative to the corresponding `PROJECTS.csv` code path. Concord evidence is relative to `Concord (d196596) / `.

The exact before-and-after text for all 83 changed lines is in delta-second.tsv.

Related occurrences of the same correction are grouped below.

| id | file and section | was | now | evidence (path:line) | severity |
|---|---|---|---|---|---|
| FY-01 | P-GOV-337:8 | Entire release Apache 2.0 | Commercial directory requires separate authorization | `README.md:193–195`, `packages/agentsociety/agentsociety/commercial/README.md:3–5` | Material |
| FY-02 | F-01:112, F-03:123, F-09:122, F-13:95, F-14:113, F-16:117, F-17:107, F-18:97, F-19:111, F-20:107, F-22:117, F-25:106, F-29:152, REVIEW:362,368 | Project-wide licence descriptions | Restricted descriptions to cited components | GOV-337 `README.md:195`, GOV-330 and GOV-357 `LICENSE:1–5` | Material |
| FY-03 | P-GOV-332:159 | Templates described as executing information transfers | Templates contain fields for those transfers | `GOV-332.md:36–53,59–82,88–97` | Material |
| FY-04 | P-GOV-325:184 | Opinions and candidate slots both mapped back during aggregation | Opinions and critiques shuffled for generation, candidate rankings mapped back | `habermas_machine/machine.py:104–156` | Material |
| FY-05 | P-GOV-331:171 | Explanations and approval IDs always share one reply | Two-step path collects a separate explanation | `scripts/pb_voting_basic.py:203–233,279–318` | Material |
| FY-06 | P-GOV-352:187 | Fixed economic incentives | Specified costs with possible profit penalties | `GOV-352.md:18,100–109` | Material |
| FY-07 | P-GOV-357:179 | Pagination limit checked after loading history | Limit checked beforehand, supplied IDs checked on nonempty results | `terralingua/server/graph_history.py:24–67` | Material |
| FY-08 | P-GOV-363:162 | Manager introduction always includes agenda | Agenda requires both agenda text and leader persona | `simulation/persona/cognition/converse.py:74–109,135–159` | Material |
| FY-09 | P-GOV-379:160 | Incorrect drafting sequence and unconditional constituency information | Coalition drafting, conditional redrafting, failed-vote fallback and district-specific excerpts | `simulation/deliberate.py:754–783,829–881,1174–1198,1393–1462` | Material |
| FY-10 | P-GOV-379:166 | Incomplete evidence for dependencies and tally dispatch | Cites actual imports and dispatch | `simulation/main.py:8–30`, `simulation/pipeline.py:22–37`, `simulation/voting.py:913–956` | Material |
| FY-11 | P-GOV-379:178 | Forced comparison described without admission conditions or fallback | Requires matching rankings, bills and persona. Invalid answers can default to A | `simulation/mode_compare.py:164–181,306–360` | Material |
| FY-12 | P-GOV-361:91 | Missing execution evidence | Added contract execution and abort logic | `GOV-361.md:300–345,1022–1077,2016–2077` | Material |
| FY-13 | P-GOV-381:164 | Simocracy instructions presented as implemented lookup behavior | Identified as instructions | `skills/simocracy/SKILL.md:8–19,42–67` | Material |
| FY-14 | P-GOV-381:125 | Path and byte hashes | File paths and content hashes | `plugins/av-events/_backup.py:365–386` | Material |
| FY-15 | P-GOV-381:75 | Adapter opens rooms and sends invitations | Adapter requests rooms and forwards invitee lists | `plugins/village-bridge/__init__.py:152–202,333–385,1247,1411–1421` | Material |
| FY-16 | P-GOV-354:226 | Multiple replies attributed to every represented thread | 428 of 470 threads have multiple replies | `comments.csv:1–14511`, `posts.csv:1–537310` | Material |
| FY-17 | P-GOV-371:113,215,216 | Agents receive private payoffs | Agents receive private values or costs | `ARXIV-2608.04020.html:213,383` | Material |
| FY-18 | P-GOV-371:193 | Outcomes may be explicitly unavailable | Non-reproducibility requires a missing-input reason | `docs/ECONOMY_MARKETPLACE_CONTRACT.md:204` | Material |
| FY-19 | P-GOV-044:37 | Ambiguous no-replacement statement | Dead agents are not replaced during a run | `extracted/NormSim.java:90–107,181–195`, `extracted/SimEnvironment.java:516–552` | Minor |
| FY-20 | P-GOV-324:185 | Separate random allocation streams | Separate allocation lists following one seed | `08.13.2016.generate-random-assignments-sticky_experiment_1.R:4–25` | Minor |
| FY-21 | P-GOV-326:32 | Unreachable branch without qualification | Unreachable with a nonempty input profile | `gedi.py:61–80,93–113` | Minor |
| FY-22 | P-GOV-326:45,203,226 | Ambiguous minimax sign and undefeated-option descriptions | Zero diagonal floors incoming maximum and caps negated tally | `gedi.py:250–279` | Minor |
| FY-23 | P-GOV-326:46 | Dictionary entries described as enforcing voter identity | Tally lacks a voter-key check | `gedi.py:24–46,74–80` | Minor |
| FY-24 | P-GOV-326:223 | Unqualified short-vector and ignored-value statements | Distinguished in-scale vectors and tally behavior | `gedi.py:24–46,162–173` | Minor |
| FY-25 | P-GOV-331:183, F-27:32 | Small samples cited for full-cohort diversity | Complete temperature-zero exports cited | `outcome/llama_temp/temp0/votes.json:1–2342`, `outcome/gpt_temp/temp0/votes.json:1–2342` | Minor |
| FY-26 | P-GOV-331:224, F-01:95, F-05:111 | Partial evidence for recounts and rank changes | Full individual exports and applicable baselines cited | `outcome/gpt_vote/votes_reversed_id.json:1–2342`, `outcome/llama_vote/votes_llama70bq8_reversed_id_1.json:1–2342` | Minor |
| FY-27 | F-01:33,95 | Function body cited without declaration | Added function declaration | `scripts/pb_voting_basic.py:179,228–245` | Minor |
| FY-28 | P-GOV-332:147 | Template interpolation and incomplete version-check citation | Template fields and actual record comparison | `GOV-332.md:30–41,59–63,103–114`, `src/governance/sandbox/runtime.js:250–251` | Minor |
| FY-29 | P-GOV-340:142, P-GOV-344:25,143 | Incomplete authorization and durable approval citations | Included signature, nonce and pending-operation insertion where applicable | `src/governance/sandbox/runtime.js:176–194,207–309` | Minor |
| FY-30 | P-GOV-357:124 | Semaphore scope and timeout behavior oversimplified | Remote/human bypass, queue time and full-window wait explained | `terralingua/experiment/runner.py:1344–1421,2161–2166` | Minor |
| FY-31 | P-GOV-358:196 | Two optional probes | Optional two-step reasoning and three-question probe | `GOV-358.md:8,46–49` | Minor |
| FY-32 | P-GOV-361:109 | Monitor classes | Monitor agent types | `GOV-361.md:35–40` | Minor |
| FY-33 | P-GOV-363:203 | Incomplete agenda and fixture evidence | Added candidate presentation and validation ranges | `simulation/persona/cognition/act_prompts.py:163–199`, `qa/jon58/validate-fixtures.mjs:58–76` | Minor |
| FY-34 | P-GOV-371:38, F-02:62 | One trade per period | At most one trade per period. Corrected register citation | `GOV-371.md:21`, `DECISIONS.md:1021` | Minor |
| FY-35 | P-GOV-371:180,231 | Reasoning type asserted and PASS fields described as unspecified | Removed unsupported type and distinguished keys from required values | `GOV-371.md:7–23` | Minor |
| FY-36 | P-GOV-371:199,217 | Fixed payoffs and incomplete Gemini evidence | Fixed payoff schedule and direct efficiency evidence | `ARXIV-2608.04020.html:213–225,258` | Minor |
| FY-37 | CONCORD-MAP:23, P-GOV-357:21 | Ceiling-trigger comment cited alone | Included enforcing SQL | `src/population/migrations/001_population.sql:35–42` | Minor |
| FY-38 | CONCORD-MAP:26,172, F-15:7 | Registry calls cited for immutable storage | Added both languages’ SQL enforcement | `src/population/migrations/001_population.sql:25–32,44–57`, `src/concord/population/migrations/001_population.sql:25–32,44–57` | Minor |
| FY-39 | CONCORD-MAP:101 | Fixture function declaration alone | Included provenance enforcement | `test/scheduler/fixtures.js:44–49` | Minor |
| FY-40 | CONCORD-MAP:265,391, P-GOV-330:26, F-14:14 | First export line only | Complete governance export list | `src/governance/index.js:1–21` | Minor |
| FY-41 | CONCORD-MAP:389 | Partial population export citation | Complete Python exports | `src/concord/population/__init__.py:3–9` | Minor |
| FY-42 | CONCORD-MAP:390 | Unqualified Unicode and NUL restrictions | Required-string scope and expanded validation evidence | `src/concord/population/registry.py:88–108,128–155,190–225,339–379`, `src/concord/validation.py:71–84,92–102` | Minor |
| FY-43 | CONCORD-MAP:393,414 | Draw hash declaration alone | Complete ranking and selection calculation | `src/concord/governance/bootstrap_impeachment.py:909–924` | Minor |
| FY-44 | F-03:38 | One roster cited for three | All three 20-person roster files cited | GOV-338 `sim_storage/{invest_seed,pd_game_seed,sign_seed}/step_0/reverie/meta.json:2–24` | Minor |
| FY-45 | F-06:25, F-15:29, F-26:119 | Ambiguous companion-extract paths | Explicit sibling extract paths | `../in-paper-code/GOV-327.md:65–74,125–146` | Minor |
| FY-46 | F-16:117 | Evidence relationship definition omitted | Added defining line | `docs/design/CHECKPOINT_NEIGHBORHOOD.md:47` | Minor |
| FY-47 | F-24:54, P-GOV-357:161 | JavaScript import alone demonstrated browser operation | Included browser document access | `terralingua/server/static/js/graph_replay.js:1–9` | Minor |
| FY-48 | F-29:190 | Client displays confirmation | Client attempts confirmation and catches failures | `plugins/av-vote/__init__.py:105,253–258,316–320,367–384` | Minor |

## Found but not fixed

- Three GEDI edits and additional scratch files appeared during this run. Their origin was not independently established. The three changed claims were checked and retained.
- Historical drafting and checking claims cannot all be established from the available source files.
- The previous audit’s findings concerning protected briefs, frozen facet inputs and historical records remain outside the permitted edit scope.
- Register comparison initially flagged GOV-337 and GOV-366 because their multiple identifiers use different separators between records. The identifiers themselves agree. GOV-044’s register version is `normsim.jar 2002`; its sheet correctly reports no Git commit.
- No further confirmed factual error was deliberately left uncorrected. This does not establish that the remaining documents are error-free.

## What I did not check

**8,282 nonblank lines across all 81 documents remain without complete semantic clearance**, including unchanged portions of corrected lines.

The exact outstanding file-and-line list is outstanding-second.txt. The line-level record is coverage-second.tsv.

| Coverage classification | Lines |
|---|---:|
| Formatting checked | 3,775 |
| Changed assertions checked, remaining assertions unresolved | 83 |
| Full factual meaning unresolved | 8,199 |
| **Total** | **12,057** |

Remaining work includes exhaustive two-ended source verification, negative-claim searches, licence interpretations, transfer recommendations, rankings and a fresh error-free semantic pass.

No project code, Concord code or simulation was run. No archive was extracted. No network, browser, external connector or Claude consultation was used. No changes were staged, committed or pushed.
