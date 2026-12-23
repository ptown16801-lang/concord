# P-GOV-349 · Batch 3

> [Study index](../../README.md) · [349 sources](../../README.md#p-gov-349) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

| ID | Class | Paper value | Original | Patched | Decision original | Decision patched | Note |
|---|---|---|---|---|---|---|---|
| T1 | A | creation, modification, removal | Pay 1 → Pay 2 → one active | Pay 1 → Pay 2 → zero active | MISS | MATCH | One law through the monthly dispatcher. Original rejected removal without content. |
| T2 | C | “better protection of the rights of vulnerable individuals” | — | — | NOT TESTED | NOT TESTED | Crime trends and protection. Excluded because this requires real crime series and legal worlds (inference). |

Original — BLOCKED 0, MATCH 0, MISS 1, REDUCED 0, NOT TESTED 1.
Patched — BLOCKED 0, MATCH 1, MISS 0, REDUCED 0, NOT TESTED 1.

Reversing patch 1 leaves the amended law active again. The prompt hunk needed loose context matching. The removal block reversed successfully.

No model answers. Fixed inputs only.

Seed 1. Run `bash batch3.sh` in `work/`. Probe · Original · Patched · Reversals and traces.
