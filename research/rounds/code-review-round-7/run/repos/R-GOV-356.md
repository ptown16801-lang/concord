# R-GOV-356 — GOV-356 in-paper copy

## Repository

GOV-356. Code root `sources/third-party-code/round2-code/in-paper-code`. Reviewed file `GOV-356.md`. Code commit `round 2 copy`. Licence designation in-paper copy.

## A. Code against paper

| Item | Paper says | Code does | Verdict |
| --- | --- | --- | --- |
| A1.1 Transcription: Appendix A.2 GPT-5 prompt | [paper] Appendix A.2 prints a single extraction prompt with seven requirements and a JSON output example (GOV-356, p. 13). | [code] The instruction, task, all seven requirements, and output example match the arXiv HTML after decoding entities and normalizing whitespace. The PDF wraps the same template differently. `GOV-356.md:5-25` | match |
| A1.2 Extraction model | [paper] The authors used GPT-5 to propose themes (GOV-356, p. 7). | [code] The listing identifies the template as GPT-5's. The model invocation and its configuration are not present. `GOV-356.md:5-12` | match |
| A1.3 Balanced input per community | [paper] Extraction uses 100 posts per matched community, 50 from each platform (GOV-356, p. 7). | [code] The prompt specifies one community and a 50/50 split of 100 sampled posts. `GOV-356.md:8-12` | match |
| A1.4 Random selection | [paper] The authors sampled 50 posts randomly from each platform for each matched community (GOV-356, p. 7). | [code] [none] The prompt presupposes sampled posts. A random sampler and the sampled posts are not present in the copy. `GOV-356.md:8-25` | not in code |
| A1.5 Number and purpose of model proposals | [paper] The GPT-5 stage proposes central themes shared by the two platforms and yields 15 curated terms per community after review (GOV-356, p. 7). | [code] The prompt requests exactly 15 concepts and prioritizes themes central and recurring on both platforms. `GOV-356.md:10-16` | match |
| A1.6 Lexical and output requirements | [paper] The Appendix A.2 template asks for short lowercase anchors, excludes specified noise, and requests a JSON object with the community and its anchors (GOV-356, p. 13). | [code] The template gives those constraints, including a topic-level restriction with an exception for central named entities. No mechanical filter or validator accompanies them. `GOV-356.md:13-25` | match |
| A1.7 Manual validation | [paper] Methods credits the first and second authors with validation. The measurement caveats credit a single author (GOV-356, p. 7, and GOV-356, p. 11). | [code] [none] No manual validation procedure, reviewer count, or review record is present in the copy. `GOV-356.md:5-25` | not in code |
| A1.8 Final anchor selection | [paper] The authors combine curated anchors with shared top TF-IDF terms, filter for minimum distinct-author support on both platforms, and retain 15 per community (GOV-356, p. 7). | [code] [none] The listing requests the model's proposals. The TF-IDF computation, union, support filter and final selection rule are not present. `GOV-356.md:8-25` | not in code |
| A1.9 Final anchor lists | [paper] Appendix A.2 prints 15 curated anchors for each of the five communities (GOV-356, p. 13). | [code] [none] The copy ends the prompt with illustrative placeholders. The five lists printed after the prompt are not present. `GOV-356.md:22-27` | not in code |
| A1.10 Observational setting and corpus | [paper] The study compares five matched communities on Moltbook and Reddit from January 27 through February 9, 2026, with 5,042 Moltbook authors and 81,083 Reddit authors. Moltbook authors vary in model and configuration (GOV-356, p. 1, GOV-356, p. 3, GOV-356, p. 4, and GOV-356, p. 10). | [code] [none] The prompt denotes two generic platforms and one input community. The named pairs, observation window, author census, platform configurations and data collection are not present. `GOV-356.md:8-12` | not in code |
| A1.11 Semantic evaluation | [paper] RQ3 uses all-MiniLM-L6-v2 contextual embeddings, centroid cosine distance, within-platform spread, standardized shift, and one-sided Mann-Whitney U tests. The sensitivity analysis applies author caps and excludes the most active 1% (GOV-356, p. 7, and GOV-356, p. 15). | [code] [none] Context extraction, encoding, aggregation, statistical tests, and sensitivity runs are not present. `GOV-356.md:5-27` | not in code |
| A1.12 Participation evaluation | [paper] RQ1 measures per-author Gini, fits activity distributions, and counts cross-community authors (GOV-356, p. 4, and GOV-356, p. 15). | [code] [none] Author counting and participation analyses are not present in the extraction template. `GOV-356.md:5-27` | not in code |
| A1.13 Linguistic evaluation | [paper] RQ2 uses LIWC-2015, readability and surface metrics, and pragmatic keyword rates. The detection experiment uses linguistic and TF-IDF features with logistic regression and XGBoost (GOV-356, p. 4, GOV-356, p. 5, GOV-356, p. 6, and GOV-356, p. 13). | [code] [none] Feature extraction, the Appendix A.1 marker lists and CDI formula, training, and scoring are not present. `GOV-356.md:5-27` | not in code |
| A1.14 Community and author distinctiveness | [paper] RQ4 uses unigram Jensen-Shannon divergence, TF-IDF vocabulary overlap and topic classification, and evaluates within-author style and author attribution (GOV-356, p. 8, and GOV-356, p. 9). | [code] [none] Vocabulary comparison, classifier code, and stylistic analyses are not present. `GOV-356.md:5-27` | not in code |

