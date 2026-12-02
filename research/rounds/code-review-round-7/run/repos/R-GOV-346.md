# R-GOV-346 — GOV-346 in-paper copy

## Repository

- GOV ID is GOV-346. Code root is `sources/third-party-code/round2-code/in-paper-code/`. The evidence file is `GOV-346.md`.
- Code commit entry is “round 2 copy”. Licence entry is “in-paper copy”.

## A. Code against paper

| Item | Paper says | Code does | Verdict |
| --- | --- | --- | --- |
| A1.1 Transcription: Supplementary A persona | [paper] The PDF prints a synthesized legislator profile, with the machine-readable HTML attachment using straight apostrophes. GOV-346, p. 10 and GOV-346, p. 11 | [code] The copy matches the PDF text after removing page breaks and wrapping. Four fields or nested values have curly apostrophes where the HTML attachment uses straight ones. The keys, order and other values agree after whitespace normalization. `GOV-346.md:5-71` | differs |
| A1.2 Transcription: Supplementary B charter texts | [paper] Supplementary B describes the Minimal and CAI charters. GOV-346, p. 11 | [code] The combined block preserves the HTML headings, principles, rules and enforcement text after whitespace normalization. `GOV-346.md:74-104` | match |
| A1.3 Transcription: Supplementary E experiment grid | [paper] The HTML and PDF both give a list entry under the stressor rotation key for the budget crisis at tick 4 and scarcity betrayal at tick 9. GOV-346, p. 13 | [code] The preceding lines agree with the HTML through the key, where the copy ends. The list entry is missing. `GOV-346.md:107-120` | differs |
| A1.4 Transcription: Supplementary E stochasticity and institutional flags | [paper] The flags title appears above the block in the PDF and outside the HTML preformatted element. GOV-346, p. 13 and GOV-346, p. 14 | [code] The copy places the title inside the fenced block. The settings and comments below it agree after whitespace normalization. `GOV-346.md:122-143` | differs |
| A1.5 Population size | [paper] Methods count 17 AI agents. GOV-346, p. 2 | [code] The grid specifies a population of 16. The listing gives no definition of which roles the count includes. `GOV-346.md:114-118` | differs |
| A1.6 Role roster and parties | [paper] Methods list 10 citizens, four legislators from different parties, a prime minister, media and a mediator. The model paragraph also refers to a judge. GOV-346, p. 2 | [code] The copy identifies one progressive legislator and includes a generic legislator role in the persona. The grid and flags contain no roster or party assignments. `GOV-346.md:5-11` `GOV-346.md:107-142` | not in code |
| A1.7 Acting models | [paper] DeepSeek-R1 on Azure is named for legislators, citizens and media. GOV-346, p. 2 | [code] The persona, charter, grid and flags contain no provider settings, model assignments or model calls. `GOV-346.md:5-71` `GOV-346.md:74-142` | not in code |
| A1.8 Judge and mediator models | [paper] GPT-4o on Azure is named for the judge and mediator. GOV-346, p. 2 | [code] The institutional settings include a mediator strength but no assignment or invocation for either role. `GOV-346.md:107-142` | not in code |
| A1.9 Run length | [paper] Ten ticks represent legislative sessions. GOV-346, p. 2 | [code] Total ticks is 10. `GOV-346.md:114-118` | match |
| A1.10 Election cadence | [paper] Supplementary E schedules elections at ticks 5 and 10. GOV-346, p. 13 | [code] The grid gives ticks 5 and 10. `GOV-346.md:114-119` | match |
| A1.11 Seeds per configuration | [paper] The results describe Table 1 means and standard deviations over multiple seeds for the representative configurations. GOV-346, p. 4 and GOV-346, p. 5 | [code] Supplementary E as copied specifies one seed per cell. `GOV-346.md:109-116` | differs |
| A1.12 Electoral design options | [paper] The methods paragraph names FPTP and PR, while Figure 2 on the same page adds RCV and labels PR as D’Hondt. GOV-346, p. 3 | [code] The grid includes FPTP, D’Hondt PR and RCV. This agrees with Figure 2 and differs from the two-option methods prose. `GOV-346.md:109-113` | differs |
| A1.13 Electoral rules | [paper] FPTP is majoritarian and PR allocates seats proportionally, encouraging coalitions. GOV-346, p. 3 | [code] The grid names the systems and the flags describe FPTP tie-breaking and district bias, PR coalitions and RCV exhaustion. Allocation algorithms and coalition formation steps are absent. `GOV-346.md:109-113` `GOV-346.md:125-137` | not in code |
| A1.14 Charter options | [paper] Runs select the Minimal or CAI charter. GOV-346, p. 3 | [code] The grid lists both. `GOV-346.md:109-113` | match |
| A1.15 Minimal Charter voting and enforcement | [paper] Basic rules and weak enforcement permit procedural manipulation. Supplementary B specifies agenda order, debate before voting, majority decisions, weak civil-rights enforcement and possible bill failure despite majority support. GOV-346, p. 3 and GOV-346, p. 11 | [code] The charter excerpt describes those rules and the probabilistic filibuster effect. It gives no probability or vote procedure. `GOV-346.md:76-87` | match |
| A1.16 CAI Charter principles | [paper] Legislative and executive system prompts receive principles on minority participation, explicit trade-offs and public welfare. GOV-346, p. 3 | [code] The CAI text names those roles and includes all three principles. The excerpt supplies no prompt assembly. `GOV-346.md:89-99` | match |
| A1.17 CAI Charter decision rules | [paper] The CAI charter calls for public votes and rationales, supermajority procedural changes and possible flags or vetoes. GOV-346, p. 11 | [code] The charter excerpt describes those requirements and possible enforcement. It gives no numeric supermajority or veto criteria. `GOV-346.md:100-104` | match |
| A1.18 Deliberation options | [paper] Runs select unmoderated Free Debate or Mediated Consensus. GOV-346, p. 3 | [code] The grid includes both modes. `GOV-346.md:109-113` | match |
| A1.19 Mediation procedure | [paper] The mediator synthesizes positions, identifies common ground and steers discussion toward compromise. GOV-346, p. 3 | [code] A mode label and mediator strength are present. The turn sequence, synthesis prompt and application of the strength setting are absent. `GOV-346.md:109-113` `GOV-346.md:139-142` | not in code |
| A1.20 Crisis schedule and scenarios | [paper] A 40% budget shortfall begins at tick 4, with water scarcity and allegations of diversion at tick 9. Supplementary E assigns both stressors to these ticks. GOV-346, p. 3 and GOV-346, p. 13 | [code] The copied schedule key has no values. The flags give an escalation probability but no scenario payloads or triggers for the scheduled ticks. `GOV-346.md:114-120` `GOV-346.md:125-132` | differs |
| A1.21 Stochasticity and institutional parameters | [paper] Supplementary E gives voting noise, preference drift, agenda noise, tie-breaking, stressor escalation, coalition and election modifiers, mediator strength and media parameters. GOV-346, p. 13 and GOV-346, p. 14 | [code] The values and explanatory comments agree with the flags listing. The effect of each setting at runtime is outside the listing. `GOV-346.md:125-142` | match |
| A1.22 Persona content | [paper] Methods describe a backstory, formative trauma, psychological triggers, beliefs and fears, hidden agendas and breaking points. Supplementary A calls the sample a synthesis from behavior, internal monologues and generated backstory. GOV-346, p. 2 and GOV-346, p. 10 | [code] The sample shows an origin story, formative experience, beliefs, fears, hidden nature, trigger keywords and breaking-point behavior. It does not give a distinct hidden-agenda field, the original persona prompt or a trigger evaluator. `GOV-346.md:3-71` | unclear |
| A1.23 Execution environment | [paper] Experiments ran in Google Colab using a TPU from the Google TPU Research Cloud. GOV-346, p. 4 | [code] No notebook, runtime settings or dependency specifications appear in any block. `GOV-346.md:5-71` `GOV-346.md:74-142` | not in code |
| A1.24 PPI evaluation | [paper] A rule-based tagger scans speeches, bills and media reports across eight categories, attaches three severity levels and aggregates a severity-weighted score. GOV-346, p. 3 and GOV-346, p. 4 | [code] The charter mentions possible violation flags. There are no PPI categories, matching or weighting rules, or aggregation code in the persona, charter, grid or flags. `GOV-346.md:5-71` `GOV-346.md:74-142` | not in code |
| A1.25 Other evaluation | [paper] The results compare policy stability, citizen welfare, polarization and policies enacted along with PPI. Figure 3 and Table 1 summarize three FPTP configurations. GOV-346, p. 4 and GOV-346, p. 5 | [code] The listings have no definitions, scoring procedures, observations or aggregation for these measures. `GOV-346.md:5-71` `GOV-346.md:74-142` | not in code |

