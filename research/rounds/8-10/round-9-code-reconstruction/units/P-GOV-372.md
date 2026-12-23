# P-GOV-372: Why fragmented parliaments stop passing legislation: Opposition discipline and representation across four democratic institutions

> [Study index](../../README.md) · [372 sources](../../README.md#p-gov-372) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-372 — [source record](../../README.md#p-gov-372) (historical locator `ARXIV-2608.24554__Why_fragmented_parliaments_stop_passing_legislation.pdf`). Code: [code record](../../README.md#p-gov-372) (historical locator `institutional-representation-abm`) (REGISTER-FILES.csv revision `8f1e087e3e78`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Pages 4–5 specify four institutional pipelines, confidence, overrides and mechanism ablations. Page 12 describes replication and a companion interface.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 372-1 | Version identity | Paper replication p.12 | README.md:30–43 names v1.0.2 and warns that main differs | version or dependency problem | cannot tell (inference) | Obtain the frozen release and compare before applying any changes. | high |
| 372-2 | Initial draws | No stochastic initial conditions p.4 | institutions/parliamentary.py:163 and institutions/republican.py:147–152 use random.choice for officeholders | other | cannot tell (inference) | Separate officeholder draws from bill RNG and offer fixed initial roster. | medium |
| 372-3 | Confidence | Stronger whip p.4 | institutions/parliamentary.py:181,198–224,268 use same _get_disciplined_vote and strength | setting has no effect | cannot tell (inference) | Pass confidence flag and specify capped increase, report sensitivity where magnitude unknown. | high |
| 372-4 | Override | Two thirds p.4 | config/institutions.py:53 and institutions/republican.py:234–236 use int(N × 0.67)+1 on existing vote | bug | oversight (inference) | Compare 3 × yes >= 2 × N, document whether a second vote is needed. | high |
| 372-5 | Ablation timing | Live patch p.5 | experiments/ablation.py:53–54,64–65,75–76,86–87 dataclasses.replace before construction | undocumented step | cannot tell (inference) | Set strength after matched initialization or prove constructor independence. | high |
| 372-6 | Committee edge | Committee gate p.4 | agents/committee.py:66–90,132 shrinks size and divides by len(self.members) | bug | oversight (inference) | Reject empty eligible set, fill remaining seats and keep intended size separate. | medium |
| 372-7 | Controls | All sliders p.12 | streamlit_app/configs.py:77 documents selectboxes | other | cannot tell (inference) | Document categorical controls separately. No scientific change needed. | high |

## What running it would need
Python 3.13 per README.md:6. requirements.txt:1–11 lists Mesa >=2.4,<3, NumPy >=1.26, pandas >=2, SciPy >=1.11, matplotlib >=3.8, joblib >=1.3, SALib >=1.5, Streamlit >=1.30, pytest >=8 and jsonschema >=4 (PyPI). Generated scenarios. No provider or keys for Paper 1, zero model calls. Frozen source via README.md:30–31 GitHub or Zenodo DOI 10.5281/zenodo.22119501.

## What could run offline without model calls
Institution votes and experiments/ablation.py compare mechanisms. Check 16 of 24 override and same seed officeholders before full sweeps. (inference)

## Can it be made to work the way the paper describes?
Yes for simulation. Exact historical attribution needs the frozen release and a confidence multiplier specification. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not inspect all companion studies, prove every slider mapping or reconcile all figure exports. PDF reader flagged embedded font mismatch, cited passages readable.

## Earlier project work used

Round 2 reading note GOV-372. Reading note line 64 and the Round 2 synthesis line 154 limit Appendix A coverage. The PDF p.12 points to a file that is present locally at docs/ODD_PROTOCOL.md:1–16. Use this model description before seeking additional documentation. Its presence does not establish frozen-version parity.

The checks-on-power B comparison line 19 and memory B comparison line 168 support testing the override boundary. At 24 seats, institutions/republican.py:234–236 with config/institutions.py:53 requires 17 votes where exactly two thirds is 16 (inference). Keep gap 372-4.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-372.md`. [Unit source lines](../work/earlier-sources.md#p-gov-372) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2324–2349 · D2 — 27,43,154 · D5 — 51 · D7 — 5,11,15,17,21,23,65,79,81 · D9 — 52 · D10 — 11,63,77,85,102 · D11 — 18,67,80,85,88,128 · D12 — 19,75,77 · D13 — 21,28,40,50,52,57 · D15 — 74,147 · D16 — 168 · D17 — 33,86 · D48 — 18,44,55,155,177,180,301,345,354,356,430 · D49 — 145–147,162,176,232

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
