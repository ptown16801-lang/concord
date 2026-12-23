# Round 9 phase 3: code loop, 2026-12-18

> [Study index](../../README.md) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

**Correction, 2026-12-18.** Fixed counts use this order — authors-code-behaviour, authors-code-unverified, authors-test-edit, reconstruction, harness. Only the first category has a discriminating behaviour check on released code. A check can cover just one branch. The same Codex model wrote and reran the work.

Run descriptions and suite results describe the historical run, including variants since withdrawn. Counts give the current disposition of the rows known at this stage. See GAPS.tsv and verification.

This cohort has 203 fixed (114 / 47 / 2 / 27 / 13).

Led by Codex (gpt-6.3-astra, effort medium).

Three helpers inherited the lead model and effort.

- **A** handled 12 units covering simulation, diffusion, voting and agent memory.
- **B** handled 12 units covering opinion dynamics, deliberation, governance and legal simulations.
- **C** handled 10 units covering institutions, agent frameworks, courts and elections.
- The lead handled P-GOV-354 and all 15 printed-code reconstructions, reviewed helper results, reran the checks and verified patch replay.

## Result

**All 50 units were worked through. All 50 local check commands passed at their documented scope.**

| Findings | Fixed | Not a defect | Blocked | Total |
|---|---:|---:|---:|---:|
| Phase 1 | 198 (111 / 46 / 1 / 27 / 13) | 21 | 126 | 345 |
| Newly identified | 5 (3 / 1 / 1 / 0 / 0) | 2 | 1 | 8 |
| **Total** | 203 (114 / 47 / 2 / 27 / 13) | 23 | 127 | 353 |

Model behavior was simulated throughout. Passing component checks does not establish reproduction of published findings.

Complete evidence · Status · Individual gap ledger · External requirements · Package versions

The starts column identifies what actually ran. **Component** means selected implementation paths ran in isolation. **Reconstruction** means a new executable interpretation of printed material.