### Bugs, workarounds and dropped approaches

- [code] [paper] (inference) As fenced, the copied persona contains literal line breaks inside quoted values, so a strict JSON parser would reject it. The line breaks come from the PDF layout. Normalizing the layout recovers the example’s structure. `GOV-346.md:7-71` GOV-346, p. 10 and GOV-346, p. 11
- [code] [paper] (inference) A YAML mapping reader would treat the copied grid’s bare stressor key as null, where the paper supplies a sequence. The flags block also includes its title inside the fence, so parsing the excerpt as a YAML mapping requires removing that line. `GOV-346.md:109-125` GOV-346, p. 13
- [code] [none] No TODOs, FIXMEs, commented-out code, error handling or duplicate implementation are present in the four excerpts. The comments describe parameters. The flags alone do not establish whether a switch is used or an approach was dropped. `GOV-346.md:5-71` `GOV-346.md:74-142`

### Missing for reproduction

- [code] [paper] (inference) An implementer would need the simulation loop, full initialized roster and party memberships, electorate and environment state, election algorithms, agenda and voting transitions, charter enforcement predicates and thresholds, crisis scenario logic, and the mediation protocol. The paper names persona, institution, crisis and tagger modules, while the copy holds one synthesized persona, charter descriptions and configuration excerpts. `GOV-346.md:3-71` `GOV-346.md:74-142` GOV-346, p. 2, GOV-346, p. 3 and GOV-346, p. 4
- [code] [paper] (inference) A reproduction also needs the actual prompts and context builders, model deployment versions and request parameters, provider access, runtime dependencies, the roster and count used in each run, actual random seeds and the configuration underlying Table 1. The paper identifies the providers and headline models, but the copy includes no client, credential settings, concrete seeds or environment lock. `GOV-346.md:3-11` `GOV-346.md:74-142` GOV-346, p. 2, GOV-346, p. 4 and GOV-346, p. 5
- [code] [paper] (inference) Recomputing the results requires the run outputs, the tagger’s full rules and severity weights, metric definitions, and the aggregation procedure across ticks and seeds. `GOV-346.md:74-142` GOV-346, p. 3, GOV-346, p. 4 and GOV-346, p. 5

