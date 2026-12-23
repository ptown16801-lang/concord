# P-GOV-358 · Batch 1

> [Study index](../../README.md) · [358 sources](../../README.md#p-gov-358) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | any detected segment with severity ≥2, confidence ≥70, weight ≥3.0. Canonical subset for CC and severity ≥4 for SCC | Paper text only | 128/128 flag triples | BLOCKED | MATCH | 64 combinations alone and paired with a negative. All four dimensions equal the requested weight. |
| T2 | C | “governance structure is a stronger driver” below saturation | — | — | NOT TESTED | NOT TESTED | Regime vs model influence. Excluded because this requires government transcripts and original judge (inference). |

Original — 1 BLOCKED, 1 NOT TESTED. Patched — 1 MATCH, 1 NOT TESTED. All other counts zero.

No original function. Patch 4 adds flags. Whole-patch reversal failed on the later file layout. Removing its exact mechanics addition removed flags. See out/grid.json for inputs, flags and equality.

Seed 1 unless specified. No model answers. Fixed inputs only.