| unit | starts? | mechanisms run | gaps fixed | not a defect | blocked | needs from owner | Fixed by kind |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| 044 | Java simulation | Energy, ownership, activation, seeds | 9 | 1 | 0 | None offline | 6 / 3 / 0 / 0 / 0 |
| 193 | Component | Network, diffusion, feedback | 12 | 0 | 4 | Historical data and formulas | 5 / 7 / 0 / 0 / 0 |
| 196 | Component | Decisions, retries, memory | 4 | 0 | 5 | Historical assignments and model | 4 / 0 / 0 / 0 / 0 |
| 200 | Component | Scheduling, checkpoints, decoding | 5 | 1 | 0 | Llama for behavioral runs | 5 / 0 / 0 / 0 / 0 |
| 202 | Component | Opinion updates and convergence | 7 | 0 | 0 | Historical model | 6 / 1 / 0 / 0 / 0 |
| 203 | Component | Schedule lookup and seed fixtures only | 6 | 1 | 5 | CGSS and models | 6 / 0 / 0 / 0 / 0 |
| 270 | Component | Message validation and timing | 9 | 0 | 0 | GitLab dependencies | 7 / 1 / 1 / 0 / 0 |
| 324 | Python only | Database fixture and UTC replay | 6 | 0 | 4 | R and private histories | 2 / 4 / 0 / 0 / 0 |
| 325 | Mock pipeline | Mediation, critique, ranking | 6 | 2 | 1 | Survey data and models | 3 / 1 / 1 / 0 / 1 |
| 326 | Component | Ballot admission and aggregation | 4 | 0 | 0 | Benchmark pipeline | 3 / 0 / 0 / 0 / 1 |
| 327 | Configuration | Five configurations and voting fixtures | 3 | 0 | 2 | MALLM and benchmarks | 0 / 0 / 0 / 0 / 3 |
| 329 | Component | Planning, reflection, retrieval | 6 | 0 | 1 | Historical runtime | 4 / 2 / 0 / 0 / 0 |
| 330 | Component | Entity creation and checkpoints | 1 | 2 | 0 | Historical revision | 1 / 0 / 0 / 0 / 0 |
| 331 | Component | Four ballot formats | 7 | 0 | 0 | Models for experiments | 3 / 4 / 0 / 0 / 0 |
| 332 | Reconstruction | Negotiation and feedback | 3 | 0 | 1 | Coalition data | 0 / 0 / 0 / 3 / 0 |
| 333 | Component | Survival, perturbations, memory | 5 | 1 | 1 | Historical labels | 3 / 1 / 0 / 0 / 1 |
| 334 | Reconstruction | Debate, memory, assessment | 1 | 0 | 3 | Profiles and expert ratings | 0 / 0 / 0 / 1 / 0 |
| 335 | Reconstruction | Election schedule and ballots | 1 | 0 | 4 | Minecraft and PIANO | 0 / 0 / 0 / 1 / 0 |
| 337 | Component | Scheduling, broadcasts, search | 5 | 0 | 3 | Map and population | 3 / 2 / 0 / 0 / 0 |
| 338 | Component | Gossip, configuration, recovery | 5 | 1 | 0 | Python 3.13 for full stack | 2 / 2 / 0 / 0 / 1 |
| 339 | Component | Judge validation and thresholds. Inclusive prompt withdrawn | 6 | 0 | 1 | GitHub dependency | 5 / 1 / 0 / 0 / 0 |
| 340 | Component | Vote parsing and metrics. Latest export only | 6 | 0 | 3 | Parliamentary records | 3 / 1 / 0 / 0 / 2 |
| 342 | Component | Voting history and grouping | 3 | 0 | 2 | Historical settings | 1 / 2 / 0 / 0 / 0 |
| 343 | Component | Evaluation and data splits. Identical fixed answers in controls | 6 | 1 | 1 | Qwen and benchmarks | 5 / 1 / 0 / 0 / 0 |
| 344 | Component | Trading limits, audit, resets | 5 | 0 | 5 | Policy and attribution records | 5 / 0 / 0 / 0 / 0 |
| 346 | Reconstruction | 12 configurations and elections | 2 | 0 | 3 | Engine and seed records | 0 / 0 / 0 / 2 / 0 |
| 347 | Reconstruction | Tax gates and JSON validation | 1 | 0 | 2 | Rules and judge | 0 / 0 / 0 / 1 / 0 |
| 348 | Reconstruction | Consensus and round boundaries | 2 | 0 | 2 | Benchmark and voting policy | 0 / 0 / 0 / 2 / 0 |
| 349 | Component | Court cycle, transfers, retirement | 4 | 1 | 3 | Models and legal formulas | 4 / 0 / 0 / 0 / 0 |
| 350 | Reconstruction | Segmentation and clock ablation | 0 | 1 | 3 | Transcripts and training data | 0 / 0 / 0 / 0 / 0 |
| 352 | Reconstruction | Market settlement and enforcement | 2 | 0 | 4 | Oracle manifests | 0 / 0 / 0 / 2 / 0 |
| 353 | Reconstruction | Fitness and eliminations | 1 | 0 | 3 | Evolution environment | 0 / 0 / 0 / 1 / 0 |
| 354 | CSV pipeline | Five figures and response analysis | 4 | 1 | 2 | Extraction and scoring rules | 1 / 3 / 0 / 0 / 0 |
| 355 | Component | Record merging and similarity | 4 | 1 | 1 | Network data and annotations | 0 / 1 / 0 / 0 / 3 |
| 356 | Reconstruction | Sampling and anchor filtering | 0 | 0 | 3 | Paired posts and human review | 0 / 0 / 0 / 0 / 0 |
| 357 | Component | Historical component probes including withdrawn variants | 2 | 0 | 4 | Artifact identity | 1 / 1 / 0 / 0 / 0 |
| 358 | Reconstruction | Corruption scoring and aggregation | 1 | 1 | 3 | Simulation and judge scripts | 0 / 0 / 0 / 1 / 0 |
| 361 | Reconstruction | Reputation, release and routing | 5 | 0 | 2 | Contracts and experiment assets | 0 / 0 / 0 / 5 / 0 |
| 362 | Component | Routing and session memory | 3 | 1 | 1 | Retrieval services | 3 / 0 / 0 / 0 / 0 |
| 363 | Component | Elections, allocation, confidence | 11 | 1 | 3 | Batch grid and ranking | 11 / 0 / 0 / 0 / 0 |
| 365 | Reconstruction | Amendments and public goods | 3 | 0 | 2 | Evolution assets | 0 / 0 / 0 / 3 / 0 |
| 366 | Exports only | Trace analysis and simulated guards | 0 | 0 | 8 | Private platform | 0 / 0 / 0 / 0 / 0 |
| 367 | Mock pipeline | Five court stages and retrieval | 4 | 0 | 5 | Case selection and evaluator rubric | 3 / 1 / 0 / 0 / 0 |
| 371 | Reconstruction | Five market institutions | 2 | 0 | 2 | Replication bundle | 0 / 0 / 0 / 2 / 0 |
| 372 | Two simulations | Institutional variants. Original threshold restored | 4 | 3 | 1 | Frozen release | 1 / 2 / 0 / 0 / 1 |
| 373 | Mock pipeline | Two compiled LangGraph workflows | 4 | 0 | 5 | Variant validation and model records | 3 / 1 / 0 / 0 / 0 |
| 375 | Reconstruction | Fishery, repairs and persistent laws | 3 | 0 | 3 | Validator and replay bundle | 0 / 0 / 0 / 3 / 0 |
| 376 | Static only | C# and prefab checks | 0 | 0 | 11 | Unity and session assets | 0 / 0 / 0 / 0 / 0 |
| 379 | Component | Seats, voting and persistence | 10 | 2 | 1 | Holistic judging | 5 / 5 / 0 / 0 / 0 |
| 381 | Plugin only | Referendum callbacks | 0 | 1 | 4 | California event infrastructure | 0 / 0 / 0 / 0 / 0 |
| **Total** |  |  | 203 | 23 | 127 |  | 114 / 47 / 2 / 27 / 13 |

