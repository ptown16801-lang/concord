# P-GOV-200 · Batch 1

> [Study index](../../README.md) · [200 sources](../../README.md#p-gov-200) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

[Frozen targets](TARGETS.md) · Raw output · Test

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | 2 | 2 × 10 | 2 × 10 | MATCH | MATCH | N=24, W=2. Five agreements gave both +100 and five disagreements gave both −50. |
| T2 | A | empty | 13 first appearances empty | 13 first appearances empty | MATCH | MATCH | Both histories empty. Exclude the current partner already logged. |
| T3 | A | 10,000 per model except 5,000 for Llama-3-70B-Instruct | 5,000 each | 5,000 / 10,000 / 10,000 / 10,000 | MISS | MATCH | Llama 3, Llama 3.1, Claude 3.5, Llama 2. Dry calls return null. |
| T4 | C | P = .068, .116, .757, .849 | — | — | NOT TESTED | NOT TESTED | Collective amplification and individual bias tests. Excluded because this requires model-specific samples and 40 consensus runs (inference). |

Original — 2 MATCH, 1 MISS, 1 NOT TESTED. Patched — 3 MATCH, 1 NOT TESTED. All other counts zero.

Fixed QQ, QM alternating. Reversing patch 1 restored 5,000 each.

Seed 1 unless specified. No model answers. Fixed inputs only.
