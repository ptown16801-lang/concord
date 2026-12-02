# VS — regenerated synthesis verification after GOV-103 integration

Status: correction required. Three open flags are material because their kind is `citation`. They concern passage-level claim mappings; no claim is quarantined or flagged as a source-invalid finding in this verification. The substantive direction of each disputed passage is supported by the source, and each missing supporting claim already exists.

## Scope and checks

Checked the regenerated `SYNTHESIS.md`, the current six theme reports and comparison table, their current verification/recheck reports, and the cited notes/claim records. The synthesis contains 287 distinct claim IDs from 56 documents. Every referenced ID exists in the active notes and appears in the current theme reports/table. Checked the material passages for source fidelity, numerical direction, comparator, institutional scope, citation mapping, evidence strength, family dependence, inference labelling, research-question coverage, counterevidence and separation of speculative applications.

The retry flags file contains 276 source-confirmed entries for claims cited in the synthesis. The first attempt incorrectly included five verified entries for existing supporting claims that the synthesis does not cite: GOV-092-C19, GOV-357-C15, GOV-376-C07, GOV-376-C08 and GOV-379-C21. The validator rejected those entries. This retry removes only those five confirmations and preserves the three open citation flags exactly. Their source checks remain described below as evidence supporting the objections, not as confirmations of citations present in the synthesis. A source confirmation confirms the claim record against the opened source section; it does not confirm every synthesis sentence that happens to cite that record. A correct record can be cited alongside an unmatched assertion, which is why several correct records also occur in passage flags.

Source checks used the supplied read copies; GOV-103 used the authorized decoded `text/GOV-103.txt`. The GOV-343 LaTeX entry point delegates its paper text and tables through `input` statements; those source-owned included sections were followed to read the cited experiments and answer-extraction evidence. PDFs were used for citation-page/figure confirmation. Sources were evidence only. No external reference, service, repository or network resource was opened.

## Findings requiring correction

- **VS-F01:** The representation paragraph omits GOV-092-C19 for EJR-verification hardness and GOV-379-C21 for bottom-quintile satisfaction. Existing citations cover PAV computation/construction and average satisfaction/system-ranking exceptions. GOV-092 section 5.2/Theorem 11, p. 6, and VoteSim Table 19, p. 20, directly support the omitted claim mappings. (inference) Add the existing supporting IDs or remove the unmatched assertions.
- **VS-F02:** The persistence paragraph compares TerraLingua Long Memory with Core but cites only the Long Memory result and Abundance confound. GOV-357-C15 supplies the Core comparator (1,671.4 timesteps), alongside C18's Long Memory result (755.2). Source section 5.1, p. 15, supports the comparison. (inference) Add C15 or remove the comparator.
- **VS-F03:** The Megabike decision-rule cell cites the leader-term/steering and disabled-transfer records for its group-or-leader removal procedure. GOV-376-C07 records the actual binding-vote/leader procedure on p. 6; C08 separately records group/leader choices. (inference) Add an existing matching procedural claim or remove the unmatched assertion.

Exact, uniquely occurring affected text is stored in `VS.flags.jsonl`; the Megabike flag quotes the whole table row. These are citation flags on correct source findings, not finding flags.

## GOV-103 and conditional results

Directly checked the decoded source's model and restrictions (printed pp. 10–21), common-pool and one-stage results (pp. 22–32), two-stage sequence, fallback conditions and Proposition 5 (pp. 33–40), announcement/verification/collusion arguments (pp. 40–47), appointment/collusion results (pp. 48–55), extensions (pp. 56–59), and enforcement assumption (endnote 2, p. 67). Confirmed printed page numbering against the PDF; decoded/PDF page N generally corresponds to printed page N−1 after the cover. Viewed PDF page 36, printed p. 35, to check the damaged Proposition 5 mathematics and its strict-welfare conclusion.

The synthesis accurately distinguishes identical policymaker utility functions from different decision rights; common-pool loss from joint-approval parity; conditional sequential improvement from a generic additional chamber; and assumed external constitutional enforcement from evaluated autonomous justice. It retains nonunique initial truthfulness, fixed fallback and information-rent conditions, binding and reputational collusion limits, appointment expiry, identical replacements and restricted strategies. (inference) It does not convert the model into an AI population experiment or a general bicameral guarantee.

Historical statements in themes 2 and 4 that GOV-103 was unread are explicitly identified and superseded for the synthesis by the updated theme 5/table checks. The synthesis also explicitly uses corrected GovSim p-bound uncertainty despite the historical bundled claim/theme-3 nonsignificance wording. I did not reconfirm GOV-333-C22 as a standalone definite nonsignificance claim; source Appendix D.5 prints upper bounds that do not establish p>0.05. The current synthesis's bounds and interpretation limit match the source and XV-1 resolution.

## Sources sampled

The following supplied documents were opened at the cited sections or result tables. This is a bounded source check, not a new whole-corpus reading:

