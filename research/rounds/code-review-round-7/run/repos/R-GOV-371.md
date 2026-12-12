# R-GOV-371 — GOV-371 in-paper copy

## Repository

GOV-371. Code root `sources/third-party-code/round2-code/in-paper-code`. File `GOV-371.md`. Code commit field is round 2 copy. Licence field is in-paper copy.

## A. Code against paper

| Item | Paper says | Code does | Verdict |
|---|---|---|---|
| A1.1 Transcription: Table 2 decision-specific prompt components | Eight role and stage entries show available choices and expected response fields (GOV-371, p. 10). [paper] | All eight rows match the held HTML in order and wording, with table formatting flattened and PDF line wrapping removed. The HTML confirms literal underscores in the field names. [code] `GOV-371.md:5-19` | match |
| A1.2 Market size | Four buyers and four sellers per market (GOV-371, p. 3). [paper] | Role labels are included. Agent counts are not present in the components or the system-instruction summary. [code] [none] `GOV-371.md:10-21` | not in code |
| A1.3 Induced values and costs | Buyers have values 100, 90, 70, 50 and sellers have costs 30, 45, 65, 85 (GOV-371, p. 9). [paper] | The heading refers to private value or cost. The numeric schedules are not present. [code] [none] `GOV-371.md:10-21` | not in code |
| A1.4 Model assignments and APIs | A model family defines each model-by-institution cell. The four identifiers are GPT-5 mini, GPT-5, Claude Sonnet 4.5 and Gemini 2.5 Flash, called via provider APIs (GOV-371, p. 3) (GOV-371, p. 9). [paper] | Model selection and provider calls are not present in the table or summary. [none] `GOV-371.md:10-21` | not in code |
| A1.5 Run length and replication | Ten independent markets of five periods per model-by-institution cell give 1,000 market-period observations across four models and five institutions (GOV-371, p. 3). [paper] | The system-instruction description says the market repeats. Period and replication counts are not present. [code] [none] `GOV-371.md:10-21` | not in code |
| A1.6 Common system instruction | A shared instruction frames the repeated market, explains payoffs, limits each participant to one trade per period and directs bids and asks to stay within private limits (GOV-371, p. 9) (GOV-371, p. 10). [paper] | The summary reports the same instruction categories. [code] `GOV-371.md:21` | match |
| A1.7 Agent-specific prompt context | The user prompt gives the institution and its rules, current period, same-market public history, agent identity and only the acting agent's private value or cost (GOV-371, p. 10). [paper] | The table header refers to common market context and private value or cost. The common user prompt and its context assembly are not present. [code] [none] `GOV-371.md:7-21` | not in code |
| A1.8 Call market choices | Buyers and sellers submit bids and asks before clearing (GOV-371, p. 3) (GOV-371, p. 10). [paper] | The buyer component requests bid or pass, and the seller component requests ask or pass, with price and reasoning fields. This matches the submitted offer types. [code] `GOV-371.md:11-12` | match |
| A1.9 Call market clearing | Sealed offers are collected, sorted and matched until the best remaining bid falls below the best remaining ask or offers run out. The trade price is the rounded midpoint (GOV-371, p. 3) (GOV-371, p. 10). [paper] | Collection, sorting, matching and transaction pricing are not present in the response schemas. [none] `GOV-371.md:11-12` | not in code |
| A1.10 Posted-offer choices | A seller posts one take-it-or-leave-it ask or passes. Buyers choose one ask or pass simultaneously (GOV-371, p. 3) (GOV-371, p. 10). [paper] | The seller component requests one ask or pass. The buyer component describes the current asks, simultaneous choices and acceptance of one named seller or passing. [code] `GOV-371.md:13-14` | match |
| A1.11 Posted-bid choices | A buyer posts one take-it-or-leave-it bid or passes. Sellers choose one bid or pass simultaneously (GOV-371, p. 3) (GOV-371, p. 10). [paper] | The buyer component requests one bid or pass. The seller component describes the current bids, simultaneous choices and acceptance of one named buyer or passing. [code] `GOV-371.md:15-16` | match |
| A1.12 Posted-price conflicts | The acceptor can lose a contested target. Randomization uses fixed seeds for tie-breaking (GOV-371, p. 10). [paper] | The acceptor components describe the risk of losing a targeted buyer or seller. The allocation procedure is not present. [code] [none] `GOV-371.md:14-16` | not in code |
| A1.13 Continuous double auction choices | On arrival an agent can accept the best compatible standing offer, post an offer or pass (GOV-371, p. 3). [paper] | The component describes arrival order and standing offers and gives the matching role-specific choices. [code] `GOV-371.md:17` | match |
| A1.14 Continuous double auction scheduling | The simulator sends each agent into the market once per period in random order (GOV-371, p. 3). [paper] | The component describes arrival order as prompt context. The scheduler and its once-per-period constraint are not present. [code] [none] `GOV-371.md:17` | not in code |
| A1.15 Bilateral bargaining choices | Each member of a matched buyer-seller pair makes one proposal, with pass available in the prompt component (GOV-371, p. 3) (GOV-371, p. 10). [paper] | The component identifies a partner, describes proposal order as randomized and requests one proposal or a pass. [code] `GOV-371.md:18` | match |
| A1.16 Bilateral bargaining matching and trade | The simulator pairs buyers and sellers at random and trades if the bid is at least the ask (GOV-371, p. 3) (GOV-371, p. 10). [paper] | The pair assignment and trade test are not present in the proposal schema. [none] `GOV-371.md:18` | not in code |
| A1.17 Randomization | Offer order, arrival order, pair matching and ties use fixed seeds (GOV-371, p. 10). [paper] | Some components mention order. Seed values and randomization code are not present. [code] [none] `GOV-371.md:10-21` | not in code |
| A1.18 Response parsing | Responses are parsed to structured actions. An invalid or unparseable response defaults to pass when no valid action can be recovered (GOV-371, p. 11). [paper] | Fields and permissible choices are specified. Parser, recovery routine and invalid-response fallback are not present. [code] [none] `GOV-371.md:11-18` | not in code |
| A1.19 Mechanical feasibility | Bids above value are capped and asks below cost are floored. Acceptances of nonexistent, already allocated or infeasible offers are discarded (GOV-371, p. 11). [paper] | The system-instruction summary and posted-market components describe price limits for decisions. Mechanical enforcement is not present. [code] [none] `GOV-371.md:11-21` | not in code |
| A1.20 Outcome evaluation | Benchmarks are three trades, surplus of 120 and a price band from 65 to 70. Evaluation covers efficiency, trade count, distance from the band and surplus division (GOV-371, p. 5) (GOV-371, p. 9) (GOV-371, p. 11). [paper] | Benchmarks and evaluation calculations are not present in the prompt material. [none] `GOV-371.md:10-21` | not in code |
| A1.21 Mechanism measures | The analysis computes missed efficient trades, zero-trade periods, buyer bid shading and seller ask markup from parsed offer-level and period-level records (GOV-371, p. 11). [paper] | Analysis and input records are not present in the prompt material. [none] `GOV-371.md:10-21` | not in code |
| A1.22 Uncertainty estimates | Figure intervals use 2,000 bootstrap resamples of independent markets, stratified by model family (GOV-371, p. 5) (GOV-371, p. 8). [paper] | Resampling implementation and inputs are not present. [none] `GOV-371.md:10-21` | not in code |

