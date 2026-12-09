"""Population registry tests carried over one for one from test/population-registry.test.js.

tests/PORT_MAP.csv lists each JavaScript test beside its Python counterpart.
"""

import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from concord.population import CREATION_ROUTES, POPULATION_CEILING, PopulationRegistry

ROOT = Path(__file__).resolve().parents[2]
WORKER = ROOT / "tests" / "support" / "population_create_worker.py"
AT = "2026-09-16T12:00:00.000Z"


def creation(identity_id, **overrides):
    return {
        "id": identity_id,
        "division": "division-1",
        "identityClass": "ordinary",
        "creationRoute": "executive_authorization",
        "createdBy": "executive-1",
        "authorityReference": f"authorization-{identity_id}",
        "createdAt": AT,
        **overrides,
    }


def fill(registry, count):
    for index in range(count):
        registry.create_identity(creation(f"identity-{index}"))


def terminal(identity_id="p1", **overrides):
    return {"id": identity_id, "reason": "death", "actorId": "registrar", "authorityReference": "death:1",
            "occurredAt": AT, **overrides}


class PopulationRegistryTest(unittest.TestCase):
    def test_lawful_creation_at_299_succeeds_and_creation_at_300_fails_atomically(self):
        with PopulationRegistry() as registry:
            fill(registry, POPULATION_CEILING - 1)
            last = registry.create_identity(creation("identity-299", creationRoute="agent_petition", createdBy="petitioner-1"))
            self.assertIs(last["living"], True)
            self.assertEqual(registry.get_population(), {"living": 300, "ceiling": 300, "available": 0})
            with self.assertRaisesRegex(ValueError, "population ceiling of 300 reached"):
                registry.create_identity(creation("identity-over-cap"))
            self.assertIsNone(registry.get_identity("identity-over-cap"))
            self.assertEqual(registry.get_events("identity-over-cap"), [])

    def test_concurrent_near_cap_creators_sharing_the_authority_cannot_produce_301(self):
        with tempfile.TemporaryDirectory(prefix="concord-population-") as directory:
            filename = str(Path(directory) / "population.sqlite")
            with PopulationRegistry(filename) as first:
                fill(first, POPULATION_CEILING - 1)
                environment = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
                workers = [
                    subprocess.Popen(
                        [sys.executable, str(WORKER), filename, json.dumps(creation(candidate))],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=environment,
                    )
                    for candidate in ("candidate-a", "candidate-b")
                ]
                try:
                    for worker in workers:
                        self.assertEqual(worker.stdout.readline().strip(), "ready")
                    for worker in workers:
                        worker.stdin.write("start\n")
                        worker.stdin.flush()
                    outcomes = [json.loads(worker.stdout.readline()) for worker in workers]
                finally:
                    for worker in workers:
                        worker.stdin.close()
                        worker.wait(timeout=30)
                        worker.stdout.close()
                statuses = sorted(outcome["status"] for outcome in outcomes)
                self.assertEqual(statuses, ["created", "rejected"])
                self.assertEqual(first.get_population()["living"], POPULATION_CEILING)

    def test_duplicate_identifiers_fail_without_a_second_identity_or_audit_event(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("same-id"))
            with self.assertRaisesRegex(sqlite3.IntegrityError, "UNIQUE constraint failed"):
                registry.create_identity(creation("same-id"))
            self.assertEqual(registry.get_population()["living"], 1)
            self.assertEqual(len(registry.get_events("same-id")), 1)

    def test_terminal_transition_updates_population_and_preserves_an_attributable_audit(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("terminal-id", identityClass="investigator"))
            result = registry.mark_terminal({
                "id": "terminal-id", "reason": "death", "actorId": "registrar-1", "authorityReference": "death-record-1",
                "occurredAt": "2026-09-16T13:00:00.000Z", "details": {"source": "vital-record"},
            })
            self.assertIs(result["living"], False)
            self.assertEqual(registry.get_population()["living"], 0)
            self.assertEqual([event["eventType"] for event in registry.get_events("terminal-id")], ["created", "terminal"])
            with self.assertRaisesRegex(LookupError, "Living identity not found"):
                registry.mark_terminal({
                    "id": "terminal-id", "reason": "again", "actorId": "registrar-1", "authorityReference": "record-2",
                    "occurredAt": "2026-09-16T14:00:00.000Z",
                })

    def test_audit_failure_rolls_the_identity_insertion_back(self):
        with PopulationRegistry() as registry:
            registry.database.execute("""
                CREATE TRIGGER reject_test_audit BEFORE INSERT ON population_events
                BEGIN SELECT RAISE(ABORT, 'simulated audit failure'); END
            """)
            with self.assertRaisesRegex(sqlite3.Error, "simulated audit failure"):
                registry.create_identity(creation("rolled-back"))
            self.assertIsNone(registry.get_identity("rolled-back"))
            self.assertEqual(registry.get_population(), {"living": 0, "ceiling": 300, "available": 300})

    def test_all_identity_classes_share_the_global_ceiling(self):
        with PopulationRegistry() as registry:
            fill(registry, POPULATION_CEILING - 1)
            registry.create_identity(creation("hidden-investigator", identityClass="investigator"))
            with self.assertRaisesRegex(ValueError, "population ceiling"):
                registry.create_identity(creation("cra-over-cap", identityClass="cra"))
            self.assertIs(registry.has_capacity(), False)

    def test_jon_315_population_ids_and_attribution_use_the_same_control_character_policy_before_any_write(self):
        # The JavaScript test also refuses an array with holes; a Python list cannot have holes.
        with PopulationRegistry() as registry:
            for bad in ["a\nb", "a\u0000b", "a\u0085b", "a\u009fb", " padded ", "x" * 257]:
                for field in ["id", "division", "createdBy", "authorityReference"]:
                    with self.subTest(bad=bad[:12], field=field), self.assertRaises(TypeError):
                        registry.create_identity(creation("p1", **{field: bad}))
                    self.assertEqual(registry.get_population()["living"], 0)
            registry.create_identity(creation("p1"))
            for field in ["id", "actorId", "authorityReference"]:
                with self.subTest(field=field), self.assertRaises(TypeError):
                    registry.mark_terminal(terminal(**{field: "a\u0085b"}))
                self.assertIs(registry.get_identity("p1")["living"], True)


