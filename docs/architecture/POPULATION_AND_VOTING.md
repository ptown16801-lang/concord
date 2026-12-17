# Population and voting

The founding number of governance identities is not fixed; the owner will set it before launch ([CON-097](../../DECISIONS.md#CON-097), November 14, 2026). The ceiling is 300 living governance identities. Population is distinct from simultaneous execution. Ballot accounting distinguishes B, U and D and cannot pass when D is zero. C3 Senate conviction requires clear and convincing evidence for every required element, including intent; C4 keeps its separate preponderance standard.

## Later source corrections and register status

This summary follows two later project records:

- **Founding-count recovery — September 30, 2026:** the retained project decision file and architecture register preserve forty as the inherited founding baseline. The recovery corrects the earlier claim that forty was merely a new choice awaiting adoption, while retaining the narrower uncertainty about the exact original numeric-approval provenance.
- **C3 proof-standard correction — decision September 30, delivered October 1, 2026:** the recorded correction applies clear and convincing evidence to every required C3 Senate-conviction element, including intent. C4 keeps its separate preponderance standard. The same correction is present in local decision-reconciliation commit `c2d1c2fb403d18fd4beb3f3d446c5b0e64628ca6`; its presence locally does not establish public integration.

The [historical default decision record at 4b6e41fd](https://github.com/ptown16801-lang/concord/blob/4b6e41fd8d211746a81e870955e34475e66d02a3/DECISIONS.md) had not reconciled those records: CON-007 left the founding-count question unresolved, CON-082 retained the C3 burden conflict, and CON-020 retained the older C3 preponderance wording. In this revision, [CON-007](../../DECISION-LEDGER.md#CON-007) preserves the inherited forty-founder baseline while keeping its original numeric-approval provenance qualified; [CON-016](../../DECISIONS.md#CON-016), [CON-020](../../DECISIONS.md#CON-020) and [CON-082](../../DECISIONS.md#CON-082) record the later C3 resolution. These entries reconcile the documented source corrections; they do not establish runtime implementation or a new founding-count choice. On November 14, 2026, [CON-097](../../DECISIONS.md#CON-097) superseded CON-007: forty is no longer the baseline.

Implementation is separately tracked in the [project status](../PROJECT_STATUS.md). The accepted requirements do not establish that the current population or eligibility candidate supplies all protected-census and authenticated-authority adapters.