### Bugs, workarounds and dropped approaches

- [code] [none] The JSON example uses a literal ellipsis to stand in for intermediate entries. (inference) Parsing that example verbatim would fail. There is no parser, output-count check, retry path, TODO, disabled code, or alternate implementation in the copy. `GOV-356.md:5-27`
- [paper] The paper identifies longitudinal crawls, a generic LLM baseline, and misinformation and hate-speech comparisons as future or uncollected work (GOV-356, p. 10, and GOV-356, p. 11).

### Missing for reproduction

- [code] [paper] (inference) Recreating the model calls requires the corpus snapshot and exact sampled post IDs or sampling procedure and seed, the ordering, preprocessing and serialization of the posts, and the GPT-5 snapshot, call settings and provider access. The paper names the Moltbook crawl and Arctic Shift, and Appendix A.10 directs researchers to the authors for access to the Reddit data used. No credential field or setup is shown. `GOV-356.md:5-25` (GOV-356, p. 3, GOV-356, p. 7, and GOV-356, p. 15).
- [code] [paper] (inference) Reproducing the anchor selection requires the raw GPT-5 responses, manual review criteria and edits, and the shared TF-IDF ranking settings, author-support threshold, and rule for choosing or ordering the final 15 after filtering. Appendix A.2 provides published anchor lists. `GOV-356.md:8-25` (GOV-356, p. 7, GOV-356, p. 11, and GOV-356, p. 13).
- [code] [paper] (inference) Recreating the reported statistics requires the analysis code or equivalent settings, including exact context-span extraction and match rules, context sampling and cap implementation, embedding model revision, and the feature, classifier and split settings for the other analyses. Appendix A.10 says the authors intend to release experiment code upon acceptance. `GOV-356.md:5-27` (GOV-356, p. 5, GOV-356, p. 7, GOV-356, p. 8, GOV-356, p. 13, and GOV-356, p. 15).

### Logs and results in the repository

- [code] [none] The complete copy contains a prompt template, an illustrative response shape, and an extraction note. No API responses, run logs, stored successes or failures, or experiment exports are present. Appendix A.2's five anchor lists and the paper's aggregate results are published separately from the copy. `GOV-356.md:1-27` (GOV-356, p. 7, GOV-356, p. 13, and GOV-356, p. 15).

## C. Note claims against code

Not applicable: no pinned note for GOV-356.

## B. Record-keeping

| Area | What the code does | Notes |
| --- | --- | --- |
| B1 Storage | [code] [none] The Markdown holds the static template, which requests a JSON response. No persistence mechanism is present. `GOV-356.md:5-25` | The JSON is an output format specification. |
| B2 History | [code] [none] Event logs, history retention, and replay are not present in the prompt copy. `GOV-356.md:5-25` | |
| B3 Checkpoints and failures | [code] [none] Resume, checkpoint, retry, and error handling are not present in the prompt copy. `GOV-356.md:5-25` | |
| B4 Identity and names | [code] [none] A community name is requested for the response. Agent IDs, name assignment and stability rules are not present. `GOV-356.md:17-24` | The anchor instructions exclude usernames as platform artifacts. |
| B5 Relationships | [code] [none] The prompt groups input posts by one matched community and two source platforms. No membership-change, network-edge, role, or reputation records are present. `GOV-356.md:8-16` | |
| B6 Separation and privacy | [code] [none] The prompt asks for usernames and URLs to be excluded from anchors. Input redaction, access control, and per-agent stores are not present. `GOV-356.md:8-24` | The exclusion applies to the requested concepts. |
| B7 References between records | [code] [none] The response shape associates anchors with a community name. Post IDs, links to source records, and version pointers are not present. `GOV-356.md:22-25` | |
| B8 Messages | [code] [none] The prompt presupposes sampled posts. Message records, author and recipient fields, delivery state and ordering rules are not present. `GOV-356.md:8-25` | |
| B9 Prompts and context | [code] The static extraction prompt is printed and describes its expected input counts. Filled prompts, the source posts, and provenance for each actual model call are not present. `GOV-356.md:5-25` | The template concerns research analysis. Moltbook agent prompts are not present. |

## Findings outside the questions

- [paper] The RQ3 Methods section credits two authors with validating GPT-5 anchors. The measurement caveats credit one author (GOV-356, p. 7, and GOV-356, p. 11).
- [paper] Table 3 gives Offmychest a centroid cosine distance of 0.345. The Table A8 baseline for mean centroid cosine distance is 0.317 and specifies a cap of 200 usage contexts per anchor (GOV-356, p. 7, and GOV-356, p. 15). (inference) The table values cannot be used interchangeably to check replication.

## Coverage log

- Read all 27 lines of the GOV-356 in-paper copy, the prepared 15-page PDF text, and the matching arXiv HTML's methods and Appendix A.2. Compared the blockquote in HTML against the fenced copy after decoding entities and normalizing whitespace. Checked the Appendix A.1 formula and Appendix A.2 layout in the prepared PDF text.
- Searched the HTML for marked listings and prompts. The remaining blockquote is the introduction's epigraph. The other Appendix A.2 lists are published analysis terms. Figure 1 is a platform screenshot. No extra code listing was identified in the paper's other figures or appendices. No data or experimental code was accessed or run.

## Problems

- The `rg` executable was unavailable. Used `grep` and read-only local text parsing.
