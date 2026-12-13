"""Tests for the impeachment journal.

``ImpeachmentStoreTest`` carries over the tests in
``test/bootstrap-impeachment.test.js`` that exercise the store alone (see
``tests/PORT_MAP.csv``). ``ImpeachmentStorePortTest`` covers what the
JavaScript file reached only through the service, files written by the
JavaScript, and the Python-only rules.
"""

import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from concord.governance import impeachment_store
from concord.governance.bootstrap_impeachment import (
    BootstrapImpeachmentError,
    canonical,
    digest,
)
from concord.governance.impeachment_store import ImpeachmentStore
from concord.javascript import parse_json

ROOT = Path(__file__).resolve().parents[2]
WORKER = ROOT / "tests" / "support" / "impeachment_writer.py"
FIXTURE = Path(__file__).parent / "fixtures" / "impeachment_store_javascript.json"
CLERK = {"id": "clerk"}
TIME = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z", re.ASCII)


def one(event_type):
    return lambda history, database: [{"type": event_type}]


class StoreCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.filename = os.path.join(folder.name, "authority.sqlite")
        self.store = self.open()

    def open(self):
        store = ImpeachmentStore(self.filename)
        self.addCleanup(store.close)
        return store

    def code(self, call):
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            call()
        return caught.exception.code

    def rows(self, table):
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        return database.execute(f"SELECT * FROM {table} ORDER BY 1, 2").fetchall()


class ImpeachmentStoreTest(StoreCase):
    def test_two_database_connections_cannot_commit_competing_versions_failed_reducer_is_atomic(self):
        second = self.open()
        command = {"stream": "race", "commandId": "a", "expectedVersion": 0}
        self.store.transact(command, CLERK, one("A"))
        self.assertEqual(
            self.code(lambda: second.transact({**command, "commandId": "b"}, CLERK, one("B"))), "VERSION_CONFLICT"
        )

        def crash(history, database):
            raise RuntimeError("crash")

        with self.assertRaises(RuntimeError):
            second.transact({**command, "commandId": "c", "expectedVersion": 1}, CLERK, crash)
        self.assertEqual(len(second.load("race")), 1)

    def test_sqlite_history_rejects_update_delete_key_replacement_and_rowid_replacement(self):
        # The JavaScript test wrote its first event through the service; the store alone is enough.
        self.store.transact(
            {"stream": "case:case", "commandId": "open", "expectedVersion": 0}, CLERK, one("CASE_OPENED")
        )
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        before = self.rows("impeachment_events")
        for statement in [
            "UPDATE impeachment_events SET body='{}'",
            "DELETE FROM impeachment_events",
            "INSERT OR REPLACE INTO impeachment_events VALUES ('case:case',1,'{}')",
            "INSERT OR REPLACE INTO impeachment_events(rowid,stream,version,body) VALUES (1,'else',5,'{}')",
        ]:
            with self.subTest(statement=statement), self.assertRaises(sqlite3.Error):
                database.execute(statement)
        database.rollback()
        self.assertEqual(self.rows("impeachment_events"), before)

    def test_actual_competing_processes_serialize_at_expected_version_with_exactly_one_winner(self):
        environment = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
        workers = [
            subprocess.Popen(
                [sys.executable, str(WORKER), self.filename, command_id],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                text=True,
                env=environment,
            )
            for command_id in ["a", "b"]
        ]
        for worker in workers:
            self.addCleanup(worker.kill)
            self.addCleanup(worker.stdout.close)
            self.addCleanup(worker.stdin.close)
        for worker in workers:
            self.assertEqual(worker.stdout.readline().strip(), "ready")
        for worker in workers:
            worker.stdin.write("go\n")
            worker.stdin.flush()
        results = sorted(worker.stdout.readline().strip() for worker in workers)
        self.assertEqual(results, ["VERSION_CONFLICT", "committed"])
        self.assertEqual(len(self.store.load("competing")), 1)
        for worker in workers:
            self.assertEqual(worker.wait(timeout=10), 0)


