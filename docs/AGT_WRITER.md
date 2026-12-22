# Python single-domain writer candidate

Decision impact: No decision change

This is an isolated, synthetic implementation candidate, not an application
entry point or a replacement for the JavaScript sandbox. It extends the
[Python policy adapter](AGT_PYTHON.md) below the still-unimplemented signed-policy
and living-identity boundaries. No production authority, release or independent
acceptance is claimed.

## Run

Use Python 3.12+ and the existing `agt` optional dependencies in
[pyproject.toml](../pyproject.toml). No Node process, JavaScript interpreter,
package installation or network service is part of these commands:

```sh
PYTHONPATH=src:. python3 -B -m unittest discover -s tests -t .
PYTHONPATH=src:. python3 -B -m unittest tests.governance.test_agt_policy tests.governance.test_agt_writer -v
PYTHONPATH=src:. python3 -B examples/agt_recovery.py
```

To test storage without any optional packages:

```sh
PYTHONPATH=src:. python3 -S -B -m unittest tests.governance.test_agt_writer.StorageTests -v
```

The base Python job runs the storage and missing-engine tests. It skips tests
that require optional packages. Without AGT the writer remains importable and
denies new admissions.

The [dedicated AGT job](../.github/workflows/test.yml) requires the engine,
a nonempty policy suite and writer integration tests. Any skip or failure
fails the job. It also checks a permitted read, runs the host grant example
and runs the recovery demo. The demo removes its disposable databases on exit.

For a Node-independent rerun, set `PATH=/nonexistent` and use an absolute path
to the Python interpreter for the focused tests and demo. Child processes use
`sys.executable`, not a command discovered through `PATH`.

## Trusted host interface

[DomainWriter](../src/concord/governance/agt_writer.py) supports only
`sample.write`, with arguments exactly `{"value": "<text>"}`. The closed request
also contains `operation_id`, `authorization_id`, `resource`, `purpose` and
`expected_version`. Values are bounded UTF-8 text; versions are nonnegative
integers, not booleans or floats. Unknown fields are rejected.

The host supplies the authenticated actor separately, plus the domain, audience,
collector and `SyntheticAuthority`. Agents receive none of these objects or
database connections. `SyntheticAuthority.issue` records a host-held, expiring
assignment for one exact envelope and a source-evidence identifier. It is not an
identity verifier or a deployable capability issuer. No agent-supplied allow,
role, policy or grant object is accepted. The host serializes authority changes
with admission in this synthetic process; no distributed revocation ordering is
claimed.

Admission calls the unchanged real Microsoft Python AGT adapter. The
[existing policy](../policies/test/admission.yaml) still denies writes. A
[separate positive fixture](../tests/governance/fixtures/agt_writer_allow.yaml)
permits only the synthetic write used by the tests and demo. Policy allowance
without an exact current grant still denies.

`admit(actor, request)` returns only `approved` or `denied`, never a receipt.
An exact retry preserves the first approval and does not redeem twice; changed
operation content or reused one-use authority denies. Fresh submissions require
current authority. `resume(operation_id)` and `recover()` are host-only recovery
APIs, returning internal status, not protected results. Previously approved
scope completes after later revocation or expiry without reevaluating current
policy. `result(actor, operation_id)` separately requires a current host-held
result-access assignment for the original actor. Revoking that permission hides
the receipt but does not reverse the effect. This is not a general reader.

## Durable protocol

1. One `BEGIN IMMEDIATE` transaction checks the existing record/version, records
   the immutable envelope and complete synthetic authority/policy evidence,
   redeems the unique authorization ID, reserves the resource/version and writes
   the approval audit event. Failure rolls all of these back. Authority and policy
   are checked again before the transaction commits, including after lock waiting.
2. Pending work is durable, not a database lock held during an outage. The
   independent SQLite collector first reconciles the exact approval event.
   Missing availability or conflicting evidence pauses work without releasing
   its hold.
3. A collector `BEGIN IMMEDIATE` guard checks the **prospective committed receipt**
   before the effect and holds its write lock through the local commit. Another
   process cannot insert conflicting evidence in that interval.
4. The domain transaction applies one exact value and next version, inserts the
   immutable outcome and committed audit/outbox event, and releases only the
   matching reservation. No mutable status field authorizes release. Status is
   derived from the immutable outcome.