### Bugs, workarounds and dropped approaches

- [code] [none] The copy contains prompt components and a prose summary. Executable logic, TODOs, disabled options and duplicate implementation files are not present in the supplied file. `GOV-371.md:5-23`
- [paper] [none] The paper describes recovery of valid actions when possible and fallback to pass otherwise. The supplied material has action options only, so the recovery and validation paths cannot be inspected. (GOV-371, p. 11) `GOV-371.md:11-18`

### Missing for reproduction

- [paper] [code] (inference) A rerun would need the complete system and user templates and the code for formatting current state, actors' private inputs and same-market public history. The supplied table covers decision components, and the summary covers selected instructions. (GOV-371, p. 9) (GOV-371, p. 10) (GOV-371, p. 11) `GOV-371.md:5-21`
- [paper] [none] (inference) A rerun would also need the market engine and exact random seeds, including offer scheduling, collision resolution, transaction pricing, validation and parsing. The paper identifies the API providers and models. Exact request settings, environment dependencies and the authentication setup are not present in the copy. The paper notes that provider changes may affect exact reruns. (GOV-371, p. 9) (GOV-371, p. 10) (GOV-371, p. 11) `GOV-371.md:5-23`
- [paper] [none] (inference) Reproducing the figures and tables from existing runs would require the underlying raw and parsed records and the analysis scripts. The availability statement promises those materials and seeds in a future release and supplies no repository accession in the held version. (GOV-371, p. 11) `GOV-371.md:1-23`

