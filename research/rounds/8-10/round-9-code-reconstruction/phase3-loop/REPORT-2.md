# Round 9 phase 3: code loop, second run

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**Correction, 2026-12-18.** Fixed counts use this order — authors-code-behaviour, authors-code-unverified, authors-test-edit, reconstruction, harness. Only the first category has a discriminating behaviour check on released code. A check can cover just one branch. The same Codex model wrote and reran the work.

Run descriptions and suite results describe the historical run, including variants since withdrawn. Counts give the current disposition of the rows known at this stage. See GAPS.tsv and verification.

This cohort has 267 fixed (121 / 77 / 13 / 28 / 28).

Led by Codex (gpt-6.3-astra, effort medium).

Three helpers inherited the lead model and effort.

- **A** handled 11 simulation, voting and agent-framework units.
- **B** handled 11 deliberation, governance and legal simulation units.
- **C** handled 10 institutional, electoral and agent-framework units.
- **Lead** handled the remaining 18 units, including all 15 printed-code reconstructions, extended several helper implementations, reviewed the reports and reran all 50 unit scripts.

## Result

**All 50 units have a reduced workflow attempt recorded.**

| Outcome | Count |
|---|---:|
| Completed reduced workflows | 26 |
| Partial runs or printed-code reconstructions | 21 |
| Could not complete an application run | 3 |
| Previously blocked gaps cleared | 15 |
| New gaps identified | 79 |
| Total gaps fixed | 267 (121 / 77 / 13 / 28 / 28) |
| Not a defect | 28 |
| Still blocked | 137 |
| Total gaps assessed | 432 |

Of the original 128 blocked gaps, 13 are now fixed (0 / 6 / 1 / 0 / 6), two are classified as not a defect, and 113 remain blocked. Another 14 earlier findings now count as blocked. Ten second-run discoveries are blocked.

The following records contain the complete evidence.

- STATUS.tsv — current state of every unit.
- GAPS.tsv — the current ledger including later findings, evidence and patch references.
- REASSESSMENT.tsv — individual reassessment of all 128 previous blockers.
- EVIDENCE-2.md — entry points, substitutions, released tests and same-model rerun logs.
- PACKAGES.md — per-unit installed packages and versions.
- dependency notes — outstanding inputs, permissions and decisions.

**Model behavior was simulated throughout, except for local MiniLM embedding inference in P-GOV-355 and P-GOV-373.** No hosted model calls were made. These results establish software behavior within the tested configurations. They do not establish replication of the papers’ empirical findings.

### Unit results

Unit numbers below refer to P-GOV units. Each links to its individual report. “Partial” includes reconstructed programs where the publication supplied fragments without a complete application.

