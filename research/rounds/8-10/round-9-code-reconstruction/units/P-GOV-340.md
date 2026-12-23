# P-GOV-340: Persona-driven Simulation of Voting Behavior in the European Parliament with Large Language Models

> [Study index](../../README.md) · [340 sources](../../README.md#p-gov-340) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-340 Persona-driven Simulation of Voting Behavior in the European Parliament with Large Language Models — [source record](../../README.md#p-gov-340) (historical locator `ARXIV-2506.11798.html`)
Code: [code record](../../README.md#p-gov-340) (historical locator `european_parliament_simulation`) at `be58babab35465b00fae23cc01a4627e376384b2`. Kind: repository. Source paths below are relative to this checkout. Paper numbers are lines in the registered text above.

## What the paper says the code does

Simulate 27,770 choices by 710 MEPs on 47 votes, varying persona and reasoning. Report mean weighted F1 over three generations at temperature 0.6 (288, 364, 372, 433).

## Gaps

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Roll calls external | 288 HowTheyVote decisions | README.md:6 requires download. data/howTheyVoteDataSet/README.txt:1 is the only file there. src/main.py:111–112 reads member_votes.csv and votes.csv | missing file or data | cannot tell (inference) | Pin a dated HowTheyVote snapshot and check all three counts after joining. | high |
| 2 | Launch directory | 288 same inputs | README.md:11 launches from root but src/main.py:435 resolves ../data outside it | bug | cannot tell (inference) | Resolve all data paths from the parent of src, or document launching inside src. | high |
| 3 | Incomplete repetitions | 364 three prompts | src/main.py:238,250–275 raises “Did not answer!” inside batch and only logs after failure. No final count guard there. | bug | cannot tell (inference) | Validate complete records before appending, retain good responses and flag unfilled slots after retry cap. | high |
| 4 | Scoring absent | 372 weighted F1 and stability | src/main.py:522–528 ends at to_csv. No scorer located under src. | stub or unfinished | cannot tell (inference) | Align predictions by repetition, score each against actual labels and report mean, spread, missingness and fraction unanimous. | high |
| 5 | Counterfactual validation | 467 three annotators on 47 speeches | src/main.py:465,474 consumes counterfactual_speeches.csv without validation stage | undocumented step | cannot tell (inference) | Supply sampled speech IDs and anonymized ratings, then recompute majority and kappa. | medium |
| 6 | Speech setting collision | 467,474 use counterfactual speeches | src/main.py:72–83 checks modified first (default true at 419–423) but 508–511 labels output counter first | setting has no effect | cannot tell (inference) | Resolve a single mutually exclusive speech variant and use it for both selection and naming. | high |
| 7 | Cohort alignment | 288,354 compare personas | src/main.py:92–122 joins prompts_2019.csv in wiki mode, dated membership only in attribute mode. Lines 88,209–215 shuffle and conditionally include speeches. | undocumented step | cannot tell (inference) | Save actual member and vote IDs, ordered speech IDs and exposure per condition, compare matched sets. | medium |
| 8 | Biography provenance | 354 Wikipedia articles summarized by Llama3-70B | src/main.py:91–97 reads prompts_2019.csv and joins it to votes. No biography producer located under src | undocumented step | cannot tell (inference) | Preserve the supplied table for the main run. Recover article revisions, generation template and checkpoint before rebuilding it. | high |
| 9 | Speech baseline | 1572–1576 BERT trained on 15,389 earlier speeches | src/main.py:219–255,459–481 runs vote prediction. No BERT training or evaluation path located in src | missing file or data | cannot tell (inference) | Obtain the labeled training split and separate baseline script. Keep 2024 predictions out of training. | high |

## What running it would need

Python 3.9+ inferred from list[str] at src/main.py:48, exact environment unknown. requirements.txt includes PyTorch, Transformers and vLLM. Obtain the two CSVs from github.com/HowTheyVote/data, use bundled personas and debates, and obtain selected model weights from Hugging Face with access token if gated. No hosted inference key implied. At full coverage 83,310 desired generations per condition, up to 3 batches per decision under retries (inference, src/main.py:238–275,481).

## What could run offline without model calls

(inference) Check the released debate IDs and persona coverage with CSV readers. After data provisioning the joins in src/main.py:91–127 could check the population before generation. Scoring needs predictions.

## Can it be made to work the way the paper describes?

Partly (inference). The runner is recoverable but exact historical joins and annotations need provenance.

## What I did not check

Static comparison of the cited paths only. No execution, downloads, package resolution or numerical replication. Did not verify all prompt variants, tokenizer settings or the unpublished predictions. No evidence of deliberate withholding in the cited discrepancies.

## Earlier project work used

The memory synthesis RUN-REPORT.md:31 correction holds. The persona tables are inputs. Reading note lines 8,24 and claim C25 led to separating voting from two upstream or comparison jobs. The main run can consume supplied biographies. Recreating them requires dated Wikipedia text and the summarizer version, while reproducing the sentiment baseline requires the separate 2021–23 speech labels and BERT weights (inference). FX-49 already informs gap 7.

Compared the listed reading notes, claims, thematic and code syntheses, Round 8 facets, REVIEW.md and both correction passes. The comparison remit in the study brief and Concord’s separate design requirements in Concord (d196596) / DECISIONS.md:247–251,876–878 supply context only. No additional gap was inferred from a Concord requirement.

Reading notes — `rounds/reading-round-2/notes/GOV-340.md`. [Unit source lines](../work/earlier-sources.md#p-gov-340) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 880–920 · D6 — 5,11,13,31,61 · D10 — 11,51,75,77,101–102,114 · D15 — 68,77,90,133 · D16 — 176,201,238 · D17 — 21,65,87 · D48 — 166 · D49 — 104,183 · D50 — 67

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
