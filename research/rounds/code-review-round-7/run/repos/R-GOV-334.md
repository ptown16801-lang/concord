# R-GOV-334 — GOV-334 in-paper copy

## Repository

- GOV ID GOV-334. Code root `sources/third-party-code/round2-code/in-paper-code`; file `GOV-334.md`. The recorded code commit is `round 2 copy`. Licence entry is in-paper copy.

## A. Code against paper

| Item | Paper says | Code does | Verdict |
|---|---|---|---|
| A1.1 Transcription: Section 2.3 reflection questions | [paper] The three questions appear together in the Section 2.3 prose. GOV-334, p. 3. | [code] All three have the same wording, order and question marks as the local arXiv HTML and the PDF. The copy puts each on its own line and omits the enclosing prose punctuation. `GOV-334.md:7-15`. | match |
| A1.2 Reflection task | [paper] The evaluation asks selected agents to reflect on their actions and what they accomplished during debate. GOV-334, p. 3. | [code] The three questions solicit a description of the agent's actions, the senators it agreed and disagreed with most, and perceived progress and obstacles. `GOV-334.md:12-14`. | match |
| A1.3 Committee environment | [paper] The simulation represents the 2024 U.S. Senate Select Committee on Intelligence. GOV-334, p. 2. | [code] [none] The question about committee activity does not specify the committee or year. No environment setup appears in the copy. `GOV-334.md:5-15`. | not in code |
| A1.4 Agent roster | [paper] The methods limit the simulation to six senators, Mark Warner, Marco Rubio, Susan Collins, John Cornyn, Ron Wyden and Martin Heinrich. GOV-334, p. 2. | [code] [none] The prompt names no participant. No agent creation or roster appears in the copy. `GOV-334.md:5-15`. | not in code |
| A1.5 Persona attributes | [paper] A JSON file stores name, years of service, party, traits and policies for each senator. GOV-334, p. 2. | [code] [none] The copy includes no persona file, schema or example object. `GOV-334.md:5-15`. | not in code |
| A1.6 Persona-generation model | [paper] The authors used GPT-3.5 via the OpenAI API to generate policies and traits. GOV-334, p. 2. | [code] [none] No model or API call appears. `GOV-334.md:5-15`. | not in code |
| A1.7 Debate and reflection model | [paper] The model identification on the methods page applies to generating persona policies and traits. The debate and reflection methods give no separate model identification. GOV-334, p. 2. GOV-334, p. 3. | [code] [none] The questions give no model name, version or settings for debate or reflection. `GOV-334.md:7-15`. | unclear |
| A1.8 Scenario prompts | [paper] The authors provided scenario prompts for Russia's invasion of Ukraine and for proposals for a needed bill. GOV-334, p. 2. | [code] [none] The only copied prompt is the reflection questionnaire. No scenario wording appears. `GOV-334.md:7-17`. | not in code |
| A1.9 Debate turns | [paper] Each agent can state a position and respond to other agents during conversation cycles. GOV-334, p. 2. | [code] [none] The questions refer to activity during committee. No turn scheduler, routing or debate rules appear. `GOV-334.md:5-15`. | not in code |
| A1.10 Debate length | [paper] Section 2.2 specifies three rounds of conversation cycles before questioning and evaluation. GOV-334, p. 2. | [code] [none] No loop, cycle count or stopping condition appears. `GOV-334.md:5-15`. | not in code |
| A1.11 Reflection timing | [paper] Section 2.1 describes questioning at the end of the simulation, Section 2.2 after three rounds, and Section 2.3 at the end of each conversation cycle. GOV-334, p. 2. GOV-334, p. 3. | [code] [none] The questions do not identify the point in the run at which they are asked. `GOV-334.md:7-15`. | unclear |
| A1.12 Memory writes | [paper] Each agent has a JSON memory list that stores its interpretation of the current conversation at each step. GOV-334, p. 2. | [code] [none] No memory entry, update rule or write appears. `GOV-334.md:5-15`. | not in code |
| A1.13 Memory reads | [paper] Debate and reflection use the same memory stream for each agent. GOV-334, p. 2. | [code] [none] The questions contain no explicit reference to the list or directions for retrieving memories or adding them to context. `GOV-334.md:7-15`. | not in code |
| A1.14 Reflection sampling | [paper] The authors randomly selected agents to answer the reflection questions. GOV-334, p. 3. | [code] [none] The questions give no sampling procedure or sample size. `GOV-334.md:7-15`. | not in code |
| A1.15 Reflection assessment | [paper] Responses were examined for accuracy, depth and consistency with observed behavior. GOV-334, p. 3. | [code] [none] The copy contains questions directed to agents. It has no rater instructions or scoring implementation. `GOV-334.md:7-15`. | not in code |
| A1.16 Believability ratings | [paper] Two domain experts, a high school government teacher and a former congressional staffer, rated simulations on a 0–10 scale. GOV-334, p. 3. | [code] [none] No expert scoring scale or rating form appears. `GOV-334.md:5-15`. | not in code |
| A1.17 Expert evaluation repetitions | [paper] The entire simulation was run ten times for the quantitative evaluation, with experts assigning a single score to each round. GOV-334, p. 3. | [code] [none] There is no run repetition or score-collection procedure. `GOV-334.md:5-15`. | not in code |
| A1.18 Inter-observer agreement | [paper] Agreement was assessed by Pearson correlation. GOV-334, p. 3. | [code] [none] No analysis implementation appears. `GOV-334.md:5-15`. | not in code |
| A1.19 Perturbations | [paper] The authors introduced perturbations to both scenarios and examined subsequent interactions qualitatively. Figure 2 shows a warning about an imminent Russian overrun of Ukraine attributed to Chairman Warner. GOV-334, p. 3. GOV-334, p. 4. | [code] [none] The copy has no perturbation prompt, trigger or observation procedure. `GOV-334.md:5-17`. | not in code |
| A1.20 Decision rule | [paper] The Ukraine example reports consensus on an emergency aid package. Neither the method description nor the example specifies a formal vote or computational consensus criterion. GOV-334, p. 2. GOV-334, p. 4. | [code] [none] The questions measure perceived progress and agreement. No vote or consensus rule appears. `GOV-334.md:7-15`. | not in code |

