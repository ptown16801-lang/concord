# R-GOV-332 — GOV-332 in-paper copy
## Repository

- GOV ID `GOV-332`. Code root `sources/third-party-code/round2-code/in-paper-code`. Copy status in the manifest `round 2 copy`. Licence entry is in-paper copy.
- The copy contains one algorithm and five prompt templates. [code] [docs] `GOV-332.md:1-12` `GOV-332.md:27-54` `GOV-332.md:56-83` `GOV-332.md:85-137`

## A. Code against paper

| Item | Paper says | Code does | Verdict |
| --- | --- | --- | --- |
| A1.1 Transcription: Algorithm 1 | [paper] Algorithm 1 prints the two nested loops and their policy updates. GOV-332, p. 6. | [code] The operations and formulas match the HTML and the copy follows the PDF numbering and nesting. HTML line tags are offset where numbering appears. Differences in presentation do not change the algorithm. `GOV-332.md:7-25` | match |
| A1.2 Transcription: Initial Query | [paper] Appendix A supplies the initial query with system and user text. GOV-332, p. 12. | [code] Matches the HTML wording, placeholders and response tags. The PDF places the importance field on the same line as the explanation. `GOV-332.md:27-54` | match |
| A1.3 Transcription: Follow Up Query | [paper] Appendix A supplies the query after disagreement. GOV-332, p. 12. | [code] Matches the HTML wording, placeholders and response tags, with line breaks as formatting. `GOV-332.md:56-83` | match |
| A1.4 Transcription: Ask for Statement Refinement | [paper] Appendix A supplies the refinement query. GOV-332, p. 12. | [code] Matches the HTML wording and response tags, with line breaks as formatting. `GOV-332.md:85-98` | match |
| A1.5 Transcription: Ask for Compromise | [paper] Appendix A supplies the query for choosing a prior statement to concede. GOV-332, p. 12. | [code] Matches the HTML wording, including the repeated word in the context, the list placeholder and response tags. `GOV-332.md:100-115` | match |
| A1.6 Transcription: Compromise Follow Up | [paper] Appendix A supplies the response query for a proposed trade. GOV-332, p. 13. | [code] Matches the HTML wording, placeholders and response tags. The PDF wraps the context opening and the first field onto the same line. `GOV-332.md:117-137` | match |
| A1.7 Agent count and roles | [paper] The task assumes two parties, and agents represent the political parties. GOV-332, p. 3 and GOV-332, p. 5. | [code] The initial template casts one representative opposite one counterpart. Algorithm 1 abstracts away agent creation and scheduling. `GOV-332.md:12-24` `GOV-332.md:30-41` | match |
| A1.8 Negotiation inputs | [paper] Six European cases use party manifesto statements as negotiation inputs and the corresponding coalition agreements as the basis for gold labels. GOV-332, p. 3, GOV-332, p. 4 and GOV-332, p. 5. | [code] [none] The statements and party names stand in as placeholders. Actual cases, corpora and labels are absent from Algorithm 1 and Appendix A. `GOV-332.md:12-24` `GOV-332.md:30-41` | not in code |
| A1.9 Two levels of decisions | [paper] An agent chooses which manifesto statement to negotiate at the high level and what action to take on it at the low level, based on observed state. GOV-332, p. 6. | [code] The outer policy selects a statement from observed state. The inner policy selects a negotiation action after observing state. `GOV-332.md:13-18` | match |
| A1.10 High-level horizon | [paper] The high-level horizon is the total number of statements to discuss. GOV-332, p. 6. | [code] [none] The outer loop uses a symbolic upper bound. Computing the bound from the statement pool is absent from Algorithm 1 and the templates. `GOV-332.md:12-24` `GOV-332.md:27-54` | not in code |
| A1.11 Low-level round cap | [paper] The maximum is three rounds per statement. GOV-332, p. 6 and GOV-332, p. 9. | [code] [none] The inner loop is bounded symbolically. The value three is absent from Algorithm 1 and the five prompts. `GOV-332.md:13-18` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.12 Early termination | [paper] A state-based termination function can end the low-level policy early when the parties agree. GOV-332, p. 6. | [code] The pseudocode tests the function before choosing an action and breaks if it returns true. The listing leaves the agreement predicate abstract. `GOV-332.md:15-18` | match |
| A1.13 Support and opposition | [paper] Support and opposition indicate whether a party accepts inclusion of a statement. GOV-332, p. 6. | [code] The initial query asks for a binary stance. The follow-up also offers those stances among its four choices. `GOV-332.md:36-53` `GOV-332.md:59-82` | match |
| A1.14 Refinement | [paper] Refinement proposes revised wording. GOV-332, p. 6. | [code] The follow-up includes refinement and the dedicated prompt solicits a new wording reflecting the parties' priorities. `GOV-332.md:64-82` `GOV-332.md:85-98` | match |
| A1.15 Compromise | [paper] An agent can change its position on a previously opposed statement to bargain over its current one. GOV-332, p. 6. | [code] The prompts solicit a concession from the prior opposition list and present the resulting conditional trade to the other party. `GOV-332.md:64-82` `GOV-332.md:100-137` | match |
| A1.16 Low-level trajectory | [paper] The low-level trajectory alternates states and actions and ends with a state. GOV-332, p. 6. | [code] The low-level tuple has that structure. `GOV-332.md:19` | match |
| A1.17 High-level trajectory | [paper] The prose interleaves states, actions and low-level subtrajectories in the high-level trajectory. GOV-332, p. 6. | [code] Algorithm 1 shows state and p-symbol pairs with no explicit low-level subtrajectory fields. `GOV-332.md:19-24` | differs |
| A1.18 Policy updates | [paper] Agents execute the high- and low-level σ policies. At each iteration, Critique uses the respective trajectory and reward to update each policy. GOV-332, p. 6. | [code] Both Critique calls take the respective trajectory and reward and assign the result to σ, while statement and action selection call π. Algorithm 1 leaves the relationship between the symbols unspecified. (inference) Whether subsequent choices use the Critique updates is unclear. `GOV-332.md:14-24` | unclear |
| A1.19 Reward inputs | [paper] The prose gives state-action inputs for the low-level reward and state-statement inputs for the high-level reward. GOV-332, p. 6. | [code] Both calls in Algorithm 1 take trajectories directly. `GOV-332.md:19-24` | differs |
| A1.20 Low-level reward computation | [paper] The low-level reward indicates whether the previous negotiation round succeeded, represented in natural language. GOV-332, p. 6. | [code] [none] The pseudocode names the natural-language result and calls a reward function. The function body and success-to-text conversion are absent from the algorithm and prompts. `GOV-332.md:15-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.21 High-level reward computation | [paper] The high-level reward depends on overall accuracy against the ground truth. GOV-332, p. 6 and GOV-332, p. 7. | [code] [none] The call names an abstract reward function. Ground-truth access and the accuracy calculation are absent from the algorithm and prompts. `GOV-332.md:22-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.22 Model engines | [paper] Experiments use gpt-3.5-turbo and LLaMa 7B and 13B chat models. The appendix presents GPT templates and says LLaMa uses adapted versions. GOV-332, p. 6 and GOV-332, p. 11. | [code] [none] The five templates match the published GPT versions. Client calls, engine selection and model-specific adaptations are absent from the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.23 Temperature | [paper] Experiments use temperature 0.5. GOV-332, p. 7. | [code] [none] No sampling settings appear in the algorithm or templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.24 Seed | [paper] The stated random seed is 111. GOV-332, p. 7. | [code] [none] No seed or random number generator appears in the algorithm or templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.25 Annotation pipeline | [paper] GPT-4 labels statements using FAISS-retrieved coalition agreement passages selected by cosine similarity with OpenAI text-embedding-ada-002. GOV-332, p. 4 and GOV-332, p. 5. | [code] [none] The annotation prompt and retrieval pipeline are absent from the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.26 Prediction labels | [paper] Each manifesto statement receives one of three inclusion labels. GOV-332, p. 3. | [code] [none] The prompts request stances, revised wording or a statement selection. No mapping from a negotiation outcome to the three labels appears in Algorithm 1 or the prompts. `GOV-332.md:12-24` `GOV-332.md:43-82` `GOV-332.md:85-137` | not in code |
| A1.27 Evaluation | [paper] The stated evaluation is macro F1 against gold inclusion labels. GOV-332, p. 3 and GOV-332, p. 7. | [code] [none] No metric calculation appears in Algorithm 1 or the prompts. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.28 Policy ablations | [paper] HMDP-LO randomly selects the next statement and retains the low-level policy. HMDP-Base uses local statement information and drops both learned policies. GOV-332, p. 7. | [code] [none] Algorithm 1 retains both policy levels. Separate ablation logic and configurations are absent from the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |
| A1.29 Simulation baselines | [paper] Classifier predicts inclusion directly. OpenNeg uses open-ended discussion for three rounds and an external LLM to judge agreement. GOV-332, p. 8. | [code] [none] Neither baseline workflow or its prompts appear in the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | not in code |

