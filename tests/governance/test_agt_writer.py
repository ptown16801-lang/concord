"""SQLite storage tests and optional AGT integration, required in the AGT job.

StorageTests seed the storage layer with labelled storage-only evidence. They do
not assert policy approval and can run without optional dependencies.
"""

import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from concord.governance import agt_policy
from concord.governance.agt_writer import (
    DomainWriter, Refused, SQLiteCollector, SyntheticAuthority, _envelope,
)


ROOT = Path(__file__).resolve().parents[2]
ALLOW = (Path(__file__).parent / "fixtures/agt_writer_allow.yaml").read_text(encoding="utf-8")
DENY = (ROOT / "policies/test/admission.yaml").read_text(encoding="utf-8")
DOMAIN, AUDIENCE, ACTOR = "synthetic", "sample-writer", "agent-1"


def request(op="op-1", authorization="grant-1", version=0):
    return {
        "operation_id": op, "authorization_id": authorization,
        "action": "sample.write", "resource": "sample/one", "purpose": "test",
        "arguments": {"value": "after"}, "expected_version": version,
    }


def open_writer(directory, *, authority=None, checkpoint=None, collector_name="collector.sqlite"):
    collector = SQLiteCollector(Path(directory) / collector_name, DOMAIN, AUDIENCE)
    writer = DomainWriter(Path(directory) / "domain.sqlite", domain=DOMAIN, audience=AUDIENCE,
                          collector=collector, authority=authority, checkpoint=checkpoint)
    return writer, collector