class PopulationRegistryPortTest(unittest.TestCase):
    """Behaviour the port pins down that the JavaScript tests did not cover."""

    def test_schema_is_the_same_file_as_the_javascript_schema(self):
        python_schema = ROOT / "src" / "concord" / "population" / "migrations" / "001_population.sql"
        javascript_schema = ROOT / "src" / "population" / "migrations" / "001_population.sql"
        if not javascript_schema.exists():
            self.skipTest("the JavaScript registry has been removed")
        self.assertEqual(python_schema.read_bytes(), javascript_schema.read_bytes())

    def test_database_refuses_plain_over_cap_inserts_updates_and_deletes_without_this_class(self):
        # This does not cover every raw write: see test_known_schema_gap_is_recorded.
        with tempfile.TemporaryDirectory(prefix="concord-population-") as directory:
            filename = str(Path(directory) / "population.sqlite")
            with PopulationRegistry(filename) as registry:
                fill(registry, POPULATION_CEILING)
            raw = sqlite3.connect(filename)
            try:
                row = ("intruder", "d", "ordinary", "founding", "x", "y", AT)
                with self.assertRaisesRegex(sqlite3.Error, "population ceiling of 300 reached"):
                    raw.execute("INSERT INTO population_identities (id, division, identity_class, creation_route,"
                                " created_by, authority_reference, created_at) VALUES (?,?,?,?,?,?,?)", row)
                with self.assertRaisesRegex(sqlite3.Error, "append-only"):
                    raw.execute("DELETE FROM population_events")
                with self.assertRaisesRegex(sqlite3.Error, "append-only"):
                    raw.execute("UPDATE population_events SET actor_id = 'someone-else'")
                with self.assertRaisesRegex(sqlite3.Error, "immutable"):
                    raw.execute("UPDATE population_identities SET division = 'elsewhere' WHERE id = 'identity-0'")
            finally:
                raw.close()

    def test_known_schema_gap_is_recorded(self):
        # A writer with its own connection can still replace an event row. The schema is shared
        # with the JavaScript version and is not changed by this port; this test pins the gap so
        # that closing it later is a visible change.
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1"))
            registry.database.execute(
                "INSERT OR REPLACE INTO population_events (identity_id, event_type, actor_id,"
                " authority_reference, occurred_at, details) VALUES ('p1', 'created', 'someone-else', 'y', ?, '{}')",
                (AT,),
            )
            self.assertEqual(registry.get_events("p1")[0]["actorId"], "someone-else")

    def test_journaling_cannot_be_switched_off_to_defeat_rollback(self):
        with PopulationRegistry() as registry:
            mode = registry.database.execute("PRAGMA journal_mode = OFF").fetchone()[0]
            self.assertNotEqual(mode.lower(), "off")
            registry.database.execute("""
                CREATE TRIGGER reject_test_audit BEFORE INSERT ON population_events
                BEGIN SELECT RAISE(ABORT, 'simulated audit failure'); END
            """)
            with self.assertRaises(sqlite3.Error):
                registry.create_identity(creation("p1"))
            self.assertEqual(registry.get_population()["living"], 0)

    def test_a_silently_skipped_audit_event_rolls_the_change_back(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1"))
            registry.database.execute("""
                CREATE TRIGGER skip_test_audit BEFORE INSERT ON population_events
                BEGIN SELECT RAISE(IGNORE); END
            """)
            with self.assertRaisesRegex(sqlite3.IntegrityError, "audit event was not recorded"):
                registry.create_identity(creation("p2"))
            with self.assertRaisesRegex(sqlite3.IntegrityError, "audit event was not recorded"):
                registry.mark_terminal(terminal())
            self.assertIsNone(registry.get_identity("p2"))
            self.assertIs(registry.get_identity("p1")["living"], True)
            self.assertEqual(len(registry.get_events("p1")), 1)
            self.assertIs(registry.database.in_transaction, False)

    def test_an_interrupt_as_the_transaction_begins_leaves_none_open(self):
        class InterruptAsBeginReturns:
            def __init__(self, database):
                self._database = database

            def __getattr__(self, name):
                return getattr(self._database, name)

            def execute(self, sql, *parameters):
                cursor = self._database.execute(sql, *parameters)
                if sql.startswith("BEGIN"):
                    raise KeyboardInterrupt
                return cursor

        for change in (lambda r: r.create_identity(creation("p2")), lambda r: r.mark_terminal(terminal())):
            with PopulationRegistry() as registry:
                registry.create_identity(creation("p1"))
                real = registry.database
                registry.database = InterruptAsBeginReturns(real)
                try:
                    with self.assertRaises(KeyboardInterrupt):
                        change(registry)
                finally:
                    registry.database = real
                self.assertIs(real.in_transaction, False)
                self.assertEqual(registry.get_population()["living"], 1)
                registry.create_identity(creation("p3"))

    def test_a_callers_own_open_transaction_is_refused_and_left_intact(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1"))
            registry.database.execute("CREATE TABLE callers_work (note TEXT)")
            registry.database.execute("BEGIN")
            registry.database.execute("INSERT INTO callers_work VALUES ('pending')")
            for change in (lambda: registry.create_identity(creation("p2")), lambda: registry.mark_terminal(terminal())):
                with self.assertRaisesRegex(sqlite3.OperationalError, "within a transaction"):
                    change()
                self.assertIs(registry.database.in_transaction, True)
            registry.database.execute("COMMIT")
            self.assertEqual(registry.database.execute("SELECT note FROM callers_work").fetchall(), [("pending",)])
            self.assertIsNone(registry.get_identity("p2"))
            self.assertIs(registry.get_identity("p1")["living"], True)

    def test_connection_settings_and_triggers_cannot_fake_or_hide_a_change(self):
        with PopulationRegistry() as registry:
            # An old SQLite setting that makes every write return a row.
            registry.database.execute("PRAGMA count_changes = ON")
            registry.create_identity(creation("p1"))
            registry.mark_terminal(terminal())
            self.assertEqual([event["eventType"] for event in registry.get_events("p1")], ["created", "terminal"])
        with PopulationRegistry() as registry:
            # A trigger that writes a row elsewhere and then silently skips the audit event.
            registry.database.execute("CREATE TABLE decoy (n INTEGER)")
            registry.database.execute("""
                CREATE TRIGGER skip_with_decoy BEFORE INSERT ON population_events
                BEGIN INSERT INTO decoy VALUES (1); SELECT RAISE(IGNORE); END
            """)
            with self.assertRaisesRegex(sqlite3.IntegrityError, "audit event was not recorded"):
                registry.create_identity(creation("p1"))
            self.assertIsNone(registry.get_identity("p1"))

    def test_details_are_stored_as_javascript_would_store_them(self):
        # Expected text taken from JSON.stringify in Node for the same values.
        cases = [
            ({"b": 1, "10": "ten", "2": "two", "07": "text key", "a": {"1": 1, "0": 0}},
             '{"2":"two","10":"ten","b":1,"07":"text key","a":{"0":0,"1":1}}'),
            ({"9" * 4301: 1, "4294967294": 2, "4294967295": 3, "1": 4},
             '{"1":4,"4294967294":2,"' + "9" * 4301 + '":1,"4294967295":3}'),
            ({"n": [1.0, -0.0, 0.1, 1e-7, 1.5e-7, 0.000001, 1e21, 1.5e21, 123456789012345680000.0, 1e300, -2.5, 5e-324]},
             '{"n":[1,0,0.1,1e-7,1.5e-7,0.000001,1e+21,1.5e+21,123456789012345680000,1e+300,-2.5,5e-324]}'),
            ({"big": 9007199254740994.0, "t": True, "f": False, "z": None, "s": 'a"b\\c\n\u0001'},
             '{"big":9007199254740994,"t":true,"f":false,"z":null,"s":"a\\"b\\\\c\\n\\u0001"}'),
        ]
        with PopulationRegistry() as registry:
            for index, (details, expected) in enumerate(cases):
                registry.create_identity(creation(f"p{index}", details=details))
                stored = registry.database.execute(
                    "SELECT details FROM population_events WHERE identity_id = ?", (f"p{index}",)
                ).fetchone()[0]
                self.assertEqual(stored, expected)
            for too_big in [2**53, -(2**53), 9007199254740993]:
                with self.subTest(too_big=too_big), self.assertRaises(TypeError):
                    registry.create_identity(creation("q", details={"n": too_big}))
            registry.create_identity(creation("q", details={"n": 2**53 - 1}))
            self.assertEqual(registry.get_events("q")[0]["details"], {"n": 2**53 - 1})

    def test_number_subclasses_and_deep_nesting_cannot_store_unreadable_details(self):
        import enum

        class Status(int, enum.Enum):
            OK = 1

            def __str__(self):
                return "Status.OK"

        class Ratio(float):
            def __repr__(self):
                return "Ratio"

        deep = {}
        cursor = deep
        for _ in range(600):
            cursor["a"] = {}
            cursor = cursor["a"]
        within = {}
        cursor = within
        for _ in range(62):
            cursor["a"] = {}
            cursor = cursor["a"]
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1", details={"status": Status.OK, "ratio": Ratio(0.5), "within": within}))
            stored = registry.database.execute("SELECT details FROM population_events").fetchone()[0]
            self.assertTrue(stored.startswith('{"status":1,"ratio":0.5,"within":{"a":'))
            self.assertEqual(registry.get_events("p1")[0]["details"]["status"], 1)
            with self.assertRaisesRegex(TypeError, "nested more than 64 levels"):
                registry.create_identity(creation("p2", details=deep))
            self.assertIsNone(registry.get_identity("p2"))

    def test_an_interrupted_rollback_is_undone_before_the_next_change(self):
        class InterruptTheRollback:
            def __init__(self, database):
                self._database = database

            def __getattr__(self, name):
                return getattr(self._database, name)

            def execute(self, sql, *parameters):
                if sql == "ROLLBACK":
                    raise KeyboardInterrupt
                return self._database.execute(sql, *parameters)

        with PopulationRegistry() as registry:
            registry.database.execute("""
                CREATE TRIGGER reject_test_audit BEFORE INSERT ON population_events
                WHEN NEW.identity_id = 'p1'
                BEGIN SELECT RAISE(FAIL, 'simulated audit failure'); END
            """)
            real = registry.database
            registry.database = InterruptTheRollback(real)
            try:
                with self.assertRaises(KeyboardInterrupt):
                    registry.create_identity(creation("p1"))
            finally:
                registry.database = real
            self.assertIs(real.in_transaction, True)  # the half-finished change is pending, not saved
            registry.create_identity(creation("p2"))
            self.assertIsNone(registry.get_identity("p1"))
            self.assertEqual(registry.get_population()["living"], 1)

    def test_stored_numbers_read_back_as_javascript_reads_them(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1"))
            registry.database.execute("DROP TRIGGER population_events_no_update")
            stored = '{"exact":9007199254740991,"rounded":9007199254740993,"negative":-9007199254740993,"decimal":1.5,"zero":-0}'
            registry.database.execute("UPDATE population_events SET details = ?", (stored,))
            details = registry.get_events("p1")[0]["details"]
            self.assertEqual(details, {"exact": 9007199254740991, "rounded": 9007199254740992.0,
                                       "negative": -9007199254740992.0, "decimal": 1.5, "zero": 0})
            self.assertEqual(str(details["zero"]), "-0.0")
            self.assertIsInstance(details["exact"], int)
            self.assertIsInstance(details["rounded"], float)

    def test_checks_run_in_the_javascript_order(self):
        with PopulationRegistry() as registry:
            # An unknown route is reported before a value only Python's stricter details check refuses.
            with self.assertRaisesRegex(ValueError, "creationRoute must be one of"):
                registry.create_identity(creation("p1", creationRoute="decree", details={"n": float("inf")}))
            # A details value that is not an object is reported before an unknown route, as in JavaScript.
            with self.assertRaisesRegex(TypeError, "details must be an object"):
                registry.create_identity(creation("p1", creationRoute="decree", details=[]))
            loop = {}
            loop["self"] = loop
            with self.assertRaisesRegex(TypeError, "details must not contain itself"):
                registry.create_identity(creation("p1", creationRoute="decree", details=loop))
            with self.assertRaisesRegex(TypeError, "createdAt must be a non-empty string"):
                registry.create_identity(creation("p1", createdAt="  "))
            with self.assertRaisesRegex(TypeError, "createdAt must be an ISO timestamp"):
                registry.create_identity(creation("p1", createdAt="yesterday"))

    def test_a_stored_number_too_long_for_python_is_still_readable(self):
        with PopulationRegistry() as registry:
            registry.create_identity(creation("p1"))
            registry.database.execute("DROP TRIGGER population_events_no_update")
            registry.database.execute("UPDATE population_events SET details = ?", ('{"n":' + "9" * 4301 + "}",))
            self.assertEqual(registry.get_events("p1")[0]["details"], {"n": float("inf")})

    def test_half_a_surrogate_pair_is_refused_before_any_write(self):
        with PopulationRegistry() as registry:
            for field in ["id", "division", "createdBy", "authorityReference"]:
                with self.subTest(field=field), self.assertRaises(TypeError):
                    registry.create_identity(creation("p1", **{field: "x\ud800"}))
            with self.assertRaises(TypeError):
                registry.create_identity(creation("p1", identityClass="x\ud800"))
            with self.assertRaises(TypeError):
                registry.create_identity(creation("p1", details={"note": "x\ud800"}))
            registry.create_identity(creation("p1"))
            with self.assertRaises(TypeError):
                registry.mark_terminal(terminal(reason="x\ud800"))
            self.assertIs(registry.get_identity("p1")["living"], True)
            self.assertIs(registry.database.in_transaction, False)

    def test_reopening_the_database_keeps_identities_and_history(self):
        with tempfile.TemporaryDirectory(prefix="concord-population-") as directory:
            filename = str(Path(directory) / "population.sqlite")
            with PopulationRegistry(filename) as registry:
                registry.create_identity(creation("p1", details={"note": "caf\u00e9", "list": [1, 2.5, None, True]}))
                registry.mark_terminal(terminal(occurredAt="2026-09-16T13:00:00.000Z"))
            with PopulationRegistry(filename) as reopened:
                self.assertEqual(reopened.get_identity("p1")["terminalReason"], "death")
                events = reopened.get_events("p1")
                self.assertEqual([event["sequence"] for event in events], [1, 2])
                self.assertEqual(events[0]["details"], {"note": "caf\u00e9", "list": [1, 2.5, None, True]})
                with self.assertRaisesRegex(sqlite3.Error, "terminal state is final"):
                    reopened.database.execute("UPDATE population_identities SET terminal_reason = 'undone' WHERE id = 'p1'")
                # A dead identity's id can never be reused.
                with self.assertRaisesRegex(sqlite3.IntegrityError, "UNIQUE constraint failed"):
                    reopened.create_identity(creation("p1"))
                self.assertEqual(reopened.get_population()["living"], 0)

    def test_refused_inputs_write_nothing(self):
        with PopulationRegistry() as registry:
            bad_inputs = [
                None, "p1", creation("p1", identityClass="  "), creation("p1", identityClass=7),
                creation("p1", createdAt="2026-09-16"), creation("p1", createdAt="2026-09-16T12:00:00Z"),
                creation("p1", createdAt="2026-02-30T12:00:00.000Z"), creation("p1", createdAt=1789000000000),
                creation("p1", details=[]), creation("p1", details="note"), creation("p1", details={"when": object()}),
                creation("p1", details={"n": float("nan")}), creation("p1", details={1: "numeric key"}),
                creation("p1", details={"t": (1, 2)}),
            ]
            for bad in bad_inputs:
                with self.subTest(bad=repr(bad)[:60]), self.assertRaises(TypeError):
                    registry.create_identity(bad)
            loop = {}
            loop["self"] = loop
            with self.assertRaises(TypeError):
                registry.create_identity(creation("p1", details=loop))
            with self.assertRaisesRegex(ValueError, "creationRoute must be one of"):
                registry.create_identity(creation("p1", creationRoute="decree"))
            self.assertEqual(registry.get_population()["living"], 0)
            self.assertIsNone(registry.get_identity("p1"))
            for amount in [-1, 1.0, True, "1", None]:
                with self.subTest(amount=amount), self.assertRaises(ValueError):
                    registry.has_capacity(amount)
            self.assertIs(registry.has_capacity(300), True)
            self.assertIs(registry.has_capacity(301), False)
            self.assertEqual(CREATION_ROUTES, ("founding", "executive_authorization", "agent_petition"))
            with self.assertRaises(TypeError):
                registry.get_identity(" padded ")
            with self.assertRaises(LookupError):
                registry.mark_terminal(terminal("nobody"))

    def test_text_with_a_nul_character_is_refused(self):
        # Node 22 reads such text back cut off at the NUL, so it is never stored.
        with PopulationRegistry() as registry:
            with self.assertRaisesRegex(TypeError, "NUL"):
                registry.create_identity(creation("p1", identityClass="ordinary\x00investigator"))
            self.assertIsNone(registry.get_identity("p1"))
            self.assertEqual(registry.get_events("p1"), [])
            registry.create_identity(creation("p1"))
            with self.assertRaisesRegex(TypeError, "NUL"):
                registry.mark_terminal(terminal("p1", reason="death\x00confirmed"))
            self.assertIsNone(registry.get_identity("p1")["terminalAt"])
            self.assertEqual(len(registry.get_events("p1")), 1)
            registry.create_identity(creation("p2", details={"note": "a\x00b"}))
            self.assertEqual(registry.get_events("p2")[0]["details"], {"note": "a\x00b"})



if __name__ == "__main__":
    unittest.main()
