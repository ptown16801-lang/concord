# VS-4

| Unit | Verdict | Evidence |
|---|---|---|
| L89.1 | confirmed | The section heading, the declaration on line 89 and the options-column heading all identify the Concord applications as speculative. |
| L89.2 | confirmed | DECISIONS.md distinguishes acceptance from implementation in its opening and records the operative rules under CON-008, CON-009, CON-041, CON-046 and CON-062. Identity Persistence Contract §1 and Security Domain Contract §§2–4 and 7–9 specify design constraints. |
| L89.3 | confirmed | GOVERNMENT_RECORDS.md opening and §§3–4 present the domain map and common event, command, admission and outbox tables as design proposals. |
| L89.4 | confirmed | Bootstrap audit lines 102–145 discuss same-host storage, rebuildable search, workload, concurrency, authorization and recovery checks. The source inspection date is November 11. |
| L89.5 | confirmed | SOURCES.csv lines 2–6 give all five files the same full commit beginning 33792e04. The five pinned files also match their respective listed SHA-256 digests. |
| L89.6 | confirmed | DECISIONS.md CON-097 supersedes the forty-founder baseline in CON-007 and assigns the prelaunch choice to the owner. GOVERNMENT_RECORDS.md §6 Q8 retained that older baseline. |
| L93.e1 | confirmed | R-GOV-337 B1 traces v1 per-experiment relational storage and the v2 reader's in-memory DuckDB queries against sharded JSONL. |
| L93.e2 | confirmed | R-GOV-381 B1 and XV-9 distinguish the Hermes session and cron stores from the recall index. The recall command implements on-demand rebuild. `GOV-381__agentvillage/skills/recall/scripts/recall.ts:1087-1093` |
| L93.o1 | confirmed | proposal only |
| L93.o2 | confirmed | proposal only |
| L93.o3 | confirmed | proposal only |
| L93.o4 | confirmed | The 27 promoted reports describe their own releases. A search across them for Concord workload and cross-domain transaction evidence found no such measurement or demonstration. The Bootstrap audit lines 128–144 expressly leave benchmarks and adoption checks open. |
| L94.e1 | overstated | R-GOV-337 B6 and V-4 establish per-ID mailbox selection and a common checkpoint. The reader returns and clears the mailbox for its argument. The ReAct router forwards tool arguments to the method. (inference) This supports a filtered view but does not establish mailbox ownership enforcement at the interface. `GOV-337-GOV-370__AgentSociety/packages/agentsociety2/agentsociety2/contrib/env/simple_social_space.py:141-154` `GOV-337-GOV-370__AgentSociety/packages/agentsociety2/agentsociety2/contrib/env/simple_social_space.py:272-291` `GOV-337-GOV-370__AgentSociety/packages/agentsociety2/agentsociety2/contrib/env/simple_social_space.py:309-317` `GOV-337-GOV-370__AgentSociety/packages/agentsociety2/agentsociety2/env/router_react.py:410-440` |
| L94.e2 | confirmed | R-GOV-366 B6 identifies a publicly released successful diary write that includes the entry text, mood and location. |
| L94.o1 | confirmed | proposal only |
| L94.o2 | confirmed | Security Domain Contract §§2–3 lists archive, census and public-view boundaries. DECISIONS.md CON-008, CON-009, CON-016 and CON-034 specify the respective secrecy and proceedings constraints. GOVERNMENT_RECORDS.md §3 distinguishes ballot audiences and qualifies the proposed physical map. |
| L94.o3 | confirmed | proposal only |
| L94.o4 | confirmed | proposal only |
| L94.o5 | confirmed | GOVERNMENT_RECORDS.md §3 expressly leaves physical registry separation and lifecycle interfaces for reconciliation with logical population ownership. Its ballot discussion ties writer separation to domain decisions. Security Domain Contract §§2–3 specifies service boundaries. |
| L95.e1 | confirmed | R-GOV-338 B3 allows the highest step to contain a partial save. R-GOV-339 A1.14 appends a score before explanation parsing can retry. R-GOV-357 B3 allows a previous checkpoint to load while event files reopen for append. XV-4 checked the first two failure paths. |
| L95.o1 | confirmed | proposal only |
| L95.o2 | confirmed | proposal only |
| L95.o3 | confirmed | GOVERNMENT_RECORDS.md §4 proposes insertion checks on all unique keys and a second transaction to append a failure event following rollback. The sketch is illustrative. |
| L95.o4 | confirmed | Identity Persistence Contract §§4–5 specifies source versions, a digest and a raw-history high-water mark, followed by replay after that mark. GOVERNMENT_RECORDS.md §4 illustrates a domain sequence and an externally anchored head hash. |
| L95.o5 | confirmed | Identity Persistence Contract §§4–5 requires current registry and authorization checks and post-checkpoint reconciliation. Security Domain Contract §7 requires durable participant outcomes and treats uncertainty as a separate state. |
| L96.e1 | confirmed | R-GOV-357 B7 records before and after version identifiers and a digest of the post-interaction payload. `GOV-357__terralingua/terralingua/environment/base_env.py:1182-1190` |
| L96.e2 | confirmed | R-GOV-349 B7 links a pollution case via its incident turn to the laws and facts copied for that turn. V-10 confirms that lookup. |
| L96.e3 | confirmed | XV-8 identifies the unresolved material omission in R-GOV-379 B7. The producer includes the optional persona tag, the reader's filename omits it, and voter intersection follows file selection. `GOV-379__VoteSim/simulation/policy_ranking.py:725-737` `GOV-379__VoteSim/simulation/mode_compare.py:219-246` `GOV-379__VoteSim/simulation/mode_compare.py:306-345` |
| L96.o1 | confirmed | proposal only |
| L96.o2 | confirmed | proposal only |
| L96.o3 | confirmed | GOVERNMENT_RECORDS.md §§4 and 5.1 proposes retaining signed inputs with issuer versions and consuming-event references. (inference) The retained copy can show the assertions available for an earlier decision after the source changes. |
| L96.o4 | confirmed | Security Domain Contract §4 requires authority and version constraints in addition to a digest. GOVERNMENT_RECORDS.md §5.1 specifies issuer, schema version, audience, purpose and authority separately from integrity evidence. |
| L96.o5 | confirmed | GOVERNMENT_RECORDS.md §5.1 describes audience-specific references, minimized assertions and protected denial responses. Security Domain Contract §§4 and 9 covers existence-sensitive denial and filtering. |
| L97.e1 | confirmed | R-GOV-329 B2 and XV-2 trace the raw movement viewer posting updated positions to the environment writer at a step path. |
| L97.e2 | confirmed | R-GOV-357 B6 identifies host-readable decision logs and checkpoints with private memory. R-GOV-342 B6 identifies per-seat votes and reasons in shared game exports. |
| L97.e3 | confirmed | R-GOV-381 B2 and XV-9 establish that ending the session removes the cards and order while retaining a pool hash, nonce, status and ending time. R-GOV-381 A1.2 dates the overlay. |
| L97.o1 | confirmed | proposal only |
| L97.o2 | confirmed | proposal only |
| L97.o3 | confirmed | Identity Persistence Contract §8 specifies distinct fields for historical attribution and current permission, with current authorization at discovery and dereference. CON-041 preserves attributable exposure history after access expires. |
| L97.o4 | confirmed | DECISIONS.md CON-062 requires filtering before graph aggregation, search and export because counts, identities and topology can expose protected facts. Security Domain Contract §9 identifies protected membership and resource existence. |
| L98.e1 | confirmed | R-GOV-366 B8 matches sender, recipient and message to a later unread-inbox response that marks it read. A separate send reports a destination lookup failure. XV-1 verified the export comparison. |
| L98.e2 | confirmed | R-GOV-330 B8 traces a read that clears the recipient's queue before the sequential engine calls the recipient's observation method. |
| L98.o1 | confirmed | proposal only |
| L98.o2 | confirmed | proposal only |
| L98.o3 | overstated | Security Domain Contract §§4 and 7 requires stable operation and idempotency bindings for protected effects. GOVERNMENT_RECORDS.md §4 associates a destination with an outbox ID and records delivery by that ID. (inference) These sources support a stable delivery identity. They do not establish a separately required recipient key for retries. |
| L98.o4 | confirmed | Security Domain Contract §9 protects membership, mission metadata and resource existence. GOVERNMENT_RECORDS.md §5.1 discusses linkage across recipients. (inference) A shared recipient log could expose contacts through its metadata. |
| L99.e1 | confirmed | GOV-331-C01 and R-GOV-331 A3 give a paper budget of CHF60,000 and an exported prompt budget of CHF50,000. R-GOV-331 B9 identifies the saved ballot context. |
| L99.e2 | confirmed | R-GOV-357 B9 and XV-6 distinguish corrective conversation turns held in memory from the single rendered user prompt and final action in a decision row. |
| L99.e3 | confirmed | R-GOV-381 B9 describes content-addressed registration in full capture. The registered body has a digest, while the brief labels source types and supplies no complete source-revision manifest. |
| L99.o1 | confirmed | proposal only |
| L99.o2 | confirmed | proposal only |
| L99.o3 | confirmed | proposal only |
| L99.o4 | confirmed | Identity Persistence Contract §§4 and 8 distinguishes evidence available at observation time from later reconstruction. GOVERNMENT_RECORDS.md §§4 and 5.1 identifies exact consumed inputs. (inference) Current data alone leaves historical availability unestablished. |
| L100.e1 | confirmed | R-GOV-376 B3 and V-9 establish that the logger reports append errors and returns. The gameplay state has no corresponding rollback or forced termination on that path. |
| L100.e2 | confirmed | R-GOV-344 B2, R-GOV-344 B3 and XV-5 establish the order in the action handler. It updates trust and enforcement history before the audit call. The ordinary constructor can already fail on its own audit event, so this is a source-path observation. |
| L100.e3 | confirmed | R-GOV-381 B3 and XV-9 identify transient-failure backoff, adoption of abandoned batches and quarantine of rejected batches. |
| L100.o1 | confirmed | DECISIONS.md CON-046 requires durable preservation, pause during collector outage and resumption without duplicate effects after availability returns. |
| L100.o2 | confirmed | DECISIONS.md CON-046 leaves recovery engineering open within its requirements. GOVERNMENT_RECORDS.md §4 says the protocol must reconcile the intent, effect and delivery record. |
| L100.o3 | confirmed | DECISIONS.md CON-046 and Security Domain Contract §7 preserve the authority of a lawfully admitted operation. Resumption requires safe transaction conditions and collector availability. Uncertain outcomes remain under review. |
| L100.o4 | confirmed | GOVERNMENT_RECORDS.md §4 specifies a durable delivery obligation after a commit and reconciliation with the original effect. Security Domain Contract §7 prohibits a duplicate effect. |
| L100.o5 | confirmed | DECISIONS.md CON-046 preserves prior evidence and forbids fabricating historical receipts. Security Domain Contract §§7–8 requires review of uncertain outcomes before recovery. |
| L100.o6 | confirmed | R-GOV-381 B2 and R-GOV-381 B3 describe dropped or skipped telemetry. DECISIONS.md CON-046 governs protected effects. (inference) The research telemetry path supplies no case in which a protected Concord operation is authorized to proceed during an outage. |
| L101.e1 | confirmed | R-GOV-357 B4 describes a generated run ID, founder tag, configurable display name at creation and parent-derived offspring tags. Restarts restore these fields. |
| L101.e2 | confirmed | R-GOV-337 B4 identifies the numeric input profile ID and distinguishes its reuse from assignment of a unique experiment ID. |
| L101.e3 | confirmed | R-GOV-366 B4 distinguishes the failed initial rename from the successful versioned change and shows the new name on the following action. |
| L101.e4 | confirmed | R-GOV-340 B4 locates model labels in result paths and R-GOV-366 B4 identifies roster roles. The other two examples have support in the earlier B4 paragraph on line 75. R-GOV-325 B4 names statement provenance and R-GOV-331 B4 locates district labels in persona descriptions. `GOV-325__habermas_machine/analysis/serialise.py:62-72` `GOV-331__LLM_voting/data/lab_persona.csv:1-3` |
| L101.o1 | confirmed | Identity Persistence Contract §1 defines a persistent immutable registry ID, temporary execution session and replaceable credentials. |
| L101.o2 | confirmed | proposal only |
| L101.o3 | confirmed | proposal only |
| L101.o4 | confirmed | The round 3 handoff §9 explicitly leaves name and tag details to the owner. Identity Persistence Contract §§1 and 8 specifies identity and access semantics. GOVERNMENT_RECORDS.md §§3 and 5.1 specifies record custody and derivative audiences. Neither establishes a general tag vocabulary or who may assign tags. |
| L101.o5 | confirmed | GOVERNMENT_RECORDS.md §5.1 discusses linkage through shared assertions and small cohorts across audience-specific references. Identity Persistence Contract §8 restricts discovery by current permission. (inference) Reusing a public alias or tag can supply such a link. |
| L102.e1 | confirmed | R-GOV-340 B5 selects external affiliations by date. R-GOV-372 B5 stores simulated legislators, committees and current officeholders. R-GOV-338 B5 traces subjective ratings. R-GOV-357 B5 locates communities in offline interaction analysis. |
| L102.o1 | confirmed | proposal only |
| L102.o2 | confirmed | proposal only |
| L102.o3 | confirmed | proposal only |
| L102.o4 | confirmed | DECISIONS.md CON-062 lists the initial typed relationships and requires permission filtering before aggregation, layout, queries or export. |
| L102.o5 | confirmed | DECISIONS.md CON-062 requires explicit authorized derivatives for cross-domain disclosure and treats graph exploration as non-authoritative. Identity Persistence Contract §8 requires current access at dereference. |
| L106.1 | confirmed | The table on lines 39–67 identifies the report for each folder and uses the B1–B9 header to designate the row for each cell. Line 37 explains the classification method. |
| L106.2 | confirmed | The table header and definitions on lines 69–85 distinguish storage, history, restart, identification, relations, privacy, links, messaging and prompt capture. |
| L106.3 | confirmed | R-GOV-329 B1 describes embedding files and the Django database. R-GOV-333 B1 describes local run files and remote metrics. Both table entries are files. |
| L106.4 | confirmed | R-GOV-367 B3 describes API retry without run resumption and R-GOV-367 B8 describes saved, ordered stage utterances. The table gives that project's B3 cell the category other. |
| L106.5 | confirmed | Line 37 gives criterion-specific priorities for multiple paths. For example, R-GOV-337 B1 covers a v1 SQL writer and v2 replay files, and R-GOV-366 B1 covers an architecture description alongside exported traces. |
| L106.6 | confirmed | R-GOV-366 B1 documents PostgreSQL while leaving transactions and schema unverified. R-GOV-337 B1 cites a writer and model definitions. (inference) The latter gives direct implementation evidence about writes. |
| L106.7 | confirmed | RUN-REPORT.md records offline static reads for the full run. V-2, V-9 and V-10 describe checks of sources, exports, archive members and paper copies. |
| L106.8 | confirmed | R-GOV-333 A1.9 and the reproduction notes record missing historical inputs. R-GOV-366 B6 leaves deployment enforcement unverified. The Bootstrap audit lines 128–145 leaves comparative performance evaluation open. RUN-REPORT.md records static review rather than reproduced runs. |
| L107.1 | confirmed | V-2 and the coverage and problems sections of R-GOV-325 identify both the missing separate supplement and the externally hosted research Parquets. R-GOV-325 A1.3 describes the cohort selection available in the notebook. |
| L107.2 | confirmed | R-GOV-327 A1.28 and V-2 identify templates and documentation in the tracked release and the external MALLM package needed for execution. |
| L107.3 | confirmed | R-GOV-355 B1 identifies presentation assets, browser code and a pointer to external data. |
| L107.4 | confirmed | R-GOV-366 B9 and its coverage log identify prompt documentation and selected Season 1 traces. R-GOV-381 A1.2 and GOV-381-C01 distinguish the later India deployment from the Esmeralda experiment. |
| L107.5 | confirmed | R-GOV-349 B2 distinguishes mutable in-memory state, selective exported snapshots and logs. R-GOV-379 A1.47 and V-10 distinguish final comparative bills and round counts from intermediate drafts and votes. |
| L107.6 | confirmed | R-GOV-366 B8 and its coverage log specify targeted excerpts of the large tool traces. XV-1 checks the matched send, inbox read and failed send. V-10 also identifies finite samples from large VoteSim score files. |
| L107.7 | confirmed | R-GOV-366 coverage records a shallow clone. R-GOV-325 A1.3 and V-2 identify missing study inputs. R-GOV-379 reproduction notes identify the absent original provider snapshot. R-GOV-357 A5 and its reproduction notes identify missing seeds and separate random generators. |
| L108.1 | confirmed | XV-3 flags R-GOV-330 A1.13. The Island configuration offers a sequential engine, chooses the first eligible actor and advances the clock after the roster acts. `GOV-330__concordia/examples/concordia_island/island_simulation.py:387-403` `GOV-330__concordia/examples/concordia_island/prefabs/island_gm.py:1286-1300` `GOV-330__concordia/examples/concordia_island/sim/fixed_clock.py:547-570` |
| L108.2 | confirmed | XV-8 flags R-GOV-379 B7. The comparison reader omits the producer's cohort tag, and its write-mode output also omits the tag. `GOV-379__VoteSim/simulation/policy_ranking.py:725-737` `GOV-379__VoteSim/simulation/mode_compare.py:219-246` `GOV-379__VoteSim/simulation/mode_compare.py:441-452` |
| L108.3 | confirmed | XV-9 flags R-GOV-381 B7. The marker can include run-level counts and a refusal carrying retained text, feedback, code, time and keys. `GOV-381__agentvillage/skills/index-network/scripts/welcome.ts:687-691` `GOV-381__agentvillage/skills/index-network/scripts/welcome.ts:717-719` `GOV-381__agentvillage/skills/index-network/scripts/welcome.ts:831-846` |
| L108.4 | confirmed | R-GOV-381 B7's event, parent-run and request references and sanitized-prompt hashes support the evidence category independently of the marker issue identified in XV-9 in the same paragraph. `GOV-381__agentvillage/plugins/av-events/_collector.py:790-815` `GOV-381__agentvillage/plugins/av-events/__init__.py:374-404` |
| L108.5 | confirmed | XV-8 confirms the ordinary joins in R-GOV-379 B7 while identifying the separate cohort issue. Compare intersects issue and voter keys and uses ranked system names to fetch bills. `GOV-379__VoteSim/simulation/mode_compare.py:278-289` `GOV-379__VoteSim/simulation/mode_compare.py:306-345` |
| L109.1 | confirmed | XV-7 identifies the shared name in the test question and mocked answer, which prevents its assertion from isolating the answer. It separately confirms the append and reload paths in R-GOV-362 A1.7. |
| L109.2 | confirmed | R-GOV-343 A1.34 cites page 14. XV-5 locates both the 30-item sample and version 3.0.0 on page 15 and retains the substantive uncertainty. |
| L109.3 | confirmed | V-5 identifies appendix page 3 for the templates in R-GOV-342 A12 and the all-self rule in R-GOV-342 A14. |
| L109.4 | confirmed | V-6 gives pages 16–17 for the seven role descriptions in R-GOV-343 A1.25 and page 15 for the paper's test split in R-GOV-343 A1.30. |
| L109.5 | confirmed | V-5, V-6 and XV-5 expressly preserve the template, scoring, split and subset comparisons after correcting their paper locations. |
| L109.6 | confirmed | RUN-REPORT.md and STATUS.csv record the promotions. XV-1 through XV-9 identify the changed rows, which include the remaining material qualifications recorded in the preceding paragraph. |
| L109.7 | unsupported | V-10 and XV-3 record unavailable ripgrep during verification. RUN-REPORT.md and the S entry in STATUS.csv record the synthesis stage without a command chronology. The first synthesis inventory command is independently unverified. |
| L109.8 | confirmed | V-10 records Git and shell searches, XV-3 records standard text searches, and R-GOV-366's coverage log documents bounded text samples. These accounts support the stated methods that supplied the local evidence. |

## Summary

Of 105 assigned units, 102 are confirmed, 0 wrong, 1 unsupported, 2 overstated and 0 missed.

- L94.e1 — overstated. The common checkpoint and per-ID reads are supported. The interface accepts the supplied mailbox ID without establishing the caller's ownership.
- L98.o3 — overstated. The contract requires stable operation and idempotency bindings. The proposed outbox tracks a destination-specific delivery by outbox ID and does not require a separate recipient key.
- L109.7 — unsupported. Earlier verifiers documented unavailable ripgrep. The available synthesis-stage records do not identify its first inventory command.

The initial check found the task directory absent. It was created before writing this report. An inventory lookup found no retained file in the synthesis work directory, including the queried placeholder. Bounded follow-up reads recovered the relevant passages after terminal output truncation. A line-numbering pipeline reported a closed pipe after printing the requested CSV header. A direct bounded read of the source rows verified the district labels.
