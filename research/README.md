Research only. Nothing here is adopted or decided. App code must not depend on it.

# Concord research

This folder publishes the reports, reviews and syntheses of Concord's research rounds (owner decision, 2026-12-01, recorded in [AGENTS.md](../AGENTS.md)). The work was done in the owner's private research folder and is mirrored here from that folder's committed state; [PUBLICATION-RECORD.md](PUBLICATION-RECORD.md) names the commit, what was copied, what was sanitised and what was held back. Research decides nothing: an outside approach does not become Concord architecture because it was published ([CON-066](../DECISIONS.md#CON-066)), and changes to Concord go through the decision register.

## Implementation research

[Identity, authority and recovery PRD](rounds/synthesis-all-rounds/working-government/identity.md) · [First Python assignment](rounds/synthesis-all-rounds/working-government/identity.md#first-factory-assignment) · [Technical reports and corrections for rounds 8–10](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md)

[Implementation plan](rounds/synthesis-all-rounds/working-government/plan.md) · [From Concord research to a working government](rounds/synthesis-all-rounds/working-government/README.md) links the existing studies to proposed requirements, a ballot experiment, the architecture comparison and the public mechanism index.

## Cross-round syntheses

| Topic | Evidence | Application to Concord | Implementation analysis | Checks and limits |
|---|---|---|---|---|
| Checks on power | [A · Evidence](rounds/synthesis-all-rounds/checks-on-power/A-evidence.md) | [B · Design options](rounds/synthesis-all-rounds/checks-on-power/B-concord-use.md) | [C · Build analysis](rounds/synthesis-all-rounds/checks-on-power/C-build.md) | [Report](rounds/synthesis-all-rounds/checks-on-power/RUN-REPORT.md) · [A](rounds/synthesis-all-rounds/checks-on-power/A-recheck.md) · [B](rounds/synthesis-all-rounds/checks-on-power/B-recheck.md) · [C](rounds/synthesis-all-rounds/checks-on-power/C-recheck.md) |
| Memory and voting | [A · Evidence](rounds/synthesis-all-rounds/memory/A-evidence.md) | [B · Design options](rounds/synthesis-all-rounds/memory/B-concord-use.md) | [C · Build analysis](rounds/synthesis-all-rounds/memory/C-build.md) | [Report](rounds/synthesis-all-rounds/memory/RUN-REPORT.md) · [A](rounds/synthesis-all-rounds/memory/A-recheck.md) · [B](rounds/synthesis-all-rounds/memory/B-recheck.md) · [C](rounds/synthesis-all-rounds/memory/C-recheck.md) |

The topics use historical snapshots. Their recommendations are research proposals. For later corrections, see the [Round 3 recheck](rounds/code-review-round-3/recheck-2026-12-01/XV-RECHECK.md) and [NomicLaw reconciliation, revision 2](reviews/NOMICLAW-GEE-RECONCILE-2026-11-24.md). For other experiments see the [project research guide](../docs/RESEARCH.md) and [scheduler comparison](jon127/REPORT.md).

## What is here

| Path | Holds |
|---|---|
| `rounds/reading-round-2/` | 67 works read (papers, abstracts and web material): one note and one claims file per work (`notes/GOV-nnn.md`, `notes/GOV-nnn.claims.jsonl`), sample verification (`verify/`), six theme syntheses (`themes/`), `SYNTHESIS.md`. |
| `rounds/code-review-round-3/` | The code of 27 folders covering 30 round-2 papers, read against the papers and Concord's documents: one report per folder (`repos/R-GOV-nnn.md`), verification and re-verification (`verify/`), `SYNTHESIS-round3.md`, `RUN-REPORT.md`, the re-check of three corrected rows (`recheck-2026-12-01/`). |
| `rounds/round-4-human-vs-agent/` | The round 4 reading list for the human-versus-agent question. Round 1's write-up is not in this repository. |
| `rounds/round-5-library-reading/`, `rounds/round-6-library-reading/` | 87 and 154 library papers read: notes and claims per paper (`run/notes/`), block reports, verification (`run/verify/`), `run/RUN-REPORT.md`, `run/STATUS.csv`. |
| `rounds/code-review-round-5/`, `rounds/code-review-round-7/` | Code reviews of 4 and 19 papers whose repositories or in-paper listings were held (`run/repos/`, `run/verify/`, `run/RUN-REPORT.md`, `run/STATUS.csv`). |
| `rounds/synthesis-all-rounds/` | Synthesis across the rounds, one topic per folder. See also the memory and voting study above. `checks-on-power/` holds the first topic: A (combined evidence), B (what Concord can use), C (build synthesis), each with its check and re-check, and `RUN-REPORT.md`. |
| `reviews/` | Assessments of the research itself: the round 3 gaps, the independent check of the round 3 synthesis, the library gap assessment, the NomicLaw statistics reconciliation, the Emergence anchor case. Round 6's `checks/PILOT-CROSSCHECK-2026-11-28.md` compares an independent check of the pilot notes with Codex's. |
| `REGISTER.csv` | The source register, one row per work keyed by GOV number: bibliographic columns, plus where Concord read or cited each work. |
| `CODE-SOURCES.md` | Where the reviewed code lives, at the versions that were read. |
| `PUBLICATION-RECORD.md` | Source commit, sanitised files with hashes, what was held back and why, and the credential and private-marker scan. |
| `jon127/` | Earlier research (JON-127), unchanged. |

Folders named `archive/` hold superseded versions (`.v1.md`, `.pre-….md`) that the checks and run reports refer to. Where a round has them, the status ledgers (`STATUS.csv`) and block reports record each task's attempts and checks; round 2 and the synthesis record theirs in their pilot and run reports.

## How to read a citation

- `GOV-nnn` is a work in `REGISTER.csv`; `GOV-nnn, p. 4` is a page of that paper.
- `GOV-nnn-Cnn` is a claim in that paper's `.claims.jsonl` (rounds 2, 5 and 6).
- `R-GOV-nnn A1.3`, `R-GOV-nnn B7` or `R-GOV-nnn GOV-nnn-Cnn` is a row of that code-review report (rounds 3, 5 and 7).
- `GOV-330__concordia/concordia/environment/engines/sequential.py:148-174` is a path and line range inside a reviewed repository, at the version listed in `CODE-SOURCES.md`. `GOV-332.md:12-24` cites a round 2 copy of code printed inside a paper; the copies are not published, the paper is linked there.
- `[paper]`, `[code]`, `[docs]` and `[none]` say where a report's row found its evidence; `(inference)` marks the writer's own reasoning.
- Quotations were meant to stay under fifteen words; the record lists the marked ones that run longer, and the round 4 reading list says which of its columns quotes the bibliography.
- Who wrote and who checked: round 2, round 6 and the synthesis name their models in their reports; round 3's are in `reviews/ROUND3-GAPS-2026-11-24.md`; the round 5 reading and the code reviews of rounds 5 and 7 name roles in their run reports, their private configuration having assigned GPT-6.2 Sol to the readers and GPT-6.2 Astra to the verifiers, and the round 5 code-review reports also name the Claude models that checked and corrected them. Not every piece was checked by a model other than its writer: round 2 beyond its pilot and round 6's main run used the same model to read and to verify, and round 3's arrangement is described in the gaps review; the synthesis used Sol to build and Astra to check, and the outside checks by Claude models (the gaps review, the round 6 pilot cross-check) were independent of the writers.

## What is not here

Paper files and prepared texts, third-party code (linked from `CODE-SOURCES.md`), pinned inputs and manifests, the scripts and Codex configurations that ran the rounds, the handoffs and briefs, raw Codex session logs and the standalone command-output files (the block reports quote the outputs they discuss), setup tests and fix logs, and the files held back by name in the record. The private originals, including the full register and the publication checks, stay in the owner's research folder.
