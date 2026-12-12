# Papers for the human-vs-agent question, 2026-11-23

Part A (below): unread library papers. Part B (at the end): web finds from deep research, with ~100 sources and plain findings per sub-question.

# Part A — Unread library papers

By Claude (Opus 5.5), read-only, at the request of the coordinating Claude session. This is the only file I wrote.
**Question (owner, 2026-11-23, as relayed by the coordinating session; not yet filed):** "Do methods designed for human group decisions work for AI agents, and for which goals and models?" Sub-questions: 1 Voting, 2 Deliberation, 3 Checks between bodies, 4 Rule change, 5 Appointments, 6 Rules and judging, 7 Manipulation, 8 Diversity.
**Owner rule applied:** no topic or human-only work is dropped as off-topic. My earlier "off-topic" labels for groups E, J, L, Q, T, V and O (`LIBRARY-GAP-ASSESSMENT-2026-11-23.md` §2) are set aside here.
**Method:** all 307 unread records in `Multi-Agent Governance Research Articles/governance_annotated_bibliography.md`. "Read" means the 17 library papers from rounds 1–2; GOV-325–383 are not in the 324-record library. I used titles and the bibliography's one-line relevance notes, and opened the first pages of 6 on-disk PDFs whose titles were ambiguous (GOV-193, 195, 196, 199, 203; GOV-049 and 201 are not on disk). **Every sub-question tag is my inference.** The "Reason" column quotes the bibliography's relevance note.
**"Kind" column:** *Human* = the bibliography tags it as a human-institution analogy. *Human (formal theory)* = social choice, logic or game theory built for human or general decisions. *Agent* = about artificial agents. *Method (modelling)* = how to build and report simulations, which is useful for running a human-vs-agent test. "Method" in the sub-question column means the same.

## Summary

1. 220 of the 307 unread papers bear on at least one sub-question (inference); 67 of them are on disk.
2. Most come from the human domain: political science, law, social choice, psychology of groups, opinion dynamics.
3. Voting (52 papers) and deliberation (66) are the best covered, almost all by human-domain or formal theory: Arrow, May, Gibbard, judgment aggregation, DeGroot consensus, opinion pooling, group polarisation.
4. Rules and judging (61) has two halves: logic for agent rules (group B), and human collegial-court theory (I-133, 135, 136, 139).
5. Checks between bodies (19) are almost all human political science on committees, oversight and delegation (group F).
6. Appointments is the thinnest (11). It covers delegation, role assignment and reputation, with nothing on elections to office, vacancies or sortition.
7. Manipulation (19): strategy-proofness and agenda manipulation from social choice, plus Byzantine faults and covert channels from computing (inference that these transfer).
8. Diversity (34) draws on human homophily, polarisation and diverse-team research. None tests mixing AI models.
9. **No unread paper is a controlled human-vs-agent comparison.** GOV-195 compares LLM-agent opinion simulation against real human social-media data (partial). GOV-049 compares norm internalisation in humans and AI conceptually (title only).
10. 87 papers bear on none of the 8 (listed at the end, not dropped): mainly scheduling, cryptography proofs, verification and organisational-memory papers. Every sub-question has some library paper, but none has direct comparison evidence. That evidence needs a web search.

## Counts by sub-question (inference; a paper can count under several)

| Sub-question | Papers | On disk | Human | Human (formal theory) or Method | Agent |
|---|---:|---:|---:|---:|---:|
| 1 Voting | 52 | 11 | 7 | 42 | 3 |
| 2 Deliberation | 66 | 20 | 30 | 23 | 13 |
| 3 Checks between bodies | 19 | 3 | 12 | 4 | 3 |
| 4 Rule change | 26 | 7 | 7 | 7 | 12 |
| 5 Appointments | 11 | 1 | 5 | 4 | 2 |
| 6 Rules and judging | 61 | 19 | 10 | 24 | 27 |
| 7 Manipulation | 19 | 7 | 4 | 14 | 1 |
| 8 Diversity | 34 | 17 | 18 | 9 | 7 |
| Method (for running comparisons) | 13 | 7 | – | 13 | – |

## Direct human-vs-agent comparisons

