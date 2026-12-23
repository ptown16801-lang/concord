# P-GOV-044: Group Reputation Supports Beneficent Norms

> [Study index](../../README.md) · [044 sources](../../README.md#p-gov-044) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-044 — [source record](../../README.md#p-gov-044) (historical locator `incoming-2026-11-28/GOV-044/GOV-044__Group_Reputation_Supports_Beneficent_Norms.html`). Code: [code record](../../README.md#p-gov-044) (historical locator `normsim`) (REGISTER-FILES.csv revision `normsim.jar 2002`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
HTML §§2–5 compare survival, energy dispersion and aggression under ownership and reputation rules in a toroidal food contest. All Java paths below are under extracted/.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 044-1 | Attack energy | Four units per participant §2.6, Table 1 | Agent.java:25,111–113,457–458 passes 4 but executes strength - 1 | bug | oversight (inference) | Subtract i and retain zero clamping. | high |
| 044-2 | Renewal | Remove before choosing location §2.5 | SimEnvironment.java:264–267 finds destination before jump | bug | oversight (inference) | Allow consumed cell when sampling food-free cells. | high |
| 044-3 | Ownership | Nearest agent §2.6 | FoodItem.java:64–72 adds same cell and four neighbors, omits distant owners | bug | oversight (inference) | Search increasing wrapped distance, declare tie convention. | high |
| 044-4 | Consumption | Eat is a listed action Table 1 | Agent.java:328–341 credits energy without registering an action, permitting further choice | other | cannot tell (inference) | If eating uses its own turn register eat and end selection, compare with free-eat variant. | medium |
| 044-5 | Activation | 50 selections with replacement Fig.2 | NormSim.java:98–105,209 and SimEnvironment.java:523–532 sample AllSobs including food for list-size draws | bug | oversight (inference) | Draw exactly 50 times from living agents, stop on extinction. | high |
| 044-6 | Death | Immediate removal §2.3 | Agent.java:116–122,312–315 flags removal, SimEnvironment.java:532 cleans after cycle | bug | oversight (inference) | Remove deceased from eligible pool immediately while deferring list cleanup. | high |
| 044-7 | Seeds | Different seeds per run §3.1 | NormSim.java:79–81 setRndSeed before loop | undocumented step | cannot tell (inference) | Log and set independent seeds per replicate. | high |
| 044-8 | Groups | Ten groups of five §5.3 | NormSim.java:189 nextRndIntBetween assigns labels independently | bug | oversight (inference) | Shuffle five copies of each label once then deal without replacement. | high |
| 044-9 | Strength aggregation | HTML §3.2 line 190 defines a sum of final energies | SimEnvironment.java:468–485 records individual strengths. NormSim.java:111–127,165 averages by strategy and then across runs. com/davidhales/support/bk.java:352–366 uses integer division | other | cannot tell (inference) | Emit exact sums, counts and means for each strategy and whole run before averaging. Compare published units separately. | high |

## What running it would need
Java source, compiler version unspecified. NormSim.java:13–19 imports bundled com.davidhales.support (bk.java and db.java). Standard Java including AWT, no external data, model calls or keys. Use local JDK if available, otherwise approve OpenJDK from distribution repository. Compile source into isolated output and avoid existing class files and fixed normsim-output.txt (NormSim.java:32).

## What could run offline without model calls
Entire simulation. First check decStrength on 40 with cost 4, expect 36, then verify exact group sizes and 50 eligible activations before the 100 × 2,000 batch. (inference)

## Can it be made to work the way the paper describes?
Yes for mechanics. Nearest-owner ties and eat sequencing warrant separate sensitivity checks. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. No bytecode equivalence, archival output or graphics checks.

## Earlier project work used

Round 6 reading note GOV-044. Note C47 flags a potential unit problem in mixed versus homogeneous strength. Rechecking §3.2 against the accumulation and output routines produced 044-9. The historical table-generation path remains unknown.

Note C14 and facet F-12 line 97 require distinguishing random and systematic grouping. NormSim.java:46–54,92–96,187–194 enforces size in the systematic branch through integer division. Limit 044-8 to the random branch. FY-19 concerns lack of replacement after death, distinct from repeated activation draws.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-6-library-reading/run/notes/GOV-044.md`. [Unit source lines](../work/earlier-sources.md#p-gov-044) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 7,42 · D48 — 427,431 · D49 — 45,64–66,176,211,232 · D50 — 57,93

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