### Bugs, workarounds and dropped approaches

- [paper] The error analysis describes generated statement IDs outside the provided list. [code] [none] The compromise template asks the agent to choose from a supplied list. Neither it nor Algorithm 1 gives validation, retries or a fallback. GOV-332, p. 7 and GOV-332, p. 8. `GOV-332.md:12-24` `GOV-332.md:100-115`
- [code] [none] No TODOs, comment-disabled approaches, unused switches or duplicate implementations appear in the single copy. [paper] The ablations and baselines are reported as evaluated variants. `GOV-332.md:1-24` `GOV-332.md:27-83` `GOV-332.md:85-139` GOV-332, p. 7 and GOV-332, p. 8.

### Missing for reproduction

- [paper] [code] An implementer still needs the case manifests and gold labels as used, the annotation prompt, the exact retrieval count and index configuration, and preprocessing and data selection details. The paper identifies the upstream datasets, embedding model and annotator. GOV-332, p. 4 and GOV-332, p. 5. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137`
- [paper] [code] Recreating negotiation runs requires executable turn scheduling, state transitions and agreement rules, high-level selection and Critique prompts or policy implementations, statement-importance scores and how they were obtained, and the rules that construct and update reflection and context. GOV-332, p. 6. `GOV-332.md:12-24` `GOV-332.md:36-53` `GOV-332.md:59-82`
- [paper] [code] The model calls and exact snapshots, LLaMa template adaptations, runtime and access configuration, and how the stated seed was applied are absent from the material. The copy contains no credential configuration. GOV-332, p. 6, GOV-332, p. 7 and GOV-332, p. 11. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137`
- [paper] [code] Reproduction of the comparisons needs the baseline instructions, ablation configurations, output parsing and handling, the final three-class mapping and metric implementation. GOV-332, p. 3, GOV-332, p. 7 and GOV-332, p. 8. `GOV-332.md:12-24` `GOV-332.md:43-82` `GOV-332.md:85-137`

