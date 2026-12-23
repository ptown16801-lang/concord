"""Disposable Python-only writer demonstration, not a production authority.

Run from the checkout: PYTHONPATH=src:. python3 -B examples/agt_recovery.py
The real optional AGT engine is required; absence is an error, not a skip.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

from concord.governance.agt_writer import DomainWriter, SQLiteCollector, SyntheticAuthority


ROOT = Path(__file__).resolve().parents[1]
ALLOW = (ROOT / "tests/governance/fixtures/agt_writer_allow.yaml").read_text(encoding="utf-8")
DENY = (ROOT / "policies/test/admission.yaml").read_text(encoding="utf-8")
DOMAIN, AUDIENCE, ACTOR = "synthetic", "sample-writer", "agent-1"


def proposal(op="first", *, version=0):
    return {
        "operation_id": op, "authorization_id": "grant-" + op,
        "action": "sample.write", "resource": "sample/one", "purpose": "test",
        "arguments": {"value": "after-" + op}, "expected_version": version,
    }


def authority_for(request, *, policy=ALLOW):
    authority = SyntheticAuthority(DOMAIN, AUDIENCE, policy, clock=lambda: 1000)
    authority.issue(ACTOR, request, expires_at=1100, evidence_id="synthetic-host-assignment")
    return authority


def open_domain(directory, authority=None, checkpoint=None):
    collector = SQLiteCollector(Path(directory) / "collector.sqlite", DOMAIN, AUDIENCE)
    writer = DomainWriter(Path(directory) / "domain.sqlite", domain=DOMAIN, audience=AUDIENCE,
                          collector=collector, authority=authority, checkpoint=checkpoint)
    return writer, collector


def launch(directory, mode, operation_id):
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src") + os.pathsep + str(ROOT)}
    return subprocess.Popen(
        [sys.executable, "-B", str(Path(__file__).resolve()), mode, str(directory), operation_id],
        cwd=ROOT, env=env, text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def worker(mode, directory, op):
    request = proposal(op, version=1)
    authority = authority_for(request) if mode == "compete" else None
    def checkpoint(phase):
        if mode == "crash" and phase == "after_domain_commit":
            print("REACHED after_domain_commit", flush=True)
            os._exit(73)
    writer, collector = open_domain(directory, authority, checkpoint)
    try:
        if mode == "compete":
            print("READY", flush=True)
            assert sys.stdin.readline().strip() == "go"
            print(json.dumps(writer.admit(ACTOR, request)))
        elif mode == "crash":
            writer.resume(op)
            raise AssertionError("lost-reply fault was not reached")
        elif mode == "recover":
            print(json.dumps(writer.recover()))
        else:
            raise AssertionError("unknown worker")
    finally:
        writer.close()
        collector.close()


def main():
    with tempfile.TemporaryDirectory(prefix="concord-writer-") as directory:
        request = proposal()
        authority = authority_for(request)
        writer, collector = open_domain(directory, authority)
        try:
            writer.seed("sample/one", "before")
            authority.policy = DENY
            assert writer.admit(ACTOR, request) == {"status": "denied"}
            authority.policy = ALLOW
            assert writer.admit(ACTOR, proposal("missing")) == {"status": "denied"}
            print("negative controls: existing write-denial policy and missing grant denied")
            changed = {**request, "arguments": {"value": "substitution"}}
            assert writer.admit(ACTOR, changed) == {"status": "denied"}
            assert writer.admit("other-actor", request) == {"status": "denied"}
            assert writer.admit(ACTOR, request) == {"status": "approved"}
            assert writer.admit(ACTOR, {**request, "operation_id": "replay"}) == {"status": "denied"}
            collector.available = False
            assert writer.resume("first")["reason"] == "COLLECTOR_UNAVAILABLE"
            assert writer.record("sample/one")["version"] == 0
            authority.revoke(request["authorization_id"])
            assert writer.admit(ACTOR, request) == {"status": "denied"}
            collector.available = True
            collector.collect("first", "committed", '{"conflict":true}')
            assert writer.resume("first")["reason"] == "AUDIT_CONFLICT"
            collector.close()
            collector = SQLiteCollector(Path(directory) / "repaired-collector.sqlite", DOMAIN, AUDIENCE)
            writer.collector = collector
            reached = []
            def fail(phase):
                if phase == "after_release":
                    reached.append(phase)
                    raise sqlite3.IntegrityError("injected post-release rollback")
            writer.checkpoint = fail
            assert writer.resume("first")["status"] == "waiting"
            assert reached == ["after_release"]
            assert writer.record("sample/one")["version"] == 0
            writer.close()
            collector.close()
            # A replacement collector reconciles the original durable approval.
            # No damaged evidence is removed and no current grant is needed.
            writer, collector = open_domain(directory, authority)
            collector.close()
            collector = SQLiteCollector(Path(directory) / "repaired-collector.sqlite", DOMAIN, AUDIENCE)
            writer.collector = collector
            assert writer.resume("first") == {"status": "committed"}
            assert writer.resume("first") == {"status": "committed"}
            assert writer.record("sample/one") == {"version": 1, "value": "after-first"}
            assert writer.result(ACTOR, "first") == {"status": "denied"}
            print("happy path: exact scope recovered once after revocation, outage, conflict and rollback/reopen")
            print("substitution and one-use replay denied; result disclosure remains separately denied")
        finally:
            writer.close()
            collector.close()

        # Use a new collector file for the independent-process part while retaining
        # the earlier damaged and repaired collector evidence untouched.
        with tempfile.TemporaryDirectory(prefix="concord-writer-race-") as race_directory:
            writer, collector = open_domain(race_directory)
            try:
                writer.seed("sample/one", "race-before")
                bootstrap = proposal("bootstrap")
                writer.authority = authority_for(bootstrap)
                assert writer.admit(ACTOR, bootstrap)["status"] == "approved"
                assert writer.resume("bootstrap")["status"] == "committed"
                children = [launch(race_directory, "compete", name) for name in ("left", "right")]
                try:
                    for process in children:
                        assert process.stdout.readline().strip() == "READY"
                    for process in children:
                        process.stdin.write("go\n")
                        process.stdin.flush()
                    outputs = [process.communicate(timeout=20) for process in children]
                finally:
                    for process in children:
                        if process.poll() is None:
                            process.kill()
                            process.wait()
                decisions = []
                for process, (out, error) in zip(children, outputs):
                    assert process.returncode == 0, error
                    decisions.append(json.loads(out)["status"])
                assert sorted(decisions) == ["approved", "denied"]
                winner = ("left", "right")[decisions.index("approved")]
                process = launch(race_directory, "crash", winner)
                out, error = process.communicate(timeout=20)
                assert process.returncode == 73 and out.strip() == "REACHED after_domain_commit", (out, error)
                assert writer.record("sample/one")["version"] == 2
                assert collector.db.execute(
                    "SELECT count(*) FROM receipts WHERE operation_id=? AND phase='committed'", (winner,)
                ).fetchone()[0] == 0
                process = launch(race_directory, "recover", winner)
                out, error = process.communicate(timeout=20)
                assert process.returncode == 0, error
                assert json.loads(out)[winner] == {"status": "committed"}
                assert writer.record("sample/one") == {"version": 2, "value": "after-" + winner}
                assert collector.db.execute(
                    "SELECT count(*) FROM receipts WHERE operation_id=? AND phase='committed'", (winner,)
                ).fetchone()[0] == 1
                print("process race: one approval; lost reply after actual commit recovered to one effect and one receipt")
            finally:
                writer.close()
                collector.close()
    print("PASS: synthetic Python-only demo; disposable databases removed")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        worker(*sys.argv[1:])
    else:
        main()
