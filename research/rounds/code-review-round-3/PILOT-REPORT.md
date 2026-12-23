# Round 3 pilot report

The pilot reviewed GovSim and Emergence World in parallel, then verified all 64 comparison and record-keeping rows. All three reports passed the automated checker and were promoted. V-1 confirmed 53 rows, marked two as overstated, and flagged nine material issues. The pilot stopped after verification. The repository reports retain their original findings alongside V-1. The full run and Concord synthesis remain pending owner approval. [Task status](STATUS.csv) · [Verification](verify/V-1.md)

## Tasks and checks

| Task | Evidence reviewed | Elapsed | Checker result |
| --- | --- | --- | --- |
| R-GOV-333 | GovSim, GOV-333, commit `1d11adf047b2`. 18 comparison rows and nine record-keeping rows. | 4m 25s for the first report, plus a retry completed in several seconds | First check failed on two citation ranges. Retry passed. [Report](repos/R-GOV-333.md) |
| R-GOV-366 | Emergence World, GOV-366, GOV-374 and GOV-382, commit `a7aa4bb17cbb`. 28 comparison rows and nine record-keeping rows. | 5m 51s | Passed on the first attempt. [Report](repos/R-GOV-366.md) |
| V-1 | Both repository reports and their cited evidence. | Approximately 7m 35s | Passed on the first attempt. A separate count confirmed that every A and B row appeared exactly once. [Verification](verify/V-1.md) |

Elapsed times are based on helper timestamps. Repository code was read offline and left unexecuted. The prescribed checker ran on the staged reports. Nothing was downloaded, published or committed.

## Material flags

| Report and row | Verdict | Verifier finding |
| --- | --- | --- |
| GovSim A1.13 | Missed | The newcomer figure axis reaches month 15. The caption and survival table give 12, and the analysis helper uses 12 for a run with no collapse. The sources leave the runtime horizon uncertain. |
| GovSim A1.14 | Wrong | The paper defines the threshold for the group's sustainable take. The code uses a per-person share in the prompt. In the baseline example with stock of 100, those values are 50 and 10. |
| GovSim A1.18 | Missed | The initiating agent's model generates every utterance in a group discussion while the code switches speaker identity and retrieves that speaker's memory. |
| Emergence World A08 | Missed | An early diary entry gives an agent's self-report of starting with three credits. The opening ledger and initialization code remain unavailable. |
| Emergence World A23 | Unsupported | The governance guide allows either an administrator or a citizen to implement decisions. The guide leaves the paper's specific assignment of constitutional and population changes to the administrator unverified. |
| Emergence World B4 | Missed | The Gemini trace records a successful rename, links the old and new names and versions, and shows a subsequent action under the new name. Internal ID stability remains unknown. |
| Emergence World B5 | Missed | A Mixed-world trace records a successful relationship update with actor, target, category and rationale. The original citation covers a failed attempt. |
| Emergence World B6 | Missed | The public trace contains the text, mood and location of a personal diary entry, giving readers access to some material subject to in-world sharing rules. |
| Emergence World B8 | Missed | A successful send and a matching recipient inbox entry corroborate one delivery. The original citation covers a failure to resolve the destination. |

The verifier also found two overstated match verdicts. GovSim A1.10 overstates agreement where printed prompt listings are incomplete. Emergence World A02 overstates what common starting capabilities establish about profession-dependent tool access. [Evidence and citations for all flags](verify/V-1.md)

## Problems and evidence limits

- GovSim's first check found a citation ending at line 21 in a 19-line YAML file and a separate 85-line citation that exceeded the 80-line limit. The reader corrected both on retry. [GovSim report](repos/R-GOV-333.md)
- The histories were shallow, including GovSim's PathFinder submodule. GovSim lacks completed run logs and resolved run settings in the checkout, and some printed prompt listings end mid-sentence. Emergence World provides documentation and released data. The backend, orchestration code and schema were unavailable for direct inspection. Large Season 1 traces were sampled and Season 2 archive payloads were skipped. [GovSim coverage](repos/R-GOV-333.md#coverage-log) · [Emergence World coverage](repos/R-GOV-366.md#coverage-log)
- The GOV-366 evaluation rubric is absent where the paper indicates it should appear. The supplied GOV-382 blog has conflicting provenance, no separate citation copy and missing referenced figures. The Emergence World README tree also misstates the path for the founding documents. [Emergence World report](repos/R-GOV-366.md#problems)
- `rg` was unavailable, so the reviews used `grep`, `find` and Git inventory commands. Helpers recovered from mistaken paths, truncated terminal output and early-reader broken pipes using corrected paths and smaller reads. A claim-field lookup was repeated with the correct JSON field. Targeted GOV-374 extracts were readable despite a font warning. A coordinator Git status probe failed because the output folder was unavailable as a Git worktree. File inventory and the two input commit checks succeeded. [GovSim problems](repos/R-GOV-333.md#problems) · [Emergence World problems](repos/R-GOV-366.md#problems) · [Verifier summary](verify/V-1.md#summary)

## Recommended changes before the full run

- (inference) Use the handoff's correction pass to resolve the nine pilot material flags before relying on these reports in synthesis. Revisit the two overstated verdicts at the same time. For a comparison with several independent claims, give each distinct condition its own row or explicit verdict.
- (inference) Ask readers to state whether each finding comes from executable source, documentation, or an observed export. For exports, sample successful and failed outcomes where both are available. Check linked records such as send and inbox entries, and examine what exported records reveal about information described as private in the simulation.
- (inference) Check figure axes, captions, and analysis transformations when run horizons and reported statistics disagree. Check which model generates each utterance when the launcher assigns models by agent.
- (inference) Have readers verify citation bounds before handoff and keep the coordinator checker as the promotion gate. Repeat the one-to-one verifier coverage count because the current V check validates report names and verdict labels without checking coverage. Record shallow history and source-copy gaps at intake.

The pilot ends here.