## What now works that did not

- **P-GOV-044:** Attack energy falls by four units. Food renewal terminates on a one-cell world. Exact activation counts and independent replicate seeds work.
- **P-GOV-193:** Both notebook simulation functions complete small diffusion cascades. Repeated seed 7 produces matching directed edges.
- **P-GOV-196:** All three tested notebook variants reject malformed clothing decisions instead of silently choosing blue.
- **P-GOV-325:** Opinion and critique rounds complete with explicit mock clients. Missing real rankings remain rejected. **83 package tests passed with edited fixtures.**
- **P-GOV-326:** Invalid profiles are excluded by default. The documented partial-ballot exception preserves candidate alignment.
- **P-GOV-330:** Entity collisions no longer overwrite the original registration. **11 released checkpoint tests passed.**
- **P-GOV-344:** Daily history resets correctly. Warning and blocking paths are distinguishable.
- **P-GOV-354:** All five released figures generate successfully from the local CSVs.
- **P-GOV-363:** Requests of six and four against a pool of five allocate three and two to the correct agents.
- **P-GOV-372:** The withdrawn alternative accepted 16 of 24. The restored release threshold requires 17.
- **P-GOV-373:** Both released graph builders execute through completion with simulated workers.
- **P-GOV-375:** Invalid proposals receive bounded repairs, minority proposals fail, and accepted catch limits persist.

### Verification

| Check | Result |
|---|---:|
| Unit checks passing | 50/50 |
| Original file and archive-member hashes verified | 218,126 |
| Patch files replayed | 286 |
| Units with successful patch replay | 49/49 |
| Additional released tests passing | 125 |

P-GOV-381 required no applicable source patch.

Four initial patch replay failures exposed missing final-newline markers and a filename containing a space. The patch files were corrected and replayed successfully.

## What the fixes show about the papers

**Some discrepancies change outcomes.** The energy deduction, voting threshold, allocation attribution and malformed-response defaults all produce different observable behavior under controlled inputs.

**Some apparent discrepancies reflect different conventions.** P-GOV-379 ordinarily uses its stored 65-seat map. P-GOV-325 explicitly describes substitute implementations. These distinctions matter when assessing fidelity.

**Some printed examples are internally inconsistent.** P-GOV-352 reports round profit of 1,600. The displayed prices and costs imply 100. Applying the paper’s demand equation with its stated baseline parameters produces 1,450. A unit slope yields the displayed prices. Neither calculation gives the printed total. The excerpt is unchanged. The historical experiment’s inputs remain unknown.