def child(directory, mode, *args):
    return subprocess.run(
        [sys.executable, "-B", "-m", "tests.governance.test_agt_writer", mode, str(directory), *args],
        cwd=ROOT, env={**os.environ, "PYTHONPATH": str(ROOT / "src") + os.pathsep + str(ROOT)},
        text=True, capture_output=True, timeout=20,
    )


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.writer, self.collector = open_writer(self.temp.name)
        self.addCleanup(lambda: self.collector.close())
        self.addCleanup(lambda: self.writer.close())
        self.writer.seed("sample/one", "before")
        self.req = request()
        self.approve(self.req)

    def approve(self, req):
        self.writer._store.approve(
            _envelope(ACTOR, DOMAIN, AUDIENCE, req),
            {"kind": "storage-only-fixture", "authority": "not-a-policy-decision"},
            lambda phase: None,
        )

    def reopen(self):
        self.writer.close()
        self.collector.close()
        self.writer, self.collector = open_writer(self.temp.name)

    def snapshot(self):
        return {table: self.writer._store.db.execute(f"SELECT * FROM {table} ORDER BY 1").fetchall()
                for table in ("operations", "reservations", "records", "outcomes", "audit")}

    def assert_pending(self):
        self.assertEqual(self.writer.record("sample/one"), {"version": 0, "value": "before"})
        self.assertEqual(self.writer._store.db.execute("SELECT * FROM reservations").fetchall(),
                         [("sample/one", "op-1", 0, self.writer._store.operation("op-1")[4])])
        self.assertEqual(self.writer._store.db.execute(
            "SELECT * FROM outcomes WHERE operation_id='op-1'").fetchall(), [])

    def assert_competitor_denied(self):
        with self.assertRaisesRegex(Refused, "RESOURCE_RESERVED"):
            self.approve(request("competing-op", "competing-grant"))

    def assert_once(self):
        self.assertEqual(self.writer.resume("op-1"), {"status": "committed"})
        self.assertEqual(self.writer.resume("op-1"), {"status": "committed"})
        self.assertEqual(self.writer.record("sample/one"), {"version": 1, "value": "after"})
        db = self.writer._store.db
        self.assertEqual(db.execute("SELECT count(*) FROM reservations").fetchone()[0], 0)
        self.assertEqual(db.execute("SELECT count(*) FROM outcomes").fetchone()[0], 1)
        self.assertEqual(db.execute("SELECT phase FROM audit ORDER BY phase").fetchall(), [("approved",), ("committed",)])
        local = db.execute("SELECT receipt FROM outcomes").fetchone()[0]
        remote = self.collector.db.execute("SELECT body FROM receipts WHERE phase='committed'").fetchall()
        self.assertEqual(remote, [(local,)])
        return local

    def test_prevent_removal_and_substitution_both_recursive_settings(self):
        before = self.snapshot()
        for recursive in (0, 1):
            with sqlite3.connect(Path(self.temp.name) / "domain.sqlite", isolation_level=None) as outside:
                outside.execute(f"PRAGMA recursive_triggers={recursive}")
                attacks = [
                    "DELETE FROM reservations",
                    "UPDATE reservations SET resource='sample/two'",
                    "UPDATE reservations SET operation_id='other'",
                    "UPDATE reservations SET version=99",
                    "UPDATE reservations SET binding='changed'",
                    "UPDATE operations SET status='committed'",
                    "UPDATE operations SET envelope='changed'",
                    "DELETE FROM operations",
                    "DELETE FROM audit",
                    "INSERT OR REPLACE INTO reservations SELECT 'sample/two',operation_id,version,binding FROM reservations",
                    "INSERT OR REPLACE INTO reservations SELECT resource,'other',version,binding FROM reservations",
                    "INSERT OR REPLACE INTO operations SELECT * FROM operations",
                    "INSERT OR REPLACE INTO audit SELECT * FROM audit",
                    "UPDATE records SET version=1,value='forged'",
                    "INSERT OR REPLACE INTO records VALUES ('sample/one',99,'forged')",
                ]
                # There are no physical row aliases on WITHOUT ROWID tables.
                for table in ("reservations", "operations", "audit", "records", "outcomes"):
                    for alias in ("rowid", "_rowid_", "oid"):
                        attacks += [
                            f"UPDATE OR REPLACE {table} SET {alias}=99",
                            f"INSERT OR REPLACE INTO {table} ({alias}) VALUES (1)",
                        ]
                for sql in attacks:
                    with self.subTest(recursive=recursive, sql=sql):
                        with self.assertRaises(sqlite3.Error):
                            outside.execute(sql)
                        self.assertEqual(self.snapshot(), before)
                        self.assert_competitor_denied()
            self.reopen()
            self.assertEqual(self.snapshot(), before)
        self.assert_once()

    def test_second_binding_cannot_replace_or_release_first(self):
        self.writer.seed("sample/two", "other")
        second = request("op-2", "grant-2")
        second["resource"] = "sample/two"
        self.approve(second)
        self.assertEqual(self.writer.resume("op-2"), {"status": "committed"})
        self.assert_pending()
        self.assert_competitor_denied()
        for recursive in (0, 1):
            with sqlite3.connect(Path(self.temp.name) / "domain.sqlite", isolation_level=None) as outside:
                outside.execute(f"PRAGMA recursive_triggers={recursive}")
                with self.assertRaises(sqlite3.Error):
                    outside.execute("DELETE FROM reservations WHERE operation_id='op-1'")
        self.assertEqual(self.writer.resume("op-1"), {"status": "committed"})
        self.assertEqual(self.writer.record("sample/one")["version"], 1)
        self.assertEqual(self.writer.record("sample/two")["version"], 1)

    def test_failure_after_release_rolls_back_across_reopen(self):
        before = self.snapshot()
        reached = []
        def fail(phase):
            if phase == "after_release":
                reached.append(phase)
                self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM reservations").fetchone()[0], 0)
                raise sqlite3.IntegrityError("injected rollback after release")
        self.writer.checkpoint = fail
        self.assertEqual(self.writer.resume("op-1")["status"], "waiting")
        self.assertEqual(reached, ["after_release"])
        self.reopen()
        self.assertEqual(self.snapshot(), before)
        self.assert_pending()
        self.assert_competitor_denied()
        self.assertEqual(self.collector.db.execute("SELECT phase FROM receipts").fetchall(), [("approved",)])
        self.assert_once()

    def test_real_process_death_after_effect_and_after_release_rolls_back(self):
        for phase in ("after_effect", "after_release"):
            before = self.snapshot()
            result = child(self.temp.name, "crash", phase)
            self.assertEqual(result.returncode, 73, result.stderr)
            self.assertEqual(result.stdout.strip(), "REACHED " + phase)
            self.reopen()
            self.assertEqual(self.snapshot(), before)
            self.assert_pending()
            self.assert_competitor_denied()
        self.assert_once()

    def test_lost_reply_after_actual_commit_fresh_process_reconciles_once(self):
        result = child(self.temp.name, "crash", "after_domain_commit")
        self.assertEqual(result.returncode, 73, result.stderr)
        self.assertEqual(result.stdout.strip(), "REACHED after_domain_commit")
        self.reopen()
        self.assertEqual(self.writer.record("sample/one")["version"], 1)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM outcomes").fetchone()[0], 1)
        self.assertEqual(self.collector.db.execute("SELECT phase FROM receipts").fetchall(), [("approved",)])
        result = child(self.temp.name, "recover")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"op-1": {"status": "committed"}})
        self.assert_once()

    def test_outage_conflict_and_collector_replacement_preserve_hold(self):
        before = self.snapshot()
        self.collector.available = False
        self.assertEqual(self.writer.resume("op-1"), {"status": "waiting", "reason": "COLLECTOR_UNAVAILABLE"})
        self.assertEqual(self.snapshot(), before)
        self.collector.available = True
        self.collector.collect("op-1", "committed", '{"conflicting":true}')
        self.assertEqual(self.writer.resume("op-1"), {"status": "waiting", "reason": "AUDIT_CONFLICT"})
        self.reopen()
        self.assertEqual(self.writer.resume("op-1")["reason"], "AUDIT_CONFLICT")
        self.assertEqual(self.snapshot(), before)
        self.assert_competitor_denied()
        self.collector.close()
        self.collector = SQLiteCollector(Path(self.temp.name) / "replacement.sqlite", DOMAIN, AUDIENCE)
        self.writer.collector = self.collector
        self.assert_once()

    def test_conflicting_approval_is_not_replaced(self):
        self.collector.collect("op-1", "approved", '{"wrong":"approval"}')
        self.assertEqual(self.writer.resume("op-1")["reason"], "AUDIT_CONFLICT")
        self.assert_pending()
        self.assertEqual(self.collector.db.execute("SELECT body FROM receipts").fetchall(), [('{"wrong":"approval"}',)])

    def assert_outage_rolls_back(self, boundary):
        before = self.snapshot()
        reached = []

        def unavailable(phase):
            if phase == boundary:
                reached.append(phase)
                self.collector.available = False

        self.writer.checkpoint = unavailable
        self.assertEqual(self.writer.resume("op-1"), {"status": "waiting", "reason": "COLLECTOR_UNAVAILABLE"})
        self.assertEqual(reached, [boundary])
        self.reopen()
        self.assertEqual(self.snapshot(), before)
        self.assert_competitor_denied()
        self.assertEqual(self.collector.db.execute("SELECT phase FROM receipts").fetchall(), [("approved",)])
        self.assert_once()

    def test_outage_at_guard_prevents_effect(self):
        self.assert_outage_rolls_back("under_collector_guard")

    def test_outage_after_effect_rolls_back_write(self):
        self.assert_outage_rolls_back("after_effect")

    def test_outage_after_release_restores_hold(self):
        self.assert_outage_rolls_back("after_release")

    def test_outage_after_commit_only_delays_receipt(self):
        def unavailable(phase):
            if phase == "after_domain_commit":
                self.collector.available = False

        self.writer.checkpoint = unavailable
        self.assertEqual(self.writer.resume("op-1"), {"status": "waiting", "reason": "COLLECTOR_UNAVAILABLE"})
        self.reopen()
        self.assertEqual(self.writer.record("sample/one"), {"version": 1, "value": "after"})
        self.assertEqual(self.collector.db.execute("SELECT phase FROM receipts").fetchall(), [("approved",)])
        self.assert_once()

    def test_replacement_collector_must_match_before_receiving_any_evidence(self):
        before = self.snapshot()
        self.collector.available = False
        for domain, audience in (("other", AUDIENCE), (DOMAIN, "other")):
            with self.subTest(domain=domain, audience=audience):
                wrong = SQLiteCollector(":memory:", domain, audience)
                self.addCleanup(wrong.close)
                self.writer.collector = wrong
                self.assertEqual(self.writer.resume("op-1"),
                                 {"status": "waiting", "reason": "COLLECTOR_DOMAIN_MISMATCH"})
                self.assertEqual(wrong.db.execute("SELECT count(*) FROM receipts").fetchone()[0], 0)
                self.assertEqual(self.snapshot(), before)
        self.writer.collector = self.collector
        self.collector.available = True
        self.assert_once()

    def test_collector_change_during_commit_preserves_pending_work(self):
        other = SQLiteCollector(":memory:", "other", AUDIENCE)
        self.addCleanup(other.close)

        def replace(phase):
            if phase == "after_release":
                self.writer.collector = other

        self.writer.checkpoint = replace
        self.assertEqual(self.writer.resume("op-1"), {"status": "waiting", "reason": "COLLECTOR_CHANGED"})
        self.assertEqual(other.db.execute("SELECT count(*) FROM receipts").fetchone()[0], 0)
        self.reopen()
        self.assert_pending()
        self.assert_once()

    def test_collector_guard_prechecks_prospective_receipt_before_effect(self):
        reached = []
        def inspect(phase):
            if phase == "under_collector_guard":
                reached.append(phase)
                self.assert_pending()
                other = child(self.temp.name, "collector-lock")
                self.assertEqual(other.returncode, 0, other.stderr)
                self.assertEqual(other.stdout.strip(), "LOCKED; no committed receipt")
                raise sqlite3.IntegrityError("fail after prospective check")
        self.writer.checkpoint = inspect
        self.assertEqual(self.writer.resume("op-1")["status"], "waiting")
        self.assertEqual(reached, ["under_collector_guard"])
        self.assert_pending()
        self.assertEqual(self.collector.db.execute("SELECT phase FROM receipts").fetchall(), [("approved",)])
        self.writer.checkpoint = lambda phase: None
        self.assert_once()

    def test_conflict_introduced_after_approval_collection_prevents_effect(self):
        reached = []
        def insert(phase):
            if phase == "after_approval_collection":
                reached.append(phase)
                self.collector.collect("op-1", "committed", '{"wrong":"outcome"}')
        self.writer.checkpoint = insert
        self.assertEqual(self.writer.resume("op-1")["reason"], "AUDIT_CONFLICT")
        self.assertEqual(reached, ["after_approval_collection"])
        self.assert_pending()

    def test_matching_preexisting_receipt_and_immutable_history(self):
        expected = self.writer._store.operation("op-1")[5]
        self.collector.collect("op-1", "committed", expected)
        self.assertEqual(self.assert_once(), expected)
        before = self.snapshot()
        for recursive in (0, 1):
            for db in (self.writer._store.db, self.collector.db):
                db.execute(f"PRAGMA recursive_triggers={recursive}")
            for table in ("operations", "outcomes", "audit"):
                for sql in (f"DELETE FROM {table}", f"INSERT OR REPLACE INTO {table} SELECT * FROM {table}"):
                    with self.assertRaises(sqlite3.Error):
                        self.writer._store.db.execute(sql)
            for sql in ("DELETE FROM receipts", "UPDATE receipts SET body='bad'",
                        "INSERT OR REPLACE INTO receipts SELECT * FROM receipts"):
                with self.assertRaises(sqlite3.Error):
                    self.collector.db.execute(sql)
        self.reopen()
        self.assertEqual(self.snapshot(), before)
        self.assert_once()

    def test_atomic_admission_failure_and_one_use_redemption(self):
        new = request("op-2", "grant-2")
        new["resource"] = "sample/two"
        self.writer.seed("sample/two", "before")
        before = self.snapshot()
        reached = []
        def fail(phase):
            reached.append(phase)
            if phase == "before_admission_commit":
                raise sqlite3.IntegrityError("approval audit failure")
        with self.assertRaises(sqlite3.Error):
            self.writer._store.approve(_envelope(ACTOR, DOMAIN, AUDIENCE, new), {"kind": "storage-only"}, fail)
        self.assertEqual(reached, ["after_redemption", "before_admission_commit"])
        self.reopen()
        self.assertEqual(self.snapshot(), before)
        self.approve(new)
        replay = request("op-3", "grant-2")
        with self.assertRaisesRegex(Refused, "AUTHORIZATION_USED"):
            self.approve(replay)
        changed = {**self.req, "arguments": {"value": "changed"}}
        with self.assertRaisesRegex(Refused, "OPERATION_REUSED"):
            self.approve(changed)

    def test_store_and_collector_cannot_change_domain(self):
        with self.assertRaisesRegex(Refused, "DATABASE_DOMAIN_MISMATCH"):
            SQLiteCollector(Path(self.temp.name) / "collector.sqlite", "other", AUDIENCE)
        other = SQLiteCollector(Path(self.temp.name) / "other.sqlite", DOMAIN, "other")
        self.addCleanup(other.close)
        with self.assertRaisesRegex(Refused, "DATABASE_DOMAIN_MISMATCH"):
            DomainWriter(Path(self.temp.name) / "domain.sqlite", domain=DOMAIN, audience="other", collector=other)