| Unit | Starts? | Mechanisms run | Fixed | Not a defect | Blocked | Needs from owner or authors | Fixed by kind |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| 044 | Reduced | NormSim, all 16 conditions | 10 | 1 | 0 | — | 6 / 3 / 0 / 0 / 1 |
| 193 | Reduced | SE and TOL notebooks, CSV output | 14 | 0 | 4 | Historical corpus and equations | 5 / 9 / 0 / 0 / 0 |
| 196 | Reduced | Two-day worker simulation | 4 | 0 | 5 | Historical assignments and model | 4 / 0 / 0 / 0 / 0 |
| 200 | Reduced | Bias and population convergence | 5 | 1 | 0 | — | 5 / 0 / 0 / 0 / 0 |
| 202 | Reduced | Transitions, magnetization, splitting | 7 | 0 | 0 | — | 6 / 1 / 0 / 0 / 0 |
| 203 | Reduced | Schedule lookup and seed fixtures only | 12 | 1 | 5 | External sample and other prerequisites unavailable | 7 / 4 / 0 / 0 / 1 |
| 270 | Reduced | Three local processes, five complaints | 13 | 0 | 0 | — | 7 / 2 / 3 / 0 / 1 |
| 324 | Partial | R preparation, four subgroup fits and two preregistered estimates (runs/adjusted.txt). No H1, randomization inference or figures. | 8 | 0 | 4 | Historical linkage and moderation records | 2 / 4 / 0 / 0 / 2 |
| 325 | Reduced | Mediation, ranking, survey preprocessing | 8 | 2 | 1 | Provider semantics | 3 / 2 / 2 / 0 / 1 |
| 326 | Reduced | GEDI consultation, five MMLU questions | 4 | 0 | 0 | — | 3 / 0 / 0 / 0 / 1 |
| 327 | Reduced | MALLM baseline and majority discussion | 5 | 0 | 2 | Exact revision and study data | 2 / 0 / 0 / 0 / 3 |
| 329 | Reduced | Reverie three-person tick and persistence | 10 | 0 | 1 | Retired model services | 4 / 5 / 0 / 0 / 1 |
| 330 | Reduced | Daisyworld, two ticks and reports | 2 | 2 | 0 | — | 1 / 1 / 0 / 0 / 0 |
| 331 | Reduced | 20 voting conditions | 8 | 0 | 0 | — | 3 / 4 / 0 / 0 / 1 |
| 332 | Partial | Negotiation, retrieval and critique | 3 | 0 | 1 | Manifestos and annotations | 0 / 0 / 0 / 3 / 0 |
| 333 | Reduced | Five agents, two fishing rounds | 6 | 2 | 2 | Reference labels and test fixture | 3 / 1 / 1 / 0 / 1 |
| 334 | Partial | Debates and reflection schedules | 1 | 0 | 3 | Profiles and expert judgments | 0 / 0 / 0 / 1 / 0 |
| 335 | Partial | 24 constant-input loop passes. Local amendment prompts and scripted ballots. No Minecraft or ablation estimate. | 1 | 0 | 4 | Minecraft environment and study configuration | 0 / 0 / 0 / 1 / 0 |
| 337 | No | Intervention and disaster input validation | 8 | 0 | 3 | Maps, population and intervention policy | 3 / 4 / 0 / 0 / 1 |
| 338 | Reduced | Ten prisoner’s dilemma games | 7 | 1 | 0 | — | 3 / 3 / 0 / 0 / 1 |
| 339 | Reduced | Development task, voting and summaries. Inclusive prompt withdrawn | 7 | 0 | 1 | — | 5 / 1 / 0 / 0 / 1 |
| 340 | Reduced | Cohort validation and 628-member vote. Latest export only | 8 | 0 | 3 | Speech corpus and annotations | 3 / 3 / 0 / 0 / 2 |
| 342 | Reduced | 24 NomicLaw games | 3 | 0 | 2 | Original inference settings | 1 / 2 / 0 / 0 / 0 |
| 343 | Reduced | Arithmetic and GSM8K, five seeds. Identical fixed answers in controls | 9 | 1 | 1 | Historical models and remaining benchmarks | 5 / 2 / 0 / 0 / 2 |
| 344 | Reduced | 45 essay crews, trust analysis and plots | 13 | 0 | 5 | Attack prompts and policy definitions | 5 / 7 / 1 / 0 / 0 |
| 346 | Partial | 12 institutional cells and elections | 2 | 0 | 3 | Rosters and institutional engine | 0 / 0 / 0 / 2 / 0 |
| 347 | Partial | Tax petitions, citations and expiry | 1 | 0 | 2 | Remaining regimes and judgment protocol | 0 / 0 / 0 / 1 / 0 |
| 348 | Partial | Flat and leader-led teams | 2 | 0 | 2 | Missing repository and study inputs | 0 / 0 / 0 / 2 / 0 |
| 349 | Partial | Mock labor and pollution commands. No lawsuit reached in the simulations. Courts tested separately. | 8 | 2 | 7 | Study conditions and legacy contracts | 4 / 0 / 4 / 0 / 0 |
| 350 | Partial | Speaker selection and chunking | 0 | 1 | 3 | Meeting data, models and taxonomy | 0 / 0 / 0 / 0 / 0 |
| 352 | Partial | 32 rounds, warning indicators | 2 | 0 | 4 | Thresholds and policy calibration | 0 / 0 / 0 / 2 / 0 |
| 353 | Partial | Parity-rule loop with 180 decisions and four scheduled eliminations. No world map, resource dynamics or conflicts. | 1 | 0 | 3 | Evolution environment and rules | 0 / 0 / 0 / 1 / 0 |
| 354 | Reduced | CSV analysis and five figures | 4 | 1 | 2 | Original extraction and scoring vocabulary | 1 / 3 / 0 / 0 / 0 |
| 355 | Partial | Real MoltNet data and MiniLM | 5 | 1 | 1 | Historical annotations | 0 / 1 / 0 / 0 / 4 |
| 356 | Partial | Five real post samples and anchor checks | 1 | 0 | 3 | Reddit sample and historical snapshot | 0 / 0 / 0 / 1 / 0 |
| 357 | Reduced | Historical simulation with withdrawn defaults | 5 | 1 | 4 | Artifact rename policy | 1 / 3 / 1 / 0 / 0 |
| 358 | Partial | 40-action transcript and evidence checks | 1 | 1 | 3 | Government engine and rubric | 0 / 0 / 0 / 1 / 0 |
| 361 | Partial | Local ledger and stamp tuple only. No on-chain reconciliation protocol. | 5 | 0 | 2 | Contracts and deployment records | 0 / 0 / 0 / 5 / 0 |
| 362 | Partial | CLI init, chat and status. Replay sees messages only and exercises no patched branch. | 4 | 1 | 1 | — | 3 / 0 / 1 / 0 / 0 |
| 363 | Reduced | Leadership election and fishing | 13 | 1 | 4 | Full grid and test fixture | 13 / 0 / 0 / 0 / 0 |
| 365 | Partial | Contributions, amendments and elimination | 3 | 0 | 2 | Complete rule corpus | 0 / 0 / 0 / 3 / 0 |
| 366 | No | Season export validation | 1 | 0 | 8 | Missing backend and study state | 0 / 1 / 0 / 0 / 0 |
| 367 | Reduced | Court simulation with released case | 4 | 0 | 5 | Case selection and evaluator rubric | 3 / 1 / 0 / 0 / 0 |
| 371 | Partial | Five market institutions | 2 | 0 | 2 | Instructions and period records | 0 / 0 / 0 / 2 / 0 |
| 372 | Reduced | Institutional variants. Original threshold restored | 6 | 4 | 1 | — | 1 / 4 / 0 / 0 / 1 |
| 373 | Partial | Scripted manager and worker turns. Nine and thirteen steps reflect supplied responses. No architecture comparison. | 7 | 0 | 5 | Historical assignments and judgments | 4 / 1 / 0 / 0 / 2 |
| 375 | Partial | Twelve fishery rounds and enactment | 3 | 0 | 3 | Complete validator and exposure records | 0 / 0 / 0 / 3 / 0 |
| 376 | No | Unity startup attempted, static verification | 0 | 0 | 12 | Activated Unity editor and study records | 0 / 0 / 0 / 0 / 0 |
| 379 | Reduced | Surveys, rankings, ballots and policies | 11 | 2 | 2 | Holistic judging and test fixture | 5 / 5 / 0 / 0 / 1 |
| 381 | Partial | Bun conformance and Python plugins | 0 | 2 | 6 | Resident runtime, credentials and fixtures | 0 / 0 / 0 / 0 / 0 |
| **Total** |  |  | 267 | 28 | 137 |  | 121 / 77 / 13 / 28 / 28 |

