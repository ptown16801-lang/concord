# Round-2 papers: available code (2026-11-15)

Scope: the 67 papers in `reading-round-2/MANIFEST.csv`. Read-only; nothing in the research folder was changed. Nothing was cloned or downloaded on purpose (see the note at the end).

How the code was found:
- **paper**: the link is in the local copy of the paper (scanned from `round2-sources`). The repo itself was not opened unless noted.
- **web**: found by a web-search subagent. Rows marked ✓ were opened and checked in the main session.

Excluded: generic tools the papers cite (LangChain, LangGraph, faiss, OpenClaw, openevolve, model weights) and arXiv page boilerplate links.

## Papers with their own code (29)

| ID | Paper (short) | Code | Found via | Conf. |
|---|---|---|---|---|
| GOV-325 | Habermas Machine (Tessler, Science) | https://github.com/google-deepmind/habermas_machine | web ✓ README cites the paper | high |
| GOV-326 | Electoral approach (GEDI) | https://github.com/xiutian/GEDI | web ✓ About names the paper | high |
| GOV-327 | Voting or Consensus? | https://github.com/lkaesberg/decision-protocols | paper | high |
| GOV-329 | Generative Agents | https://github.com/joonspk-research/generative_agents | paper | high |
| GOV-330 | Concordia | https://github.com/google-deepmind/concordia | paper | high |
| GOV-331 | LLM Voting | https://github.com/ethz-coss/LLM_voting | paper | high |
| GOV-333 | GovSim | https://github.com/giorgiopiatti/GovSim | paper | high |
| GOV-337 | AgentSociety v1 | https://github.com/tsinghua-fib-lab/agentsociety | web, README cites v1 | high |
| GOV-338 | RepuNet | https://github.com/RGB-0000FF/RepuNet | paper | high |
| GOV-339 | PoliCon | https://github.com/bigai-nlco/PoliCon | web, project page | high |
| GOV-340 | European Parliament personas | https://github.com/dess-mannheim/european_parliament_simulation | paper | high |
| GOV-342 | NomicLaw | https://github.com/asutosh7hota/NomicLaw | paper ✓ (has Appendix.pdf) | high |
| GOV-343 | Debate or Vote | https://github.com/deeplearning-wisc/debate-or-vote | paper | high |
| GOV-344 | Governance-as-a-Service | github.com/jatinkchaudhary/-GUARDIAN | web; paper names it, no link | medium |
| GOV-348 | Lessons from human teams | https://github.com/Rasikamurali/ai-agents | paper | medium |
| GOV-354 | OpenClaw on Moltbook | https://github.com/manikm-114/OpenClaw-Agents-on-Moltbook | paper | medium |
| GOV-355 | MoltNet | https://github.com/iNLP-Lab/MoltNet | paper | high |
| GOV-357 | TerraLingua | https://github.com/cognizant-ai-lab/terralingua | paper | high |
| GOV-362 | Persistent Identity (soul.py) | https://github.com/menonpg/soul.py | web, paper's Code Availability | high |
| GOV-363 | Elected leadership (GovSimElect) | https://github.com/rfaulkner/GovSimElect | paper | high |
| GOV-366, 374, 382 | Emergence World (3 papers) | https://github.com/EmergenceAI/Emergence-World | paper | high |
| GOV-367 | Civil Court simulation | https://github.com/foggpoy/Civil-Court | paper | high |
| GOV-370 | AgentSociety 2 | https://github.com/tsinghua-fib-lab/AgentSociety | paper | high |
| GOV-372 | Fragmented parliaments ABM | https://github.com/tofuadmiral/institutional-representation-abm | paper | high |
| GOV-373 | Loop-Back Authority | https://github.com/cihatburak/loop-back-authority-llm-agents | arXiv listing ✓; PDF links old name `Master_Thesis_Multi_Agents` (appears to redirect) | high |
| GOV-376 | Self-governing testbed | https://zenodo.org/records/23661081 | paper | high |
| GOV-381 | Agent Village (Edge Esmeralda) | https://github.com/Edge-City/agentvillage | web ✓ Edge-City org; the post itself has no link | medium |

## No code found (24)

- **Code promised but not linked:** 346, 350, 353, 356, 358, 359, 371, 375
- **Repo or dataset only, no code:** 335 (Project Sid: PDF and video only), 364 (dataset only)
- **No code statement:** 332, 334, 336, 341, 345, 347, 349, 351, 352, 360, 361, 365, 368, 369 (368 and 365 were only partly read)

## Not identified (2)
GOV-379 and GOV-383: the subagent found no paper matching these titles online. The local copies weren't checked.

## Not applicable (12)
Theory and political-science papers: 061, 089, 092, 094, 103, 160, 197, 302, 328, 377, 378, 380.

## Note
While fetching two arXiv pages, the web tool saved the PDFs (2609.22600v2, 2608.04020) automatically to Claude's session `tool-results` folder. Both were deleted on the owner's instruction the same day.