@unittest.skipUnless(agt_policy.ENGINE_AVAILABLE, "AGT Python engine not installed")
class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.now = 1000
        self.authority = SyntheticAuthority(DOMAIN, AUDIENCE, ALLOW, clock=lambda: self.now)
        self.writer, self.collector = open_writer(self.temp.name, authority=self.authority)
        self.addCleanup(lambda: self.collector.close())
        self.addCleanup(lambda: self.writer.close())
        self.writer.seed("sample/one", "before")
        self.req = request()
        self.issue(self.req)

    def issue(self, req, actor=ACTOR, expires=1100):
        self.authority.issue(actor, req, expires_at=expires, evidence_id="host-assignment")

    def test_real_engine_allow_negative_policy_and_missing_authority_controls(self):
        self.assertEqual(agt_policy.evaluate_policy(ALLOW, ACTOR, {
            "action": "sample.write", "resource": "sample/one", "purpose": "test",
        }), "allowed")
        self.authority.policy = DENY
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "denied"})
        self.authority.policy = ALLOW
        self.assertEqual(self.writer.admit(ACTOR, request("op-2", "missing")), {"status": "denied"})
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM operations").fetchone()[0], 0)
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "approved"})
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "approved"})
        self.assertEqual(self.writer.resume("op-1"), {"status": "committed"})
        self.assertEqual(self.writer.record("sample/one"), {"version": 1, "value": "after"})
        evidence = json.loads(self.writer._store.operation("op-1")[3])
        self.assertEqual(evidence["policy"], ALLOW)
        self.assertEqual(evidence["authorized_envelope"]["request"], self.req)
        self.assertEqual(evidence["policy_result"], "allowed")

    def test_unavailable_policy_authority_and_wrong_target_deny(self):
        self.authority.policy = None
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "denied"})
        self.writer.authority = None
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "denied"})
        for domain, audience in (("other", AUDIENCE), (DOMAIN, "other")):
            wrong = SyntheticAuthority(domain, audience, ALLOW, clock=lambda: 1000)
            wrong.issue(ACTOR, self.req, expires_at=1100, evidence_id="wrong-host")
            with self.assertRaisesRegex(Refused, "AUTHORITY_DOMAIN_MISMATCH"):
                DomainWriter(Path(self.temp.name) / "domain.sqlite", domain=DOMAIN, audience=AUDIENCE,
                             collector=self.collector, authority=wrong)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM operations").fetchone()[0], 0)

    def test_exact_binding_malformed_requests_and_one_use_replay(self):
        bad = [None, [], {}, {**self.req, "authority": True}, {**self.req, "actor": ACTOR},
               {**self.req, "expected_version": True}, {**self.req, "expected_version": -1},
               {**self.req, "expected_version": 1.0}, {**self.req, "arguments": {"value": "\ud800"}},
               {**self.req, "arguments": {"value": "x" * 4097}},
               {**self.req, "arguments": {"value": "x", "extra": True}}]
        for field, value in (
            ("operation_id", "op-2"), ("authorization_id", "other"),
            ("action", "sample.read"), ("resource", "sample/two"), ("purpose", "other"),
            ("arguments", {"value": "substituted"}), ("expected_version", 1),
        ):
            bad.append({**self.req, field: value})
        for candidate in bad:
            with self.subTest(candidate=repr(candidate)[:100]):
                self.assertEqual(self.writer.admit(ACTOR, candidate), {"status": "denied"})
        self.assertEqual(self.writer.admit("agent-2", self.req), {"status": "denied"})
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM operations").fetchone()[0], 0)
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "approved")
        self.req["arguments"]["value"] = "changed after approval"
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "denied")
        self.assertEqual(self.writer.resume("op-1")["status"], "committed")
        self.assertEqual(self.writer.record("sample/one")["value"], "after")
        reused = request("op-1", "grant-fresh", 1)
        self.issue(reused)
        self.assertEqual(self.writer.admit(ACTOR, reused)["status"], "denied")
        self.assertEqual(self.writer.admit(ACTOR, request("op-2", "grant-1", 1))["status"], "denied")

    def test_expiry_revocation_and_internal_recovery_separate_from_disclosure(self):
        self.collector.available = False
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "approved")
        self.assertEqual(self.writer.resume("op-1")["reason"], "COLLECTOR_UNAVAILABLE")
        self.authority.revoke("grant-1")
        self.now = 1200
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "denied")
        fresh = request("op-2", "grant-2")
        self.issue(fresh, expires=1100)
        self.assertEqual(self.writer.admit(ACTOR, fresh)["status"], "denied")
        result = child(self.temp.name, "recover")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"op-1": {"status": "committed"}})
        self.assertEqual(self.writer.result(ACTOR, "op-1"), {"status": "denied"})
        self.authority.issue_result_access(ACTOR, "op-1", expires_at=1300)
        self.assertEqual(self.writer.result(ACTOR, "op-1")["receipt"]["value"], "after")
        self.assertEqual(self.writer.result("agent-2", "op-1"), {"status": "denied"})
        self.authority.revoke_result_access(ACTOR, "op-1")
        self.assertEqual(self.writer.result(ACTOR, "op-1"), {"status": "denied"})
        self.assertEqual(self.writer.record("sample/one")["version"], 1)

    def test_replacement_authority_must_match_before_disclosure(self):
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "approved")
        self.assertEqual(self.writer.resume("op-1")["status"], "committed")
        for domain, audience in (("other", AUDIENCE), (DOMAIN, "other"), (DOMAIN, AUDIENCE)):
            with self.subTest(domain=domain, audience=audience):
                replacement = SyntheticAuthority(domain, audience, ALLOW, clock=lambda: self.now)
                replacement.issue_result_access(ACTOR, "op-1", expires_at=1100)
                self.writer.authority = replacement
                result = self.writer.result(ACTOR, "op-1")
                if (domain, audience) == (DOMAIN, AUDIENCE):
                    self.assertEqual(result["receipt"]["value"], "after")
                else:
                    self.assertEqual(result, {"status": "denied"})

    def test_stale_version_and_expiry_at_final_admission_check_are_atomic(self):
        stale = request("stale", "grant-stale", 1)
        self.issue(stale)
        self.assertEqual(self.writer.admit(ACTOR, stale)["status"], "denied")
        reached = []
        def expire(phase):
            if phase == "after_redemption":
                reached.append(phase)
                self.now = 1100
        self.writer.checkpoint = expire
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "denied")
        self.assertEqual(reached, ["after_redemption"])
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM operations").fetchone()[0], 0)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM reservations").fetchone()[0], 0)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM audit").fetchone()[0], 0)

    def test_independent_process_competition_has_one_approval(self):
        commands = [[sys.executable, "-B", "-m", "tests.governance.test_agt_writer",
                     "compete", self.temp.name, str(i)] for i in (1, 2)]
        env = {**os.environ, "PYTHONPATH": str(ROOT / "src") + os.pathsep + str(ROOT)}
        children = [subprocess.Popen(cmd, cwd=ROOT, env=env, text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE) for cmd in commands]
        try:
            for p in children:
                self.assertEqual(p.stdout.readline().strip(), "READY")
            for p in children:
                p.stdin.write("go\n")
                p.stdin.flush()
            results = [p.communicate(timeout=20) for p in children]
        finally:
            for p in children:
                if p.poll() is None:
                    p.kill()
                    p.wait()
        for p, (_, error) in zip(children, results):
            self.assertEqual(p.returncode, 0, error)
        self.assertEqual(sorted(json.loads(out)["status"] for out, _ in results), ["approved", "denied"])
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM operations").fetchone()[0], 1)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM reservations").fetchone()[0], 1)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM audit").fetchone()[0], 1)
        self.assertEqual(list(self.writer.recover().values()), [{"status": "committed"}])
        self.assertEqual(self.writer.record("sample/one")["version"], 1)

    def test_real_approved_scope_survives_each_crash_boundary(self):
        self.assertEqual(self.writer.admit(ACTOR, self.req)["status"], "approved")
        for phase, expected_version in (("after_effect", 0), ("after_release", 0), ("after_domain_commit", 1)):
            run = child(self.temp.name, "crash", phase)
            self.assertEqual(run.returncode, 73, run.stderr)
            self.assertEqual(run.stdout.strip(), "REACHED " + phase)
            self.assertEqual(self.writer.record("sample/one")["version"], expected_version)
        self.authority.revoke("grant-1")
        self.now = 1200
        self.assertEqual(self.writer.admit(ACTOR, self.req), {"status": "denied"})
        run = child(self.temp.name, "recover")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), {"op-1": {"status": "committed"}})
        self.assertEqual(self.writer.record("sample/one")["version"], 1)
        self.assertEqual(self.writer._store.db.execute("SELECT count(*) FROM outcomes").fetchone()[0], 1)
        self.assertEqual(self.collector.db.execute("SELECT count(*) FROM receipts WHERE phase='committed'").fetchone()[0], 1)


