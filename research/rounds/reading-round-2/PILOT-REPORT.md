# Round 2 pilot report — phase 1 stop

## Outcome

The requested PT-GOV-337 revalidation succeeded: `PT-GOV-337: PROMOTED`. The VP single-task batch then started, the verify helper returned, and `python3 scripts/batch.py finish` exited 0. It reported `VP: VALID, 2 files ready to promote`, promoted `verify/VP.flags.jsonl` and `verify/VP.md`, recorded `verify/VP.checked.json`, and ended with `VP: PROMOTED`. No phase 2 work was started.

## VP judgement

The VP report found the three Sol pilot outputs generally compliant on the sampled checks. GOV-337 and GOV-343 had recorded full coverage and relevant figure review; GOV-361's selective appendix coverage was disclosed. Sampled claims matched notes and source passages, fact sheets had the required rows and references, and claim citation locations and quote lengths passed the review.

The verifier found two open issues in the Terra copy (`pilot/GOV-337-terra.md`):

- `VP-F01` (high, omission): Terra disclosed extraction truncation and that essential outcome figures were not viewed, so its coverage was incomplete against the VP rubric.
- `VP-F02` (medium, factual): Terra described the inflammatory-message simulation as involving hundreds of agents but did not report that Figure 14 labels it as 100 agents, conflicting with §7.3.

The verifier recorded eight verified claim entries: GOV-337-C56, C57, C70 and C71; GOV-343-C02 and C04; GOV-361-C34 and C47. No claims were quarantined. These are the verifier's findings, not a coordinator quality assessment.

## AgentCity measurement and packing recommendation

GOV-361 has 71,944 `body_words` in the index. At 1.35 tokens per word, the estimate is 97,124.4 tokens, below the 250,000-token reader budget. It therefore did not require a partial-section pilot.

The supplied record does not state a proposed packing size, and the three pilot reader assignments were each single documents; a combined-size threshold was not measured. This remains unestablished by phase 1. (inference) Keep packs small until a batch of multiple same-theme documents measures a comfortable combined size; do not infer a numerical limit from these single-document runs.

## Tasks and files

- PT-GOV-337: revalidated and promoted; `pilot/GOV-337-terra.md` and `pilot/GOV-337-terra.claims.jsonl` (the task had already been run before this resumed step).
- VP: promoted; `verify/VP.md`, `verify/VP.flags.jsonl`, and `verify/VP.checked.json`.
- The Sol pilot materials already present are `notes/GOV-337.md`, `notes/GOV-337.claims.jsonl`, `notes/GOV-343.md`, `notes/GOV-343.claims.jsonl`, `notes/GOV-361.md`, and `notes/GOV-361.claims.jsonl`.

No source documents were read by the coordinator in this resumed step. Pilot reader/helper model and effort records from the manifest are: GOV-337 reader, GPT-6.1 Sol, medium; GOV-343 reader_formal, GPT-6.1 Sol, high; GOV-361 reader, GPT-6.1 Sol, medium; VP verify, GPT-6.1 Sol, high. PT-GOV-337 was the Terra pilot; its configured role is reader_terra, GPT-6.1 Terra, medium.

## Failures and unexpected behavior

An earlier attempt to dispatch VP using the codex_tui tool was rejected because it required approval under an environment with approval policy `never`; it did not run a helper. The resumed attempt used the built-in helper dispatch and completed successfully. The earlier false isolation alarm for PT-GOV-337 was cleared by the owner; the specified revalidation passed. `rg` was unavailable during the initial inspection, so file discovery used `find`. No other script failure occurred in this resumed step.

## Stop

Phase 1 pilot reporting is complete. No phase 2 task was started.
