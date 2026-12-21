# Python AGT policy checks for Concord

Implementation candidate under [the Python language decision](../DECISIONS.md#CON-100). This document covers the policy step in the [protected-domain design](SECURITY_DOMAIN_CONTRACT.md). It grants no new authority.

## What an agent does

An agent asks its institution for a specific operation. For example, a House investigator may need a field from a record for an assigned investigation. The request goes to the target institution’s gateway. A mediator or custodian checks its shape and narrows the request to the fields and purpose needed.

The authorization service checks the authenticated identity, current assignment, grant, jurisdiction and compatible policy versions. Microsoft Agent Governance Toolkit (AGT) evaluates a narrower question. Does the policy permit this action on this resource for this purpose? A matching denial overrides a matching permission. Without an explicit match the request fails.

An AGT allow cannot create a grant, appoint an investigator, give anyone a vote or establish that a motion passed. An agent cannot supply its own authority by setting a role, quoting a prior session or obtaining a high trust score. For example, a House assignment gives no access to a [Senate investigator roster](design/SEALED_CENSUS.md). A denial and a missing protected record must look the same to an unauthorized requester. Detailed failure evidence stays within the authorized domain.

Only the domain reader can return permitted fields. Only the domain writer can commit a change. A write is bound to its arguments, expected version and one-use authorization. If approval is durable before a grant expires, the original operation keeps its exact scope. New requests need fresh authority. During an audit outage, approved work waits and later resumes without duplicate effects. See [admission](../DECISIONS.md#CON-045) and [audit availability](../DECISIONS.md#CON-046).

## Deliverable and limits

The Python implementation takes the three policy fields from a synthetic request and runs the actual Microsoft Python engine. The example separates policy from a trusted local grant check. No live registry, real credentials, protected data, tool execution or agent-written storage is part of the example. The phone can propose an action. Its output never supplies authority.

Keep the [JavaScript sandbox](GOVERNANCE_SANDBOX.md) and [signed admission contract](../contracts/ADMISSION_KERNEL.md) intact. The adapter cannot validate an entire signed request, authorize or execute a write, enforce independent process isolation or certify a deployment. A Python replacement for the rest of the sandbox must separately demonstrate those behaviors. Python and JavaScript SDK version identifiers are distinct. Never present a Python 4.1.0 runtime as a compatible 5.0.0 service.

## Acceptance

- Evaluate known positive, negative, no-match and conflicting rules. Require equivalent decisions for both conflict orders.
- Reject malformed or ambiguous input before it could broaden access. A missing grant or mismatched actor, domain, purpose, resource or expiry must block the example even if policy allows.
- Preserve the reference policy and decisions. Test using the installed Python engine and a fresh JavaScript comparison. Report invalid requests separately from requests that reached the engine.
- Preserve the distinction between an agent choosing a proposal, a policy check, authorization, durable admission and a committed result.

## Running the example

Use Python 3.12 or later with the `agt` optional dependencies in [pyproject.toml](../pyproject.toml). The base environment alone skips engine tests. From the repository root run

```sh
PYTHONPATH=src python3 -B -m unittest tests.governance.test_agt_policy -v
PYTHONPATH=src python3 -B examples/agt_python.py
```

The [adapter](../src/concord/governance/agt_policy.py) exposes `policy_allows(policy_text, actor_id, request)`. The host supplies trusted policy text and the authenticated actor ID. Only `action`, `resource` and `purpose` come from the proposal. The [example](../examples/agt_python.py) uses the [same synthetic policy](../policies/test/admission.yaml) as JavaScript. Only the matching read with a current grant reaches eligibility. The host blocks the write, missing grant, expired grant and mismatched grants. Nothing is committed.

The adapter limits policy text to 65,536 UTF-8 bytes and 1–100 unique rules. It rejects duplicate keys, aliases, explicit tags and multiple documents. Plain JSON numbers, booleans and null are invalid names. Quote those values to express literal strings. Each validated rule becomes three equality checks joined by AND. The Python engine uses deny overrides. Only an affirmative result naming an applicable allow rule passes. Missing dependencies or evaluation errors block the request.

## Comparison on 2026-12-21

The Python adapter using AGT core 4.1.0 agreed with JavaScript SDK 5.0.0 on all 702 decisions in the 33 applicable synthetic scenarios from the December comparison. Python completed 366 engine evaluations, allowing 21 and denying 345. Validation rejected the other 336 requests before evaluation. The comparison used the JavaScript SDK directly and checked the saved decisions. It did not exercise the full signed admission path. The historical input set is separate from the [repository tests](../tests/governance/test_agt_policy.py). [Test coverage by contract](../tests/PORT_MAP.csv) records the remaining gaps.

See [S26 proposals and Python policy checks](AGT_S26_RESULTS.md) for the synthetic phone trial and its limits.