5. Only after the domain commit does the collector receive the committed receipt.
   A process can die in this gap. Recovery replays the durable outbox to exactly
   the same collector key/body without repeating the effect. It reconciles
   already-committed operations even if the record has since advanced again.

All binding and evidence tables use `WITHOUT ROWID`, so `rowid`, `_rowid_` and
`oid` are not alternate mutation paths. `BEFORE INSERT` conflict guards protect
primary and secondary unique bindings from `REPLACE` with recursive triggers
both off and on. Update/delete triggers reject immutable-row changes. A
connection-local function grants permission for one **exact row statement**,
not a global unlock. Release additionally requires the matching outcome,
receipt binding and resulting record version. Ordinary outside connections
have no such function and fail closed.

Keep database files private to the trusted host. These protections address
ordinary SQL DML through outside connections, **not** a database administrator
who can drop triggers, register a forged authorization function, replace files
or modify the Python process. SQLite hashes here identify bytes; they are not
signatures or a tamper-evident chain against an administrator.

## Producer evidence and five-gate grade

The [new regression suite](../tests/governance/test_agt_writer.py) separates
storage-only fixtures from actual engine-backed admissions. Storage-only
evidence is explicitly labelled and never presented as a policy decision.

Local producer checks on Python 3.12.3, SQLite 3.45.1, AGT core 4.1.0 and
PyYAML 6.0.4 passed:

- Full Python discovery: **310 tests**, including all **20 existing policy
  tests** and **21 new writer tests**.
- Focused policy/writer rerun with `PATH=/nonexistent`: **41 tests**.
- Storage-only rerun with `-S` and `PATH=/nonexistent`: **13 tests**.
- Standalone demo, including its Python child processes, with
  `PATH=/nonexistent`: passed.
- Skips: **zero** in these runs. Repository-only `npm run check` also passed;
  that command checks JavaScript syntax and is not a deliverable dependency.

| Gate | Producer result | Main test evidence |
| --- | --- | --- |
| Prevent removal | Pass | `test_prevent_removal_and_substitution_both_recursive_settings` |
| Prevent substitution | Pass | Same test: resource, operation, version, binding, unique-key replacement and all three physical aliases |
| Reject competing approval | Pass | `test_independent_process_competition_has_one_approval`, two processes synchronized before admission |
| Retain after rollback/restart | Pass | `test_failure_after_release_rolls_back_across_reopen`, plus real process death after effect and release |
| Release once on matching commit | Pass | `test_second_binding_cannot_replace_or_release_first` and repeated recovery/receipt comparisons |

These are builder observations, **not self-approval**. The earlier JavaScript
2/5 baseline is historical evidence, not a Python before-run. Negative controls
here include the unchanged denying policy, missing authority under an allowing
policy, expired/revoked/substituted requests, collector conflicts, and forced
rollback after release. Each failure injection asserts its checkpoint was
reached. Real engine-backed scope is also crashed at all three effect/release/
post-commit boundaries before fresh-process recovery.

The suite additionally checks exact approval evidence, audit immutability,
collector locking in a separate process, conflicting approval/outcome receipts,
replacement collector reconciliation, one-use redemption, unavailable optional
dependencies and separate result disclosure. [PORT_MAP.csv](../tests/PORT_MAP.csv)
retains earlier mappings and labels this work's partial and unported contracts.

## Tested boundary and remaining gaps

The tested effect is entirely inside one local SQLite database, using full
synchronous durability and normal rollback journaling. The collector is a second
local SQLite database. This is **not a two-database atomic commit**: a durable
domain outcome can temporarily lack a delivered collector receipt. Recovery
requires intact authoritative records and a compatible available collector.
It never edits conflicting evidence or invents an old success receipt. Collector
replacement in the demo is an explicit trusted test-host action.

Process death is tested; power loss, hostile filesystem changes, permanent data
loss, remote collector failure semantics and external nontransactional effects
are not. No bounded engine deadline, signed-policy lifecycle, cross-language
canonical equivalence, policy anti-rollback, real session authentication, living
identity registry, cross-domain start ordering, Linux service isolation or
production deployment is implemented. Synthetic result-access grants are not
production disclosure authority. The independent review, hosted engine checks,
signed policy and living-session work remain separate prerequisites for any
future upstream production integration. Existing sandbox and decision contracts
remain unchanged.