class MissingEngineTests(unittest.TestCase):
    def test_import_and_denial_without_optional_dependencies_fresh_process(self):
        program = """
from pathlib import Path
from concord.governance import agt_policy
from concord.governance.agt_writer import DomainWriter, SQLiteCollector, SyntheticAuthority
from tests.governance.test_agt_writer import request, ALLOW, DOMAIN, AUDIENCE, ACTOR
import tempfile
assert not agt_policy.ENGINE_AVAILABLE
with tempfile.TemporaryDirectory() as d:
    a = SyntheticAuthority(DOMAIN, AUDIENCE, ALLOW, clock=lambda: 1000)
    a.issue(ACTOR, request(), expires_at=1100, evidence_id='host')
    c = SQLiteCollector(Path(d)/'audit', DOMAIN, AUDIENCE)
    w = DomainWriter(Path(d)/'domain', domain=DOMAIN, audience=AUDIENCE, collector=c, authority=a)
    w.seed('sample/one', 'before')
    assert w.admit(ACTOR, request()) == {'status':'denied'}
    assert w.record('sample/one')['version'] == 0
    w.close()
    c.close()
print('optional dependencies absent: denied')
"""
        env = {**os.environ, "PYTHONPATH": str(ROOT / "src") + os.pathsep + str(ROOT)}
        run = subprocess.run([sys.executable, "-S", "-B", "-c", program], cwd=ROOT, env=env,
                             capture_output=True, text=True, timeout=20)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout.strip(), "optional dependencies absent: denied")