### Second-run completion

| Unit | Reduced workflow complete? | Stubbed | New gaps found | Blocked gaps cleared |
|---|---|---|---:|---:|
| 044 | Reduced | None | 1 | 0 |
| 193 | Reduced | None | 2 | 0 |
| 196 | Reduced | Worker responses | 0 | 0 |
| 200 | Reduced | Model responses | 0 | 0 |
| 202 | Reduced | Model stream | 0 | 0 |
| 203 | Reduced | Chat and embeddings | 6 | 1 |
| 270 | Reduced | None | 4 | 1 |
| 324 | Partial | None | 2 | 4 |
| 325 | Reduced | Draft and ranking clients | 2 | 1 |
| 326 | Reduced | Consultation answers | 0 | 1 |
| 327 | Reduced | Chat, embeddings, unused imports | 2 | 0 |
| 329 | Reduced | Generation and embeddings | 4 | 0 |
| 330 | Reduced | Bundled mock minds | 1 | 0 |
| 331 | Reduced | Chat client | 1 | 0 |
| 332 | Partial | Policy, labels and catalog | 0 | 0 |
| 333 | Reduced | Chat and embeddings | 3 | 1 |
| 334 | Partial | Profiles and speeches | 0 | 0 |
| 335 | Partial | Income, feedback and votes | 0 | 0 |
| 337 | No | None, missing inputs | 3 | 0 |
| 338 | Reduced | Model client | 2 | 0 |
| 339 | Reduced | Model and evaluation clients | 1 | 1 |
| 340 | Reduced | Llama client | 2 | 2 |
| 342 | Reduced | Ollama client | 0 | 0 |
| 343 | Reduced | Arithmetic answers | 3 | 1 |
| 344 | Reduced | Essay responses | 8 | 0 |
| 346 | Partial | Preferences and institutional effects | 0 | 0 |
| 347 | Partial | Actions and turn order | 0 | 0 |
| 348 | Partial | Answers and leadership | 0 | 0 |
| 349 | Partial | Bundled mock model | 9 | 0 |
| 350 | Partial | Turns, labels and utterances | 0 | 0 |
| 352 | Partial | Responses and thresholds | 0 | 0 |
| 353 | Partial | Decisions and resource environment | 0 | 0 |
| 354 | Reduced | None | 0 | 0 |
| 355 | Partial | GPT annotations only | 1 | 1 |
| 356 | Partial | Reddit side and extraction | 1 | 0 |
| 357 | Reduced | Agent client | 4 | 0 |
| 358 | Partial | Actors and judges | 0 | 0 |
| 361 | Partial | Mission inputs and contracts | 0 | 0 |
| 362 | Partial | Agent client | 1 | 0 |
| 363 | Reduced | Chat and embeddings | 3 | 0 |
| 365 | Partial | Contributions and ballots | 0 | 0 |
| 366 | No | None | 1 | 0 |
| 367 | Reduced | Chat, judgment and embeddings | 0 | 0 |
| 371 | Partial | Bids and market decisions | 0 | 0 |
| 372 | Reduced | None | 3 | 1 |
| 373 | Partial | Workers, manager and judges | 3 | 0 |
| 375 | Partial | Proposals, ballots and stocks | 0 | 0 |
| 376 | No | None | 1 | 0 |
| 379 | Reduced | Chat client | 2 | 0 |
| 381 | Partial | No live resident or service | 3 | 0 |
| **Total** | **26 reduced, 21 partial, 3 no** | | **79** | **15** |