### Bugs, workarounds and dropped approaches

- [code] [none] Implementation bugs, TODOs, fallbacks, disabled switches and duplicate implementations cannot be inspected in the three-question copy. `GOV-334.md:5-19`.
- [paper] The authors name resource constraints as the reason for limiting the simulated committee to six selected senators. They propose expanding to the full Congress in future work. GOV-334, p. 2. GOV-334, p. 5.

### Missing for reproduction

- [paper] [code] (inference) An implementer would need the persona-generation prompts and complete persona records, the exact model snapshot and generation settings for each kind of call, the debate and reflection model choices, and the API configuration for reproducing the reported OpenAI calls. The paper describes the persona model and example output. The copy supplies only reflection questions. GOV-334, p. 2. GOV-334, p. 3. `GOV-334.md:5-17`.
- [paper] [code] (inference) Rebuilding debate requires the full scenario and perturbation inputs, their timing, the agent turn schedule and any consensus or stopping criteria. Reproducing reflection also requires the memory entry format, update and retrieval logic, full prompt assembly, exact questioning cadence, sample size and randomization details. GOV-334, p. 2. GOV-334, p. 3. GOV-334, p. 4. `GOV-334.md:5-17`.
- [paper] [code] (inference) Checking the evaluations requires the complete run transcripts and paired expert scores, the definition of a scored round, the materials and instructions the experts received, and the exact Pearson test configuration. Qualitative replication also requires details of how reflection quality and bipartisanship were judged. GOV-334, p. 3. GOV-334, p. 4. `GOV-334.md:5-19`.

### Logs and results in the repository

- [code] [none] The held file has no run logs, saved responses, failure records or scores to sample. `GOV-334.md:1-19`.
- [paper] The publication provides two reflection excerpts, representative dialogue before and after the Ukraine perturbation, and aggregate ratings and correlations in Table 1. The examples span polarized debate before the intervention and agreement afterward. The paper supplies no corresponding full run logs or individual expert score records. GOV-334, p. 3. GOV-334, p. 4.

