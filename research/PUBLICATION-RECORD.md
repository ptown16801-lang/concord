# Publication record: Concord research, 2026-12-01

Source: the owner's private research folder, committed state `e640411fe137716cfb02b509b42537d8a45200bd` (local git, no remote). Built by `proposals/publish_research_2026-12-01.py` as committed at that state. Owner decision (chat, 2026-12-01): the syntheses, reviews and review rounds are public in this repository; paper texts, third-party code, pinned source inputs, credentials and private records stay out of Git. Earlier builds were checked by Codex GPT-6.2 Astra (read-only, offline, no part in the build); this build applies its findings. The check reports stay in the private folder because they quote masked examples of what they found; the pull request summarises them.

## What was copied

- 1569 files from `rounds/` and `reviews/`, at the same relative paths under `research/`.
- 1565 of them are byte-identical to the source (sha256 checked).
- 4 are sanitised derivatives (table below). The replacements actually made were of these kinds: Codex home name, access-programme name; each became a placeholder in braces (for example `{codex-home-…}`, `{access programme}`) or a neutral phrase. Nothing else in them changed. The originals are preserved privately.
- `REGISTER.csv` is a derivative of the private source register: the bibliographic columns (gov_id, title, authors, year, venue, doi, arxiv, url, kind, family, license, aliases, read_in, cited_in, was_id); file paths, holdings, identity checks and procurement notes are left out. `read_in` and `cited_in` keep their references to rounds, notes and, in a few rows, the owner's Notion write-up. In the `url` column, 3 signed download links were removed and 23 publisher URLs lost their cookie-error parameters.
- `CODE-SOURCES.md` is generated from the private file register (repository URL, version, licence) and the published reports.

## Sanitised files

| File | Replacements | sha256 of the original | sha256 as published |
|---|---|---|---|
| `reviews/ROUND3-GAPS-2026-11-24.md` | Codex home name ×1 | `646d52c666b4e1f69b67b59eed68cf6780cd07c45d06224ddc2039cda12c5387` | `02e7e81e166aaeddb3f82c9474d7591a39ca731ee2283e9d860398c042eb89e9` |
| `rounds/code-review-round-3/archive/pilot-6.1-interrupted-20261119/README.md` | Codex home name ×1 | `7ada6ebd81acc82c2b036035e4d97fab16825e1e637d34a1918b27f2040ef779` | `bcd35334f9a255e128cbcc3bad7f4162eb45188d0a314154302199c1a48cf0be` |
| `rounds/round-6-library-reading/run/PASS2-REPORT.md` | access-programme name ×1 | `ae8ccd5a22f802c4b9aff3ed23f9a3e6f991df2407721e4a34789bc34b335b3d` | `e08f9502249c5d5017e8baeee625e24b010af4897008282b2d9e655d4b082548` |
| `rounds/round-6-library-reading/run/STATUS.csv` | access-programme name ×2 | `ce0815a1cd74bd0383578c289793b61036b407a40405ef6119873baf2bc191e9` | `31e7e24e050fbf13df526cbe9f95f547089608469684ec05052a49e010b5ca22` |

## Not published

948 tracked files under `rounds/` and `reviews/` were left out, by category (first matching rule):

- **held back by name (reasons below)**: 21 files.
- **library audit spreadsheet (binary)**: 1 files.
- **publication check reports (kept private; they quote masked examples of what they found)**: 5 files.
- **handoffs, briefs and usage records (operating instructions)**: 31 files.
- **scripts, tests and a source patch**: 72 files.
- **Codex home drafts (host configuration)**: 19 files.
- **prepared paper texts**: 259 files.
- **pinned inputs and manifests**: 26 files.
- **run state, raw logs and command-output files**: 503 files.
- **setup tests, fix logs and build reports (operating records)**: 11 files.

Held back by name, with the reason (numbers refer to the findings of the publication check and re-check):