**Repeated records can alter denominators.** P-GOV-354 contains 5,712 comment observations representing 2,856 unique comments. Simple response proportions remain identical after deduplication.

**Reconstruction has limits.** A working implementation of printed pseudocode establishes that the specified mechanism can execute under the recorded assumptions. It cannot establish which implementation the researchers actually ran.

(inference) The most consequential remaining uncertainty lies in historical configurations, missing datasets, unpublished controllers and model-dependent behavior. The evidence does not establish deliberate concealment.

## Packages downloaded

All installations used PyPI within unit-specific virtual environments.

The complete package inventory records all **333 installed package-version entries**, including transitive dependencies.

| Unit | Principal installed packages | Complete versions |
|---|---|---|
| 193 | Mesa 1.2.1, NumPy 1.26.4, pandas 2.3.3 | Freeze |
| 325 | google-generativeai 0.8.6, NumPy 2.5.5, absl-py 2.5.1 | Freeze |
| 326 | NumPy 2.5.5 | Freeze |
| 330 | absl-py 2.5.1, NumPy 2.5.5, pandas 3.1.2 | Freeze |
| 331 | NumPy 1.26.1, pandas 2.1.1, python-dotenv 1.2.4 | Freeze |
| 349 | OpenAI 3.72.0, pandas 3.1.2, pytest 9.2.0 | Freeze |
| 354 | matplotlib 3.11.2, pandas 3.1.2 | Freeze |
| 362 | requests 2.34.2 | Freeze |
| 367 | faiss-cpu 1.16.1, OpenAI 3.72.0 | Freeze |
| 372 | Mesa 2.4.0, NumPy 2.5.5, pytest 9.2.0 | Freeze |
| 373 | LangGraph 1.3.4, Pydantic 2.14.4 | Freeze |
| 379 | NumPy 1.26.4 | Freeze |

The remaining 38 units used existing runtimes or isolated standard-library checks.

Some dependency stacks remain incomplete because of incompatible Python versions, unverified packages, external repositories or unavailable hardware. Installation commands are recorded in each applicable `INSTALL-LOG.txt`.

## Needs the owner's yes

The complete unit-by-unit requirements register records the external inputs, sources, purposes and known sizes.

Priority items include:

| Unit | Required item | Source | Purpose |
|---|---|---|---|
| 270 | protocheck and spearmint | GitLab | Original experiment harness |
| 324 | R and analysis libraries | R Project and CRAN | Execute published statistical analysis |
| 325 | Four survey Parquet files, approximately 450 MB | Google Cloud Storage, habermas_machine/datasets | Historical survey analysis |
| 337 | Paradise map and agent profiles | AgentSociety authors | Full evacuation simulation |
| 340 | Vote and member-vote records | HowTheyVote.eu | Parliamentary comparison |
| 343 | Qwen2.5-7B-Instruct and CNN/DailyMail | Hugging Face | Benchmark execution |
| 355 | MoltNet dataset | Hugging Face, iNLP-Lab/Moltbook-MoltNet | Network reconstruction |
| 372 | Frozen v1.0.2 release | Authors’ repository | Historical version comparison |
| 373 | MiniLM weights and product records | Hugging Face and authors | Retrieval and evaluation |
| 376 | Unity 6000.3.17f1, registry packages, Qwen weights | Unity and study release | Compile and execute simulation |
| 381 | California deployment, consent-cleared records and surveys | Study authors | Historical event reconstruction |

Other sizes remain unknown unless specified in the register.

A local `PERMISSION-UPDATE.md` proposed wider authorization during the run. I retained the explicit PyPI-only boundary in the task message.

## What I did not do

- No real AI model calls, provider requests or API-key use.
- No downloads outside PyPI.
- No modification of published sources or Round 8.
- No Git writes, commits or pushes.
- No claim that synthetic behavior reproduces published findings.
- No full reproduction of all 50 experimental pipelines.

**127 findings in this cohort remain blocked.** Their individual explanations and evidence are recorded in the gap ledger.

All 50 units have checks. In this cohort, five have no gaps classified as fixed. The remaining blockers are documented for the next round.