def _child_main():
    mode, directory, *args = sys.argv[1:]
    if mode == "collector-lock":
        with sqlite3.connect(Path(directory) / "collector.sqlite", isolation_level=None, timeout=0) as db:
            assert db.execute("SELECT count(*) FROM receipts WHERE phase='committed'").fetchone()[0] == 0
            try:
                db.execute("BEGIN IMMEDIATE")
            except sqlite3.OperationalError as exc:
                assert "locked" in str(exc)
                print("LOCKED; no committed receipt")
                return
            raise AssertionError("collector write guard absent")
    authority = None
    if mode == "compete":
        authority = SyntheticAuthority(DOMAIN, AUDIENCE, ALLOW, clock=lambda: 1000)
        r = request("competitor-" + args[0], "authorization-" + args[0])
        authority.issue(ACTOR, r, expires_at=1100, evidence_id="host")
    def crash(phase):
        if mode == "crash" and phase == args[0]:
            print("REACHED " + phase, flush=True)
            os._exit(73)
    writer, collector = open_writer(directory, authority=authority, checkpoint=crash)
    try:
        if mode == "compete":
            print("READY", flush=True)
            assert sys.stdin.readline().strip() == "go"
            print(json.dumps(writer.admit(ACTOR, r)))
        elif mode == "recover":
            print(json.dumps(writer.recover()))
        elif mode == "crash":
            writer.resume("op-1")
            raise AssertionError("crash injection not reached")
        else:
            raise AssertionError("unknown child mode")
    finally:
        writer.close()
        collector.close()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in {"crash", "recover", "compete", "collector-lock"}:
        _child_main()
    else:
        unittest.main()