- `reviews/AUDIT-round3-2026-11-20.md`: marks itself private; chat identifiers and local configuration [3, 6].
- `reviews/STATE-OF-RESEARCH-2026-11-23.md`: marks itself private; reproduces Linear issue comments and private page titles [4].
- `reviews/PHASE7-PLAN-CHECK-2026-11-25.json`: chat identifiers and quoted owner messages [3].
- `reviews/CON099-DRAFT-CHECK-2026-11-25.json`: quotes the owner's conversation at length [4].
- `reviews/CON099-FOLLOWUP-REVIEW-2026-11-25.json`: quotes Linear issue content.
- `reviews/LIBRARY-READING-PLAN-CHECK-2026-11-26.jsonl`: subagent routing records and Linear content.
- `reviews/RESEARCH-LIBRARY-HELD-MAP-2026-11-25.json`: quotes Linear issue content at length.
- `reviews/REGISTER-BUILD-REPORT-2026-11-24.md`: describes a search through personal files and backup locations [7].
- `reviews/NOMICLAW-GEE-CODEX-CHECK-2026-11-24.md`: embeds the Codex operating brief and session identifier [2, 5, 11].
- `reviews/SYNTHESIS-L28-CODEX-CHECK-2026-11-24.md`: embeds the Codex operating brief and session identifier [2, 5, 11].
- `reviews/PR79-CODEX-REVIEW-2026-11-25.md`: embeds the Codex operating brief and session identifier [2, 5].
- `reviews/PR79-CODEX-REVIEW-931a508-2026-11-25.md`: embeds the Codex operating brief and session identifier [2, 5].
- `reviews/PR79-CODEX-WHOLE-CHANGE-REVIEW-2026-11-25.md`: embeds the Codex operating brief and session identifier [2, 5].
- `reviews/PR80-CODEX-REVIEW-2026-11-25.md`: embeds the Codex operating brief and session identifier [2, 5].
- `reviews/emergence-anchor-case-2026-11-30/anchor-case.json`: pinned case input extracted from third-party data [9].
- `reviews/emergence-anchor-case-2026-11-30/anchor-run-output.txt`: raw planner output [8].
- `rounds/round-1-small-population/README.md`: points to a private Notion page [4].
- `rounds/round-6-library-reading/run/PASS2-REPORT-2.md`: account access route, provider routing and usage readings [6].
- `rounds/reading-round-2/IDENTITY-CHECK-round2.csv`: maps works to private reading copies with hashes (a manifest) [9].
- `rounds/code-review-round-5/checks/FABLE-RUN-CHECK-2026-11-28.md`: holds an unposted draft comment for a Linear issue; the owner has not accepted this check [4, 26].
- `rounds/round-5-library-reading/checks/VERSION-AUDIT-2026-11-27.md`: workflow identifier, session scratchpad, quoted owner requests and register operating instructions [28, 29].

Also left out: the research folder's own `README.md`, `AGENTS.md`, `process/`, `proposals/`, `inventory/`, `backups/`, `earlier-work/`, `CANDIDATES.csv`, `PATH-MAP.csv` and `REGISTER-FILES.csv` (private operating records), everything under `sources/` (paper files, prepared texts, third-party code), and the publication check reports.

Candidates for a later sanitised publication, on the owner's say: the round handoffs and briefs (they define the formats the checks refer to), the held-back reviews above, the library audit spreadsheet, and the scripts.

## Judgement calls

The checks asked for more than the rules above remove. These were left as they are, and the owner can decide otherwise:

- **Owner decisions attributed to chat, relayed owner instructions, and references to issue comments** stay. Examples: a
  status-ledger note `owner: "Go ahead"`; a review that opens `Recorded at the owner's request (chat, 2026-11-24: "Yes, record
  them")` (`reviews/ROUND3-GAPS-2026-11-24.md:3`); the library gap assessment relaying the owner's goal as given to the
  coordinating session. Concord's public documents record owner decisions that way (`AGENTS.md`, `DECISIONS.md`), and the
  owner's rule requires every stated decision to name where it came from. Files that reproduce the owner's conversation at
  length, or quote Linear issue content, are held back (list above).
- **Masked access-programme notes** in `rounds/round-6-library-reading/run/PASS2-REPORT.md:193` and `run/STATUS.csv:416,424`
  stay. With the programme's name replaced, the report line says that one task's two first attempts were rejected because the
  session lacked the access programme, and the two ledger rows record that task's attempts and its re-check with the timestamps,
  model names, effort settings, the owner's `Go ahead` and the promotion that this ledger carries for its tasks. The report that
  discussed the account's access route and gave quota and credit readings (`run/PASS2-REPORT-2.md`) is held back.
- **Account readings** appeared in two run reports: `run/PASS2-REPORT-2.md` (held back) and the Checks-on-power `RUN-REPORT.md`,
  which was edited in the private folder before this build to drop its quota, reset-time and credit-balance readings (the file
  says so at its line 37). Run metadata stays: session counts, start and end times, token totals, model names, and the statement
  that the runs used no API billing.