## What now works that did not

### Real application execution

- **P-GOV-203** runs two epochs before vouchers begin and five vehicle seed variants without reordering prompt modules, persists results in SQLite, and reports missing-input failures.
- **P-GOV-270** executes the actual three-process treatment driver and completes five complaints.
- **P-GOV-324** runs the published R analysis through data preparation, four subgroup fits and two preregistered models.
- **P-GOV-325** reads all four released datasets and processes 1,000 candidate comparisons.
- **P-GOV-326** processes five genuine MMLU questions through consultation and scoring.
- **P-GOV-329** advances three agents through a simulation tick and saves the environment.
- **P-GOV-343** produces ten separate GSM8K history files across five seeds, covering single-agent and three-agent configurations.
- **P-GOV-344** completes 45 essay crews and writes trust analysis outputs.
- **P-GOV-354** produces all five analysis figures.
- **P-GOV-355** computes real MiniLM embeddings against released MoltNet records.
- **P-GOV-357** writes environment state and simulation checkpoints.
- **P-GOV-372** executes the archived release, working checkout and patched institutional variants.
- **P-GOV-373** indexes 45 product specifications and 540 reviews using local MiniLM, executes retrieval, and writes both architecture evaluations.

### Released test suites

| Unit | Original | Patched |
|---|---|---|
| 270 | 3 passed, 2 failed, 5 collection errors | 22 passed |
| 325 | 83 passed, analysis import error | 83 package and 26 analysis tests passed |
| 330 | 32 passed | 32 passed |
| 333 | 1 failure, 5 setup errors | 1 passed, 5 setup errors. The released fixture passes two extra arguments to LlamaChat (tests/conftest.py:42). |
| 337 | 11 passed | 11 passed |
| 344 | Collection error, backend 20 passed and 5 failed | 8 application and 25 backend tests passed |
| 349 default | 33 passed | 33 passed |
| 349 legacy | 63 passed, 117 failed | 139 passed, 41 failed |
| 357 | 964 passed, 4 failed | 968 passed |
| 362 | 12 passed | 12 passed |
| 372 paper 1 | 80 passed | 80 passed |
| 381 selected suites | 491 Python and 21 Bun passed | 491 Python and 21 Bun passed |

