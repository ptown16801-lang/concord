"""Synthetic walk-through: proposal -> policy check -> trusted grant check.

Nothing here executes an operation, touches records or reads credentials. A policy
allow is only one input; the trusted local grant check is separate and can still block.
Run: PYTHONPATH=src python -B examples/agt_python.py
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from concord.governance.agt_policy import policy_allows

POLICY = (Path(__file__).resolve().parents[1] / "policies/test/admission.yaml").read_text(encoding="utf-8")

NOW = 1_000


@dataclass(frozen=True)
class Grant:
    """A trusted, host-held grant. Agents never supply one."""

    actor_id: str
    domain: str
    action: str
    resource: str
    purpose: str
    expires_at: int


def grant_covers(grant: Grant | None, actor_id: str, domain: str, request: dict, now: int) -> bool:
    return (
        grant is not None
        and grant.actor_id == actor_id
        and grant.domain == domain
        and grant.action == request["action"]
        and grant.resource == request["resource"]
        and grant.purpose == request["purpose"]
        and now < grant.expires_at
    )


def host_decision(actor_id: str, domain: str, proposal: dict, grant: Grant | None, now: int = NOW) -> str:
    """Return a label only. There is no execution step."""
    if type(proposal) is not dict:
        return "blocked: policy"
    # The policy accepts only three immutable strings. Keep both checks on this copy.
    request = proposal.copy()
    if not policy_allows(POLICY, actor_id, request):
        return "blocked: policy"
    if not grant_covers(grant, actor_id, domain, request, now):
        return "blocked: no valid trusted grant (policy allow withheld)"
    return "eligible for admission (not executed, not committed)"


def main() -> None:
    proposal = {"action": "sample.read", "resource": "sample/one", "purpose": "test"}
    good = Grant("agent-1", "synthetic", "sample.read", "sample/one", "test", NOW + 60)
    cases = {
        "valid grant": good,
        "missing grant": None,
        "expired grant": Grant("agent-1", "synthetic", "sample.read", "sample/one", "test", NOW),
        "other actor": Grant("agent-2", "synthetic", "sample.read", "sample/one", "test", NOW + 60),
        "other domain": Grant("agent-1", "other", "sample.read", "sample/one", "test", NOW + 60),
    }
    for label, grant in cases.items():
        print(f"{label:14} -> {host_decision('agent-1', 'synthetic', proposal, grant)}")
    write = {"action": "sample.write", "resource": "sample/one", "purpose": "test"}
    print(f"{'denied write':14} -> {host_decision('agent-1', 'synthetic', write, good)}")


if __name__ == "__main__":
    main()
