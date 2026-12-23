# P-GOV-372 offline results

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 372](../../../README.md#p-gov-372) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

See check.py and runs/check.log for tested paths. Fixtures are synthetic where model answers or study inputs are required. No live models or replication. Scope limited to the paths listed.

| id | status | evidence |
|---|---|---|
| 372-1 | fixed | Retrieved v1.0.2 from the named release. Six core files match byte for byte and 16 passage counts match the original (runs/cli3). |
| 372-2 | fixed | Deterministic first member and modal presidency for listed draws (inference). Executive selected with no RNG and both simulations run. Other stochastic activity remains |
| 372-3 | fixed | At .85 confidence changes a no to yes. Half remaining slack is a reconstruction (inference) |
| 372-4 | blocked | Restored 0.67 and released strict threshold. Exact two thirds is a different convention. Sixteen of 24 now fails and seventeen passes. Earlier patch withdrawn from ORDER.txt. |
| 372-5 | not a defect | experiments/ablation.py:53 replaces parameters before construction, valid for static comparison (inference). Does not demonstrate live intervention |
| 372-6 | fixed | Empty committee refers a covered bill. Check — check.py:27. |
| 372-7 | not a defect | streamlit_app/configs.py:77 documents discrete UI, no numerical mismatch established (inference) |
| 372-8 | not a defect | Withdrawn round 9 change. Restored original 0.67 test with original convention. The conflict came from our threshold change. Earlier patch withdrawn from ORDER.txt. |

| 372-9 | fixed | Unconditional fixed initial offices changed two seed-42 fixtures. FIXED_OFFICES now opts in, retaining released draws by default. check.py:21–23 forces the option on. Removing the option breaks construction. The earlier suite changed both options together. |
| 372-10 | fixed | Applying the inferred confidence boost unconditionally broke the fragmented rescue ordering at 0.5 and 0.8 in combination with fixed offices. STRONGER_WHIP is independently selectable. Default grid passes, variant failure retained. check.py:17–19 forces the option on. The suite failure with both changes does not isolate this one. |
| 372-11 | not a defect | Withdrawn round 9 change. Restored published seed-42 fixture and notes. Fourteen to fifteen was a consequence of our alternative rule. Earlier patch withdrawn from ORDER.txt. |

## Reduced run (historical)

`timeout 420 bash second.sh` runs experiments.multiseed_comparison on the archived release, original, patched and both experimental switches together. No stubs. Each directory under runs contains results_long.csv, summary.csv and hypothesis_tests.csv. Baseline and fragmented with two seeds and four institutions yielded 16 cells. Passage changed in one cell with the default correction and six with both switches. SciPy warns about nearly identical samples, so no significance inference. First pass ran two single models.

`timeout 240 bash suite.sh TREE` ran all 12 test modules in the paper 1 release. See runs/suite-*.txt and runs/final-suite. Frozen and original 80/80 each. Initial patched 77/80, then 79/80, then 80/80. First short timeout and CLI contention were resolved with longer limits and bounded workers. The newer unrelated paper 2 and 3 suites were excluded. Those suite results include the now-withdrawn change to the expected fixture. The first-pass check.py explicitly selects the alternatives.

## Live-answer run

Not applicable. The institutional comparison used seeded numerical models. Zero prompts, no responder, no live changes or new findings. The second-run outcome stands.

## Correction, 2026-12-18

Historical tests and outcomes below predate restoration of the original threshold and fixture.

Removed from the working tree and order: 372-11, 372-4, 372-8. The earlier run descriptions refer to the prior tree. See patches/not-applied/ and the current rows above.
