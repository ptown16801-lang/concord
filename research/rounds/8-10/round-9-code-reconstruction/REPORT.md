# Round 9 code reconstruction, phase 1 (read-only), 2026-12-18

> [Study index](../README.md) · [Corrections and limits](../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Led by Codex (gpt-6.3-astra, effort medium).

Three Codex helpers inherited the lead session’s model and reasoning settings. They reviewed repository units 1–12, 13–24 and 25–35 respectively. The lead reviewed all 15 printed-code units, checked helper findings against local sources and corrected findings during reconciliation.

## Result

**50 of 50 unit reports exist**, covering 35 repositories and 15 printed-code units. All contain the six requested sections and eight-column gap tables.

The reports identify **345 gaps** and propose corresponding repairs.

| Classification | Count |
|---|---:|
| Bug | 119 |
| Undocumented step | 53 |
| Missing file or data | 51 |
| Other | 50 |
| Stub or unfinished | 24 |
| Setting has no effect | 15 |
| Prompt only | 13 |
| Version or dependency problem | 12 |
| External service or model needed | 8 |
| **Total** | **345** |

All reports are structurally complete. **Exhaustive verification remains unfinished across all 50 units.** The investigation covered identifiable implementation discrepancies and selected experimental claims. Individual reports identify their remaining unchecked areas.

No project code, tests, notebooks or simulations ran. No downloads, installations, network access or Git writes occurred.

## Table

Repository means a locally held repository or repository archive. Printed means material transcribed from the paper.

Feasibility and offline assessments are inferences. Offline capability includes isolated components where appropriate. Download requirements describe full reconstruction, subject to checking existing installations.

A dash in the last column means no affirmative evidence of deliberate withholding was established.

| unit | kind | gaps found | can be made to work (yes/partly/no) | runs offline without models (yes/partly/no) | needs downloads | possibly withheld (evidence) |
|---|---|---:|---|---|---|---|
| P-GOV-200 | Repository | 6 | Partly | Partly | Python packages, model access | — |
| P-GOV-202 | Repository | 7 | Yes | Partly | Python packages, model access | — |
| P-GOV-325 | Repository | 8 | Partly | Partly | Study data, trained models | README.md:51–65 explicitly describes a substitute implementation |
| P-GOV-326 | Repository | 4 | Partly | Partly | NumPy, benchmarks, models | — |
| P-GOV-327 | Repository | 5 | Partly | No | MALLM, datasets, weights | — |
| P-GOV-329 | Repository | 7 | Partly | Partly | Python packages, model access | — |
| P-GOV-330 | Repository | 3 | Yes | Partly | Python dependencies, model access | — |
| P-GOV-331 | Repository | 7 | Partly | Partly | Python dependencies, model access | — |
| P-GOV-333 | Repository | 7 | Partly | Partly | Simulation dependencies, models | — |
| P-GOV-337 | Repository | 8 | Partly | Partly | Maps, profiles, packages, models | — |
| P-GOV-338 | Repository | 6 | Partly | Partly | Python dependencies, models | Local configuration excluded through .gitignore:32 |
| P-GOV-339 | Repository | 7 | Yes | Partly | Full experiment dependencies and models | — |
| P-GOV-340 | Repository | 9 | Partly | Partly | HowTheyVote data, model weights | — |
| P-GOV-342 | Repository | 5 | Partly | Partly | Python packages, Ollama models | — |
| P-GOV-343 | Repository | 8 | Yes | Partly | Datasets, model weights, packages | — |
| P-GOV-344 | Repository | 10 | Partly | Partly | Python packages, local models | — |
| P-GOV-349 | Repository | 8 | Partly | Partly | Simulation packages, model weights | — |
| P-GOV-354 | Repository | 6 | Yes | Yes | pandas and matplotlib if absent | — |
| P-GOV-355 | Repository | 6 | Partly | No | Dataset and analysis implementation | — |
| P-GOV-357 | Repository | 6 | Partly | Partly | Python packages, models, analysis assets | — |
| P-GOV-362 | Repository | 5 | Partly | Partly | Client packages, retrieval services | — |
| P-GOV-363 | Repository | 15 | Partly | Partly | Python dependencies, models | — |
| P-GOV-366 | Repository | 8 | Partly | Partly | Platform, database, model services | README.md:32 identifies proprietary material, without establishing deliberate omission |
| P-GOV-367 | Repository | 9 | Partly | Partly | Chat and embedding services, packages | — |
| P-GOV-372 | Repository | 7 | Yes | Yes | Python 3.13 packages, frozen release for exact comparison | — |
| P-GOV-373 | Repository | 9 | Partly | Partly | Python packages, MiniLM, model access | — |
| P-GOV-376 | Repository | 11 | Partly | Partly | Unity, registry packages, Qwen weights | — |
| P-GOV-379 | Repository | 13 | Partly | Partly | Full experiment packages and models | — |
| P-GOV-381 | Repository | 5 | Partly | Partly | Bun, yaml, hosted infrastructure | README.md:67–70 explicitly identifies private components |
| P-GOV-193 | Repository | 15 | Yes | Yes | Python dependencies, validated input data | — |
| P-GOV-196 | Repository | 8 | Partly | Partly | Python packages, OpenAI access | — |
| P-GOV-203 | Repository | 12 | Partly | Partly | Python packages, models, population inputs | — |
| P-GOV-270 | Repository | 8 | Yes | Yes | Python packages and GitLab dependencies | — |
| P-GOV-044 | Repository | 9 | Yes | Yes | None expected with local JDK | — |
| P-GOV-324 | Repository | 10 | Partly | Partly | R packages for full analysis | — |
| P-GOV-332 | Printed | 4 | Partly | No | Political datasets, retrieval and model components | — |
| P-GOV-334 | Printed | 4 | Partly | No | Profiles, debate implementation, model access | — |
| P-GOV-335 | Printed | 5 | Partly | Partly | Minecraft environment, agent framework, models | — |
| P-GOV-346 | Printed | 5 | Partly | Partly | Simulation engine, personas, model access | — |
| P-GOV-347 | Printed | 3 | Partly | Partly | Rule packs, judge and policy implementation | — |
| P-GOV-348 | Printed | 4 | Partly | No | Linked repository, datasets, models | Paper HTML:262 identifies a separate repository |
| P-GOV-350 | Printed | 4 | Partly | No | Transcripts, training pipeline, weights | — |
| P-GOV-352 | Printed | 5 | Partly | Partly | Complete manifests, controller, model access | Appendix D explicitly supplies a schematic |
| P-GOV-353 | Printed | 4 | Partly | Partly | OpenEvolve, environments, model weights | — |
| P-GOV-356 | Printed | 3 | Partly | No | Sampled corpora, analysis tools, GPT-5 | — |
| P-GOV-358 | Printed | 5 | Partly | Partly | Named simulation and judging scripts, models | — |
| P-GOV-361 | Printed | 7 | Partly | No | Simulator, deployment components, models | Paper HTML:1915 explicitly describes preregistered hypotheses |
| P-GOV-365 | Printed | 5 | Partly | Partly | OpenEvolve, Pydantic, environments, weights | — |
| P-GOV-371 | Printed | 4 | Partly | No | Replication package, model access | Paper HTML:489 promises a future release |
| P-GOV-375 | Printed | 6 | Partly | Partly | Complete sandbox, environment, model access | Appendix B explicitly prints a validator excerpt |

## Patterns across projects

### 1. Some experiments cannot start as published

Confirmed examples include:

- **P-GOV-202** omits the required temperature argument when calling its simulation.
- **P-GOV-363** supplies incompatible constructor arguments before the election experiment can proceed.
- **P-GOV-324** contains an invalid superclass call and a resume attribute that masks its method.
- **P-GOV-193** has missing input paths and inconsistent seed arguments.

These should be repaired before investigating scientific results.

### 2. Successful execution would not establish experimental fidelity

Several discrepancies could change results while allowing an experiment to finish.

- **P-GOV-044** deducts one energy unit where the configured attack cost is four.
- **P-GOV-337** indexes memories without the metadata required by its search filter.
- **P-GOV-343** contains an inconsistent best-score update.
- **P-GOV-344** blocks trading violations that include nominal warnings.
- **P-GOV-379** has electoral allocation and evaluation paths that diverge from the described procedures.

**Inference:** Recovering the intended experiment requires checking intermediate decisions and calculations, alongside whether execution succeeds.

### 3. Published data can have misleading denominators

Two independent read-only checks were particularly informative.

**P-GOV-354** contains 5,712 comment records representing 2,856 distinct comment IDs. Every pair differs only in `dump_date`. The repository also contains 2,151 posts without an originating agent ID.

**P-GOV-324** contains 62,759 non-AMA comment records after the published script’s exclusions, including 18,264 newcomer comment records. Those quantities need separate labels.

**Inference:** Dataset provenance and denominator checks should precede statistical replication.

### 4. Prompts frequently stand in for implementation

The printed material includes instructions for voting, negotiation, legislation, market behavior and constitutional enforcement. Many examples supply no corresponding parser, state transition, persistence mechanism or enforcement procedure.

P-GOV-346 also demonstrates that transcription itself can introduce errors. Its local extract omits the stress schedule present at paper HTML lines 1447–1448.

**Inference:** Recovering missing implementation and correcting an incomplete transcription are separate tasks. Both matter for reproduction.

### 5. Deliberate omission remains unproven

The strongest evidence concerns explicit release boundaries.

- P-GOV-381 identifies private infrastructure and research-data components.
- P-GOV-325 openly describes its substitute implementation.
- P-GOV-371 states that a replication package will be released.
- P-GOV-375 identifies its validator as an excerpt.

These establish limitations on the available material. They do not establish an intention to obstruct reproduction.

**Inference:** The evidence supports several explanations, including incomplete releases, different software revisions, unpublished infrastructure, transcription loss and ordinary programming errors. Assigning a general motive to authors would exceed the evidence.

## Proposed phase 2

Begin with deterministic components whose expected behavior can be calculated independently. Obtain approval for each run and any required download separately.

### First group — no downloads expected

The local filesystem contains Python 3.12, NumPy 1.26.4 and a Java compiler. Their presence was established through file inspection. Runtime compatibility remains untested.

| Priority | Unit | First approved experiment | Downloads |
|---:|---|---|---|
| 1 | P-GOV-353 | Isolate `compute_stability_score`. Check perfect production, survival, conflict penalties and empty input. | None |
| 2 | P-GOV-379 | Isolate `simulation/voting.py`. Compare hand-calculated electoral results, exhausted ballots and seat totals. | None |
| 3 | P-GOV-339 | Check voting thresholds, veto boundaries and weighted aggregation against fixed scores. | None |
| 4 | P-GOV-344 | Isolate trading governance rules. Compare same-day and previous-day trade histories. | None |
| 5 | P-GOV-326 | Exercise prepared ballots, missing choices, unsorted alternatives and malformed score vectors. | None if local NumPy is usable |
| 6 | P-GOV-044 | Compile the supplied Java sources into isolated output. Check energy deductions, activation and group allocation. | None if local JDK is compatible |
| 7 | P-GOV-362 | Supply a synthetic model client to the routing function and check focused versus exhaustive selection. | None |
| 8 | P-GOV-365 | Restore the missing dataclass import in a separate reconstruction and verify the blank constitution seed. | None |

### Second group — limited dependency approvals

| Unit | Proposed download and source | Purpose |
|---|---|---|
| P-GOV-354 | [pandas](https://pypi.org/project/pandas/) and [matplotlib](https://pypi.org/project/matplotlib/) from PyPI, only where missing | Reproduce the supplied CSV analysis and compare snapshot and unique-comment denominators. |
| P-GOV-326 | [NumPy](https://pypi.org/project/numpy/) from PyPI, only if the existing installation is incompatible | Run the complete ballot showcase. |
| P-GOV-372 | Python 3.13 from [Python.org](https://www.python.org/), if absent. Mesa ≥2.4,<3, NumPy ≥1.26, pandas ≥2, SciPy ≥1.11, matplotlib ≥3.8, joblib ≥1.3, SALib ≥1.5, Streamlit ≥1.30, pytest ≥8 and jsonschema ≥4 from [PyPI](https://pypi.org/). | Reproduce institutional votes and controlled ablations. |
| P-GOV-372 | [Frozen research release on Zenodo](https://doi.org/10.5281/zenodo.22119501), separately approved | Compare the held checkout with the designated publication snapshot. |
| P-GOV-193 | Mesa, NumPy, pandas, NetworkX, matplotlib, seaborn and Jupyter from [PyPI](https://pypi.org/), after selecting compatible historical versions | Verify one deterministic information cascade before population runs. |

Dependency resolution may identify additional packages. Those should be enumerated before download approval.

### Reconstruction procedure

For each approved experiment:

1. Preserve the published source unchanged.
2. Record the exact source revision and input checksums.
3. Prepare a separate reconstruction with the smallest proposed repair.
4. Define expected outputs independently of the implementation.
5. Compare original and repaired behavior on identical synthetic inputs.
6. Record which changes restore execution and which change scientific outcomes.
7. Request separate approval before obtaining model weights, contacting providers or running larger experiments.

**Inference:** P-GOV-044, P-GOV-326, P-GOV-339, P-GOV-344, P-GOV-353 and P-GOV-379 offer the strongest initial opportunities to establish whether reconstruction improves fidelity without incurring model costs.

## What I did not check

- Exhaustive line-by-line coverage of every repository, notebook, archive member and experimental variant.
- Independent confirmation of every individual helper interpretation. Source reconciliation covered cited mechanisms and selected claims.
- Whether proposed repairs compile, execute or reproduce published results.
- Current availability of external repositories, datasets, historical model endpoints or private infrastructure.
- Complete dependency compatibility and transitive download requirements.
- Statistical significance after correcting the identified discrepancies.
- Whether any omission was intentional beyond explicit release statements.
- Production suitability or acceptance for Concord.

The GOV-370 PDF produced syntax errors during text reading, so the registered HTML was used for the relevant scenario. Several other PDFs produced embedded-font warnings. Their cited passages remained readable. A CSV field-size limit encountered during dataset inspection was resolved through a larger read limit.

All 50 local reports are under `rounds/round-9-code-reconstruction/units/`. They remain uncommitted for the owner’s Claude session to review.