- **Where the models are named.** Round 2, round 6 and the synthesis name the writing and checking models in their reports;
  round 3's are in `reviews/ROUND3-GAPS-2026-11-24.md`; the round 5 reading and the code reviews of rounds 5 and 7 name roles
  in their run reports, and the private Codex configuration of all three assigned GPT-6.2 Sol to the readers and GPT-6.2 Astra
  to the verifiers; the round 5 code-review reports also name the Claude models that checked and corrected them. Token totals
  stay where documents have them (for example `reviews/SYNTHESIS-CHECK-round3-2026-11-24.md:108`).
- **Linear and Notion as product names** stay (issue numbers, "the owner's Notion write-up"); workspace names and links do
  not appear.
- **Quotations over fifteen words** are listed below rather than edited: the quotations stay as their authors left them (the
  only text changes made anywhere are the placeholder replacements listed above). The round 4 reading list declares at its line
  10 that its "Reason" column quotes the bibliography's one-line notes; those unmarked cells are not counted (one, at line 241,
  has sixteen words).

## Quotations over fifteen words

Quotations marked with quotation marks in the Markdown files (1), as file, line and word count; counted as whitespace-separated words containing a letter or digit. Unmarked quoted table cells (see the judgement calls) are not counted:

- `rounds/round-4-human-vs-agent/PAPERS-FOR-HUMAN-VS-AGENT-QUESTION-2026-11-23.md:8` (17)

JSONL files (claims and verification flags) whose `quote` fields exceed fifteen words (15 fields in 7 files):

- `rounds/reading-round-2/verify/V-1.flags.jsonl` (1)
- `rounds/reading-round-2/verify/VP.flags.jsonl` (1)
- `rounds/reading-round-2/verify/VS.flags.jsonl` (3)
- `rounds/reading-round-2/verify/XV-1.flags.jsonl` (1)
- `rounds/reading-round-2/verify/XVS.flags.jsonl` (3)
- `rounds/reading-round-2/verify/archive/VS.pre-GOV103.flags.jsonl` (3)
- `rounds/reading-round-2/verify/archive/XVS.pre-GOV103.flags.jsonl` (3)

## Scan

Credential patterns and private markers (`SECRET_PATTERNS`, `PRIVATE_RE` in the build script) over every text file under `research/` except `jon127/` and this record: 0 hits.

## Additional publication · 21 December 2026

The counts above describe the December 1 snapshot. The [memory and voting study](rounds/synthesis-all-rounds/memory/RUN-REPORT.md) adds ten files. The three corrected studies and their six checks and rechecks match private research revision 596bec20e6abac4d79e1a739a5aec4d081a33f52 byte for byte. The four minor qualifications in the rechecks remain visible. The corresponding ten checks-on-power files already matched the earlier source and were left in place.

The public run report summarizes the steps and limits and retains the material findings. It omits local operations, private coordination and account details. Its original SHA-256 is e4f61d40c2ce6f5627d5eed02f081a50f2cd1b13fd1b39fb210382ab71d620dc and its publication SHA-256 is 125ed7a4680840e66674e1c73b8172947f68c0c2e49dfb335290cd7789a55ef9. Drafts, logs, scripts and inputs remain outside this update. The source revision identifies provenance only. The published files can be read without access to that repository.

The incremental check reused the original publication script’s exclusions, replacements and credential and privacy checks on an explicit list of files. The full December 1 export was not regenerated. Publication does not establish acceptance of any recommendation.

## Implementation index · 21 December 2026

The [implementation research guide](rounds/synthesis-all-rounds/working-government/README.md) and its six companion documents are sanitized derivatives of private research revision 8841959c596076c72e7e37d6c533864463d8fdeb. The guide reorganizes the requirements, architecture assessment, ballot proposal and two research maps around public sources. It replaces private references with published decision, code and report links. It summarizes the synthetic examples and unresolved review limits.

The original inventory, work tracker, issue text, handoffs, raw responses, prototype files, third-party inputs and private paths remain outside this publication. The comparison topics are navigation aids. The full later comparison reports and review records are outside this update. No decision change.

## Identity requirements and source links · 23 December 2026

The [identity PRD](rounds/synthesis-all-rounds/working-government/identity.md) is a new proposal. It uses the [Concord implementation baseline](https://github.com/ptown16801-lang/concord/tree/c356dc75fc3f6b2f644d9d3d93ed1930876bbba6), the existing research guide and the [separate public edition of rounds 8–10](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md). It separates a synthetic reference assignment from implementation and acceptance of a live protected reader. No runtime was built or tested for this publication.

The evidence table now links each comparison unit to its sources, later findings and available tests. The original inventory and historical registry remain unchanged. The two Moltbook rows now point to the decision on participant boundaries. The founders row points to the decision that leaves the number open. The source guide adds publication links without replacing the editions used for the experiments. No decision change.
