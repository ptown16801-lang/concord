# VS-2

| Unit | Verdict | Evidence |
| --- | --- | --- |
| L37.1 | confirmed | The table contains 27 unique report IDs and nine populated columns. The classification is labelled as an inference. For example, the first storage cell maps to R-GOV-325 B1. |
| L37.2 | confirmed | The row heading and column heading identify one report row by their intersection, such as R-GOV-337 B3. |
| L37.3 | confirmed | Lines 69–85 specify criteria for all nine columns, including durable event streams for B2 and dated affiliation for B5. R-GOV-357 B2 and R-GOV-340 B5 illustrate the distinction. |
| L37.4 | confirmed | The notes identify explicit preferences, including SQL when shards coexist, state restoration with batch skipping, and a separate persisted FAISS cache under files. R-GOV-337 B1, R-GOV-337 B3 and R-GOV-367 B1. |
| L37.5 | overstated | The priority statement is broader than the B1 rule at line 69. Civil Court actively searches an in-process FAISS index over its law corpus, yet its persisted index and case records receive the files category. The narrower priority applies to retrieval databases such as Chroma. R-GOV-367 B1, R-GOV-367 A1.32 and R-GOV-373 B1. `GOV-367__Civil-Court/utils/knowledge_base.py:31-85` |
| L37.6 | confirmed | GEDI's ballot data and example serve a tally computed entirely in memory. The table assigns memory. R-GOV-326 B1. |
| L37.7 | confirmed | AgentSociety v2 reloads run, environment and agent checkpoints while skipping the completed prefix, and the table assigns state. R-GOV-337 B3. |
| L37.8 | confirmed | The stated meaning is limited to the reviewed evidence. For example, R-GOV-366 B2 describes exported actions and paper claims about diaries while qualifying the durable capture mechanism. |
| L37.9 | confirmed | The template names a result path, the architecture describes SQL, a trace demonstrates a name change and a writer implements replay appends. These support different claims. R-GOV-327 B1, R-GOV-366 B1, R-GOV-366 B4 and R-GOV-337 B2. |
| T-GOV-325-B1 | confirmed | R-GOV-325 B1. The mediator keeps its working arrays and candidate lists in memory. External Parquets belong to analysis. |
| T-GOV-325-B2 | confirmed | R-GOV-325 B2. Candidates and critiques accumulate in the live object. A winner can be replaced in place. |
| T-GOV-325-B3 | confirmed | R-GOV-325 B3. A failed ranking can leave extra critiques in memory. No checkpoint loader is identified. |
| T-GOV-325-B4 | confirmed | R-GOV-325 B4. Participants are positional. Display labels in the research schema describe statements. |
| T-GOV-325-B5 | confirmed | R-GOV-325 B5. The mediator works with a fixed group. Launch IDs group observations. |
| T-GOV-326-B1 | confirmed | R-GOV-326 B1. The tally and ballot filter operate on supplied objects in memory. The example prints the result. |
| T-GOV-326-B2 | confirmed | R-GOV-326 B2. Tallies and rejected-ballot handling are transient. |
| T-GOV-326-B3 | confirmed | R-GOV-326 B3. An empty choice set can raise. The source has no saved tally from which to resume. |
| T-GOV-326-B4 | confirmed | R-GOV-326 B4. Ballots and alternatives have labels. The contract supplies no voter identity or display name. |
| T-GOV-326-B5 | confirmed | R-GOV-326 B5. The sample dictator label and the ballot draw define a role for this tally. |
| T-GOV-327-B1 | confirmed | R-GOV-327 B1. Templates specify paths for a separately supplied runner and evaluator. |
| T-GOV-327-B2 | confirmed | R-GOV-327 B2. The tracked templates disclose no event writer or history outputs. |
| T-GOV-327-B3 | confirmed | R-GOV-327 B3. The templates disclose no implemented recovery path. |
| T-GOV-327-B4 | confirmed | R-GOV-327 B4. Agent counts appear in templates. The persona names described in the paper have no local identity records. |
| T-GOV-327-B5 | confirmed | R-GOV-327 B5. The tracked configuration has no membership or role-assignment records. |
| T-GOV-329-B1 | confirmed | R-GOV-329 B1. Numbered JSON files and persona files hold the simulation records. Django has a separate web database. |
| T-GOV-329-B2 | confirmed | R-GOV-329 B2. Movement frames occupy replaceable step paths. Persona memories are reserialized. XV-2. |
| T-GOV-329-B3 | confirmed | R-GOV-329 B3. Saving writes roster, time and individual snapshots. Starting a fork reloads that saved state. |
| T-GOV-329-B4 | confirmed | R-GOV-329 B4. Full names serve as both lookup keys and directory names. |
| T-GOV-329-B5 | confirmed | R-GOV-329 B5. The reported ties are descriptions or generated summaries. The partner timer controls when another chat may start. |
| T-GOV-330-B1 | confirmed | R-GOV-330 B1. JSON checkpoints supply the durable store for components whose live memories are pandas objects. |
| T-GOV-330-B2 | confirmed | R-GOV-330 B2. The raw log grows in memory. Deep Time replaces its on-disk save. |
| T-GOV-330-B3 | confirmed | R-GOV-330 B3. The generic loader restores named components and logs. Deep Time can resume its own game. |
| T-GOV-330-B4 | confirmed | R-GOV-330 B4. The configured name keys the entity, configuration and restoration lookup. |
| T-GOV-330-B5 | confirmed | R-GOV-330 B5. A pairwise relationship matrix affects scoring. The examples also store an elected winner and treaty state. XV-3. |
| T-GOV-331-B1 | confirmed | R-GOV-331 B1. Ballot JSON and aggregate CSV are the persisted study records. |
| T-GOV-331-B2 | confirmed | R-GOV-331 B2. The voting loop buffers turns and exports whole result files. |
| T-GOV-331-B3 | confirmed | R-GOV-331 B3. The two terminal writes are independent. The voting run has no resume loader. |
| T-GOV-331-B4 | confirmed | R-GOV-331 B4. Agent slot IDs recur. The reviewed schemas lack a separate agent display name. |
| T-GOV-331-B5 | confirmed | R-GOV-331 B5. District and topic preferences are persona inputs. The study records voter choices. |
| T-GOV-333-B1 | confirmed | R-GOV-333 B1. Local JSON holds environmental and persona state. Online metrics and traces are additional outputs. |
| T-GOV-333-B2 | wrong (material) | R-GOV-333 B2. R-GOV-333 B1 and R-GOV-333 B9 describe the ordinary online trace. The dedicated writer attaches model inputs and responses and commits each preceding agent or phase span to a new run-history step. This satisfies the substantive event criterion alongside rewritten local snapshots. `GOV-333__GovSim/simulation/utils/logger.py:41-75` `GOV-333__GovSim/simulation/utils/logger.py:118-144` `GOV-333__GovSim/simulation/utils/logger.py:146-167` |
| T-GOV-333-B3 | confirmed | R-GOV-333 B3. Fresh runs reset the environment. The optional associative-memory loader raises. |
| T-GOV-333-B4 | confirmed | R-GOV-333 B4. The slot ID comes from persona position and the display name comes from configuration. |
| T-GOV-333-B5 | confirmed | R-GOV-333 B5. The newcomer changes the active simulation roster. Co-location selects a conversation group. The row identifies no distinct social or institutional affiliation. |
| T-GOV-337-B1 | confirmed | R-GOV-337 B1. Version 1 writes study records to SQL. Version 2 also has file shards and checkpoints. |
| T-GOV-337-B2 | confirmed | R-GOV-337 B2. Version 1 adds dialogue rows. Version 2 appends selected replay records to locked shards. |
| T-GOV-337-B3 | confirmed | R-GOV-337 B3. Version 2 restores agent, environment and society checkpoints and skips the completed prefix. |
| T-GOV-337-B4 | confirmed | R-GOV-337 B4. Profiles pair an integer ID with a name, and version 2 reloads the two fields. |
| T-GOV-337-B5 | confirmed | R-GOV-337 B5. Employment links run in both directions in v1. Version 2 groups retain mutable member lists. XV-3. |
| T-GOV-338-B1 | confirmed | R-GOV-338 B1. A filesystem tree holds each step's roster, persona and reputation JSON and text results. |
| T-GOV-338-B2 | wrong (material) | R-GOV-338 B2. Per-step JSON snapshots coexist with a dedicated per-pair results writer. It appends the participants’ decisions, payoffs and game outcome to a step file. `GOV-338__RepuNet/task/pd_game/pd_game.py:430-447` `GOV-338__RepuNet/task/pd_game/pd_game.py:534-559` |
| T-GOV-338-B3 | confirmed | R-GOV-338 B3. The loader accepts an explicit step or the highest numbered directory. Recovery can omit negotiation memories. XV-4. |
| T-GOV-338-B4 | confirmed | R-GOV-338 B4. The enumerated ID and separately supplied roster name both persist in scratch. |
| T-GOV-338-B5 | confirmed | R-GOV-338 B5. Directed links, blacklists and subjective ratings belong to identified actors. |
| T-GOV-339-B1 | confirmed | R-GOV-339 B1. The runner exports separate detail and aggregate JSON files. |
| T-GOV-339-B2 | confirmed | R-GOV-339 B2. The detail writer replaces the full list after computation. |
| T-GOV-339-B3 | confirmed | R-GOV-339 B3. The runner tests for a detail path and skips that job on rerun. |
| T-GOV-339-B4 | confirmed | R-GOV-339 B4. Party abbreviations and model paths label cases and results. There is no separate drafter identity field. |
| T-GOV-339-B5 | confirmed | R-GOV-339 B5. Positions tie party stances to weights. The veto-holder field identifies an input scenario role. |
| T-GOV-340-B1 | confirmed | R-GOV-340 B1. The release reads tabular inputs and writes a prediction CSV for each proposal. |
| T-GOV-340-B2 | confirmed | R-GOV-340 B2. Same-condition reruns replace the CSV. A retry can leave an unmatched reason. XV-4. |
| T-GOV-340-B3 | confirmed | R-GOV-340 B3. The runner retries a voter and handles construction errors. A fresh invocation processes proposals again. |
| T-GOV-340-B4 | confirmed | R-GOV-340 B4. Real-persona records carry both MEP ID and display name. |
| T-GOV-340-B5 | confirmed | R-GOV-340 B5. Attribute-based selection uses an affiliation interval covering the vote date. |
| T-GOV-342-B1 | confirmed | R-GOV-342 B1. The simulation exports each completed game to JSON. Downstream analysis writes CSV. |
| T-GOV-342-B2 | confirmed | R-GOV-342 B2. Round events accumulate in memory before the completed history goes into one JSON file. |
| T-GOV-342-B3 | confirmed | R-GOV-342 B3. A new game begins from scratch. Output occurs at its end. |
| T-GOV-342-B4 | confirmed | R-GOV-342 B4. Seat ID doubles as the participant's prompt name and repeats across games. |
| T-GOV-342-B5 | confirmed | R-GOV-342 B5. The voter points to a proposal owner. Coalition membership in the analysis comes from agreement with the winner. |
| T-GOV-343-B1 | confirmed | R-GOV-343 B1. The experiment writes nested history to JSONL and a run summary to TSV. |
| T-GOV-343-B2 | confirmed | R-GOV-343 B2. The sample-history file is rewritten. Only the end-of-run aggregate is appended. |
| T-GOV-343-B3 | confirmed | R-GOV-343 B3. Completed samples may survive on disk. A new run initializes fresh accumulators. |
| T-GOV-343-B4 | confirmed | R-GOV-343 B4. A composite of dataset, model, persona and ordinal serves as the agent's key and name. |
| T-GOV-343-B5 | confirmed | R-GOV-343 B5. The experiment uses fixed ring, full or center topology for visibility. |
| T-GOV-344-B1 | confirmed | R-GOV-344 B1. Experiment files hold essay and trading results. The API's file logger and in-process action dictionary have different contents. XV-5. |
| T-GOV-344-B2 | confirmed | R-GOV-344 B2. The experiments replace exports. Audit severity validation blocks the ordinary event path. XV-5. |
| T-GOV-344-B3 | confirmed | R-GOV-344 B3. The partial package loader requires initialization, which can fail at audit validation. The experiment runners start fresh. XV-5. |
| T-GOV-344-B4 | confirmed | R-GOV-344 B4. The package registration record pairs an order-derived ID with a supplied display name. Audit logging can fail before registration returns. XV-5. |
| T-GOV-344-B5 | confirmed | R-GOV-344 B5. The monitor keeps a changing trust value per agent. Essay crews also have fixed roles. |
| T-GOV-349-B1 | confirmed | R-GOV-349 B1. Phase results, pollution outputs and macro results use JSON and additional text or CSV files. |
| T-GOV-349-B2 | confirmed | R-GOV-349 B2. The code copies phase states, amends laws in place and buffers memories. The verdict output also uses a text log. |
| T-GOV-349-B3 | confirmed | R-GOV-349 B3. The reviewed simulation loops have no resume loader. Production of some exports depends on normal completion. |
| T-GOV-349-B4 | confirmed | R-GOV-349 B4. The pollution model assigns indexed resident IDs and draws display names from configuration. |
| T-GOV-349-B5 | confirmed | R-GOV-349 B5. Employment status and worker-keyed contracts change with model actions. |
| T-GOV-354-B1 | confirmed | R-GOV-354 B1. The released observations are CSVs. The upstream observatory's database is outside this checkout. |
| T-GOV-354-B2 | confirmed | R-GOV-354 B2. Dated observation dumps survive. The local analysis reads them and writes figures. |
| T-GOV-354-B3 | confirmed | R-GOV-354 B3. Regenerating figures starts again from the CSVs. |
| T-GOV-354-B4 | confirmed | R-GOV-354 B4. Posts and comments carry author names and profile IDs. |
| T-GOV-354-B5 | confirmed | R-GOV-354 B5. Follower totals, karma and community labels describe observations. The release lacks follower edges or membership changes. |
| T-GOV-355-B1 | confirmed | R-GOV-355 B1. The presentation site points to the external study data. |
| T-GOV-355-B2 | confirmed | R-GOV-355 B2. The site lacks a collector or stored observation history. The paper describes upstream snapshots. |
| T-GOV-355-B3 | confirmed | R-GOV-355 B3. The site has no research restart routine. |
| T-GOV-355-B4 | confirmed | R-GOV-355 B4. The local release lacks agent identity records. The paper describes UUIDs and metadata. |
| T-GOV-355-B5 | confirmed | R-GOV-355 B5. The site describes posting and communities. It provides no local relationship records or persistence. |
| T-GOV-357-B1 | confirmed | R-GOV-357 B1. Files hold decisions, world events, checkpoints and outputs. Optional PostgreSQL holds accounts and tokens. |
| T-GOV-357-B2 | confirmed | R-GOV-357 B2. World events, decisions and receipts append through their respective writers. |
| T-GOV-357-B3 | confirmed | R-GOV-357 B3. The loader tries the previous checkpoint if latest cannot be read and restores simulation state. |
| T-GOV-357-B4 | confirmed | R-GOV-357 B4. The internal tag and display name are separate at creation and are restored together. |
| T-GOV-357-B5 | confirmed | R-GOV-357 B5. The world stores parent-to-child links. Optional modules track roles, follow requests and assignments. |
| T-GOV-362-B1 | confirmed | R-GOV-362 B1. The retrieval subsystem supports Qdrant and Chroma alongside the Markdown source. |
| T-GOV-362-B2 | confirmed | R-GOV-362 B2. Remembered exchanges and notes append to Markdown. Module regeneration can replace derived text. XV-7. |
| T-GOV-362-B3 | confirmed | R-GOV-362 B3. The next session reads existing files with fresh session state. |
| T-GOV-362-B4 | confirmed | R-GOV-362 B4. The local name is editable persona prose. Extracted entity spellings belong to graph mentions. |
| T-GOV-362-B5 | confirmed | R-GOV-362 B5. The graph stores typed triples, inverse edges and source references. XV-7. |
| T-GOV-363-B1 | confirmed | R-GOV-363 B1. The writers use per-agent Markdown, run-level JSON lines and environment JSON. W&B also receives telemetry. |
| T-GOV-363-B2 | confirmed | R-GOV-363 B2. Memory and cognition writers append dated records alongside the periodic rewritten world snapshots. |
| T-GOV-363-B3 | confirmed | R-GOV-363 B3. The run initializes fresh. Appended memories can outlive an incomplete round. |
| T-GOV-363-B4 | confirmed | R-GOV-363 B4. Positional IDs map to separately configured display names. |
| T-GOV-363-B5 | confirmed | R-GOV-363 B5. The election assigns the winning persona to a shared leadership office and records appointment notices. |
| T-GOV-366-B1 | confirmed | R-GOV-366 B1. The documented architecture assigns study state to PostgreSQL. The released evidence consists of JSON traces. |
| T-GOV-366-B2 | confirmed | R-GOV-366 B2. The release supplies sampled actions and documents archival and replacement behavior. A durable append writer for those actions is unverified. |
| T-GOV-366-B3 | confirmed | R-GOV-366 B3. The release and architecture documents identify no runtime checkpoint loader. |
| T-GOV-366-B4 | confirmed | R-GOV-366 B4. A rejected rename and a separate successful versioned rename are visible in the trace. XV-1. |
| T-GOV-366-B5 | confirmed | R-GOV-366 B5. The guide specifies directed ties and trust ratings. A released action reports a relationship update. XV-1. |
| T-GOV-367-B1 | confirmed | R-GOV-367 B1. Case transcripts are JSON. The statutory retrieval cache uses NumPy and FAISS files. |
| T-GOV-367-B2 | confirmed | R-GOV-367 B2. Writing each utterance replaces the whole case JSON. Stage summaries can also be replaced. |
| T-GOV-367-B3 | confirmed | R-GOV-367 B3. API calls retry and the batch can continue after a case exception. A new run starts a new directory. |
| T-GOV-367-B4 | confirmed | R-GOV-367 B4. Judge and litigant role labels select fixed profiles. Case strings contain party names. |
| T-GOV-367-B5 | confirmed | R-GOV-367 B5. The hearing follows fixed procedural roles without stored membership or office changes. |
| T-GOV-372-B1 | confirmed | R-GOV-372 B1. The model keeps live state in Mesa and writes aggregate CSVs and optional plots. |
| T-GOV-372-B2 | confirmed | R-GOV-372 B2. The batch writes aggregates to fixed paths. DataCollector observations reside in memory. |
| T-GOV-372-B3 | confirmed | R-GOV-372 B3. The batch collects workers before writing. The runner supplies no checkpoint. |
| T-GOV-372-B4 | confirmed | R-GOV-372 B4. Party labels derive from creation order. Legislators and constituencies use IDs, and committee identifiers are local. |
| T-GOV-372-B5 | confirmed | R-GOV-372 B5. Members and chairs have IDs. Cabinet reformation can reassign offices and committee membership. |
| T-GOV-373-B1 | confirmed | R-GOV-373 B1. Chroma holds product specifications and reviews, with traces and evaluations in separate files. |
| T-GOV-373-B2 | confirmed | R-GOV-373 B2. The final blackboard is a snapshot. Named generation and evaluation outputs are replaced. |
| T-GOV-373-B3 | confirmed | R-GOV-373 B3. Resume skips a parseable evaluation for that product and arm. A missing arm starts afresh. XV-8. |
| T-GOV-373-B4 | confirmed | R-GOV-373 B4. Fixed role names map to drawn models. The ASIN used for the session identifies a product. |
| T-GOV-373-B5 | confirmed | R-GOV-373 B5. The worker hierarchy and Manager's routing choices implement the fixed workflow. |
| T-GOV-376-B1 | confirmed | R-GOV-376 B1. The Unity logger writes multiple CSVs and run information under the session directory. |
| T-GOV-376-B2 | confirmed | R-GOV-376 B2. The session logger appends attributed events, utterances and sampled movement. |
| T-GOV-376-B3 | confirmed | R-GOV-376 B3. Pausing can preserve the live round. No saved game-state loader is described. |
| T-GOV-376-B4 | confirmed | R-GOV-376 B4. The displayed rider number derives from the zero-based seat and is reused for later rosters. |
| T-GOV-376-B5 | confirmed | R-GOV-376 B5. Bike membership, leader seat and expiry are state. Transfers and elections produce events. |
| T-GOV-379-B1 | confirmed | R-GOV-379 B1. Comparative records and judge outputs use JSON alongside tabular and JSON inputs. |
| T-GOV-379-B2 | confirmed | R-GOV-379 B2. Deliberation records accumulate in memory. The writer replaces the issue file with final bill and count fields. |
| T-GOV-379-B3 | confirmed | R-GOV-379 B3. Completed issues can survive a crash. Issue mode iterates again on relaunch. |
| T-GOV-379-B4 | confirmed | R-GOV-379 B4. At party level, a separately supplied display name accompanies the ideology key used for party responses. Voter IDs and generated MP seat names have different semantics. R-GOV-379 A1.6. |
| T-GOV-379-B5 | confirmed | R-GOV-379 B5. Voters have district assignments and coalition membership is computed as party-to-seat mappings. |
| T-GOV-381-B1 | confirmed | R-GOV-381 B1. Sessions and cron use separate per-home SQLite databases. The overlay also has files, a ballot ledger and a recall index. XV-9. |
| T-GOV-381-B2 | confirmed | R-GOV-381 B2. Observer batches and Plaza outcomes append. Later deletion of batches and replacement of local ballot state qualify retention. XV-9. |
| T-GOV-381-B3 | confirmed | R-GOV-381 B3. Flushing, archive transfers and ballot-card sessions have recovery paths. Full experiment recovery is unestablished. XV-9. |
| T-GOV-381-B4 | confirmed | R-GOV-381 B4. A validated resident nickname is read from a local profile. Account and tenant identity have independent fields. |
| T-GOV-381-B5 | confirmed | R-GOV-381 B5. Connections pass through proposed, negotiated and accepted states. Recorded meeting marks have owner and attendee identifiers. |
| L69.1 | confirmed | The SQL definition matches the kinds of records in the three SQL cells, including study state, per-experiment dialogue and home-local sessions. R-GOV-366 B1, R-GOV-337 B1 and R-GOV-381 B1. |
| L69.2 | confirmed | All three SQL cells appear in the column. PostgreSQL is documented beside JSON exports in R-GOV-366 B1. Versioned writers and sharded replay are distinguished in R-GOV-337 B1. Per-home SQLite stores appear in R-GOV-381 B1. |
| L69.3 | confirmed | The column has two index entries. R-GOV-362 B1 supports Qdrant and Chroma on selected paths beside Markdown. R-GOV-373 B1 keeps Chroma collections beside run files. |
| L69.4 | confirmed | The table classifies the case JSON and saved NumPy/FAISS cache as files. R-GOV-367 B1. |
| L69.5 | confirmed | The files category occurs 18 times in the table. The statutory index file and optional online telemetry are represented by R-GOV-367 B1 and R-GOV-333 B1. |
| L69.6 | confirmed | The table has two memory entries and two external entries. R-GOV-325 B1, R-GOV-326 B1, R-GOV-327 B1 and R-GOV-355 B1 identify the respective working objects, runner and data. |
| L69.7 | confirmed | The notebook reads remote comparison data and documents other Parquets. The research columns include participant IDs, statement labels and provenance. R-GOV-325 B1, R-GOV-325 B4 and R-GOV-325 A1.16. |
| L69.8 | confirmed | JSON files serve simulation state and both playback paths. The SQLite file belongs to the Django web project. R-GOV-329 B1. |
| L71.1 | confirmed | Substantive durable streams are exemplified by replay rows, agent decisions and session utterances. The end-of-run aggregate is excluded by definition. R-GOV-337 B2, R-GOV-357 B2, R-GOV-376 B2 and R-GOV-343 B2. |
| L71.2 | wrong (material) | The column prints six. Two additional entries meet its rule, yielding at least eight. R-GOV-333 B1 and R-GOV-333 B9 describe committed response traces. R-GOV-338 B1 identifies step results, whose writer appends named decisions and payoffs. `GOV-333__GovSim/simulation/utils/logger.py:59-75` `GOV-333__GovSim/simulation/utils/logger.py:118-144` `GOV-338__RepuNet/task/pd_game/pd_game.py:534-559` |
| L71.3 | wrong (material) | The column prints 21 other entries. Counting the qualifying GovSim trace and RepuNet result writers leaves at most 19. The examples of overwritten histories, dumps and transient tallies do hold. R-GOV-333 B9, R-GOV-338 B1, R-GOV-343 B2, R-GOV-354 B2 and R-GOV-326 B2. `GOV-333__GovSim/simulation/utils/logger.py:59-75` `GOV-338__RepuNet/task/pd_game/pd_game.py:534-559` |
| L71.4 | confirmed | R-GOV-343 B2 distinguishes the appended final TSV summary from sample histories rewritten in place. This fits the stated exclusion. |
| L71.5 | confirmed | R-GOV-381 B2 removes sent telemetry batches, R-GOV-376 B2 reinitializes CSV headers and R-GOV-362 B2 describes replacement of derived modules alongside exchanged-text appends. |
| L71.6 | confirmed | R-GOV-344 B2 and XV-5 identify a severity mismatch before ordinary initialization and action events can reach the append. |
| L71.7 | overstated | Only the first example identifies a replay implementation. R-GOV-329 B2 describes movement playback. R-GOV-379 B2 and R-GOV-379 A1.47 describe persistence of final results without intermediate deliberation sufficient to replay those rounds. |
| L71.8 | confirmed | Raw playback posts coordinates to the frame writer. The persona screen loads one saved state regardless of the requested step. R-GOV-329 B2 and XV-2. |
| L71.9 | confirmed | The comparative JSON retains the adopted bill and round count. Drafts and member votes live in the in-process history. R-GOV-379 B2 and R-GOV-379 A1.47. |
| L73.1 | confirmed | The five state entries are R-GOV-329 B3, R-GOV-330 B3, R-GOV-337 B3, R-GOV-338 B3 and R-GOV-357 B3. Their paths include save-and-fork, step directories and fallback checkpoints. |
| L73.2 | confirmed | The column has two skip, one service and 19 other entries. R-GOV-339 B3 and R-GOV-373 B3 skip prior output. R-GOV-381 B3 resumes several local services. |
| L73.3 | confirmed | Existing memories can feed a fresh session, an API call can retry and GUARDIAN's partial loader requires an initialization path that can fail. R-GOV-362 B3, R-GOV-367 B3, R-GOV-344 B3 and XV-5. |
| L73.4 | confirmed | The highest directory can precede completion of its writes. Even complete snapshots omit investor and trustee encounter histories reinitialized on load. R-GOV-338 B3 and XV-4. |
| L73.5 | confirmed | Latest can fall back to previous while previously appended rows remain. R-GOV-357 B3. |
| L73.6 | confirmed | The existence check uses the detail path, and the aggregate is written afterward. An interrupted second write leaves the skip condition satisfied. R-GOV-339 B3. |
| L73.7 | confirmed | Resume redraws model assignments and skips already evaluated product/arm pairs. R-GOV-373 B3 and XV-8. |
| L75.1 | confirmed | The counts of table entries are 2 editable, 10 separate and 15 other. For examples of the three categories see R-GOV-366 B4, R-GOV-337 B4 and R-GOV-343 B4. |
| L75.2 | confirmed | R-GOV-381 B4 describes the selected resident nickname and R-GOV-366 B4 identifies the exported before-and-after name change. |
| L75.3 | confirmed | Configuration-supplied display names beside slot IDs and external member IDs beside recorded names are represented paths. R-GOV-333 B4 and R-GOV-340 B4. |
| L75.4 | confirmed | These forms occur in R-GOV-342 B4, R-GOV-343 B4, R-GOV-329 B4, R-GOV-362 B4, R-GOV-325 B4 and R-GOV-327 B4, respectively. |
| L75.5 | confirmed | The exported invalid version precedes a separate successful rename whose new display name appears on the next action. R-GOV-366 B4 and XV-1. |
| L75.6 | confirmed | Repeat signup with the same email is documented to return the same user UUID. The resident nickname comes from a validated local profile. R-GOV-381 B4. |
| L75.7 | confirmed | The numeric profile ID can be reused across experiments. It has no global uniqueness guarantee for the person represented. R-GOV-337 B4. |
| L75.8 | confirmed | The checkpoint restores the run ID, internal tags and display names. Creation handles collisions by suffixing display names. R-GOV-357 B4. |
| L75.9 | confirmed | Statement provenance and question topic, persona roles, experiment model labels, district preferences and filename cohort labels appear across R-GOV-325 B4, R-GOV-366 B4, R-GOV-343 B4, R-GOV-331 B4 and R-GOV-379 B4. |
| L75.10 | confirmed | Fields attach to individual roles, experiment conditions and individual statements or posts. R-GOV-366 B4, R-GOV-343 B4, R-GOV-325 B4 and R-GOV-354 B4. |
| L77.1 | confirmed | The table prints 14 formal and 13 other. Examples include current offices in R-GOV-372 B5 and observed follower totals in R-GOV-354 B5. |
| L77.2 | confirmed | The listed structures are represented by R-GOV-372 B5, R-GOV-376 B5, R-GOV-340 B5, R-GOV-344 B5, R-GOV-362 B5, R-GOV-357 B5 and R-GOV-381 B5. |
| L77.3 | confirmed | Stance inputs, fixed debate topology, prose ties, vote edges and follower-based proxies appear in R-GOV-339 B5, R-GOV-343 B5, R-GOV-329 B5, R-GOV-342 B5 and R-GOV-354 B5. |
| L77.4 | confirmed | The membership-interval branch selects the affiliation applicable on the date of the vote. R-GOV-340 B5. |
| L77.5 | confirmed | A cabinet can be cleared and reformed. Premier, president and committee membership have distinct state in the model. R-GOV-372 B5. |
| L77.6 | confirmed | RepuNet stores outgoing links in the initiator’s scratch, copies the gossip to named parties and records the listener’s evaluation. Reputation entries reflect an individual holder’s judgment. R-GOV-338 B5, R-GOV-338 B7 and R-GOV-338 B8. |
| L77.7 | confirmed | Each extracted edge can identify source text. The graph-plus-RLM route caches its graph while rereading the underlying log. R-GOV-362 B5 and XV-7. |
| L77.8 | confirmed | The labelled inference follows from interaction-derived community sets and observational follower and karma counts. Neither measure records reciprocal agreement. R-GOV-357 B5, R-GOV-357 A40 and R-GOV-354 B5. |

## Summary

186 units checked. Confirmed 180, wrong 4 (all material), unsupported 0, overstated 2, missed 0. Verdicts and their effects on the counts are the verifier’s assessments (inference).

- L37.5 — overstated. The general retrieval-engine priority omits the file-backed FAISS exception that line 69 allows.
- T-GOV-333-B2 — wrong (material). The W&B writer commits substantive model-response traces at advancing run-history steps.
- T-GOV-338-B2 — wrong (material). The per-pair results writer appends identified choices, payoffs and outcomes to a durable per-step file.
- L71.2 — wrong (material). The printed six matches the column, but GovSim and RepuNet bring the supported append count to at least eight.
- L71.3 — wrong (material). The printed 21 matches the column, but the two additional append writers leave at most 19 other entries.
- L71.7 — overstated. Generative Agents implements raw playback. VoteSim keeps final bill text and a count without a corresponding deliberation replay.

The three unresolved material rows in XV-3, XV-8 and XV-9 concern A1.13 or B7. None supplied a classification or factual assertion in this assignment. The initial file inventory encountered an unavailable `rg` command, and the task directory did not yet exist. Standard text tools and narrower reads recovered clipped output. The report was written after creating its assigned directory.
