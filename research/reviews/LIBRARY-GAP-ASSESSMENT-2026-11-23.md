# Library gap assessment before the technique catalogue, 2026-11-23

By Claude (Opus 5.5), read-only, at the request of the coordinating Claude session. This is the only file I wrote.
Sources: `Multi-Agent Governance Research Articles/governance_annotated_bibliography.md` (titles, one-line relevance notes, class tags: no abstracts exist there), its `MANIFEST.csv`, the files on disk, `RESEARCH-INVENTORY-2026-11-22.md` §1, and `reading-round-2/SYNTHESIS.md` §1, §5–6 and the theme-report gap sections. I read no papers.
Owner's goal and decisions are as relayed by the coordinating session (owner chat, 2026-11-23): learn how others implemented agent self-government techniques; a technique catalogue from rounds 1–3, then round 4 finds open-source code; round 3 needs no Concord code comparison; licences recorded but not a constraint. "Inference" marks my judgement.

## Summary

1. The library has 324 records in 23 groups. Only 17 have been read (9 in round 1, 8 in round 2), and only 104 have a PDF on disk.
2. 307 records are unread; 87 of those have a PDF on disk (74 in the 16 unread groups, 13 in groups read in part). 220 have no PDF.
3. Almost all are journal articles from 1948–2023: theory, logic, political science and engineering foundations. Only 8 are about LLM agents, and rounds 1–2 already read 3 of them.
4. Rounds 1–2 covered LLM-agent experiments (59 new documents) plus political theory on veto players, committees, elections, commons and representation.
5. Inference: the library's unread value for a technique catalogue sits in three groups: **B** (rules for agents: how to write, check and change them), **G** (commitments and agreements between agents) and **I** (courts, arguments, responsibility). Also small parts of A, C, M, O, P, R and S.
6. Mostly off-topic or redundant: **T** (real-time scheduling), **Q** (cryptography theory), **J** (bounded rationality), **L** (opinion-network measurement), **E** (voting impossibility theorems), **V** (simulation method), **O**'s 1990s management papers.
7. Inference: these papers will rarely have their own code. They supply named techniques that round 4 can then look for in open source.
8. **Recommendation: (b) one targeted round of 25 papers already on disk**, plus up to 20 key papers not on disk if you approve downloading them.
9. A full read (c) would be 87 PDFs now, or 307 if everything were obtained. Most of it would add no technique.
10. Several important areas exist only outside the library and need a web search (§4): working governance tools, secret-ballot software, rule-engine and argumentation software, sortition algorithms, and post-2026-11-14 papers.

## 1. What is unread, compared with what was read

Counts are from my parse of the bibliography and MANIFEST (324 records; 104 on disk), matching the inventory (l.47, l.123). "Kind" uses the bibliography's tags: Direct (about agents/institutions directly), Analogy (human institutions), Foundation (theory/engineering), Method.

| Group | Topic | Records | Read | Unread PDFs on disk | Kind | Years |
|---|---|---:|---:|---:|---|---|
| A | Agent autonomy, organisations | 9 | 0 | 3 | mostly Direct | 1987–2016 |
| B | Norms: representing, checking, changing rules | 23 | 0 | 8 | 16 Direct | 1951–2023 |
| C | Norm emergence, social enforcement | 22 | 0 | 6 | Direct/Analogy | 1964–2019 |
| D | Governance, constitutions | 8 | 1 | 0 | Analogy | 1991–2011 |
| E | Social choice, judgment aggregation | 30 | 2 | 3 | all Foundation | 1948–2017 |
| F | Delegation, committees, checks | 16 | 4 | 0 | all Analogy | 1984–2004 |
| G | Negotiation, agreements, commitments | 15 | 0 | 2 | 13 Direct | 1950–2023 |
| H | Coalitions, cooperation | 8 | 5 | 0 | mixed | 1981–2016 |
| I | Argumentation, legal reasoning, due process | 14 | 0 | 4 | mixed | 1980–2016 |
| J | Knowledge, bounded rationality | 8 | 0 | 2 | Foundation | 1955–2017 |
| K | Collective intelligence, group decisions | 14 | 1 | 4 | Foundation/Analogy | 1956–2017 |
| L | Networks, polarisation, influence | 28 | 0 | 17 | Analogy/Method | 1990–2025 |
| M | LLM societies, agent cognition | 8 | 3 | 4 | Direct | 2024–2026 |
| N | Trust, reputation, identity | 5 | 0 | 2 | Foundation | 1998–2005 |
| O | Memory, archives, provenance | 16 | 0 | 1 | 14 Analogy (management) | 1990–2011 |
| P | Authorisation, information flow | 9 | 0 | 2 | Foundation | 1975–2012 |
| Q | Cryptography, zero-knowledge | 17 | 0 | 9 | Foundation | 1984–2026 |
| R | Privacy, secrecy | 6 | 0 | 3 | Foundation | 2002–2017 |
| S | Distributed consensus, transactions | 14 | 0 | 4 | Foundation | 1978–2022 |
| T | Real-time scheduling, recovery | 21 | 0 | 2 | Foundation | 1973–2011 |
| U | Formal verification | 12 | 1 | 2 | Foundation | 1977–2025 |
| V | Simulation methodology | 15 | 0 | 8 | Method | 1984–2023 |
| W | Online community governance | 6 | 0 | 1 | Analogy | 2001–2019 |