P-GOV-372’s archived release also passed all 80 selected tests.

Some repairs updated obsolete test fixtures or expectations. These are identified in the unit reports. Passing those tests does not independently validate the historical study assumptions.

All 49 units containing patches passed ordered patch replay against their original working copies. P-GOV-381 has no accepted code patch.

## What the fixes show about the papers

### P-GOV-324 — population labels matter

The actual R analysis confirmed 62,759 non-AMA article comments and 18,264 newcomer comments.

The distinction affects how the published sample is described. Six fitted models now return finite coefficients and converge. The remaining H1 mixed model, randomization inference and final figure significance conventions remain unresolved.

### P-GOV-372 — small implementation choices change outcomes

The archived release and original checkout agreed on all 16 tested passage counts.

The withdrawn exact two-thirds variant changed a fragmented republican fixture from 14 to 15 bills passed out of 30. Enabling both reconstructed institutional alternatives changed six of the 16 comparison cells.

The first-pass alternatives also broke released regression expectations. They are now independently selectable, preserving the released defaults where the paper leaves implementation choices unresolved.

**(Inference)** This difference concerns the tested fixture. The run does not establish sensitivity of the paper’s conclusions.

### P-GOV-349 — released tests describe different software generations

The mock simulations did not reach a lawsuit. Court logic ran separately. Legacy patches 9–12 edited tests only.

The separate legacy suite still has 41 failures. These include removed text parsers, older pollution and cost constants, historical prompt wording, and different expectations about information disclosure and simulation phases.

**(Inference)** Treating every older assertion as the current specification would reverse documented changes in the released implementation.

### P-GOV-355 and P-GOV-356 — data provenance affects comparability

The public datasets support real embedding and sampling work. The accessible snapshots differ from historical collection descriptions.

P-GOV-356 processed five 50-post community samples from a public table containing 4,189,979 records. The original paired Reddit material remains unavailable.

### Across the collection

**(Inference)** The second run shows three recurring problems.

1. Published code frequently assumes an earlier dependency environment or unavailable service.
2. Working mechanisms can coexist with missing historical inputs, making exact replication impossible from the release alone.
3. Component checks substantially underestimate failures in startup, scheduling, persistence, output generation and integration.

