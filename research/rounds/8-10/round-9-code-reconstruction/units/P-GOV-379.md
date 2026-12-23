# P-GOV-379: Simulating Democratic Deliberation: Representing Pluralistic Preferences through Electoral Systems in Multi-Agent LLMs

> [Study index](../../README.md) · [379 sources](../../README.md#p-gov-379) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-379 — [source record](../../README.md#p-gov-379) (historical locator `UNLISTED__VoteSim_Simulating_Democratic_Deliberation_Faulkner_et_al_2026.pdf`). Code: [code record](../../README.md#p-gov-379) (historical locator `VoteSim`) (REGISTER-FILES.csv revision `c389c9af5579`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 4–7 and Appendix A compare seven electoral systems, coalition bargaining, deliberation and scoring. Pages 22 and 27 describe harm evaluation in different terms.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 379-1 | District magnitudes | Linear 4–15 seats totaling 65 p.4 | dataset/regions/region.json:8–131 stores 65, simulation/voting.py:117–135 interpolation differs (85,000 yields 9 versus 7) | other | cannot tell (inference) | Freeze map and disclose method or provide constrained apportionment rule matching total. | high |
| 379-2 | STV underfill | Transfer through seat completion p.14 | simulation/voting.py:789–810 removes elected party from rankings and remaining_parties despite comment | bug | oversight (inference) | Represent multiple candidates per party, transfer surplus to eligible successors and assert seats filled or record exhaustion. | high |
| 379-3 | Two-round magnitude | One seat on outright win, all on runoff p.14 | simulation/voting.py:496,522 gives num_seats both ways | other | cannot tell (inference) | Expose paper rule as explicit variant, report resulting chamber size. | high |
| 379-4 | Coalition labels | Ideological proximity p.4 | simulation/deliberate.py:637–657 uses socialist and populist, dataset/party/socialist.json:3 and dataset/party/populist.json:3 use social-democrat and right-populist, mapping both to 100 | bug | oversight (inference) | Normalize labels and reject unknown values. | high |
| 379-5 | Second party | Opposition p.4 | simulation/deliberate.py:695–718 adds second_party on majority failure | other | cannot tell (inference) | Return hung result or document exception separately. | high |
| 379-6 | Party evidence | Full voter responses p.4 | simulation/survey.py:552 caps at 300 | setting has no effect | cannot tell (inference) | Assert cohort fits or include all responses with context check. Default 120 unaffected. | high |
| 379-7 | Prior examples | Comparison prompt pp.30–31 | simulation/prism_sampler.py:169–170 stores examples beside demographics. simulation/mode_compare.py:115,352 reads them inside demographics | bug | oversight (inference) | Pass examples explicitly. | high |
| 379-8 | Presentation seed | Deterministic shuffle pp.4,33 | simulation/survey.py:660–664,697–699 shuffles insertion order after as_completed | bug | oversight (inference) | Sort party keys before shuffle. | high |
| 379-9 | Harm definition | Separate holistic score p.22 versus averages p.27 | simulation/mode_judge.py:139 returns sum(vals)/len(vals) | other | cannot tell (inference) | Emit both separately and label analysis column. | high |
| 379-10 | Invalid judgements | Pairwise evaluation pp.7,22 | simulation/mode_judge.py:139,221–225 defaults to 3.0 and A | bug | oversight (inference) | Mark invalid, exclude incomplete pairs and report coverage. | high |
| 379-11 | Persistence | Deliberation rounds p.4 | simulation/pipeline.py:400–427 saves final policy and len(delib.rounds) only for round history | undocumented step | cannot tell (inference) | Serialize intermediate drafts and votes with stable round IDs. | high |
| 379-12 | Grok sample | 10,080 per system p.18 | scores/divisive-12.issue.grok-4.1-fast.json:2729–2738 shows per-voter scores. Local count over 12 issues gives 1,440 STV entries | missing file or data | cannot tell (inference) | Supply missing replicates or correct denominator and report per system. | high |
| 379-13 | Best-bill comparison eligibility and failure | PDF pp.7–8,30 compares each voter’s best issue and platform bills | simulation/mode_compare.py:306–349 skips missing rankings, bills or personas and :164–181 defaults malformed or unknown replies to A | undocumented step | cannot tell (inference) | Log the eligible intersection and exclusion counts. Preserve the A/B mapping and label parse failures separately before computing the win fraction. | high |

## What running it would need
Python 3.11+ README.md:419. Full PyPI requirements.txt includes torch 2.2.0, torchvision 0.17.0, torchaudio 2.2.0, transformers 4.51.0, optimum 1.26.1, numpy 1.26.4, openai, mistralai, anthropic and analysis packages. Use local region, PRISM persona and party files. simulation/conf/config.yaml:4–8,18–19,42 defaults to OpenRouter Gemma 4 31B IT with OPENROUTER_API_KEY (README.md:439), 120 voters and five-round ceiling. A single one-request-per-voter pass would be 120 calls. Total depends on issues, systems, rounds, judging and retries. Local alternatives require weights.

## What could run offline without model calls
simulation/voting.py:26–43 imports only standard library and defines VoterBallot. Isolate that file with synthetic ranked ballots to compare outright and runoff seat counts, STV exhaustion and map interpolation. No package download if Python 3.11+ already present. (inference)

## Can it be made to work the way the paper describes?
Partly. Tallies are reconstructible, but conflicting definitions and incomplete export evidence limit exact replay. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not verify every judge file, sampled persona eligibility or model seed support.

## Earlier project work used

Round 2 reading note GOV-379. Note lines 17,44 and claim C18 concern best-bill comparisons and saved records. The transcript claim is broader than simulation/pipeline.py:400–427, which retains the final policy and round count in the checked output. Keep 379-11.

Round 8 REPORT-2.md FY-11 led to 379-13, a separate comparison path from mode_judge.py. Log rejected pairs and displayed label mappings before comparing against the reported 69.5% (inference). The fallback after failed legislative votes in the voting theme line 55 is a distinct rule.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-379.md`. [Unit source lines](../work/earlier-sources.md#p-gov-379) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2601–2646 · D2 — 49,95,164 · D5 — 5,13,21,55,63,67 · D10 — 10,66,71,81,96,107–108 · D15 — 71,73,76–77,82,150 · D16 — 152,184,200,225,235,240,242,244 · D17 — 36,63,67,69,85,87,123 · D48 — 10,77,88,156,354,356,390,429,437 · D49 — 153–154 · D50 — 47–49

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