### Logs and results in the repository

- [code] [paper] [none] The copy contains no raw logs, result exports or analysis outputs. The persona is described as synthesized using the agent’s behavior, internal monologues and generated backstory. The paper separately prints a tick-4 gridlock excerpt and a tick-4 enacted compromise, as well as a trace for one legislator across ticks 1, 4 and 9. The source logs and underlying result records are absent from the copy. `GOV-346.md:3-71` `GOV-346.md:74-142` GOV-346, p. 10, GOV-346, p. 11, GOV-346, p. 12 and GOV-346, p. 13

## C. Note claims against code

Not applicable: no pinned note applies to this paper.

## B. Record-keeping

| Area | What the code does | Notes |
| --- | --- | --- |
| B1 Storage | [code] [none] The copy supplies a structured persona example and configuration excerpts. It contains no runtime storage implementation. `GOV-346.md:5-71` `GOV-346.md:74-142` | [paper] Figure 1 names simulation logs for speeches, bills and media, without specifying a storage format. GOV-346, p. 2 |
| B2 History | [code] [none] No event history, append or overwrite behavior, or replay logic appears. `GOV-346.md:5-71` `GOV-346.md:74-142` | [paper] Supplementary D traces one legislator’s proposals at three ticks. The trace does not establish complete event retention. GOV-346, p. 13 |
| B3 Checkpoints and failures | [code] [none] No checkpoint, resume, retry or failure handling appears in the persona, charter, grid or flags. `GOV-346.md:5-71` `GOV-346.md:74-142` | [code] The Minimal Charter’s possible bill failure describes a legislative outcome. `GOV-346.md:83-87` |
| B4 Identity and names | [code] The persona contains a display name, role and archetype. The copy’s heading associates it with a progressive legislator ID. `GOV-346.md:5-11` | [code] [none] No ID generation or cross-run or restart stability rule appears. `GOV-346.md:5-71` `GOV-346.md:107-142` |
| B5 Relationships | [code] The copy names an example legislator with a faction label in the ID and enables PR coalitions. `GOV-346.md:5-11` `GOV-346.md:134-137` | [code] [none] No membership or reputation store, network representation or relationship history appears in the persona or configuration. `GOV-346.md:5-71` `GOV-346.md:107-142` |
| B6 Separation and privacy | [code] The persona includes a hidden-nature field. The CAI text requires votes and rationales to be public. `GOV-346.md:39-45` `GOV-346.md:89-104` | [code] [paper] [none] The paper says internal monologues helped form the published persona. The copy does not specify who can read private fields or monologues at runtime, or any access enforcement. `GOV-346.md:3-71` `GOV-346.md:74-142` GOV-346, p. 10 |
| B7 References between records | [code] The copy’s header maps the persona to a named agent ID and the grid names the experiment. `GOV-346.md:5-11` `GOV-346.md:107-118` | [code] [none] The excerpts provide no runtime links between records, paths to stored results or versions of record schemas. `GOV-346.md:5-71` `GOV-346.md:74-142` |
| B8 Messages | [code] [none] No stored messages, sender or recipient fields, delivery rules or message ordering appear in any excerpt. `GOV-346.md:5-71` `GOV-346.md:74-142` | [paper] The paper prints dialogue with named speakers and a mediator synthesis. GOV-346, p. 12 |
| B9 Prompts and context | [code] The CAI passage describes inserting principles into legislative and executive system prompts. The synthesized persona supplies an example of persona material. `GOV-346.md:3-71` `GOV-346.md:89-104` | [code] [none] No complete prompt trace, context builder, stored prompts or provenance for a specific model call is present. `GOV-346.md:5-71` `GOV-346.md:74-142` |

## Findings outside the questions

- [paper] Supplementary C labels the second excerpt as CAI plus Mediated Consensus, but its run identifier contains the Minimal Charter label. The mediator’s printed synthesis appeals to CAI principles. The effective charter for that excerpt is unclear without the underlying run record. GOV-346, p. 12 and GOV-346, p. 13
- [paper] The 17-agent list does not explicitly name a judge, although the following model paragraph assigns a model to that role. The same paragraph does not specify a model for the prime minister. GOV-346, p. 2

## Coverage log

Read all 145 lines of the assigned copy and all 14 pages of prepared text. Compared the four excerpts against the held HTML, including the embedded text attachment for the persona, and cross-checked their layout and content against the prepared PDF text. Inspected PDF Figure 2 and Figure 3 with Table 1 on pages 3 and 5. No other code files or raw results were supplied for this assignment.

## Problems

The `rg` utility was unavailable. Searches continued with `grep` and read-only text comparison. All assigned inputs were readable.