- **Unread, partial:** ★ GOV-195 (2025, on disk). LLM-agent opinion simulation tested against four real Weibo datasets, per its abstract. It compares a model with human data, not human and agent groups under the same rules.
- **Unread, conceptual:** GOV-049 (2010, not on disk). From the title only, it is a conceptual comparison of norm internalisation in humans and AI.
- **Agents standing in for humans, no comparison found in the abstract:** GOV-196 (an LLM represents human decisions in a norm-diffusion model), GOV-203 (GPLab policy simulation with "bounded rationality" LLM agents).
- **Already read, so outside scope but relevant:** GOV-200 and GOV-202 (round 1; GOV-202's title, "beyond human scale", suggests a comparison with human group size: inference) and GOV-331 (round 2, the one you named).

## Sub-questions with no library paper of a given kind (for a web search; listed only)

No sub-question is empty. The library has **no direct human-vs-agent comparison for any of the 8**. Specific holes:
- **5 Appointments:** nothing on elections to office, vacancy filling, succession or sortition (random selection) in humans or agents.
- **8 Diversity:** nothing on whether mixing AI models or personas reproduces human variety.
- **7 Manipulation:** nothing on agent-specific manipulation (sycophancy, prompt injection, collusion between models). Only classical strategic-voting and fault theory.
- **3 Checks between bodies:** no agent study of bicameral or oversight structures in the library (round 2 covered some outside it).
- **1 Voting, 2 Deliberation:** no experimental studies that run the same voting rule or deliberation protocol on humans and LLMs, apart from GOV-331 (round 2).

## Table: papers bearing on the question

Sorted by GOV ID. Sub-question tags and the "Kind" mapping are inference; reasons are the bibliography's notes.

| GOV ID | Title | Year | Group | Sub-question(s) | Kind | On disk | Reason (bibliography) |
|---|---|---|---|---|---|---|---|
| GOV-001 | Distributed problem-solving techniques: A survey | 1987 | A | 2 Deliberation | Human (formal theory) | no | Distributed coordination and information exchange. |
| GOV-004 | Towards Flexible Teamwork | 1997 | A | 2 Deliberation, 5 Appointments | Agent | yes | Coordination, joint intentions, communication and responsibility under uncertainty. |
| GOV-005 | Modelling Social Action for AI Agents | 1998 | A | 2 Deliberation | Agent | no | Social actions, dependence and coordination among agents. |
| GOV-006 | Multiagent systems: A survey from a machine learning perspective | 2000 | A | 8 Diversity | Human (formal theory) | no | Interaction, heterogeneity and coordination; broad MAS foundation. |
| GOV-007 | A survey of multi-agent organizational paradigms | 2004 | A | 3 Checks, 5 Appointments | Agent | no | Organizational structures, roles, teams and coalitions. |
| GOV-008 | Communicating open systems | 2012 | A | 6 Rules/judging | Agent | yes | Open agent institutions and interaction governed by explicit social structures. |
| GOV-009 | Preference-based reasoning in BDI agent systems | 2016 | A | 1 Voting | Agent | yes | Preferences and practical choice within belief-desire-intention agents. |
| GOV-010 | Deontic logic | 1951 | B | 6 Rules/judging | Human (formal theory) | no | Logical foundations of permission, obligation and prohibition. |
| GOV-011 | A functional taxonomy of normative conflict | 1987 | B | 6 Rules/judging, 4 Rule change | Human (formal theory) | no | Classifying rule conflicts before selecting a remedy. |
| GOV-012 | Prescribed mental attitudes in goal-adoption and norm-adoption | 1999 | B | 6 Rules/judging | Agent | no | Separates internal attitudes from externally prescribed norms. |
| GOV-013 | From conventions to prescriptions: Towards an integrated view of norms | 1999 | B | 6 Rules/judging, 4 Rule change | Agent | no | Difference between observed regularity and binding prescription. |
| GOV-014 | Autonomous Agents with Norms | 1999 | B | 6 Rules/judging | Agent | no | Explicit obligations and permissions for autonomous agents. |
| GOV-015 | On the formal analysis of normative conflicts | 2000 | B | 6 Rules/judging | Human (formal theory) | no | Formal characterization of incompatible institutional obligations. |
| GOV-016 | Input/output logics | 2000 | B | 6 Rules/judging | Human (formal theory) | no | Separates factual inputs from normative outputs. |
| GOV-017 | Introduction to normative multiagent systems | 2006 | B | 6 Rules/judging | Agent | yes | Institutional and normative MAS research framing. |
| GOV-018 | Introduction to the special issue on normative multi-agent systems | 2008 | B | 6 Rules/judging | Agent | no | Research framing for normative agent governance; journal introduction. |
| GOV-019 | Normative conflict resolution in multi-agent systems | 2009 | B | 6 Rules/judging | Human (formal theory) | no | Formal conflict-resolution mechanisms for agent obligations. |
| GOV-020 | Normative design using inductive learning | 2011 | B | 4 Rule change | Agent | yes | Learning candidate normative rules; adoption still requires authority. |
| GOV-021 | Open issues for normative multi-agent systems | 2011 | B | 6 Rules/judging, 4 Rule change | Agent | no | Unresolved normative architecture and enforcement questions. |
| GOV-022 | The Current State of Normative Agent-Based Systems | 2011 | B | 4 Rule change, 6 Rules/judging | Agent | yes | Norm life cycles, normative architectures and terminology. |
| GOV-023 | Cognitive dynamics of norm compliance: From norm adoption to flexible automated conformity | 2012 | B | 6 Rules/judging | Agent | no | Distinguishes adopting norms from rigid compliance. |
| GOV-024 | Distributed norm management for multi-agent systems | 2012 | B | 3 Checks, 6 Rules/judging | Human (formal theory) | no | Norm management across independently governed agent domains. |
| GOV-025 | Robust regulation adaptation in multi-agent systems | 2013 | B | 4 Rule change | Agent | no | Rule adaptation and resilience to changing agent behavior. |
| GOV-026 | A logic for normative multi-agent programs | 2013 | B | 6 Rules/judging | Agent | no | Explicit semantics for agent behavior under normative constraints. |
| GOV-027 | Norms and value based reasoning: Justifying compliance and violation | 2017 | B | 6 Rules/judging | Agent | yes | Reasoned norm compliance, exceptions and value conflict. |
| GOV-028 | Detection and resolution of normative conflicts in multi-agent systems: a literature survey | 2017 | B | 6 Rules/judging | Human (formal theory) | no | Explicit conflict detection and lawful reconciliation among binding norms. |
| GOV-029 | Severity-sensitive norm-governed multi-agent planning | 2018 | B | 6 Rules/judging | Agent | yes | Explicit treatment of obligation severity and planning conflicts. |
| GOV-030 | Specification of Sociotechnical Systems via Patterns of Regulation and Control | 2020 | B | 3 Checks, 6 Rules/judging | Agent | yes | Regulation and control patterns for institutional relationships. |
| GOV-031 | Governance of Autonomous Agents on the Web: Challenges and Opportunities | 2022 | B | 6 Rules/judging, 3 Checks | Agent | yes | Governance, norms and interoperable authority across autonomous agents. |
| GOV-032 | A Normative Approach for Resilient Multiagent Systems | 2023 | B | 6 Rules/judging | Agent | yes | Resilient coordination through explicit normative relationships. |
| GOV-033 | The Internalization of Moral Norms | 1964 | C | 6 Rules/judging | Human | no | Human norm internalization as an analogy, not an agent mental-state claim. |
| GOV-034 | Norms: The Problem of Definition and Classification | 1965 | C | 6 Rules/judging | Human | no | Terminological distinction among kinds of normative claims. |
| GOV-035 | An Evolutionary Approach to Norms | 1986 | C | 6 Rules/judging, 4 Rule change | Human | no | Enforcement and metanorms as hypotheses for institutional design. |
| GOV-036 | Normative Reputation and the Cost of Compliance | 1998 | C | 6 Rules/judging, 7 Manipulation | Agent | yes | Reputation, compliance and enforcement costs. |
| GOV-037 | The Origin of Institutions: Socio-Economic Processes, Choice, Norms, and Conventions | 1999 | C | 4 Rule change | Agent | no | Institution emergence from agent interaction. |
| GOV-038 | Simulating Norms, Social Inequality, and Functional Change in Artificial Societies | 1999 | C | 4 Rule change, 8 Diversity | Agent | yes | Norms, unequal positions and institutional change. |
| GOV-039 | The Evolution of Norms | 2001 | C | 4 Rule change | Human | no | Norm sustainability through social enforcement. |
| GOV-040 | From Social Monitoring to Normative Influence | 2001 | C | 6 Rules/judging | Agent | no | Monitoring and social influence without conflating evidence and authority. |
| GOV-041 | Learning to Be Thoughtless: Social Norms and Individual Computation | 2001 | C | 2 Deliberation | Human | no | Norms reduce deliberative computational load. |
| GOV-042 | Simulation of the Learning of Norms | 2001 | C | 4 Rule change | Human (formal theory) | no | Learning normative behavior within artificial societies. |
| GOV-043 | Group Beneficial Norms Can Spread Rapidly in a Structured Population | 2002 | C | 4 Rule change | Human | no | Structured populations and spread of group-beneficial rules. |
| GOV-044 | Group Reputation Supports Beneficent Norms | 2002 | C | 6 Rules/judging | Agent | no | Group reputation and beneficial normative behavior. |
| GOV-045 | Back to Norms! On the Scope and Dynamics of Norms and Normative Action | 2002 | C | 4 Rule change | Human (formal theory) | no | Norm types, scope and change over time. |
| GOV-046 | Spread of Two Linked Social Norms on Complex Interaction Networks | 2004 | C | 4 Rule change | Human (formal theory) | no | Coupled norms and network-dependent diffusion. |
| GOV-047 | The Evolution of Norms | 2005 | C | 4 Rule change | Human | yes | Norm change and persistence as social-evolution mechanisms. |
| GOV-048 | Homo Socionicus: a Case Study of Simulation Models of Norms | 2008 | C | 6 Rules/judging | Agent | yes | Comparison of normative behavior models. |
| GOV-049 | Norm Internalisation in Human and Artificial Intelligence | 2010 | C | 6 Rules/judging, 8 Diversity | Agent; Conceptual human–AI comparison (inference from title) | no | Distinguishes human norm internalization from computational representations. |
| GOV-050 | The influence of random interactions and decision heuristics on norm evolution in social networks | 2011 | C | 4 Rule change | Agent | yes | Distinguishes topology and local heuristics in changing norms. |
| GOV-051 | Norm creation, spreading and emergence: A survey of simulation models of norms in multi-agent systems | 2011 | C | 4 Rule change | Agent | no | Compares norm creation, propagation and emergence mechanisms. |
| GOV-052 | Robust convention emergence in social networks through self-reinforcing structures dissolution | 2013 | C | 4 Rule change | Agent | no | Convention stability and local reinforcing clusters. |
| GOV-053 | Collective Learning for the Emergence of Social Norms in Networked Multiagent Systems | 2014 | C | 4 Rule change | Agent | no | Networked agent learning and collective convention formation. |
| GOV-054 | Norm emergence in multiagent systems: a viewpoint paper | 2019 | C | 4 Rule change | Agent | yes | Bottom-up norms, topology, propagation and transition toward explicit governance. |
| GOV-055 | Institutions | 1991 | D | 4 Rule change, 3 Checks | Human | no | Rules, constraints and institutional persistence. |
| GOV-056 | Aggregation and deliberation: On the possibility of democratic legitimacy | 1994 | D | 1 Voting, 2 Deliberation | Human | no | Legitimacy conditions for deliberation and voting. |
| GOV-057 | A Grammar of Institutions | 1995 | D | 6 Rules/judging, 4 Rule change | Human (formal theory) | no | Formal decomposition of institutional statements and rules. |
| GOV-058 | International Norm Dynamics and Political Change | 1998 | D | 4 Rule change | Human | no | Norm entrepreneurship, institutionalization and change as political analogies. |
| GOV-059 | Bounded rationality and public policy: Herbert A. Simon and the decisional foundation of collective choice | 2002 | D | 2 Deliberation | Human (formal theory) | no | Institutional choice under limited attention, information and computational resources. |
| GOV-060 | Social choice theory and deliberative democracy: A reconciliation | 2003 | D | 1 Voting, 2 Deliberation | Human | no | Connects deliberation with collective choice rather than treating them as substitutes. |
| GOV-062 | The Logical Space of Democracy | 2011 | D | 1 Voting, 2 Deliberation, 3 Checks | Human | no | Conceptual dimensions of democratic institutions. |
| GOV-063 | On the rationale of group decision-making | 1948 | E | 1 Voting | Human (formal theory) | no | Preference structure and group decision rules. |
| GOV-064 | A Difficulty in the Concept of Social Welfare | 1950 | E | 1 Voting | Human (formal theory) | no | Trade-offs among aggregation desiderata under stated assumptions. |
| GOV-065 | A Set of Independent Necessary and Sufficient Conditions for Simple Majority Decision | 1952 | E | 1 Voting | Human (formal theory) | no | Axiomatic characterization of binary majority decisions. |
| GOV-066 | Manipulation of Voting Schemes: A General Result | 1973 | E | 1 Voting, 7 Manipulation | Human (formal theory) | no | Strategic manipulation limits for collective choice mechanisms. |
| GOV-067 | Strategy-proofness and Arrow’s conditions: Existence and correspondence theorems for voting procedures and social welfare functions | 1975 | E | 1 Voting, 7 Manipulation | Human (formal theory) | no | Limits on strategy-proof preference aggregation. |
| GOV-068 | Collective coherence? | 2001 | E | 1 Voting, 6 Rules/judging | Human (formal theory) | no | Whether collective outcomes preserve coherence. |
| GOV-069 | Rational aggregation | 2002 | E | 1 Voting | Human (formal theory) | no | Rationality constraints on institutional aggregation. |
| GOV-070 | Aggregating Sets of Judgments: An Impossibility Result | 2002 | E | 1 Voting, 6 Rules/judging | Human (formal theory) | no | Consistency trade-offs in collective judgment. |
| GOV-071 | A Model of Path-Dependence in Decisions over Multiple Propositions | 2004 | E | 1 Voting, 7 Manipulation, 4 Rule change | Human (formal theory) | yes | Agenda order and sequential adoption effects. |
| GOV-072 | Aggregating Sets of Judgments: Two Impossibility Results Compared | 2004 | E | 1 Voting | Human (formal theory) | no | Comparison of distinct aggregation impossibility claims. |
| GOV-073 | The Probability of Inconsistencies in Complex Collective Decisions | 2005 | E | 1 Voting | Human (formal theory) | no | Risk of inconsistency across connected decisions. |
| GOV-074 | Democratic answers to complex questions—an epistemic perspective | 2006 | E | 1 Voting, 2 Deliberation | Human (formal theory) | no | Accuracy of collective responses to logically connected questions. |
| GOV-075 | Judgment aggregation: (Im)possibility theorems | 2006 | E | 1 Voting | Human (formal theory) | no | Formal limits and feasible designs for judgment aggregation. |
| GOV-076 | An Arrow-like theorem for voting with logical consequences | 2006 | E | 1 Voting | Human (formal theory) | no | Consequences of logically linked ballot questions. |
| GOV-077 | A generalised model of judgment aggregation | 2007 | E | 1 Voting | Human (formal theory) | no | General frameworks for collective propositions. |
| GOV-078 | Arrow’s theorem in judgment aggregation | 2007 | E | 1 Voting | Human (formal theory) | yes | Trade-offs when aggregating structured judgments. |
| GOV-079 | Judgment aggregation by quota rules: Majority voting generalized | 2007 | E | 1 Voting, 4 Rule change | Human (formal theory) | no | Threshold and quota-based rule adoption. |
| GOV-080 | Strategy-proof judgment aggregation | 2007 | E | 1 Voting, 7 Manipulation | Human (formal theory) | no | Manipulation incentives in proposition-by-proposition voting. |
| GOV-081 | A liberal paradox for judgment aggregation | 2008 | E | 1 Voting | Human (formal theory) | no | Conflicts between individual rights and collective judgments. |
| GOV-082 | Judgment aggregation without full rationality | 2008 | E | 1 Voting | Human (formal theory) | no | Aggregation with bounded or inconsistent individual judgments. |
| GOV-083 | Which worlds are possible? A judgment aggregation problem | 2008 | E | 1 Voting | Human (formal theory) | no | Consistency among judgments of possibility. |
| GOV-084 | Majority voting on restricted domains | 2010 | E | 1 Voting, 8 Diversity | Human (formal theory) | no | Conditions permitting coherent majority aggregation. |
| GOV-085 | The impossibility of unbiased judgment aggregation | 2010 | E | 1 Voting | Human (formal theory) | no | Limits on unbiased aggregation under explicit axioms. |
| GOV-086 | The premise-based approach to judgment aggregation | 2010 | E | 1 Voting, 6 Rules/judging | Human (formal theory) | no | Distinguishes voting on reasons from voting on conclusions. |
| GOV-087 | Aggregation of binary evaluations | 2010 | E | 1 Voting | Human (formal theory) | no | Aggregation of binary institutional decisions. |
| GOV-088 | Aggregation of binary evaluations with abstentions | 2010 | E | 1 Voting | Human (formal theory) | no | Abstentions and partial participation without synthesized assent. |
| GOV-090 | The theory of judgment aggregation: an introductory review | 2012 | E | 1 Voting | Human (formal theory) | no | Collective consistency across interconnected institutional propositions. |
| GOV-091 | Propositionwise judgment aggregation: the general case | 2013 | E | 1 Voting | Human (formal theory) | yes | General limits on independent proposition aggregation. |
| GOV-093 | Congressional Oversight Overlooked: Police Patrols versus Fire Alarms | 1984 | F | 3 Checks | Human | no | Continuous investigation versus complaint-triggered oversight. |
| GOV-095 | Collective Decision-Making and Standing Committees: An Informational Rationale for Restrictive Amendment Procedures | 1987 | F | 3 Checks, 2 Deliberation | Human | no | How committee structure and amendment rules affect information. |
| GOV-096 | Administrative Procedures as Instruments of Political Control | 1987 | F | 3 Checks | Human | no | Procedural constraints on delegated administrative discretion. |
| GOV-097 | Asymmetric Information and Legislative Rules with a Heterogeneous Committee | 1989 | F | 3 Checks, 8 Diversity | Human | no | Heterogeneous committees, expertise and legislative rule design. |
| GOV-098 | Organization of Informative Committees by a Rational Legislature | 1990 | F | 3 Checks, 5 Appointments | Human | no | Committee composition and useful reporting to a parent institution. |
| GOV-099 | Political Control Versus Expertise: Congressional Choices about Administrative Procedures | 1995 | F | 3 Checks, 5 Appointments | Human | no | Expertise and control as distinct reasons for institutional procedure. |
| GOV-101 | Formal and Real Authority in Organizations | 1997 | F | 3 Checks, 5 Appointments | Human | no | Distinguishes written authority from practical control. |
| GOV-102 | An Informational Rationale for Committee Gatekeeping Power | 1997 | F | 3 Checks, 7 Manipulation | Human | no | Committee agenda control and information quality. |
| GOV-104 | Partisan and Bipartisan Signaling in Congress | 1998 | F | 2 Deliberation, 8 Diversity | Human | no | Signals, cross-group support and strategic institutional communication. |
| GOV-105 | Legislating from Both Sides of the Aisle: Information and the Value of Bipartisan Consensus | 1999 | F | 2 Deliberation, 8 Diversity | Human | no | Inter-group agreement as an informational phenomenon rather than automatic correctness. |
| GOV-106 | Theories of Delegation | 2001 | F | 3 Checks, 5 Appointments | Human | no | Delegation, expertise, monitoring and commitment under divergent institutional objectives. |
| GOV-108 | Spatial Models of Delegation | 2004 | F | 3 Checks, 5 Appointments | Human | no | Shows why conclusions about delegation depend on information and institutional assumptions. |
| GOV-109 | The Bargaining Problem | 1950 | G | 2 Deliberation | Human (formal theory) | no | Axiomatic bargaining outcomes; a solution concept is not actual assent or registration. |
| GOV-110 | A Generic Model for Negotiating Agents | 1992 | G | 2 Deliberation | Agent | no | General structure for offers, counteroffers and coordinated agreements. |
| GOV-111 | Commitments and Conventions: The Foundation of Coordination in Multi-Agent Systems | 1993 | G | 2 Deliberation | Agent | no | Commitments and conventions as coordination abstractions. |
| GOV-112 | Designing and Building an Automated Negotiation Agent | 1995 | G | 2 Deliberation | Agent | no | Agent-level bargaining and practical negotiation mechanisms. |
| GOV-113 | Negotiation and Cooperation in Multi-Agent Environments | 1997 | G | 2 Deliberation | Agent | no | Coordination of self-directed agents through negotiation. |
| GOV-114 | Negotiation Decision Functions for Autonomous Agents | 1998 | G | 2 Deliberation | Agent | no | Offer and concession strategies for bounded agent negotiation. |
| GOV-115 | Reaching Agreements Through Argumentation: A Logical Model and Implementation | 1998 | G | 2 Deliberation | Agent | no | Argument-based negotiation with explicit acceptance conditions. |
| GOV-116 | Agents That Reason and Negotiate by Arguing | 1998 | G | 2 Deliberation | Agent | no | Logical argument exchange during negotiation. |
| GOV-117 | Automated Negotiation: Prospects, Methods and Challenges | 2001 | G | 2 Deliberation | Agent | no | Negotiation mechanisms, strategies and scope-dependent trade-offs. |
| GOV-118 | Modeling conversation policies using permissions and obligations | 2007 | G | 6 Rules/judging, 2 Deliberation | Agent | no | Explicit communication permissions and obligations. |
| GOV-119 | Normative conflicts in electronic contracts | 2011 | G | 6 Rules/judging | Agent | no | Conflicts between registered agreements and their obligations. |
| GOV-120 | Constraint satisfaction as a tool for modeling and checking feasibility of multiagent commitments | 2013 | G | 6 Rules/judging | Agent | no | Checks whether proposed commitments can jointly be satisfied. |
| GOV-121 | An Evaluation of Communication Protocol Languages for Engineering Multiagent Systems | 2020 | G | 2 Deliberation | Agent | yes | Tests communication semantics relevant to explicit institutional assent. |
| GOV-122 | Lower bounds on implementing mediators in asynchronous systems with rational and malicious agents | 2023 | G | 2 Deliberation, 7 Manipulation | Human (formal theory) | no | Limits on replacing trusted mediation with asynchronous protocols. |
| GOV-123 | Maintenance Commitments: Conception, Semantics, and Coherence | 2023 | G | 6 Rules/judging | Agent | yes | Ongoing agreements, persistent duties and commitment coherence. |
| GOV-124 | The Evolution of Cooperation | 1981 | H | 7 Manipulation | Human (formal theory) | no | Repeated interaction and cooperation; not justification of a particular sanction regime. |
| GOV-127 | Altruistic punishment in humans | 2002 | H | 6 Rules/judging | Human | no | Human enforcement behavior as a testable analogy, not assumed agent motivation. |
| GOV-129 | Five Rules for the Evolution of Cooperation | 2006 | H | 6 Rules/judging | Human (formal theory) | no | Alternative mechanisms for cooperation; no automatic transfer of biological assumptions to agents. |
| GOV-132 | A logic for default reasoning | 1980 | I | 6 Rules/judging | Human (formal theory) | no | Defeasible inference without treating defaults as irrevocable facts. |
| GOV-133 | Unpacking the court | 1986 | I | 6 Rules/judging, 1 Voting | Human | no | Court-level judgment distinct from individual judicial votes. |
| GOV-134 | Classical negation in logic programs and disjunctive databases | 1991 | I | 6 Rules/judging | Human (formal theory) | no | Explicit negation and conflicting institutional propositions. |
| GOV-135 | Modeling collegial courts. II. Legal doctrine | 1992 | I | 6 Rules/judging, 1 Voting | Human | no | Judicial panel judgments and reasoning structure. |
| GOV-136 | The one and the many: Adjudication in collegial courts | 1993 | I | 6 Rules/judging, 1 Voting | Human | no | Aggregation problems in multi-judge decisions. |
| GOV-137 | On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games | 1995 | I | 2 Deliberation, 6 Rules/judging | Human (formal theory) | no | Argument acceptance and attack relations for structured deliberation. |
| GOV-138 | Responsibility and blame: A structural-model approach | 2004 | I | 6 Rules/judging | Method (modelling) | yes | Formal causal responsibility and blame are separate from an adopted legal burden of proof. |
| GOV-139 | The many as one: Integrity and group choice in paradoxical cases | 2004 | I | 6 Rules/judging, 1 Voting | Human | no | Institutional integrity when individual reasons conflict. |
| GOV-140 | Causes and explanations: a structural-model approach. Part I: Causes | 2005 | I | 6 Rules/judging | Method (modelling) | yes | Counterfactual causation is separate from merely observing correlated actions. |
| GOV-141 | Causes and explanations: a structural-model approach. Part II: Explanations | 2005 | I | 6 Rules/judging | Method (modelling) | yes | Explanations depend on the recipient's epistemic state and uncertainty. |
| GOV-142 | Practical reasoning as presumptive argumentation using action based alternating transition systems | 2007 | I | 2 Deliberation | Human (formal theory) | no | Action justifications and defeasible practical reasoning. |
| GOV-143 | Probabilistic rule-based argumentation for norm-governed learning agents | 2012 | I | 6 Rules/judging | Agent | no | Uncertainty in argument evaluation and normative learning. |
| GOV-144 | Cause, responsibility, and blame: a structural-model approach | 2015 | I | 6 Rules/judging | Method (modelling) | yes | Separates causation, degrees of responsibility and epistemically conditioned blame. |
| GOV-145 | States, goals and values: Revisiting practical reasoning | 2016 | I | 2 Deliberation | Human (formal theory) | no | Reasoning about proposals while distinguishing goals, states and values. |
| GOV-146 | A Behavioral Model of Rational Choice | 1955 | J | 2 Deliberation, 8 Diversity | Human (formal theory) | no | Bounded rationality and satisficing under limited information and computation. |
| GOV-147 | Agreeing to Disagree | 1976 | J | 2 Deliberation | Human (formal theory) | yes | Agreement theorem under common-prior and common-knowledge assumptions; not permission to suppress dissent. |
| GOV-148 | Belief, awareness, and limited reasoning | 1988 | J | 2 Deliberation | Human (formal theory) | no | Bounded reasoning rather than treating agents as logically omniscient. |
| GOV-152 | Merging information under constraints: A logical framework | 2002 | J | 2 Deliberation, 1 Voting | Human (formal theory) | no | Combining records or beliefs while preserving constraints and conflict. |
| GOV-153 | Characterizing Solution Concepts in Terms of Common Knowledge of Rationality | 2017 | J | 7 Manipulation | Human (formal theory) | yes | Explicit rationality and common-knowledge assumptions in strategic reasoning. |
| GOV-154 | A Formal Theory of Social Power | 1956 | K | 2 Deliberation, 7 Manipulation | Human | no | Influence weights and social power in collective decisions. |
| GOV-155 | The Group as a Polarizer of Attitudes | 1969 | K | 2 Deliberation | Human | no | Deliberation need not yield moderation or independent judgment. |
| GOV-156 | Reaching a Consensus | 1974 | K | 2 Deliberation | Human (formal theory) | no | Mathematical opinion pooling; convergence is not lawful assent. |
| GOV-157 | A necessary and sufficient condition for reaching a consensus using DeGroot’s method | 1981 | K | 2 Deliberation | Human (formal theory) | no | Corrected convergence conditions; preserve corrections to foundational models. |
| GOV-158 | Combining probability distributions: A critique and annotated bibliography | 1986 | K | 1 Voting, 2 Deliberation | Human (formal theory) | yes | Pooling evidence and uncertainty; pooled belief is not authorization. |
| GOV-159 | The Social Self: On Being the Same and Different at the Same Time | 1991 | K | 8 Diversity | Human | no | Conceptual analogy for individuality and group attachment; not agent psychology evidence. |
| GOV-161 | Group knowledge and group rationality: a judgment aggregation perspective | 2005 | K | 1 Voting, 2 Deliberation | Human (formal theory) | no | Distinguishes group knowledge from individual information. |
| GOV-162 | The Discursive Dilemma and Public Reason | 2006 | K | 1 Voting, 2 Deliberation, 6 Rules/judging | Human (formal theory) | no | Reasoned public decisions and inconsistent majorities. |
| GOV-163 | Bayesian group belief | 2010 | K | 1 Voting, 2 Deliberation | Human (formal theory) | yes | Collective beliefs with explicit uncertainty. |
| GOV-164 | Evidence for a Collective Intelligence Factor in the Performance of Human Groups | 2010 | K | 2 Deliberation, 8 Diversity | Human | no | Group-level performance measurement; human findings do not establish an equivalent factor in LLM populations. |
| GOV-165 | Group Communication and the Transformation of Judgments: An Impossibility Result | 2011 | K | 2 Deliberation, 1 Voting | Human (formal theory) | no | Limits of deliberation as a route to consistent collective judgment. |
| GOV-166 | Probabilistic Opinion Pooling Generalized—Part One: General Agendas | 2017 | K | 1 Voting, 2 Deliberation | Human (formal theory) | yes | Pooling uncertain beliefs over connected propositions. |
| GOV-167 | Probabilistic Opinion Pooling Generalized—Part Two: The Premise-based Approach | 2017 | K | 1 Voting, 2 Deliberation | Human (formal theory) | yes | Reason-level rather than conclusion-only uncertainty aggregation. |
| GOV-168 | Social Influence and Opinions | 1990 | L | 2 Deliberation | Human | no | Opinion-update models with persistent individual positions. |
| GOV-169 | A Theory of Group Stability | 1991 | L | 2 Deliberation, 8 Diversity | Human | no | Relationships between shared knowledge and group stability. |
| GOV-170 | Identification of Endogenous Social Effects: The Reflection Problem | 1993 | L | 8 Diversity | Method (modelling) | no | Limits on separating individual influence from group-level common causes. |
| GOV-171 | The Dissemination of Culture: A Model with Local Convergence and Global Polarization | 1997 | L | 8 Diversity, 2 Deliberation | Human | no | Local similarity can coexist with population-level polarization. |
| GOV-172 | Birds of a Feather: Homophily in Social Networks | 2001 | L | 8 Diversity | Human | no | Similarity-based association as an alternative to causal influence. |
| GOV-173 | Opinion Dynamics and Bounded Confidence: Models, Analysis and Simulation | 2002 | L | 2 Deliberation | Human | no | Interaction within confidence bounds; model assumptions are not established agent behavior. |
| GOV-174 | Dynamics of Political Polarization | 2007 | L | 2 Deliberation, 8 Diversity | Human | yes | Relational trajectories and issue alignment without assuming fixed blocs. |
| GOV-175 | Situating Social Influence Processes: Dynamic, Multidirectional Flows of Influence within Social Networks | 2007 | L | 2 Deliberation | Human | no | Relational rather than isolated-actor interpretation. |
| GOV-176 | Mixed Membership Stochastic Blockmodels | 2008 | L | 8 Diversity | Method (modelling) | yes | Overlapping and uncertain group memberships rather than fixed faction labels. |
| GOV-177 | How to Get the Timing Right. A Computational Model of the Effects of the Timing of Contacts on Team Cohesion in Demographically Diverse Teams | 2008 | L | 8 Diversity, 2 Deliberation | Human | yes | Interaction order and timing as possible confounders of agent alignment. |
| GOV-178 | Distinguishing influence-based contagion from homophily-driven diffusion in dynamic networks | 2009 | L | 8 Diversity | Method (modelling) | yes | Separating selection from influence in longitudinal relationship analysis. |
| GOV-180 | Identification of peer effects through social networks | 2009 | L | 8 Diversity | Method (modelling) | yes | Conditions needed before attributing behavior to peer influence. |
| GOV-181 | Local Convergence and Global Diversity: From Interpersonal to Social Influence | 2011 | L | 8 Diversity, 2 Deliberation | Human | yes | Different reference-group levels can yield different convergence patterns. |
| GOV-182 | Small Worlds and Cultural Polarization | 2011 | L | 8 Diversity, 2 Deliberation | Human | yes | Network topology and polarization in interacting populations. |
| GOV-183 | Homophily and Contagion Are Generically Confounded in Observational Social Network Studies | 2011 | L | 8 Diversity | Method (modelling) | yes | Observed behavioral similarity alone does not identify influence or coordination. |
| GOV-184 | Differentiation without Distancing. Explaining Opinion Bi-Polarization without Assuming Negative Influence | 2013 | L | 2 Deliberation, 8 Diversity | Human | yes | A rival explanation for polarization that does not assume antagonistic motivation. |
| GOV-185 | In the Short Term We Divide, in the Long Term We Unite: Demographic Crisscrossing and the Effects of Faultlines on Subgroup Polarization | 2013 | L | 8 Diversity, 2 Deliberation | Human | yes | Time horizons alter apparent group alignment. |
| GOV-186 | Quantifying the Effects of Social Influence | 2013 | L | 2 Deliberation, 7 Manipulation | Human | yes | Measuring influence effects rather than equating observed agreement with independence. |
| GOV-187 | Social Influence and the Collective Dynamics of Opinion Formation | 2013 | L | 2 Deliberation, 8 Diversity | Human | yes | Individual-to-collective opinion dynamics in experiments. |
| GOV-188 | Aggregating Causal Judgements | 2014 | L | 1 Voting, 6 Rules/judging | Method (modelling) | no | Combining causal judgments without equating correlation and causation. |
| GOV-189 | Dissonance Minimization as a Microfoundation of Social Influence in Models of Opinion Formation | 2014 | L | 2 Deliberation | Human | no | Alternative micro-level explanation of observed convergence. |
| GOV-190 | Opinion Dynamics under the Influence of Radical Groups, Charismatic Leaders, and Other Constant Signals: A Simple Unifying Model | 2015 | L | 2 Deliberation, 7 Manipulation | Human | yes | Persistent external signals and leader influence on group trajectories. |
| GOV-191 | Disambiguation of social polarization concepts and measures | 2016 | L | 8 Diversity | Human | no | Distinguishes polarization metrics before creating alignment scores. |
| GOV-192 | Models of Social Influence: Towards the Next Frontiers | 2017 | L | 2 Deliberation | Method (modelling) | yes | Maps influence models and their empirical limitations; relevant to alignment trajectories. |
| GOV-193 | Understanding Dynamics of Polarization via Multiagent Social Simulation | 2023 | L | 2 Deliberation, 8 Diversity | Method (modelling) | yes | Temporal polarization mechanisms and comparison of agent groups. |
| GOV-194 | The Blame Game: Understanding Blame Assignment in Social Media | 2024 | L | 6 Rules/judging | Method (modelling) | yes | Observed blame attribution versus justified findings of responsibility. |
| GOV-195 | Social opinions prediction utilizes fusing dynamics equation with LLM-based agents | 2025 | L | 2 Deliberation, 8 Diversity | Agent; ★ Partial: LLM agents vs real human opinion data (abstract) | yes | Hybrid opinion-dynamics modeling; descriptive prediction does not establish motives or guilt. |
| GOV-196 | Generative agent-based modeling: An introduction and tutorial | 2024 | M | 8 Diversity | Agent | yes | Integrating generative models into agent-based experiments, with explicit modeling assumptions. |
| GOV-199 | A survey on large language model based autonomous agents | 2024 | M | 8 Diversity | Agent | yes | Autonomous agent architectures and evaluation constraints. |
| GOV-201 | The rise and potential of large language model based agents: a survey | 2025 | M | 8 Diversity | Agent | no | Agent capabilities, societies and open research limitations. |
| GOV-203 | GPLab: A Generative Agent-Based Framework for Policy Simulation and Evaluation | 2026 | M | 8 Diversity | Agent | yes | Policy simulation using heterogeneous language agents and modular subsystems; simulation validity is distinct from governing authority. |
| GOV-204 | The Social Structure of Trust | 1998 | N | 5 Appointments | Human (formal theory) | no | Trust depends on relational network structure. |
| GOV-206 | Reputation Formalization for an Information-Sharing Multi-Agent System | 2002 | N | 5 Appointments, 7 Manipulation | Human (formal theory) | no | Formal reputation in information-sharing agent communities. |
| GOV-207 | The Digitization of Word of Mouth: Promise and Challenges of Online Feedback Mechanisms | 2003 | N | 1 Voting, 7 Manipulation | Human (formal theory) | yes | Feedback-system incentives and limits for the discussion community. |
| GOV-208 | Review on Computational Trust and Reputation Models | 2005 | N | 5 Appointments, 7 Manipulation | Human (formal theory) | no | Comparison of reputation models; reputation is not legal authority. |
| GOV-221 | Collective Memory Support and Cognitive-Conflict Group Decision-Making: An Experimental Investigation | 2004 | O | 2 Deliberation | Human | no | Memory support in deliberation with genuine disagreement. |
| GOV-225 | The protection of information in computer systems | 1975 | P | 3 Checks | Human (formal theory) | no | Least privilege, complete mediation and fail-safe defaults. |
| GOV-227 | Proposed NIST Standard for Role-Based Access Control | 2001 | P | 3 Checks, 5 Appointments | Human (formal theory) | no | Separates identities, roles, permissions, hierarchy and separation-of-duty constraints. |
| GOV-231 | Using first-order logic to reason about policies | 2008 | P | 6 Rules/judging | Agent | yes | Policy entailment, permissions and consistency checking. |
| GOV-233 | OWL-POLAR: A framework for semantic policy representation and reasoning | 2012 | P | 6 Rules/judging | Agent | yes | Machine-readable authorization policies and their interpretation. |
| GOV-240 | Bit commitment using pseudo-randomness | 1991 | Q | 1 Voting | Human (formal theory) | yes | Binding an exact hidden proposition before later disclosure. |
| GOV-248 | Secure Distributed Key Generation for Discrete-Log Based Cryptosystems | 2007 | Q | 3 Checks | Human (formal theory) | yes | Distributed key control; distinct from merely requiring multiple political approvals. |
| GOV-251 | k-Anonymity: A Model for Protecting Privacy | 2002 | R | 1 Voting | Human (formal theory) | no | Disclosure control and quasi-identifiers; k-anonymity is not absolute secrecy. |
| GOV-253 | Anonymity and information hiding in multiagent systems | 2005 | R | 1 Voting | Agent | yes | Observer-relative anonymity, protected identities and probabilistic inference. |
| GOV-254 | A survey of covert channels and countermeasures in computer network protocols | 2007 | R | 7 Manipulation | Human (formal theory) | no | Hidden communication and metadata leakage beyond encrypted payloads. |
| GOV-255 | Secrecy in multi-agent systems | 2008 | R | 1 Voting | Agent | no | Formal secrecy requirements; authorization alone is not nondeducibility. |
| GOV-258 | Reaching Agreement in the Presence of Faults | 1980 | S | 7 Manipulation | Human (formal theory) | no | Agreement despite faulty participants under stated communication assumptions. |
| GOV-260 | The Byzantine Generals Problem | 1982 | S | 7 Manipulation | Human (formal theory) | yes | Fault-tolerant message agreement; not a model of political legitimacy. |
| GOV-261 | The Weak Byzantine Generals Problem | 1983 | S | 7 Manipulation | Human (formal theory) | no | How altered agreement definitions change fault bounds. |
| GOV-267 | The Part-Time Parliament | 1998 | S | 1 Voting | Human (formal theory) | no | Consensus despite intermittently unavailable participants. |
| GOV-269 | Fast Paxos | 2006 | S | 1 Voting | Human (formal theory) | no | Latency and quorum trade-offs in consensus. |
| GOV-298 | Enforceable security policies | 2000 | U | 6 Rules/judging | Human (formal theory) | no | Limits on what an execution monitor can enforce. |
| GOV-305 | Appearances Can Be Deceiving: Lessons Learned Re-Implementing Axelrod’s ‘Evolutionary Approach to Norms’ | 2005 | V | Method (modelling) | Method (modelling) | no | Independent reimplementation and avoiding overstated norm-emergence findings. |
| GOV-306 | A standard protocol for describing individual-based and agent-based models | 2006 | V | Method (modelling) | Method (modelling) | no | Foundational model-description protocol for reproducible agent populations and processes. |
| GOV-307 | Using the ODD protocol for describing three agent-based social simulation models of land-use change | 2008 | V | Method (modelling) | Method (modelling) | yes | Worked examples of transparent social-model description; method only, not domain equivalence. |
| GOV-308 | The ODD protocol: a review and first update | 2010 | V | Method (modelling) | Method (modelling) | no | Versioning a methodological specification while preserving its conceptual structure. |
| GOV-309 | MAIA: A framework for developing agent-based social simulations | 2013 | V | Method, 6 Rules/judging | Method (modelling) | yes | Documenting institutional assumptions in agent-based social experiments. |
| GOV-310 | Describing human decisions in agent-based models—ODD+D, an extension of the ODD protocol | 2013 | V | Method (modelling) | Method (modelling) | no | Documenting decision processes rather than inferring them from agent outputs. |
| GOV-311 | Verification and validation of simulation models | 2013 | V | Method (modelling) | Method (modelling) | no | Separates implementation verification, conceptual-model validity and operational validation. |
| GOV-312 | Merging validation and evaluation of ecological models to ‘evaludation’: a review of terminology and a practical approach | 2014 | V | Method (modelling) | Method (modelling) | no | Methodological analogy for distinguishing model evaluation, validation and fitness for a declared purpose. |
| GOV-313 | Towards better modelling and decision support: documenting model development, testing, and analysis using TRACE | 2014 | V | Method (modelling) | Method (modelling) | yes | Traceable assumptions, tests and analysis records; transferable methodology, not a governance validation result. |
| GOV-315 | Different Modelling Purposes | 2019 | V | Method (modelling) | Method (modelling) | yes | Separates explanatory, predictive, descriptive and exploratory uses of governance experiments. |
| GOV-316 | Strengthening the reporting of empirical simulation studies: Introducing the STRESS guidelines | 2019 | V | Method (modelling) | Method (modelling) | yes | Reporting experimental conditions, assumptions and replication details. |
| GOV-317 | The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism | 2020 | V | Method (modelling) | Method (modelling) | yes | Explicit, reproducible description of agents, processes and assumptions; documentation is not proof of execution. |
| GOV-318 | A methodology to develop agent-based models for policy support via qualitative inquiry | 2023 | V | Method (modelling) | Method (modelling) | yes | Connecting qualitative governance evidence to explicit agent-model assumptions. |
| GOV-319 | Membership Size, Communication Activity, and Sustainability: The Internal Dynamics of Networked Social Structures | 2001 | W | 2 Deliberation, 8 Diversity | Human | no | Participation and community sustainability; not a validated agent-population size. |
| GOV-320 | A social influence model of consumer participation in network- and small-group-based virtual communities | 2004 | W | 2 Deliberation | Human | no | Group-level versus network-level participation in online communities. |
| GOV-321 | Online Communities: Researching Sociability and Usability in Hard to Reach Populations | 2004 | W | 2 Deliberation | Human | yes | Participation, lurking and evaluating accessible discussion environments. |
| GOV-322 | Applying Common Identity and Bond Theory to Design of Online Communities | 2007 | W | 8 Diversity | Human | no | Distinguishes attachment to the group from interpersonal bonds in the community forum. |
| GOV-323 | The Rise and Decline of an Open Collaboration System: How Wikipedia’s Reaction to Popularity Is Causing Its Decline | 2013 | W | 4 Rule change, 6 Rules/judging | Human | no | Participation barriers, governance response to growth and newcomer retention in an online community. |
| GOV-324 | Preventing harassment and increasing group participation through social norms in 2,190 online science discussions | 2019 | W | 6 Rules/judging, 2 Deliberation | Human | no | Experimental forum moderation and participation; relevant to community discussion, not evidence of agent votes. |
## Papers with no sub-question found (not dropped; 87)

My inference is that these bear on none of the 8 directly. Overrule freely. On-disk papers are marked *.

- **A (Agent autonomy), 2:** GOV-002, GOV-003
- **J (Knowledge, bounded rationality), 3:** GOV-149, GOV-150, GOV-151
- **L (Networks), 1:** GOV-179
- **M (LLM agents), 1:** GOV-198*
- **N (Trust), 1:** GOV-205*
- **O (Organisational memory, provenance), 15:** GOV-209, GOV-210, GOV-211, GOV-212, GOV-213, GOV-214, GOV-215, GOV-216, GOV-217, GOV-218, GOV-219, GOV-220, GOV-222, GOV-223, GOV-224*
- **P (Authorisation, information flow), 5:** GOV-226, GOV-228, GOV-229, GOV-230, GOV-232
- **Q (Cryptography), 15:** GOV-234, GOV-235*, GOV-236, GOV-237*, GOV-238, GOV-239, GOV-241*, GOV-242*, GOV-243, GOV-244, GOV-245*, GOV-246*, GOV-247, GOV-249, GOV-250*
- **R (Privacy), 2:** GOV-252*, GOV-256*
- **S (Distributed consensus), 9:** GOV-257, GOV-259, GOV-262, GOV-263*, GOV-264, GOV-265, GOV-266, GOV-268*, GOV-270*
- **T (Real-time scheduling), 21:** GOV-271, GOV-272, GOV-273, GOV-274, GOV-275, GOV-276, GOV-277, GOV-278, GOV-279*, GOV-280*, GOV-281, GOV-282, GOV-283, GOV-284, GOV-285, GOV-286, GOV-287, GOV-288, GOV-289, GOV-290, GOV-291
- **U (Formal verification), 10:** GOV-292, GOV-293, GOV-294, GOV-295, GOV-296, GOV-297, GOV-299, GOV-300, GOV-301*, GOV-303*
- **V (Simulation methodology), 2:** GOV-304, GOV-314*

Reasons: these concern agent architecture, logic of knowledge, scheduling, cryptographic proofs, transaction and clock correctness, program verification, organisational learning in firms, or access-control mechanics. None is about how a group decides, checks power, changes rules, appoints, judges, resists manipulation or varies. Some could matter for building Concord (e.g. records, secret ballots), but not for this question (inference).

---

# Part B — Web finds (deep research, 2026-11-23)

Added on the owner's 2026-11-23 instruction, relayed by the coordinating session, to use the deep-research skill where the library falls short. Four research helpers read web pages only; nothing was downloaded. A few URLs below point at PDFs: they are listed, not fetched. The owner approves each download one by one. The "Checked" column says whether a helper read the abstract page or only saw a search snippet. I did not re-check the sources myself.

**Overlap with the library and earlier rounds (my check):** Yang et al. (arXiv 2402.01766) is GOV-331 (round 2); GovSim (2404.16698), Rehm (2609.22600), NomicLaw (2508.05344), Evolving Constitutions (2602.00755) and AgentCity (2604.07007) were all in round 2; Persson, Roland & Tabellini is GOV-103 (round 2); Crawford & Ostrom is library GOV-057 (unread, not on disk).

## Web answer: human group methods only partly work for agents

### Plain summary (web finds)

1. Human methods work best when agents **help or serve humans** (mediating, forecasting, voting with fair counting rules). They work worst when agents are used to **stand in for a varied human population**.
2. Agents vote more uniformly than people. Ballot order and the voting rule sway them more. Simple approval-style ballots carry over better than ranked ballots.
3. Agent groups agree too fast and too much. Their talk reads like human talk, but their opinion changes do not follow human patterns.
4. Agents give in to a fake majority or an "expert" label, especially when unsure. Agent-to-agent pressure is a risk to design against.
5. As judges, frontier models follow the written rule almost always (about 100%); human judges did so about half the time. They punish in an all-or-nothing way and ignore cost.
6. As persuaders, some models match or beat paid humans. Pricing agents collude without being told to.
7. Mixing models helps on questions with a right answer. It does **not** recreate human variety: different models make the same mistakes.
8. Appointments and checks between bodies have strong human research but **no agent tests yet**. Those transfers are design ideas (inference).
9. Few studies test Claude (five found). Results differ by model and by prompt.

Nothing was downloaded. URLs below are download candidates only; the owner approves each download one by one.

### Findings by sub-question

**1 Voting.** Two direct studies used real participatory-budgeting data. Ballots were most consistent across voting formats for humans (τ = 0.81), then GPT-4 (0.71), then LLaMA-2 (0.45). Agents were more uniform and more cost-focused, and the order options were shown in changed their results ([Yang et al.](https://arxiv.org/abs/2402.01766)). Complex ranked ballots matched human ballots worse than simple ones, but fair counting rules kept outcomes robust ([Majumdar et al.](https://arxiv.org/abs/2406.11871), snippet only). Human experts rank plurality last and approval voting first ([Laslier](https://ideas.repec.org/p/hal/wpaper/hal-00609810.html)). Yet plurality is the usual rule in LLM multi-agent systems ([GEDI](https://arxiv.org/html/2410.15168v1), snippet only). Transfers: approval and proportional committee rules ([Lackner & Skowron](https://arxiv.org/abs/2007.01795)), plus random ballot order (inference). Untested: strategic voting by agents. Also untested: whether agents have the "intensity" that quadratic voting assumes (inference). No Claude results.

**2 Deliberation.** AI as **mediator for humans** works. Participants (N = 5,734) preferred AI-written group statements to those written by human mediators ([Habermas Machine](https://deepmind.google/research/publications/65220/), snippet only). AI **replacing** human deliberators does not work. Discourse quality matched real citizen assemblies, but the reasoning gain was only 29% of the human gain. Opinions started about one-third as spread out, and simulated groups moved apart where humans came together. Mixing model families did not fix this ([Flechtner](https://neurips.cc/virtual/2026/169225)). Role-played groups over-converge compared with 697 human groups ([DEBATE](https://arxiv.org/abs/2510.25110)). Agents shifted about as much without seeing peers ([Jang et al.](https://arxiv.org/abs/2609.07573)). Fine-tuning on human data narrows the gap but does not close it.

**3 Checks between bodies.** Human theory says checks bind only when bodies have **conflicting interests and must jointly agree** ([Persson, Roland & Tabellini](https://ideas.repec.org/a/oup/qjecon/v112y1997i4p1163-1202..html)). Independent courts go with more freedom ([La Porta et al.](https://www.nber.org/papers/w9775)). Small polities need their own evidence ([Veenendaal & Corbett](https://www.universiteitleiden.nl/en/staffmembers/wouter-veenendaal/publications)). The only agent work found is a design proposal ([AgentCity](https://arxiv.org/abs/2604.07007)). Two bodies built from the same or similar models may lack the needed conflict, because frontier models share errors ([Kim et al.](https://arxiv.org/abs/2506.07962)) (inference). No direct evidence.

**4 Rule change.** Human evidence: amendment difficulty, constitution length and amendment rate are linked ([Lutz](https://ideas.repec.org/a/cup/apsrev/v88y1994i02p355-370_09.html)). Habit ("amendment culture") predicts change better than the formal rule ([Ginsburg & Melton](https://chicagounbound.uchicago.edu/journal_articles/8218)). A 64% supermajority stops voting cycles when preferences are similar ([Caplin & Nalebuff](https://ideas.repec.org/a/ecm/emetrp/v56y1988i4p787-814.html)). Agent evidence is early. Only the strongest models sustain a shared resource, below 54% survival ([GovSim](https://arxiv.org/abs/2404.16698)). Agents voting on laws written as code survived better under abundance but not under scarcity. How the vote was worded mattered more than the agents' ethics ([Rehm](https://arxiv.org/abs/2609.22600), single author). Same-model populations may fit the 64% assumption better than humans do (inference). How a question is worded may matter more than the threshold (inference).

**5 Appointments.** Strong human sources exist. Fair lottery selection is used for more than 40 assemblies and is free at Panelot.org ([Flanigan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387237/)). Fixed succession led to fewer depositions than elective succession across 961 monarchs ([Kokkonen & Sundell](https://gupea.ub.gu.se/handle/2077/38982)). Term limits shifted power to governors and bureaucrats ([Carey, Niemi & Powell](https://press.umich.edu/Books/T/Term-Limits-in-State-Legislatures)). Recall is reviewed in [Welp & Whitehead](https://link.springer.com/book/10.1007/978-3-030-37610-9). **No agent studies found.** Possible transfers, all (inference): lottery selection, with model family and operator as quotas; deputies named in advance; and watching for power drifting to operators.

**6 Rules and judging.** Models are **more rule-bound and less noisy** than humans. GPT-5 and Gemini 3 Pro applied the formal rule 100% of the time; federal judges did so 52% ([Silicon Formalism](https://www.theregister.com/2026/02/15/gpt5_bests_human_judges_in/), press only). GPT-4o behaved like law students, not judges ([Judge AI](https://clsbluesky.law.columbia.edu/2025/02/19/the-role-of-ai-in-judicial-decision-making/)). LLM jurors, including Claude 3.5 Sonnet, convicted less (21% vs 49%) and copied some human biases but reversed others ([Sun et al.](https://research.shanghai.nyu.edu/node/4437), snippet). In economic games, models stay within the human range but are tighter and more cooperative ([Mei et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10907317)). They punish all-or-none and ignore cost; reasoning models were closer to humans ([Liu et al.](https://arxiv.org/abs/2510.17880)). Yet reasoning models free-ride more ([Guzman Piedrahita et al.](https://arxiv.org/abs/2506.23276)). Agent institutions may need to add discretion on purpose and cap punishments (inference).

**7 Manipulation.** As **persuaders**, GPT-4 given personal data out-persuaded humans ([Salvi et al.](https://arxiv.org/abs/2403.14380)). Claude 3.5 Sonnet beat paid humans, including when deceiving ([Schoenegger et al.](https://arxiv.org/abs/2505.09662v2)). As **targets**, models show human-like framing effects ([WildFrame](https://arxiv.org/abs/2502.17091v1)). They conform to fake majorities, more when unsure ([Zhu et al.](https://arxiv.org/abs/2410.12428); [Bellina et al.](https://arxiv.org/abs/2601.05384)), and polarise by imitation rather than social comparison ([Jagadeesha](https://neurips.cc/virtual/2026/176528)). Herding depends on the task. Claude 3.5/3.7 Sonnet herded **less** than finance professionals ([Hansen & Lee](https://www.federalreserve.gov/econres/feds/financial-stability-implications-of-generative-ai-taming-the-animal-spirits.htm)). LLM populations herded **more** than humans on popularity counts ([Hashemi et al.](https://arxiv.org/abs/2610.30769)). Pricing agents collude unprompted ([Fish et al.](https://arxiv.org/abs/2404.00806v4)). Useful safeguards (inference): independent first ballots, hidden tallies, a devil's-advocate role, and checks on "expert" labels.

**8 Diversity.** **No: mixing models does not make agents behave like a varied human population.** Agent "samples" get averages roughly right but spread wrong. They flatten or caricature groups ([Santurkar](https://arxiv.org/abs/2303.17548); [Wang et al.](https://arxiv.org/abs/2402.01908); [Cheng et al.](https://arxiv.org/abs/2310.11501)). Some return near-zero variance ([Park 2023](https://arxiv.org/abs/2302.07267)). Pew's Claude Opus 4.6 "digital twins" averaged a 12-point error and missed opinion shifts ([Pew 2026](https://www.pewresearch.org/data-labs/2026/09/30/synthetic-surveys-and-timely-and-topical-questions/)). When two models both err, they pick the same wrong answer 60% of the time, and larger models correlate more ([Kim et al.](https://arxiv.org/abs/2506.07962)). Mixing does help debate on right-answer tasks ([Zhang et al.](https://arxiv.org/abs/2502.08788); [ReConcile](https://arxiv.org/abs/2309.13007)). A 12-model crowd matched 925 human forecasters, but all 12 shared a bias toward "yes" ([Schoenegger 2024](https://arxiv.org/abs/2402.19379)). Mixing weaker models can lower quality ([Self-MoA](https://arxiv.org/abs/2502.00674)). Agents grounded in real individuals' interviews come closest ([Park 2024](https://arxiv.org/abs/2411.10109)). The best supported mix is real-person grounding + several model families + human anchors (inference).

### Web source table

★ = direct human-vs-agent comparison. Free = full text freely readable. Checked: "abstract" = abstract/landing page read; "snippet" = search snippet or secondary coverage only; "not opened" = title seen only.

| Title | Authors | Year | URL | SQ | Kind | Free | Checked | One-line finding |
|---|---|---|---|---|---|---|---|---|
| ★ LLM Voting: Human Choices and AI Collective Decision-Making | Yang, Korecki, Dailisan, Hausladen, Helbing | 2024 | https://arxiv.org/abs/2402.01766 | 1,7,8 | Direct | yes | abstract (τ values snippet) | LLM ballots less consistent and less diverse than human; order and rule sway them |
| ★ Generative AI Voting: Fair Collective Choice is Resilient to LLM Biases | Majumdar, Elkind, Pournaras | 2024–25 | https://arxiv.org/abs/2406.11871 | 1,7 | Direct | yes | snippet | Ranked ballots match humans worse; fair rules keep outcomes robust |
| ★ AI can help humans find common ground (Habermas Machine) | Tessler et al. | 2024 | https://deepmind.google/research/publications/65220/ | 2 | Direct | unknown | snippet | Humans preferred AI mediator statements over human mediators' |
| Computation and deliberation: the ghost in the Habermas Machine | Sætra | unknown | https://cacm.acm.org/blogcacm/computation-and-deliberation-the-ghost-in-the-habermas-machine | 2 | Agent (critique) | yes | snippet | Says it reduces deliberation to agreement-optimising language |
| Habermas Machine follow-up (Fishkin trilemma) | same team as Tessler | 2026 | https://arxiv.org/abs/2601.05904 | 2 | Agent | yes | snippet | Frames AI mediation around Fishkin's trilemma |
| ★ DeliberationBench | Hewitt, Kroner Dale, de Font-Reaulx | 2026 | https://arxiv.org/abs/2603.10018 | 2,7 | Direct | yes | snippet | LLM-induced opinion change tracks real deliberative polls; modest, similar across 6 models |
| ★ From Simulated Citizens to Simulated Deliberation | Jang et al. | 2026 | https://arxiv.org/abs/2609.07573 | 2,8 | Direct | yes | abstract | Agents over-concentrated; shift without interaction; miss poll distribution |
| ★ Fidelity Without Diversity (DelibSim) | Flechtner | 2026 | https://neurips.cc/virtual/2026/169225 | 2,8 | Direct | unknown | abstract | Human-like talk, 29% of human reasoning gain; mixing families doesn't fix |
| ★ DEBATE benchmark | Chuang et al. | 2025–26 | https://arxiv.org/abs/2510.25110 | 2,8 | Direct | yes | abstract | LLM groups over-converge vs 697 human groups; fine-tuning helps partly |
| Conformity and Social Impact on AI Agents | Bellina, De Marzo, Garcia | 2026 | https://arxiv.org/abs/2601.05384 | 2,7 | Agent | yes | abstract | Social-Impact-Theory conformity; larger models resist on easy items only |
| Conformity in Large Language Models | Zhu, Zhang, Stafford, Collier, Vlachos | 2024–25 | https://arxiv.org/abs/2410.12428 | 2,7 | Agent | yes | abstract | All models conform; more when uncertain; instruction-tuned less |
| A Quantitative Approach to Asch Conformity in Frontier LLMs | Rajasekaran, Vasileiou | 2026 | https://arxiv.org/abs/2610.36668 | 7 | Agent | yes | abstract | All frontier models tested conform to manufactured consensus |
| ★ Outcome Without Mechanism: group polarization by imitation | Jagadeesha | 2026 | https://neurips.cc/virtual/2026/176528 ; https://openreview.net/forum?id=mW0m1MlraP | 2,7 | Direct (vs human mechanisms) | unknown | abstract | LLMs polarise by imitation, not social comparison; varies by model |
| ★ The Wisdom of Partisan Crowds | Chuang et al. | 2023–24 | https://arxiv.org/abs/2311.09665 | 2,8 | Direct | yes | abstract | Partisan agents gain accuracy like humans; CoT hurts, fine-tuning helps |
| ★ Financial Stability Implications of Generative AI | Hansen, Lee | 2025 | https://www.federalreserve.gov/econres/feds/financial-stability-implications-of-generative-ai-taming-the-animal-spirits.htm ; https://ideas.repec.org/p/fip/fedgfe/2025-90.html | 7 | Direct | yes | abstract (figures partly snippet) | Claude/Llama/Nova cascades 0–9% vs ~20% humans |
| ★ LLM Multi-Agent Systems Are Vulnerable to Herding | Hashemi, Ji, Chen, Macy | 2026 | https://arxiv.org/abs/2610.30769 | 7 | Direct (qualitative) | yes | abstract | LLM populations herd far more than Music Lab humans |
| Contamination-aware conformity study | unknown | 2026 | https://arxiv.org/abs/2609.22090 | 7 | Agent | yes | snippet | Conformity appears only when the paradigm is labelled |
| LLM collectives on moral dilemmas | unknown | 2025 | https://arxiv.org/abs/2507.00814 | 2,6 | Agent | yes | snippet | Surface-human group reasoning, different drivers |
| Conformity to human-expert labels | unknown | 2026 | https://arxiv.org/abs/2604.19301 | 7 | Agent | yes | snippet | Models defer to "human expert" answers even when wrong |
| Dual-process account of LLM conformity | unknown | 2025 | https://arxiv.org/abs/2508.14918 | 7 | Agent | yes | snippet | Uncertainty-moderated conformity in cascade paradigm |
| Handbook of Computational Social Choice | Brandt, Conitzer, Endriss, Lang, Procaccia (eds.) | 2016 | https://www.cambridge.org/9781107060432 | 1,5,7 | Human | no | abstract | Standard reference on voting rules and manipulation |
| Multi-Winner Voting with Approval Preferences | Lackner, Skowron | 2023 | https://link.springer.com/10.1007/978-3-031-09016-5 ; https://arxiv.org/abs/2007.01795 | 1,5 | Human | yes | abstract | Approval committee rules (PAV), proportionality axioms |
| Handbook on Approval Voting | Laslier, Sanver (eds.) | 2010 | https://link.springer.com/10.1007/978-3-642-02839-7 | 1 | Human | no | abstract | 20 chapters incl. strategy, experiments, practice |
| And the loser is... Plurality Voting | Laslier | 2011/2012 | https://ideas.repec.org/p/hal/wpaper/hal-00609810.html | 1 | Human | yes | abstract | Voting theorists picked approval; plurality got no votes |
| Quadratic Voting: How Mechanism Design Can Radicalize Democracy | Lalley, Weyl | 2018 | https://www.aeaweb.org/doi/10.1257/pandp.20181002 ; https://www.microsoft.com/en-us/research/?p=891021 | 1 | Human | yes (MSR copy) | abstract | Quadratic vote pricing is robustly optimal |
| An Electoral Approach to Diversify LLM Multi-Agent Decision-Making (GEDI) | unknown | 2024 | https://arxiv.org/html/2410.15168v1 | 1 | Agent | yes | snippet | 52 LLM systems mostly use dictator or plurality decisions |
| Generative Social Choice | Fish et al. | 2023 | https://arxiv.org/abs/2309.01291 | 1 | Agent/Human | yes | snippet | LLMs loosen fixed-alternative and ballot-format limits |
| Do LLM Voters Strategize? | unknown | 2026 | https://arxiv.org/abs/2606.21001 | 1,7 | Agent | yes | not opened | Strategic-voting benchmark; unverified |
| Fair algorithms for selecting citizens' assemblies | Flanigan, Gölz, Gupta, Hennig, Procaccia | 2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8387237/ ; https://seas.harvard.edu/news/2021/08/can-ai-make-democracy-fairer | 5 | Human | yes | abstract | Max-min fair lottery; 40+ assemblies; Panelot.org |
| Delivering Stability: Primogeniture and Autocratic Survival | Kokkonen, Sundell | 2014 | https://www.cambridge.org/core/journals/american-political-science-review/article/delivering-stabilityprimogeniture-and-autocratic-survival-in-european-monarchies-10001800/2399079C174599A840E5230E8827609C ; https://gupea.ub.gu.se/handle/2077/38982 | 5 | Human | yes (repository version) | abstract | Fixed succession: fewer depositions than elective |
| Term Limits in State Legislatures | Carey, Niemi, Powell | 2000 | https://press.umich.edu/Books/T/Term-Limits-in-State-Legislatures | 5 | Human | unknown | abstract | Limits shifted power to governors and bureaucrats |
| The Politics of Recall Elections | Welp, Whitehead (eds.) | 2020 | https://link.springer.com/book/10.1007/978-3-030-37610-9 | 5 | Human | no | abstract | First broad comparative study of recall since Cold War |
| Separation of Powers and Political Accountability | Persson, Roland, Tabellini | 1997 | https://ideas.repec.org/a/oup/qjecon/v112y1997i4p1163-1202..html ; https://igier.unibocconi.eu/research/working-papers/eparation-powers-and-political-accountability | 3 | Human | yes (WP) | abstract | Checks work only with conflicting interests plus joint agreement |
| Judicial Checks and Balances | La Porta, López-de-Silanes, Pop-Eleches, Shleifer | 2004 | https://shleifer.scholars.harvard.edu/publications/judicial-checks-and-balances ; https://www.nber.org/papers/w9775 | 3,6 | Human | yes | abstract | Judicial independence linked to more freedom (71 countries) |
| Why Small States Offer Important Answers to Large Questions | Veenendaal, Corbett | 2015 | https://www.universiteitleiden.nl/en/staffmembers/wouter-veenendaal/publications ; https://academic.oup.com/book/7792 | 3 | Human | yes | abstract | Small polities must be studied directly |
| Constitutional Rigidity Matters: A Veto Players Approach | not confirmed | not confirmed | https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/DA879E2A05489D8ED85C46C6715A5B6B/S0007123420000411a.pdf/constitutional_rigidity_matters_a_veto_players_approach.pdf | 3,4 | Human | unknown | snippet (not fetched) | Links veto players to amendment difficulty |
| AgentCity: Constitutional Governance via Separation of Power | Ruan, Zhang | 2026 | https://arxiv.org/abs/2604.07007 | 3,4 | Agent | yes | abstract (meta-rule detail snippet) | Blockchain separation of powers for 50–1,000 agents; design proposal |
| Toward a Theory of Constitutional Amendment | Lutz | 1994 | https://ideas.repec.org/a/cup/apsrev/v88y1994i02p355-370_09.html | 4 | Human | no | abstract | Length, difficulty and amendment rate linked |
| The Endurance of National Constitutions | Elkins, Ginsburg, Melton | 2009 | https://www.cambridge.org/core/books/endurance-of-national-constitutions/CD671879ADBFF7420C25C3707E6135F0 ; https://clinecenter.illinois.edu/node/206 ; https://www.americanbarfoundation.org/resources/the-endurance-of-national-constitutions | 4 | Human | no | abstract | Flexibility and inclusion lower constitutional death risk |
| Does the Constitutional Amendment Rule Matter at All? | Ginsburg, Melton | 2015 | https://chicagounbound.uchicago.edu/journal_articles/8218 | 4 | Human | yes | abstract | Amendment culture beats formal rule as predictor |
| A Grammar of Institutions | Crawford, Ostrom | 1995 | https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47 | 4,6 | Human | no | abstract | ADICO syntax for writing rules |
| On 64%-Majority Rule | Caplin, Nalebuff | 1988 | https://ideas.repec.org/a/ecm/emetrp/v56y1988i4p787-814.html | 4,1 | Human | no | abstract | 64% supermajority removes cycles with similar preferences |
| Cooperate or Collapse (GovSim) | Piatti et al. | 2024 | https://arxiv.org/abs/2404.16698 | 4,6 | Agent (vs Ostrom) | yes | abstract | Only strongest models sustain commons; best <54% |
| Executable Self-Governance in a GovSim Commons | Rehm | 2026 | https://arxiv.org/abs/2609.22600 | 4,6 | Agent | yes | abstract | Code-laws help in abundance, not scarcity; vote wording dominates |
| NomicLaw | unknown | 2025 | https://arxiv.org/html/2508.05344v1 | 4 | Agent | yes | snippet | Agents draft and revise rules in a Nomic-style game |
| Evolving Interpretable Constitutions for Multi-Agent Simulation | unknown | 2026 | https://arxiv.org/abs/2602.00755 | 4 | Agent | yes | snippet | Constitutions evolved over 30 iterations |
| Can AI agents make law? | unknown | 2026 | https://arxiv.org/abs/2610.24661 | 4 | Agent | yes | not opened | Unverified |
| ★ Judge AI: Assessing LLMs in Judicial Decision-Making | Posner, Saran | 2025 | https://papers.ssrn.com/abstract=5098708 ; https://clsbluesky.law.columbia.edu/2025/02/19/the-role-of-ai-in-judicial-decision-making/ | 6 | Direct | unknown | snippet | GPT-4o follows precedent, ignores sympathy, like law students |
| ★ Silicon Formalism: Rules, Standards, and Judge AI | Posner, Saran | 2026 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6155012 ; https://www.theregister.com/2026/02/15/gpt5_bests_human_judges_in/ | 6 | Direct | unknown | snippet (press) | GPT-5/Gemini 3 Pro 100% formal rule vs judges 52% |
| ★ Multi-model judicial vignette study (title not confirmed) | not confirmed | not confirmed | https://chicagounbound.uchicago.edu/law_and_economics/1044 | 6 | Direct | unknown | snippet | GPT-4o, Claude Sonnet 4, Gemini 2.5 Flash far more rigid than humans |
| ★ Large Language Models as Jurors | Sun et al. | 2025 | https://research.shanghai.nyu.edu/node/4437 ; https://ifp.nyu.edu/2025/journal-article-abstracts/lhb0000620/ | 6 | Direct | unknown | snippet | LLMs 21% guilty vs humans 49%; mixed bias match |
| ★ Moral sensitivity of LLMs | unknown | 2025 | https://arxiv.org/html/2506.13082v3 | 6 | Direct | yes | snippet | Beat lay humans on standard vignettes, worse on noisy novel ones |
| ★ Moral Foundations Vignettes comparison | unknown | 2025 | https://arxiv.org/pdf/2511.11790 | 6 | Direct | yes | snippet | Mirror human rankings; rate loyalty violations milder |
| ★ Are LLMs moral hypocrites? | unknown | 2024 | https://arxiv.org/html/2405.11100v1 | 6 | Direct | yes | snippet | Human-level consistency within tests; abstract vs concrete conflict |
| ★ A Turing test of whether AI chatbots are behaviorally similar to humans | Mei, Xie, Yuan, Jackson | 2024 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10907317 | 6,8 | Direct | yes | abstract | Within human range, tighter, more cooperative |
| ★ Chatbot behavioral benchmark follow-up | unknown | 2024 | https://arxiv.org/html/2412.12362v1 | 6 | Direct | yes | snippet | Chatbots weight fairness more; Gemini 1.5 Pro outlier |
| ★ Outraged AI: LLMs prioritise emotion over cost | Liu et al. | 2025 | https://arxiv.org/abs/2510.17880 | 6 | Direct | yes | abstract | All-or-none, cost-blind punishment; reasoning models closer |
| Validating Generative ABMs of Social Norm Enforcement | Cross, Haber, Yamins | 2025 | https://arxiv.org/html/2507.22049v1 | 6,8 | Agent | yes | snippet | Without personas all agents punish 100% |
| Corrupted by Reasoning: Reasoning LMs Become Free-Riders | Guzman Piedrahita et al. | 2025 | https://arxiv.org/abs/2506.23276 | 6 | Agent | yes | abstract | Reasoning models struggle to cooperate |
| ★ LLM Agents as Static Level-k Players | Teo | 2026 | https://arxiv.org/abs/2606.27845 | 6 | Direct | yes | abstract | No contribution decay or last-round defection, unlike humans |
| ★ LLM ultimatum proposers (NBER w34919) | unknown | unknown | https://www.nber.org/papers/w34919 | 6,7 | Direct | unknown | snippet | LLM proposers keep more than humans |
| ★ LLM ultimatum responders | unknown | 2025 | https://arxiv.org/abs/2505.21371 | 6 | Direct | yes | snippet | Some LLMs accept lower offers than humans |
| EMNLP 2025 reasoning-vs-cooperation paper (Claude 3.7 Sonnet) | unknown | 2025 | none found | 6 | unknown | unknown | snippet | Results unknown |
| ★ On the conversational persuasiveness of GPT-4 | Salvi et al. | 2025 | https://arxiv.org/abs/2403.14380 ; https://collaborate.princeton.edu/en/publications/on-the-conversational-persuasiveness-of-gpt-4/ | 7 | Direct | yes (preprint) | snippet (press) | With personal data, GPT-4 out-persuades humans |
| ★ LLMs Are More Persuasive Than Incentivized Human Persuaders | Schoenegger et al. | 2025 | https://arxiv.org/abs/2505.09662v2 | 7 | Direct | yes | snippet | Claude 3.5 Sonnet beats paid humans, incl. deceiving |
| ★ Comparing the Framing Effect in Humans and LLMs (WildFrame) | Lior et al. | 2025 | https://arxiv.org/abs/2502.17091v1 | 7 | Direct | yes | snippet | Human-like framing; GPT least human-correlated |
| ★ Susceptibility to Influence of Large Language Models | Griffin et al. | 2023 | https://arxiv.org/abs/2303.06074 | 7 | Direct | yes | snippet | Several human influence effects replicate, one does not |
| ★ Asch-style deference to human-expert labels | unknown | 2026 | https://www.arxiv.org/pdf/2602.13568 | 7 | Direct | yes | snippet | Models defer more to "human expert" answers |
| Algorithmic Collusion by Large Language Models | Fish, Gonczarowski, Shorrer | 2024–25 | https://arxiv.org/abs/2404.00806v4 | 7 | Agent | yes | snippet | LLM pricing agents collude unprompted |
| ★ Out of One, Many | Argyle et al. | 2022/23 | https://arxiv.org/abs/2209.06899 | 8 | Direct | yes | abstract | Backstory-conditioned GPT-3 matches subgroup distributions |
| ★ Whose Opinions Do Language Models Reflect? | Santurkar et al. | 2023 | https://arxiv.org/abs/2303.17548 | 8 | Direct | yes | abstract | Misalignment as large as Dem–Rep climate gap |
| ★ Synthetic Replacements for Human Survey Data? | Bisbee et al. | 2024 | https://www.cambridge.org/core/product/B92267DC26195C7F36E63EA04A47D2FE | 8 | Direct | unknown | snippet | Coarse means OK; variance and reproducibility problems |
| ★ LLMs that replace human participants flatten identity groups | Wang, Morgenstern, Dickerson | 2024/25 | https://arxiv.org/abs/2402.01908 | 8 | Direct | yes | abstract | Models misportray and flatten 16 identity groups |
| CoMPosT: Caricature in LLM Simulations | Cheng, Piccardi, Yang | 2023 | https://arxiv.org/abs/2310.11501 | 8 | Agent | yes | abstract | GPT-4 persona sims caricature groups |
| ★ Quantifying the Persona Effect | Hu, Collier | 2024 | https://arxiv.org/abs/2402.10811 | 8 | Direct | yes | abstract | Personas explain <10% of annotation variance |
| ★ Diminished Diversity-of-Thought | Park, Schoenegger, Zhu | 2023 | https://arxiv.org/abs/2302.07267 | 8 | Direct | yes | abstract | Near-zero variance on 6 of 14 studies; 37.5% replicate |
| ★ Generative Agent Simulations of 1,000 People | Park et al. | 2024 | https://arxiv.org/abs/2411.10109 | 8 | Direct | yes | abstract | Interview-grounded agents 72.8–75.2% vs 79.5% human retest |
| ★ Homo silicus | Horton, Filippas, Manning | 2023 | https://arxiv.org/abs/2301.07543 | 8,6 | Direct | yes | abstract | Qualitative replication of behavioral-econ classics |
| ★ Can AI Stand In for Human Survey-Takers? Not Really | Pew Research Center (Chapekis) | 2026 | https://www.pewresearch.org/data-labs/2026/09/30/synthetic-surveys-and-timely-and-topical-questions/ | 8 | Direct | yes | abstract (page read) | Claude Opus 4.6 twins: 12-point error, miss shifts |
| Correlated Errors in Large Language Models | Kim, Garg, Peng, Garg | 2025 | https://arxiv.org/abs/2506.07962 | 8,3 | Agent | yes | abstract | Same wrong answer 60% of the time; grows with capability |
| Picking on the Same Person | Bommasani et al. | 2022 | https://arxiv.org/abs/2211.13972 | 8 | Agent/Human | yes | abstract | Shared data raises outcome homogenization |
| Artificial Hivemind | Jiang et al. | 2025 | https://arxiv.org/abs/2510.22954 | 8 | Agent (+human ratings) | yes | abstract | Different models give strikingly similar outputs |
| GenAI enhances individual creativity but reduces collective diversity | Doshi, Hauser | 2024 | https://arxiv.org/abs/2312.00506v2 | 8 | Human (human+AI) | yes | abstract | AI-aided stories better but more alike |
| Is Temperature the Creativity Parameter? | Peeperkorn et al. | 2024 | https://arxiv.org/abs/2405.00492 | 8 | Agent | yes | abstract | Temperature barely adds novelty |
| ★ Wisdom of the Silicon Crowd | Schoenegger et al. | 2024 | https://arxiv.org/abs/2402.19379 | 8,1 | Direct | yes | abstract | 12-LLM crowd equals 925 humans; shared "yes" bias |
| ReConcile | Chen, Saha, Bansal | 2023/24 | https://arxiv.org/abs/2309.13007 | 8,2 | Agent | yes | abstract | Cross-model diversity critical to consensus gains |
| Diversity of Thought in Multi-Agent Debate | Hegazy | 2024 | https://arxiv.org/abs/2410.12853 | 8,2 | Agent | yes | abstract | Diverse trio 91% vs same-model trio 82% (weak venue) |
| Stop Overvaluing Multi-Agent Debate | Zhang et al. | 2025 | https://arxiv.org/abs/2502.08788 | 8,2 | Agent | yes | abstract | Debate rarely beats CoT; model mixing consistently helps |
| Rethinking Mixture-of-Agents (Self-MoA) | Li et al. | 2025 | https://arxiv.org/abs/2502.00674 | 8 | Agent | yes | abstract | Mixing models often lowers quality |
| Approval Voting | Brams, Fishburn | 1983 / 2007 | none (not verified) | 1 | Human | unknown | not opened | Canonical approval-voting book |
| Behavioral Social Choice | Regenwetter et al. | 2006 | none (not verified) | 1 | Human | unknown | not opened | Candidate empirical rule comparison |
| Collective Decisions and Voting | Tideman | 2006 | none (not verified) | 1 | Human | unknown | not opened | Candidate empirical rule comparison |
| Open Democracy | Landemore | 2020 | none (not verified) | 5,2 | Human | unknown | not opened | Sortition/open-democracy theory |
| The Luck of the Draw | Stone | 2011 | none (not verified) | 5 | Human | unknown | not opened | Lottery selection theory |
| Bicameralism | Tsebelis, Money | 1997 | none (not verified) | 3 | Human | unknown | not opened | Standard bicameralism text |
| Size and Democracy | Dahl, Tufte | 1973 | none (not verified) | 3 | Human | unknown | not opened | Standard size-of-polity text |
| Judicial Review in New Democracies | Ginsburg | 2003 | none (not verified) | 3,6 | Human | unknown | not opened | Standard judicial-review text |
| Federalist No. 51 | Madison | 1788 | none (not verified) | 3 | Human | unknown | not opened | Classic checks-and-balances argument |
| Governing the Commons | Ostrom | 1990 | none (not verified) | 4 | Human | unknown | not opened | Collective-choice design principle |
| Understanding Institutional Diversity | Ostrom | 2005 | none (not verified) | 4 | Human | unknown | not opened | Operational/collective/constitutional rule levels |
| The Calculus of Consent | Buchanan, Tullock | 1962 | none (not verified) | 4 | Human | unknown | not opened | Optimal-majority cost model |

### Gaps still open after the web search

- No study compares **strategic voting** by humans and agents (arXiv 2606.21001 not opened).
- No agent studies on **appointments, succession, recall or sortition**. No agent experiment on **checks between bodies**. No evidence on checks in polities under 1,000 people.
- No multi-agent **jury deliberation** compared with human juries. No human-vs-agent **collusion** test in the same market.
- No study pools several model families plus personas and measures spread against a human survey.
- **Claude** appears in only five items (Hansen & Lee, Sun et al., the Chicago study, Schoenegger 2025, Pew). Many 2026 abstracts do not name models.
- No LLM replication of the risky shift or the Sherif experiment.
- Human baselines used inside papers were not checked directly: Spamann & Klöhn, Fraser 2023, Cipriani & Guarino 2009, Gürerk 2006, Music Lab, Coggins & Perali 1998, Charness & Rabin 2002, Kahneman 1986.
- The 12 classic books at the end of the table were named but not verified.

### Conflicts and unverified claims

- **Elkins et al. lifespan:** Cline Center says half of constitutions last more than 19 years; ABF says 9. Not checked against the book.
- **Silicon Formalism** figures (100% vs 52%) come from The Register, not the paper. SSRN returned 403.
- **Herding conflict:** Hansen & Lee found less herding than humans, Hashemi et al. much more. Task framing is the likely cause (inference).
- **Persona effect in Yang et al.:** one note says personas reduced biases; another says personas made LLMs more self-interested than humans.
- **Snippet-only claims:** Guzman Piedrahita's "reward not punishment" claim and Teo's "punishment" claim were not on the abstract pages. Yang's τ values, Habermas Machine figures (Science page blocked), Salvi's 64.4% (press), Sun's jury figures, and the 32–37% human Asch baseline are snippets.
- **Bisbee "10x sample size" claim** comes from a secondary summary with no source URL. Unverified.
- **Unconfirmed metadata:** authors and title of the Chicago judicial study; author of "Constitutional Rigidity Matters"; open-access status of Carey et al.
- **Weak or early evidence:** Hegazy (minor venue), Rehm (single author, not peer reviewed), and most 2026 preprints.
- **Contamination:** Asch-style conformity may reflect models recognising the experiment ([arXiv 2609.22090](https://arxiv.org/abs/2609.22090), snippet).
- The 50% formal-rule rate of older models may be noise, not human-like judgement (inference).