## C. Note claims against code

Not applicable: no pinned note for GOV-334.

## B. Record-keeping

| Area | What the code does | Notes |
|---|---|---|
| B1 Storage | [code] [none] Storage is not present in the prompt text. `GOV-334.md:5-15`. | [paper] The paper describes senator persona files and per-agent memory lists in JSON. It calls the persona record a file but does not establish how memory lists are persisted. GOV-334, p. 2. |
| B2 History | [code] [none] History writes and replay are not present in the copy. `GOV-334.md:5-15`. | [paper] The memory stores agent interpretations at each step. The paper gives no append, overwrite or replay rules and does not specify capture of every raw event. GOV-334, p. 2. |
| B3 Checkpoints and failures | [code] [none] Checkpoints, resume behavior and handling of failed calls or writes are not present. `GOV-334.md:5-19`. | [none] No recovery mechanism appears in the copied material. |
| B4 Identity and names | [code] [none] The second question asks respondents to identify other senators, but no ID assignment or persistence appears. `GOV-334.md:12-14`. | [paper] The persona data includes name and party. Stable machine identifiers across runs or restarts are unspecified. GOV-334, p. 2. |
| B5 Relationships | [code] The questionnaire asks for self-reported agreement and disagreement. [none] No relationship record or update appears. `GOV-334.md:12-14`. | [paper] Party and committee membership are described as persona and scenario information. No change history is specified. GOV-334, p. 2. |
| B6 Separation and privacy | [code] [none] Access checks, privacy rules and isolated stores are not present. `GOV-334.md:5-15`. | [paper] The authors assign each agent its own memory list. The paper does not specify whether or how access to other lists is blocked. GOV-334, p. 2. |
| B7 References between records | [code] [none] Record IDs, paths, links and versions are not present in the copied prompt. `GOV-334.md:7-15`. | [none] The prompt supplies no link from a response to a memory entry or transcript. |
| B8 Messages | [code] [none] Message records, sender and recipient fields, delivery and ordering rules are not present. `GOV-334.md:5-15`. | [paper] The paper describes conversational replies and shows dialogue attributed to speakers in Figure 2. This does not specify a stored message format. GOV-334, p. 2. GOV-334, p. 4. |
| B9 Prompts and context | [code] The copy preserves the three reflection question strings. [none] No run-time prompt or context saving is shown. `GOV-334.md:7-17`. | [paper] The same agent memory informs debate and reflection. Context construction, message roles and retention of the assembled inputs remain unspecified. GOV-334, p. 2. GOV-334, p. 3. |

## Findings outside the questions

- [paper] Cotton appears in the Ukraine results narrative and in the post-perturbation dialogue in Figure 2. He is absent from the six-person methods roster. (inference) The visible record leaves the roster for that example unclear. GOV-334, p. 2. GOV-334, p. 4.
- [paper] The text points to Figure 1 for representative perturbation dialogue. Figure 1 is the study overview and Figure 2 contains the dialogue. GOV-334, p. 2. GOV-334, p. 4.
- [paper] Section 3.2 prints a significance bound of p < 0.5, and Table 1 reports p-values of 0.03 and 0.02. (inference) The stated bound may be a typographical error. GOV-334, p. 3. GOV-334, p. 4.

## Coverage log

- Read the whole `GOV-334.md:1-19` and the five-page prepared text. Checked the local arXiv HTML for the three-question passage and other listings. Visually checked PDF pages 2–4 for both figures, Table 1 and the quoted questions. Figure 1 is a workflow diagram and Figure 2 contains illustrative dialogue, including the perturbation statement. Neither figure supplies a runnable listing or schema. No bulk data or executable repository was part of this assignment.

## Problems

- The initial search command could not run because the environment lacks rg. A fallback text search succeeded and all assigned sources were read.
- Unexpected paper details are the differing reflection schedules, Cotton's appearance outside the methods roster, the figure cross-reference and the printed significance bound.