**What rounds 1–2 already covered.** Round 1: veto players and legislative rules (F), commons and cooperation (H), LLM conventions and majority-following (M). Round 2 from the library: polycentric governance (D), judgment aggregation intro and justified representation (E), electoral control and separation of powers (F), information cascades (K), an LLM multi-agent survey (M), accountability requirements (U). Round 2's other 59 documents covered LLM-agent simulations, agent teams, voting and deliberation, legislatures and courts, AI societies and memory (MANIFEST themes 1–6). Round 2's synthesis says those experiments do not establish "complete justice procedures" or reliable appointments (`SYNTHESIS.md` §5, l.144). That gap is where the library's I and B groups could help (inference).

## 2. Which unread groups matter for building self-government

Mapping is inference from titles and relevance notes.

| Concord design area | Unread groups that add techniques | What they offer (from titles) | Already covered by rounds 1–3? |
|---|---|---|---|
| Chambers, offices, roles | A, F | Organisational paradigms, open agent institutions with explicit social rules (GOV-008), committee gatekeeping and oversight (F: "police patrols vs fire alarms", GOV-093) | Partly: veto players, separation of powers, committees (F read in part) |
| Elections and replacement | N, (E) | Reputation models; quota rules and abstentions in voting (E-079, E-088) | Mostly: round 2 elections, AgentElect, VoteSim; RepuNet code in round 3 |
| Voting and deliberation | K, E | Opinion pooling, DeGroot consensus, premise-based vs conclusion-based voting, agenda path-dependence (GOV-071) | Mostly: round 2 theme 3 and judgment-aggregation intro. Remaining E items are impossibility theorems (redundant for techniques) |
| Courts and disputes | **I**, B | Collegial courts and the "doctrinal paradox" (I-133/135/136/139), argument acceptance (I-137), formal responsibility and blame (I-138/140/141/144), normative conflict detection and resolution (B-011/015/019/028) | **Weak**: round 2 found no complete justice procedure |
| Rule change | **B**, C, D | Learning candidate rules (B-020), regulation adaptation (B-025), norm life cycles (B-022), rule grammar (D-057, Ostrom's "grammar of institutions", not on disk) | Partly: round 2 thresholds and constitutional-change experiments |
| Agreements and messages | **G** | Commitments, conversation policies with permissions and obligations, contract conflicts, protocol languages (G-121), maintenance commitments (G-123) | **Not covered** |
| Identity and separation | P, R | Role-based access control, usage control, declassification, contextual integrity, anonymity and secrecy in multi-agent systems | Not covered as techniques; Concord contracts already address this |
| Memory and records | O (GOV-224 only), M, S | Open Provenance Model, CoALA agent memory architecture (GOV-198), transaction commit, snapshots | Partly: round 3 record-keeping; Sept 23 brief covered Paxos Commit (inventory l.80) |
| Failure modes | S, T (GOV-282), W, U | Byzantine faults, rollback-recovery, Wikipedia's rise and decline (W-323), moderation experiment (W-324), enforceable security policies (U-298) | Partly: round 2 failure modes and stress tests |

**Redundant or off-topic for the catalogue (inference):** T except GOV-282 (scheduling already researched in JON-127), Q (crypto primitives: use established libraries), J, L (measuring influence and polarisation: evaluation only), most of E (impossibility proofs), O's 14 management-memory papers, V (useful only as a template for describing techniques), C's evolutionary-norm simulations (overlap with round 1 cooperation).

## 3. Recommendation

| Option | Papers | Reason |
|---|---:|---|
| (a) No more reading | 0 | Fastest. But courts/disputes and agreements/messages would enter the catalogue with almost no source, and round 2 already flagged justice procedures as a gap |
| **(b) Targeted round (recommended)** | **25 on disk**, + up to 20 not on disk if you approve downloads | Fills the court, rule-change and agreement gaps with Direct, technique-bearing papers; small enough for one run of round-2 size or less |
| (c) Full read | 87 on disk; 307 if all were obtained | Mostly theory with no technique to adopt; 220 have no PDF, and 219 were not open access in September (inventory l.18) |

**(b), on disk (25):**
- A: GOV-004, 008
- B: GOV-017, 020, 022, 027, 029, 030, 031, 032
- C: GOV-036, 054
- E: GOV-071
- G: GOV-121, 123
- I: GOV-138, 144 (144 updates 138; 140/141 optional)
- M: GOV-198, 203
- O: GOV-224
- P: GOV-233
- R: GOV-252, 253
- S: GOV-270
- V: GOV-317 (as a format for describing each catalogue technique)

**(b), not on disk, highest value (needs your download permission; inference that many are paywalled):** D-057; B-019, 024, 025, 026, 028; G-111, 118, 119; I-133, 136, 137, 139; F-093, 102; P-227; R-255; T-282; W-323, 324.

## 4. Gaps only a web search could fill (listed, not searched)

- Working open-source governance tools that implement voting, delegation and proposals: DAO governance frameworks, civic platforms, community-moderation and policy tools. The library's W group has only 6 human-community studies.
- Software for normative agents and agent institutions (rule engines, organisation models, interaction-protocol tooling). Inference: group B and G papers name some; their code must be found online.
- Argumentation and legal-reasoning engines, and rule-as-code languages, for courts and disputes.
- Secret-ballot and verifiable-voting software. Group Q is theory only.
- Sortition (random panel selection) algorithms and their code, for elections and replacement.
- Current provenance and identity standards: the library has only the 2011 Open Provenance Model and no decentralised-identity work.
- Append-only ledger and event-store tools for records.
- Papers published after the 2026-11-14 search, especially on LLM-agent constitutions, appeals, impeachment or recall.
- The 8 round-2 papers that promise code but give no link (JON-325 comment).

## Open point for the owner

Do you allow downloading the ~20 not-on-disk papers in §3? Each would need your explicit yes, and many may be paywalled. Without them, option (b) is the 25 on-disk papers only.