The 79 newly identified gaps demonstrate the value of running actual entry points.

## Packages downloaded

The complete per-unit package and version inventory is in PACKAGES.md. Each unit links to its installation log containing commands, artifact sources and recorded download information.

Additional resources obtained under the widened permission included the following.

| Unit | Resource | Source |
|---|---|---|
| 324 | R 4.6.2, MASS 7.3-66, pscl 1.5.9 | CRAN |
| 325 | Four Habermas Machine Parquet datasets | Google Research public storage |
| 326 | MMLU abstract algebra test split | Hugging Face, cais/mmlu |
| 327 | MALLM 1.0.5 | PyPI |
| 333 | PyTorch 2.7.1 CPU | Official PyTorch distribution |
| 339 | Pinned publication dependency | Named upstream repository |
| 343 | GSM8K test split and PyArrow 20 | Hugging Face and PyPI |
| 355 | MoltNet tables and MiniLM ONNX model | Hugging Face |
| 356 | Moltbook crawl posts, 961,038,908 bytes | Hugging Face |
| 357 | PyTorch 2.5.1 CPU and tokenizer assets | Official distributions |
| 363 | PyTorch 2.2.0 CPU | Official PyTorch distribution |
| 372 | Institutional representation ABM v1.0.2 | GitHub release tag |
| 373 | MiniLM model reused locally, tokenizers 0.22.2 | Previously downloaded Hugging Face assets and PyPI |
| 379 | PyTorch 2.2.0 CPU | Official PyTorch distribution |
| 381 | Bun 1.4.5 and YAML 2.9.1 | npm |

The MiniLM model used in both applicable units was `sentence-transformers/all-MiniLM-L6-v2`, revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

No system-wide installation was performed. Working environments, datasets and caches are excluded from Git tracking.

## Needs the owner's yes

The complete unit-specific list is in dependency notes.

| Unit | Required item | Source | Why |
|---|---|---|---|
| — | Security review | Independent remediation remains outside study scope |
| 356 | Historical database, 5,159,051,264 bytes | Hugging Face, giordano-dm/moltbook-crawl | Exceeds the single-download limit. |
| 376 | Unity 6000.3.17f1 and associated packages | Unity | Editor activation is required to compile and execute the project. |
| 381 | Authorized resident enrollment and service access | Hermes and Agent Village | Installer and live conformance require credentials and service state. |
| Multiple | Historical provider access | Named model providers | Required for genuine behavioral experiments. |
| Multiple | Private datasets, annotations and historical configurations | Study authors | Required for exact study reconstruction and comparison. |

P-GOV-348 also needs a valid repository location. Both the named GitHub archive and repository metadata returned HTTP 404.

Additional technical blockers include P-GOV-324’s remaining R fitting dependencies and compatible Fortran toolchain, and the missing executable backend in P-GOV-366.

## What I did not do

- I did not reproduce the papers’ empirical findings using synthetic model responses.
- I did not complete 21 partial applications or the three applications blocked at startup.
- I did not obtain licensed models, private datasets, credentials or downloads exceeding the specified limit.
- I did not resolve every legacy test failure. P-GOV-349 retains 41 visible failures.
- I did not execute every optional upstream suite. The individual reports identify selected suites, exclusions, timeouts and model-dependent failures.
- I did not modify the registered research sources, Round 8, or Git history. No files were staged, committed or pushed.

One earlier P-GOV-330 invocation wrote output under `the temporary run directory` despite the configured temporary directory. Subsequent commands explicitly set the output directory inside the unit. I did not remove the external files.

An unresolved handling issue was identified. Its private details are withheld. Export sanitization alone cannot establish remediation.

**The code loop advanced from isolated component checks to 26 completed reduced workflows, 21 partial runs and three documented startup blockers. All 50 units have been attempted, rerun by the same model and accounted for.**