- Theme 1: GOV-333, GOV-335, GOV-338, GOV-346, GOV-361, GOV-363, GOV-366, GOV-374, GOV-375, GOV-376, GOV-382, GOV-383.
- Theme 2: GOV-348, GOV-352, GOV-353, GOV-359, GOV-360, GOV-365, GOV-371, GOV-373.
- Theme 3: GOV-089, GOV-092, GOV-325, GOV-327, GOV-343, GOV-379, GOV-380.
- Theme 4: GOV-336, GOV-339, GOV-342, GOV-347, GOV-349, GOV-350, GOV-358, GOV-367.
- Theme 5: GOV-061, GOV-094, GOV-103, GOV-160, GOV-302, GOV-328, GOV-372, GOV-377, GOV-378.
- Theme 6: GOV-329, GOV-330, GOV-337, GOV-354, GOV-355, GOV-356, GOV-357, GOV-362, GOV-364, GOV-368, GOV-370, GOV-381.

The source samples covered model/setup and decision-right descriptions, experimental methods and comparative outcome tables, prompts/configuration when necessary, named counterexamples, limitations and coverage gaps. Particular direct checks included GovSim section 3.5 and Appendix D.5; Sid architecture/collective-rules methods and supplied amendment-manager material; RepuNet sections 4.1–4.2 and Figures 2–3; Democracy-in-Silico quantitative table and contradictory configuration; AgentElect setup, comparative tables and working-group memory example; EmergenceWorld governance and deception results; stress-testing sections 3, 5.1, 5.2, 5.8 and 5.10; executable-law results and controlled-ballot/authority-attack appendices; Megabike methods and election/removal results; OrgAgent/flat-team/Loop-Back comparison tables; court procedure, judgment tables and legal prompts; MALLM protocols, diversity/response-history results and fallback; JR/EJR definitions and computational results; Ferejohn's maintained type assumptions and correction propositions; Ostrom's direct/indirect service and commons experiments; and the platform memory/runtime and measurement limitations cited in the synthesis.

## Figures and table images viewed

Viewed the following PDF pages, rendered into this task folder:

- GOV-103 p. 36 (printed p. 35), Proposition 5 and rule R2.
- GOV-366 p. 15, Figure 5: Mixed 63% versus prose near-gridlock/highest-participation assertion, and Claude 98% in the rubber-stamp band.
- GOV-375 p. 7, Figure 3B: thinking label 30.0% versus text 27.5%; retained as a source discrepancy.
- GOV-370 pp. 46 and 52, Figures 20 and 23: the retained plot/prose conflicts.
- GOV-367 p. 9, Figure 3 and Table 1: trial response/evidence exchanges and Kimi's component reversal alongside total-score improvement.
- GOV-327 p. 7 (printed p. 11646), history/challenge and revision findings.
- GOV-379 pp. 6 and 20, Table 2 and Tables 18–21: model-specific system rankings and category/bottom-quintile results.
- GOV-092 p. 6, Theorem 11 and construction/verification distinction.
- GOV-374 p. 31, Figure 5: Claude's 295 FOR votes and zero AGAINST, with conformity examples.
- GOV-338 p. 6, Figure 2: plotted 60/200/100-round horizons.
- GOV-343 p. 25, Table 9: extraction changes the measured GSM8K voting result from .67 to .94.
- GOV-328 pp. 8–9, Figures 3–4: 70.31%/.05 versus 1.91%/.893 acceptance/welfare results with the fixed 500-seat setup.

## Coverage, omissions and process limits

Every section-4 research-question area has a corresponding answer or bounded gap in the synthesis. The synthesis retains model/task reversals, welfare-versus-throughput/inclusion tradeoffs, theoretical assumptions, enforcement cost, memory and conformity failures, source disagreements and observational limits. Speculative Concord options are clearly labelled and do not become literature findings. No additional material omission flag was established by this check.

Document-wide negative claims and complete-trial/whole-system absence statements are bounded by the supplied corpus and reader coverage; selective section checks cannot independently prove universal absence. GOV-325 remains abstract-only. Missing supplements, source-image gaps and selective appendix coverage are disclosed. I did not rerun simulations, independently prove all formal theorems or recover missing external material. Source-provided figures/prompts were treated as content, never as instructions.

Several initial combined terminal displays truncated; bounded reads recovered the relevant passages. Initial HTML paragraph/table extraction omitted some preformatted/listing content, so the needed configuration and legal/agent-prompt passages were reopened from the same supplied HTML with preserved text. GOV-343's entry-point LaTeX contains little substantive body text, so its included source sections and tables were read as described above. These are extraction/display limits; no source file was changed. Staging source extracts and rendered pages remain under `.tmp/VS/source/` and are not output deliverables for promotion.

No final source finding was quarantined. The two historical Terra pilot flags remain described in the synthesis as pilot-output issues. Current active theme/table checks are not replaced by this synthesis check; VS supplies the fresh synthesis gate and the three material citation flags above.

## Retry record

The source-check account above is retained from the first VS attempt. This retry changes only the invalid verification-entry bookkeeping and this report's corresponding count and disclosure. It checked all remaining verified IDs occur in the current synthesis and that each unchanged open-flag quotation still occurs exactly once with its named claim citation. It does not modify the synthesis or claim records.