class ImpeachmentStorePortTest(StoreCase):
    def test_a_command_stamps_its_events_and_is_answered_the_same_way_after_restart(self):
        command = {"stream": "case:case", "commandId": "c1", "expectedVersion": 0, "type": "OPEN"}

        def reducer(history, database):
            self.assertEqual(history, [])
            self.assertIs(database, self.store.database)
            return [{"type": "A", "actorId": "forged", "version": 99}, {"type": "B"}]

        with mock.patch.object(impeachment_store, "_now", return_value="2026-09-16T12:00:00.000Z"):
            first = self.store.transact(command, CLERK, reducer)
        stamp = {"actorId": "clerk", "commandId": "c1", "recordedAt": "2026-09-16T12:00:00.000Z"}
        self.assertEqual(first, [{"type": "A", **stamp, "version": 1}, {"type": "B", **stamp, "version": 2}])
        self.assertEqual(self.store.load("case:case"), first)
        self.assertEqual(self.store.load("other"), [])
        self.store.close()
        reopened = self.open()

        def never(history, database):
            self.fail("a repeated command must not run its reducer")

        self.assertEqual(reopened.transact(command, CLERK, never), first)
        self.assertEqual(
            self.code(lambda: reopened.transact({**command, "type": "OTHER"}, CLERK, never)), "COMMAND_ID_CONFLICT"
        )
        self.assertEqual(self.code(lambda: reopened.transact(command, {"id": "other"}, never)), "COMMAND_ID_CONFLICT")
        self.assertEqual(
            self.code(lambda: reopened.transact({**command, "commandId": "c2"}, CLERK, one("C"))), "VERSION_CONFLICT"
        )
        self.assertEqual(reopened.load("case:case"), first)
        self.assertEqual(
            self.rows("impeachment_commands"),
            [("case:case", "c1", digest({"command": command, "principal": CLERK}), canonical(first))],
        )
        self.assertEqual([row[2] for row in self.rows("impeachment_events")], [canonical(event) for event in first])

    def test_the_recorded_time_has_the_javascript_form(self):
        events = self.store.transact({"stream": "s", "commandId": "c", "expectedVersion": 0}, CLERK, one("A"))
        self.assertRegex(events[0]["recordedAt"], TIME)
        self.assertTrue(TIME.fullmatch(impeachment_store._now()))

    def test_refused_commands_change_nothing(self):
        command = {"stream": "s", "commandId": "c", "expectedVersion": 0}
        refusals = [
            (lambda: self.store.transact({**command, "stream": " "}, CLERK, one("A")), "INVALID_IDENTIFIER"),
            (lambda: self.store.transact({**command, "commandId": "a\nb"}, CLERK, one("A")), "INVALID_IDENTIFIER"),
            (lambda: self.store.transact({"commandId": "c"}, CLERK, one("A")), "INVALID_IDENTIFIER"),
            (lambda: self.store.transact({**command, "note": float("nan")}, CLERK, one("A")), "INVALID_JSON"),
            (lambda: self.store.transact({**command, "expectedVersion": 1}, CLERK, one("A")), "VERSION_CONFLICT"),
            (lambda: self.store.transact({**command, "expectedVersion": False}, CLERK, one("A")), "VERSION_CONFLICT"),
            (lambda: self.store.transact({**command, "expectedVersion": "0"}, CLERK, one("A")), "VERSION_CONFLICT"),
            (lambda: self.store.transact({"stream": "s", "commandId": "c"}, CLERK, one("A")), "VERSION_CONFLICT"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: []), "EMPTY_TRANSACTION"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: None), "EMPTY_TRANSACTION"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: {"type": "A"}), "EMPTY_TRANSACTION"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: ["text"]), "INVALID_EVENT"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: [{"type": "A"}, None]), "INVALID_EVENT"),
            (lambda: self.store.transact(command, CLERK, lambda h, d: [{"bad": float("inf")}]), "INVALID_JSON"),
            (lambda: self.store.transact(command, {}, one("A")), "INVALID_JSON"),
        ]
        for index, (call, code) in enumerate(refusals):
            with self.subTest(case=index):
                self.assertEqual(self.code(call), code)
                self.assertFalse(self.store.database.in_transaction)
        with self.assertRaises(TypeError):
            self.store.transact(None, CLERK, one("A"))
        with self.assertRaises(TypeError):
            self.store.transact(command, None, one("A"))
        self.assertFalse(self.store.database.in_transaction)
        for table in ["impeachment_events", "impeachment_commands"]:
            self.assertEqual(self.rows(table), [])
        self.assertEqual(self.store.transact({**command, "expectedVersion": 0.0}, CLERK, one("A"))[0]["version"], 1)

    def test_a_reducer_that_fails_part_way_leaves_no_trace_of_its_own_writes(self):
        command = {"stream": "s", "commandId": "c", "expectedVersion": 0}

        def writes_then_fails(history, database):
            self.store.remember_source("scope", {"snapshotId": "x:1", "version": 1})
            raise RuntimeError("crash")

        with self.assertRaises(RuntimeError):
            self.store.transact(command, CLERK, writes_then_fails)
        self.assertEqual(self.rows("impeachment_sources"), [])

        def writes(history, database):
            self.store.remember_source("scope", {"snapshotId": "x:1", "version": 1})
            return [{"type": "A"}]

        self.store.transact(command, CLERK, writes)
        self.assertEqual(len(self.rows("impeachment_sources")), 1)

        def nested(history, database):
            return self.store.transact({**command, "commandId": "inner", "expectedVersion": 1}, CLERK, one("B"))

        with self.assertRaises(sqlite3.OperationalError):
            self.store.transact({**command, "commandId": "outer", "expectedVersion": 1}, CLERK, nested)
        self.assertEqual(len(self.store.load("s")), 1)
        self.assertFalse(self.store.database.in_transaction)

    def test_an_interrupted_rollback_is_undone_before_the_next_command(self):
        command = {"stream": "s", "commandId": "c", "expectedVersion": 0}

        class InterruptingCursor(sqlite3.Cursor):
            def execute(self, sql, *parameters):
                if self.connection.interrupt and sql == "ROLLBACK":
                    self.connection.interrupt = False
                    raise KeyboardInterrupt
                return super().execute(sql, *parameters)

        class Interrupting(sqlite3.Connection):
            interrupt = False

            def cursor(self, factory=InterruptingCursor):
                return super().cursor(factory)

        real = self.store.database
        real.close()
        self.store.database = sqlite3.connect(self.filename, timeout=5.0, autocommit=True, factory=Interrupting)

        def writes_then_fails(history, database):
            database.execute("INSERT INTO impeachment_events VALUES ('s',1,'{}')")
            raise RuntimeError("crash")

        self.store.database.interrupt = True
        with self.assertRaises(KeyboardInterrupt):
            self.store.transact(command, CLERK, writes_then_fails)
        self.assertTrue(self.store.database.in_transaction)
        self.assertEqual(self.store.transact(command, CLERK, one("A"))[0]["type"], "A")
        self.assertEqual(len(self.store.load("s")), 1)

    def test_declared_differences_fail_closed(self):
        for bad in [1, 1.0, None, [], b"s"]:
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    self.store.load(bad)
                with self.assertRaises(TypeError):
                    self.store.remember_source(bad, {"snapshotId": "x:1", "version": 1})
        lone = "s" + chr(0xD800)
        self.assertEqual(self.code(lambda: self.store.load(lone)), "INVALID_IDENTIFIER")
        self.assertEqual(
            self.code(lambda: self.store.remember_source(lone, {"snapshotId": "x:1", "version": 1})),
            "INVALID_IDENTIFIER",
        )
        command = {"stream": lone, "commandId": "c", "expectedVersion": 0}
        self.assertEqual(self.code(lambda: self.store.transact(command, CLERK, one("A"))), "INVALID_IDENTIFIER")
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.store.remember_source("scope", {"snapshotId": 10**309, "version": 1})
        self.assertEqual(caught.exception.message, "INVALID_SNAPSHOT_ID")
        self.assertEqual(self.rows("impeachment_sources"), [])
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.store.remember_source("scope", {"snapshotId": "x" + chr(0xD800), "version": 1})
        self.assertEqual(caught.exception.message, "INVALID_SNAPSHOT_ID")
        self.assertEqual(self.rows("impeachment_sources"), [])
        self.store.close()
        self.store.close()

    def test_a_transaction_the_caller_opened_is_left_alone(self):
        self.store.database.execute("BEGIN")
        self.store.remember_source("scope", {"snapshotId": "x:1", "version": 1})
        with self.assertRaises(sqlite3.OperationalError):
            self.store.transact({"stream": "s", "commandId": "c", "expectedVersion": 0}, CLERK, one("A"))
        self.assertTrue(self.store.database.in_transaction)
        self.store.database.execute("COMMIT")
        self.assertEqual(len(self.rows("impeachment_sources")), 1)
        self.assertEqual(self.store.load("s"), [])
        # The connection never commits on its own: Python's commit() and rollback() leave a caller's transaction
        # open, so the caller ends it in SQL, as in JavaScript.
        for method in ["commit", "rollback"]:
            with self.subTest(method=method):
                self.store.database.execute("BEGIN")
                getattr(self.store.database, method)()
                self.assertTrue(self.store.database.in_transaction)
                self.store.database.execute("ROLLBACK")
        self.assertEqual(
            self.store.transact({"stream": "s", "commandId": "c", "expectedVersion": 0}, CLERK, one("A"))[0]["type"],
            "A",
        )

    def test_only_a_durable_file_is_accepted(self):
        self.assertEqual(self.code(lambda: ImpeachmentStore(":memory:")), "DURABLE_STORE_REQUIRED")
        for bad in ["", " x", None, 5, "a\nb"]:
            with self.subTest(bad=bad):
                self.assertEqual(self.code(lambda bad=bad: ImpeachmentStore(bad)), "INVALID_IDENTIFIER")
        with ImpeachmentStore(self.filename) as again:
            self.assertEqual(again.load("s"), [])

    def test_sources_are_remembered_once_and_never_roll_back_or_change(self):
        remember = self.store.remember_source
        first = {"snapshotId": "population:1", "version": 1, "identities": [{"identityId": "p1"}]}
        remember("case", first, "population")
        remember("case", dict(first), "population")
        remember("other-scope", {"snapshotId": "population:1", "version": 1})
        self.assertEqual(
            self.rows("impeachment_sources"),
            [
                ("case", 1, "population:1", digest(first)),
                ("other-scope", 1, "population:1", digest({"snapshotId": "population:1", "version": 1})),
            ],
        )

        def refused(scope, source, *authority):
            with self.assertRaises(BootstrapImpeachmentError) as caught:
                remember(scope, source, *authority)
            self.assertEqual(caught.exception.code, "INPUT_DISCREPANCY")
            return caught.exception.message, caught.exception.discrepancy_sources

        named = [{"authority": "population", "snapshotId": "population:1"}]
        changed = {**first, "identities": []}
        self.assertEqual(refused("case", changed, "population"), ("NON_IDEMPOTENT_SOURCE", named))
        self.assertEqual(
            refused("case", {**first, "snapshotId": "population:9"}, "population"),
            ("NON_IDEMPOTENT_SOURCE", [{"authority": "population", "snapshotId": "population:9"}]),
        )
        remember("case", {"snapshotId": "population:3", "version": 3}, "population")
        self.assertEqual(
            refused("case", {"snapshotId": "population:2", "version": 2}, "population"),
            ("STALE_SOURCE", [{"authority": "population", "snapshotId": "population:2"}]),
        )
        self.assertEqual(
            refused("case", {"snapshotId": "population:1", "version": 4}, "population")[0], "NON_IDEMPOTENT_SOURCE"
        )
        unknown = [{"authority": "case", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        invalid = [{"authority": "case", "snapshotId": None, "snapshotIdStatus": "INVALID"}]
        for source, expected in [
            (None, ("INVALID_SOURCE_VERSION", unknown)),
            ({"snapshotId": "x:1"}, ("INVALID_SOURCE_VERSION", [{"authority": "case", "snapshotId": "x:1"}])),
            (
                {"snapshotId": "x:1", "version": -1},
                ("INVALID_SOURCE_VERSION", [{"authority": "case", "snapshotId": "x:1"}]),
            ),
            (
                {"snapshotId": "x:1", "version": 1.0},
                ("INVALID_SOURCE_VERSION", [{"authority": "case", "snapshotId": "x:1"}]),
            ),
            (
                {"snapshotId": "x:1", "version": True},
                ("INVALID_SOURCE_VERSION", [{"authority": "case", "snapshotId": "x:1"}]),
            ),
            ({"snapshotId": "", "version": 5}, ("INVALID_SOURCE_VERSION", invalid)),
            ({"version": 5}, ("INVALID_SOURCE_VERSION", unknown)),
            ({"snapshotId": " x ", "version": 5}, ("INVALID_SNAPSHOT_ID", invalid)),
            ({"snapshotId": 7, "version": 5}, ("INVALID_SNAPSHOT_ID", invalid)),
            ({"snapshotId": ["x"], "version": 5}, ("INVALID_SNAPSHOT_ID", invalid)),
            (
                {"snapshotId": "x:5", "version": 5, "payload": float("nan")},
                ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "case", "snapshotId": "x:5"}]),
            ),
        ]:
            with self.subTest(source=source):
                self.assertEqual(refused("case", source), expected)
        self.assertEqual(len(self.rows("impeachment_sources")), 3)
        remember("zero", {"snapshotId": "z:0", "version": 0})

    def test_every_table_refuses_update_delete_and_replacement(self):
        self.store.transact({"stream": "s", "commandId": "c", "expectedVersion": 0}, CLERK, one("A"))
        self.store.remember_source("scope", {"snapshotId": "x:1", "version": 1})
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        before = {
            table: self.rows(table) for table in ["impeachment_events", "impeachment_commands", "impeachment_sources"]
        }
        statements = [
            "UPDATE impeachment_commands SET response='[]'",
            "DELETE FROM impeachment_commands",
            "INSERT OR REPLACE INTO impeachment_commands VALUES ('s','c','d','[]')",
            "INSERT OR REPLACE INTO impeachment_commands(rowid,stream,command_id,digest,response) VALUES (1,'t','u','d','[]')",
            "UPDATE impeachment_sources SET digest='x'",
            "DELETE FROM impeachment_sources",
            "INSERT OR REPLACE INTO impeachment_sources VALUES ('scope',1,'y:1','d')",
            "INSERT OR REPLACE INTO impeachment_sources VALUES ('scope',2,'x:1','d')",
            "INSERT OR REPLACE INTO impeachment_sources(rowid,scope,version,snapshot_id,digest) VALUES (1,'t',9,'q','d')",
            "INSERT OR IGNORE INTO impeachment_events VALUES ('s',1,'{}')",
        ]
        for statement in statements:
            with self.subTest(statement=statement), self.assertRaises(sqlite3.Error):
                database.execute(statement)
        database.rollback()
        with self.assertRaises(sqlite3.Error):
            self.store.database.execute("PRAGMA writable_schema=ON")
            self.store.database.execute("DELETE FROM sqlite_master")
        self.assertEqual(
            {
                table: self.rows(table)
                for table in ["impeachment_events", "impeachment_commands", "impeachment_sources"]
            },
            before,
        )

    def test_a_journal_written_by_the_javascript_is_read_answered_and_extended(self):
        recorded = parse_json(FIXTURE.read_text())
        self.store.close()
        os.remove(self.filename)
        database = sqlite3.connect(self.filename)
        database.executescript(recorded["dump"])
        database.close()
        store = self.open()

        def never(history, database):
            self.fail("a repeated command must not run its reducer")

        for answer in recorded["answers"]:
            again = store.transact(answer["command"], answer["principal"], never)
            self.assertEqual(canonical(again), canonical(answer["response"]))
        self.assertEqual(canonical(store.load("case:alpha")), canonical(recorded["answers"][1]["response"]))
        numbers = store.load("case:alpha")[1]["numbers"]
        self.assertEqual([type(n) for n in numbers], [int, int, float, float, float, int, float])
        self.assertEqual(self.rows("impeachment_sources"), [tuple(row.values()) for row in recorded["sources"]])
        # The same snapshot again is accepted: its hash matches the one the JavaScript stored.
        store.remember_source(
            "case:alpha", {"snapshotId": "population:3", "version": 3, "identities": []}, "population"
        )
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            store.remember_source("case:alpha", {"snapshotId": "population:3", "version": 3}, "population")
        self.assertEqual(caught.exception.message, "NON_IDEMPOTENT_SOURCE")
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            store.remember_source("case:alpha", {"snapshotId": "population:2", "version": 2}, "population")
        self.assertEqual(caught.exception.message, "STALE_SOURCE")
        extended = store.transact(
            {"stream": "case:alpha", "commandId": "c3", "expectedVersion": 3}, CLERK, one("PYTHON")
        )
        self.assertEqual([event["version"] for event in extended], [1, 2, 3, 4])

    def test_the_tables_and_triggers_are_the_ones_the_javascript_creates(self):
        recorded = parse_json(FIXTURE.read_text())

        def tidy(sql):
            return re.sub(r"\s+", " ", sql).replace("( ", "(").strip()

        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        found = database.execute(
            "SELECT type,name,tbl_name,sql FROM sqlite_master WHERE name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
        expected = [(row["type"], row["name"], row["tbl_name"], tidy(row["sql"])) for row in recorded["schema"]]
        self.assertEqual([(kind, name, table, tidy(sql)) for kind, name, table, sql in found], expected)
        self.assertEqual(len(expected), 15)
        self.assertEqual(self.store.database.execute("PRAGMA synchronous").fetchone()[0], 2)
        self.assertEqual(self.store.database.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        self.assertEqual(self.store.database.execute("PRAGMA busy_timeout").fetchone()[0], 5000)


if __name__ == "__main__":
    unittest.main()