### Logs and results in the repository

- [code] [none] The supplied copy has no run results, logs or captured responses to sample, successful or failed. It lists expected response fields. `GOV-371.md:5-23`
- [paper] The paper reports overall and model-specific results and says output files retain raw model text, parsed actions, prices, public histories, seeds and period outcomes. The held material provides reported aggregates and the availability statement, so record contents cannot be verified. (GOV-371, p. 4) (GOV-371, p. 7) (GOV-371, p. 11)

## C. Note claims against code

Not applicable: no pinned note for GOV-371.

## B. Record-keeping

| Area | What the code does | Notes |
|---|---|---|
| B1 Storage | [code] [none] JSON is requested as a response format in several components. A store, file format for persistence or writer is not present. `GOV-371.md:10-21` | [paper] The paper describes output files. (GOV-371, p. 11) |
| B2 History | [code] [none] No event history, update policy or replay mechanism is present in the supplied components. `GOV-371.md:10-21` | [paper] Previous-period public history in the same market is supplied to agents, and public histories are among the reported outputs. (GOV-371, p. 10) (GOV-371, p. 11) |
| B3 Checkpoints and failures | [code] [none] Checkpointing, retry and resume logic are not present in the supplied material. `GOV-371.md:10-21` | [paper] The fallback to pass applies to invalid responses from which no valid action can be recovered. (GOV-371, p. 11) |
| B4 Identity and names | [code] Buyer and seller are role labels. Posted-market acceptances use a target identifier and bargaining names a partner in context. `GOV-371.md:10-18` | [none] Allocation of identifiers, naming format and stability across runs or restarts are not present. `GOV-371.md:10-21` |
| B5 Relationships | [code] The market role and stage determine available actions. Bilateral bargaining presents an assigned partner. `GOV-371.md:10-18` | [none] A relationship store or history of pairing and role changes is not present. `GOV-371.md:10-21` |
| B6 Separation and privacy | [code] The table header describes the private value or cost as part of prompt context. `GOV-371.md:10` | [paper] The user prompt supplies only the acting agent's own private value or cost. [none] Access enforcement or private storage is not present in the copy. (GOV-371, p. 10) `GOV-371.md:10-21` |
| B7 References between records | [code] A posted-market acceptance response has a target ID for the seller or buyer selected. `GOV-371.md:14-16` | [none] Persistence, referential validation and record versioning are not present in the copied components. `GOV-371.md:10-21` |
| B8 Messages | [code] The components describe visible posted prices, standing offers and role-specific model responses. They describe simultaneous choices in posted markets and provide arrival-order context for the continuous double auction. `GOV-371.md:13-18` | [none] Message storage, sender/recipient metadata and delivery logs are not present. `GOV-371.md:10-21` |
| B9 Prompts and context | [code] Table 2 describes decision components appended after common market context and private value or cost. Stage-specific context includes posted or standing prices, arrival order and bargaining partner. A prose line describes the common system instruction. `GOV-371.md:7-21` | [none] Full templates and per-call records of assembled prompts are not present. `GOV-371.md:7-21` |

## Findings outside the questions

- [paper] GOV-371, p. 3 directs readers to Materials and Methods for full prompt templates and API interaction details. GOV-371, p. 9 names the APIs and models, GOV-371, p. 10 provides the decision-specific table and common prompt descriptions, and GOV-371, p. 11 says full replication materials will be released later. The held Methods section contains component descriptions and response schemas, with full templates absent.

## Coverage log

- Read the entire held in-paper copy. Compared all Table 2 entries and the common-instruction passage with the corresponding held HTML. Read the prepared PDF text across pp. 1–14, including the table and figure captions. The held HTML supplies the listing and underscores in identifiers, so PDF page images were unnecessary. [code] [paper] `GOV-371.md:1-23` (GOV-371, p. 10)
- Used the designated file as the only code input. Executed no repository content.

## Problems

- The initial search command could not find rg. The equivalent grep search succeeded.
- The copy attributes the common-instruction passage to PDF p. 10. Its opening sentence is on PDF p. 9, with the remainder on p. 10. (GOV-371, p. 9) (GOV-371, p. 10) `GOV-371.md:21`
