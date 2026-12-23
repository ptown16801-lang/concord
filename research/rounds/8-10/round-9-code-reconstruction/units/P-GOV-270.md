# P-GOV-270: Mandrake: Multiagent Systems as a Basis for Programming Fault-Tolerant Decentralized Applications

> [Study index](../../README.md) · [270 sources](../../README.md#p-gov-270) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-270 — [source record](../../README.md#p-gov-270) (historical locator `Mandrake_Multiagent_Systems_as_a_Basis_for_Programming_Fault-Tolerant_Decentralized_Applications.pdf`). Code: [code record](../../README.md#p-gov-270) (historical locator `mandrake`) (REGISTER-FILES.csv revision `be4f425ae75f`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

## What the paper says the code does
Page 4 defines binding constraints. Pages 18–23 measure recovery from packet loss for 1,000 complaints with a 30-second timeout and completion rate. T denotes scenarios/treatment/treatment_experiment.py.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 270-1 | Partial input check | All inputs known p.4 | mandrake/store.py:184–201 TODO, return True on first hit and exit(1) on miss | stub or unfinished | cannot tell (inference) | Check each input across compatible ancestors, return false on any miss. | high |
| 270-2 | Incomplete output | Fresh outputs p.4 | mandrake/store.py:171–178,209 checks freshness alone | bug | oversight (inference) | Require all declared outputs present before direct emission. | medium |
| 270-3 | Nil exclusion | Known nil blocks p.4 | mandrake/schema.py:41 checks context while mandrake/store.py:224 only passes batch parameters to disabled_by | bug | oversight (inference) | Check historical bindings and both directions of batch conflict. | medium |
| 270-4 | Context miss | Enactment matching p.4 | mandrake/store.py:150 reads c.bindings[p] before membership test | bug | oversight (inference) | Check membership first. | high |
| 270-5 | Baseline timeout | More than a second without progress p.19 | scenarios/treatment/treatment_experiment.py:117–122,148–154 compares adjacent polls 0.1 seconds apart | bug | oversight (inference) | Track monotonic last completion and enforce >1 second. | high |
| 270-6 | Lost results | Trial measures p.18 | scenarios/treatment/treatment_experiment.py:112 pops counters without defaults, scenarios/treatment/treatment_experiment.py:221–228 catches all and only reads while process lives | bug | oversight (inference) | Guard optional counters, catch queue.Empty only and drain final result or record failure. | high |
| 270-7 | Duration source | Rate Fig.5 p.23 | scenarios/treatment/treatment_experiment.py:109–113 emits stats and scenarios/treatment/treatment_experiment.py:238–239 expects duration | undocumented step | cannot tell (inference) | Confirm Spearmint clock boundary or export elapsed time explicitly. | medium |
| 270-8 | Stale test | Local history p.4 | tests/test_history.py:6 imports absent mandrake.history | version or dependency problem | cannot tell (inference) | Port fixtures and assertions to current store interface. | high |

Separate example outside the treatment experiment. scenarios/contracting/government.py:40–69 defines and assigns a bidding callback. The only decision_handler reference in mandrake/adapter.py:109 initializes the field. The example therefore needs an explicit invocation on the relevant event or registration through a supported handler (inference). This is not evidence of a defect in the paper’s treatment scenario.

## What running it would need
Python 3 minor unknown. setup.cfg:15–28 lists TatSu, aiocron, pyyaml, ijson, aiorun, uvloop, agentspeak, fastcore, colorama plus protocheck and spearmint from gitlab.com/masr. pyproject.toml needs setuptools and wheel. T:4–15 adds fire and pandas, tests need pytest (PyPI). Local treatment.bspl and configuration.py. No model, calls or keys.

## What could run offline without model calls
Isolated store validation against fabricated bindings, then recovery statistics. Full study needs local interprocess transport and separate approval. (inference)

## Can it be made to work the way the paper describes?
Yes for protocol and trial logic if dependency revisions are recovered. Timing comparisons also need matched host conditions. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not check external packages, all alternate protocols, or prove direct-validation defects reachable through every high-level sender.

## Earlier project work used

Round 5 reading note GOV-270. Reading note C13 distinguishes scheduled reminders from receipt and C60 concerns termination. FX-21 corrects the interpretation of an exact one-second tick. The paper p.13 allows frequency schedules. scenarios/treatment/treatment_experiment.py:79–105 configures one second. mandrake/scheduler.py:55–79 sleeps and then awaits policy and send work.

For timing comparisons capture actual send and completion times in addition to configured sleeps (inference). The baseline poll issue in 270-5 concerns a separate path. FX-20 concerns the contracting example and leaves the treatment count unchanged.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/round-5-library-reading/run/notes/GOV-270.md`. [Unit source lines](../work/earlier-sources.md#p-gov-270) cover the matching facets and corrections. Source key for the indexed passages below.

D17 — 41,59 · D48 — 11,46,54,99,311,362,393,418 · D49 — 75–76,160,183

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
