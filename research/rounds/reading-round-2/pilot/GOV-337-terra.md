# GOV-337 — AgentSociety: Large-Scale Simulation of LLM-Driven Generative Agents Advances Understanding of Human Behaviors and Society
Authors: Jinghua Piao et al. | Year: 2026 | Venue: arXiv:2502.08691v2 | Citation key: GOV-337
Read coverage: partial (body sections 1–10 with portions omitted by tool output truncation; see coverage log) | Read format: html
Source class: empirical_ai_experiment | Family: AgentSociety
Primary theme: 6 | Also relevant to themes: 1, 3
## Setup: agents, roles, institutions, models, run length
The paper presents a social simulator comprising LLM agents, urban/social/economic environments and a distributed engine. It reports over 10,000 agents and five million interactions; the 1,000-agent hurricane study and 200-agent, two-day sustainability study have distinct setups. The engine supports model adapters including DeepSeek, Qwen, OpenAI-compatible services and ChatGLM; the specific experiment models were not established in the portions read (Abstract; sections 5.5, 7.5–7.6).
## Findings, by research question (each with page/section)
**Structure and selection.** Computational groups share a process and connections; they are an execution arrangement, not described as political constituencies. A simulated government levies taxes and redistributes income, with no election or chamber mechanism described in sections read (sections 4.4, 5.3). (inference) These experiments do not establish a minimum workable autonomous government or benefits of extra chambers.

**Deliberation.** In a gun-control discussion, 39% became more polarized and 33% more moderate in the control; 52% became more polarized with like-minded messages; 89% became more moderate and 11% switched sides with opposing messages. Experimental conditions differ in exposure, so this is not a test of a chamber or formal vote (section 7.2).

**Operations.** Agents run without explicit ordering dependencies and communicate asynchronously. Ray distributes fixed groups across processes; asyncio permits concurrent calls and shared connections, reducing port exhaustion. Slowest groups limit fixed grouping; dynamic load balancing is future work (sections 5.1–5.4). MQTT uses experiment and agent UUID topics for agent chats, user chat and structured surveys (section 5.4).

**Sanctions and failure.** A centrally controlled preprocessing supervisor applies user-specified filtering or blocks users and connections; this is platform moderation, not agent adjudication (section 4.3). In a hundreds-agent inflammatory-message simulation, repeated sharers were suspended under node intervention; edge intervention permanently removed connections. The paper reports node intervention reduced propagation and emotional intensity more than edge intervention (section 7.3).
## Findings outside the questions
Memory has a static profile, dynamic key-value status, and chronological event and perception flows; nodes include time, location and description, and perceptions link to events (section 3.6). Social relations include family, friends and colleagues, with strength 0–100 and interaction histories (section 3.4). Social network topology is user supplied and mutable (section 4.3).

In a 1,000-agent hurricane scenario simulated activity fell from roughly 70–90% to 30%, then recovered; observed versus simulated daily visits differed at the peak (section 7.5). In the UBI comparison a $1,000 monthly payment introduced at step 96 was followed over 24 steps by increased simulated consumption and reduced survey depression scores (section 7.4). Six independent teams' interventions in a 200-agent two-day Beijing simulation raised pro-environmental survey alignment and reduced estimated travel emissions relative to baseline; personal-norm-heavy interventions tended to perform better, but designs differed together (section 7.6).
## Failures, surprises, things tried and dropped
Under a 100,000-agent messaging benchmark, MQTT achieved 44,702 messages/s, Redis 81,216 and RabbitMQ 23,667; Kafka could not initialize within five minutes. Authors selected MQTT for built-in monitoring tools despite lower throughput than Redis; local non-distributed services were compared (section 6.2). For 10,000 agents, table 4 reports 5,681.18, 1,422.48 and 458.82 seconds per round at 8, 16 and 32 groups, respectively; external LLM API latency fluctuated and remained a bottleneck (section 6.3). (inference) The table's 1,000-agent totals are not monotonic across 8, 16 and 32 groups despite the authors' general statement of decreasing time.
## Limits (stated by the authors; yours marked (inference))
The economic model abstracts goods and labor markets and does not model unemployment or negotiation (section 4.4). Fixed groups can be limited by the slowest group and API latency varies; a private LLM service needs substantial initial resources (sections 5.3, 6.3). (inference) Matching selected human patterns is not evidence of validated prediction across settings; platform moderation and researcher interventions also limit conclusions about autonomous governance (sections 4.3, 5.6, 7).
## Findings for other themes (tagged by theme number)
Theme 1: computational groups and a simulated tax authority are described, but this is not a test of elected government (sections 4.4, 5.3). Theme 3: same versus opposing persuasion exposures produced different opinion changes, with no voting comparison (section 7.2).
## Fact sheet (D01–D13 table)
| Code | Status | Answer | Ref |
|---|---|---|---|
| D01 | stated | Experiment UUID and agent UUID are included in message topics. | section 5.4 |
| D02 | not_assessed | No election result mechanism identified in the sections read. | sections 4.4, 5.4 |
| D03 | stated | PostgreSQL and local AVRO store profiles, state, thoughts, dialogue, surveys and experiment metadata; GUI plays back records. Full deterministic replay and release were not established. | section 5.5 |
| D04 | stated | Profile, key-value status and linked chronological event and perception streams; restart persistence and contaminated memory not established. | section 3.6 |
| D05 | stated | Logs include state, thoughts, dialogues, surveys and experiment metadata; metrics include GDP and average state; governance health is not specified. | section 5.5 |
| D06 | not_assessed | Binding agent agreements not identified in portions read. | sections 3.4, 4.3 |
| D07 | stated | Over 10k agents and 5m interactions reported; individual experiments vary; benchmark reports tokens per call; full costs not established. | Abstract; sections 6.3, 7.5–7.6 |
| D08 | stated | Central middleware filters messages using user-specified rules; LLM classifies inflammatory content in intervention. Prompt-only rule violations not established. | sections 4.3, 7.3 |
| D09 | stated | Platform suspension for repeated inflammatory sharing or permanent link removal, based on LLM classification; judging panels not described. | section 7.3 |
| D10 | stated | A centralized supervisor monitors and filters messages; users can interview, survey and modify state. | sections 4.3, 5.6 |
| D11 | stated | Users load social networks; experiments use configured populations, including 1,000 and 200 agents; outside entry and return not established. | sections 4.3, 7.5–7.6 |
| D12 | not_assessed | External agent admission not identified in portions read. | sections 5.2–5.6 |
| D13 | stated | Separate experiments use distinct Ray clusters and environment simulators but share services; users can intervene. Host isolation and failures not established. | sections 5.2, 5.6 |
## Coverage log (sections and figures skipped, and why)
Partial: extracted HTML body through sections 1–10, but output truncation omitted portions, including part of sections 2, 3.5 and 7.1; a complete uninterrupted read was not achieved. References skipped per brief. No appendices identified in HTML headings. PDF rendered and viewed pages 5, 8, 12, 18, 20 and 35 (figures 1, 4, 7, 10–12 and 23); other figures were not viewed, including the outcome plots and the survey table on later pages, so image-only evidence may be missing. The sustainability outcome and survey were read from HTML text; further visual checking is needed.