### Logs and results in the repository

- [code] [none] No stored transcripts, run logs or result files are present in the one assigned artifact. There are no successful or failed records to sample there. [paper] Figure 1 shows a generated disagreement and subsequent acceptance of a revision. Tables 2 and 3 contain aggregate results. GOV-332, p. 1 and GOV-332, p. 8. `GOV-332.md:1-25` `GOV-332.md:27-83` `GOV-332.md:85-139`

## C. Note claims against code

Not applicable: no pinned note for GOV-332.

## B. Record-keeping

| Area | What the code does | Notes |
| --- | --- | --- |
| B1 Storage | [code] The pseudocode names state, trajectories, reward values and policy variables. [none] Storage backends and persistence are absent from Algorithm 1 and the templates. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | The listings describe working state and prompt content. |
| B2 History | [code] Algorithm 1 gives ordered trajectory tuples and assigns updated policy variables. Prompts refer to the previous disagreement, negotiation status and earlier opposed statements. `GOV-332.md:19-24` `GOV-332.md:36-41` `GOV-332.md:59-63` `GOV-332.md:103-107` | [none] Event retention, append or overwrite semantics for retained history, and replay are absent from those listings. |
| B3 Checkpoints and failures | [code] The low-level loop can break on a termination condition. [none] Algorithm 1 and the templates show no checkpoints, resume or failure handling. `GOV-332.md:12-24` `GOV-332.md:27-83` `GOV-332.md:85-137` | [paper] The paper describes invalid model-generated IDs. GOV-332, p. 7. |
| B4 Identity and names | [code] The prompts identify own party and opposing party via template fields. Policy assignments use an agent subscript in Algorithm 1. `GOV-332.md:19-24` `GOV-332.md:30-41` | [none] ID generation and cross-run identity are absent from the algorithm and templates. |
| B5 Relationships | [code] Party roles are represented by own and opposing party, and the compromise context references prior opposition and a conditional offer. `GOV-332.md:30-41` `GOV-332.md:100-125` | [none] Membership tracking, network data and reputation are absent from the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:56-83` |
| B6 Separation and privacy | [code] The initial and follow-up queries address the current representative with its own party's importance score and with negotiation-status context. `GOV-332.md:30-49` `GOV-332.md:59-78` | [none] Algorithm 1 and the prompts show no access-control mechanism or separate stores. `GOV-332.md:12-24` |
| B7 References between records | [code] The compromise messages refer to a previously opposed statement and to the current statement via template fields. `GOV-332.md:103-114` `GOV-332.md:120-125` | [paper] The error discussion mentions statement IDs. [none] The prompts and algorithm show no persistent ID schema or record links. GOV-332, p. 7. `GOV-332.md:12-24` |
| B8 Messages | [code] The initial and follow-up queries distinguish own and opposing party, carry the statement and opposing party explanation or action, and request structured reason and answer fields. `GOV-332.md:30-53` `GOV-332.md:59-82` | [none] Message envelopes, delivery and message storage are absent from the algorithm and templates. `GOV-332.md:12-24` `GOV-332.md:85-137` |
| B9 Prompts and context | [code] The copy supplies static templates. Their inputs include the statement, opposing action and explanation, importance and reflection, plus prior opposed statements or a conditional offer for compromise. `GOV-332.md:27-54` `GOV-332.md:56-83` `GOV-332.md:100-137` | [none] The listings show no persistence of rendered prompts or provenance linking context to stored events. `GOV-332.md:12-24` |

## Findings outside the questions

- [code] The initial template opens with an instruction to disregard earlier instructions. It is prompt-injection-like wording in the copied system prompt. [paper] Appendix A contains it verbatim. `GOV-332.md:27-35` GOV-332, p. 12.
- [docs] [paper] The copy's introductory note says HTML drops nesting. The HTML source actually includes one indent guide for the outer loop body and two for the inner body, matching the nesting in the PDF. The HTML does give the first numbered tag to the second operation, while the PDF numbers all operations starting at the outer loop. The copy follows the PDF numbering. `GOV-332.md:7-24` GOV-332, p. 6.
- [paper] Table 1 labels Portugal 2012, while the dataset description and results tables use 2011. GOV-332, p. 4, GOV-332, p. 5 and GOV-332, p. 8.
- [paper] Table 3's caption says accuracy, even though its HMDP figures repeat the corresponding macro F1 row from Table 2 and the Metric paragraph names macro F1. GOV-332, p. 7 and GOV-332, p. 8.

## Coverage log

- [code] Read the complete 139-line copy, the prepared paper text and relevant local arXiv HTML. Compared all five Appendix A listings at token level after normalizing whitespace and compared Algorithm 1 with the HTML math and rendered PDF page 6. `GOV-332.md:1-54` `GOV-332.md:56-83` `GOV-332.md:85-139`
- [none] There were no other assigned code files, pinned claims, exports or bulk datasets to inspect.

## Problems

- The shell did not have ripgrep, so grep was used. An initial HTML comparison targeted the outer figure ID on the table tag and found no tables. The corrected comparison used the inner table IDs and verified all five templates.
Corrections after V-5: A1.18 now distinguishes the σ assignments from the π selection calls and marks whether choices use the updated policies as unclear.
