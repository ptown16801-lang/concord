"""Tests for the bootstrap impeachment service, part 1: replay, ``OPEN``, ``READ`` and the shared checks.

``ImpeachmentServiceTest`` carries over the tests and test halves in
``test/bootstrap-impeachment.test.js`` that part 1 reaches (see
``tests/PORT_MAP.csv``). The signed-command authenticator is replaced by a
stand-in, ``command_authenticator``, that checks a principal's configured
permissions and an HMAC binding the credential to the command.
``ImpeachmentServicePortTest`` covers what the JavaScript file reached only
through later commands, case journals written by the JavaScript, and the
Python-only rules.

``Fixture`` is the JavaScript test's ``fixture``: a store in a temporary file,
the snapshot sources, ballots and evidence adapters, and the helpers the later
parts of the port use.
"""

import asyncio
import copy
import hashlib
import hmac
import json
import math
import os
import sqlite3
import tempfile
import types
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from concord.governance import impeachment_store
from concord.governance.bootstrap_impeachment import (
    MISSING,
    BootstrapImpeachmentError,
    canonical,
    digest,
    fail,
    require_id,
    seed_commitment,
)
from concord.governance.impeachment_service import BootstrapImpeachmentService, replay_impeachment
from concord.governance.impeachment_store import ImpeachmentStore
from concord.javascript import parse_json
from tests.governance.test_bootstrap_impeachment import snapshot, valid

FIXTURE = Path(__file__).parent / "fixtures" / "impeachment_service_javascript.json"
PERMISSIONS = [
    "OPEN",
    "READ",
    "COMMIT_SEED",
    "ENTER_STAGE",
    "CLOSE_STAGE",
    "POST_FREEZE_WAIT",
    "RESOLVE_REVIEW",
    "ELIGIBILITY",
]
KEY = b"test key, not a secret"
NOW = "2026-12-12T00:00:00.000Z"


def _signature(key, command):
    return hmac.new(key, canonical(command).encode("utf-8"), hashlib.sha256).hexdigest()


def command_authenticator(principals):
    """Stand-in for ``createCommandAuthenticator`` (not ported): an HMAC over the command's canonical
    text takes the place of the Ed25519 signature. Keys and permissions come from this configuration,
    never from the command."""
    trusted = {require_id(name): (p["key"], set(p["permissions"])) for name, p in principals.items()}

    def authenticate(command, credential):
        name = credential.get("principalId") if isinstance(credential, dict) else None
        authority = trusted.get(name) if isinstance(name, str) else None
        kind = command.get("type")
        if authority is None or not isinstance(kind, str) or kind not in authority[1]:
            fail("UNAUTHORIZED")
        signature = credential.get("signature")
        try:
            expected = _signature(authority[0], command)
        except BootstrapImpeachmentError:
            fail("UNAUTHORIZED")
        if not isinstance(signature, str) or not signature.isascii() or not hmac.compare_digest(signature, expected):
            fail("UNAUTHORIZED")
        return {"id": name}

    return authenticate


def discrepancy_receipt(state):
    """The independent reviewer's receipt for a source hold (used from part 2 on)."""
    return {
        "caseId": state["caseId"],
        "stage": state["stage"],
        "discrepancyVersion": state["inputDiscrepancy"]["version"],
        "reviewedStateVersion": state["version"],
        "resolution": "RESUME",
        "reviewerId": "independent-reviewer",
        "authorityReference": "competent-authority:1",
        "sourceEventId": f"resolution:{state['version']}",
        "independentlyAuthorized": True,
        "competent": True,
    }


# The JavaScript test's discrepancyReview: the service calls review.assess(state, commandType, db).
discrepancy_review = SimpleNamespace(assess=lambda state, command_type, database: discrepancy_receipt(state))


class Fixture:
    """The JavaScript test's ``fixture(t, s, options)``."""

    def __init__(self, case, s=None, *, sources=None, review=MISSING, authenticate=None):
        folder = tempfile.TemporaryDirectory()
        case.addCleanup(folder.cleanup)
        self.filename = os.path.join(folder.name, "authority.sqlite")
        self.store = ImpeachmentStore(self.filename)
        case.addCleanup(lambda: self.store.close())
        self.s = snapshot() if s is None else s
        self.authenticate = authenticate or command_authenticator({"clerk": {"key": KEY, "permissions": PERMISSIONS}})
        self.sources = sources or SimpleNamespace(
            capture=lambda state, database: copy.deepcopy(self.s),
            validate_assignment=lambda identity_id, *rest: valid(identity_id),
            assignment_reason_codes=lambda state, database: copy.deepcopy(self.s["assignmentValidation"]),
        )
        self.ballots = SimpleNamespace(
            close=lambda state, database: {
                "caseId": state["caseId"],
                "stage": state["stage"],
                "panelDigest": digest(state["panels"][state["stage"]]),
                "closed": True,
                "quorumSatisfied": True,
                "sourceEventId": f"ballot:{state['stage']}",
                "ballots": [{"identityId": i, "vote": "YES"} for i in state["panels"][state["stage"]]["roster"]],
            }
        )
        self.evidence = SimpleNamespace(
            assess=lambda state, database: {
                "caseId": state["caseId"],
                "panelDigest": digest(state["panels"]["TRIAL"]),
                "standard": "CLEAR_AND_CONVINCING",
                "satisfied": True,
                "sourceEventId": "proof:1",
            }
        )
        self.review = review
        self.service = self.make()
        self.sequence = 0

    def make(self):
        return BootstrapImpeachmentService(
            event_store=self.store,
            authenticate=self.authenticate,
            sources=self.sources,
            ballots=self.ballots,
            evidence=self.evidence,
            review=self.review,
        )

    def restart(self):
        self.store.close()
        self.store = ImpeachmentStore(self.filename)
        self.service = self.make()

    @staticmethod
    def credential(command):
        return {"principalId": "clerk", "signature": _signature(KEY, command)}

    def command(self, kind, **extra):
        self.sequence += 1
        return {
            "type": kind,
            "caseId": "case",
            "commandId": f"command{self.sequence}",
            "expectedVersion": len(self.store.load("case:case")),
            **extra,
        }

    def execute(self, command):
        return self.service.execute(command, self.credential(command))

    def run(self, kind, **extra):
        return self.execute(self.command(kind, **extra))

    def empanel(self, seed="seed"):
        self.run("COMMIT_SEED", seedCommitment=seed_commitment(seed))
        return self.run("ENTER_STAGE", seed=seed)


class ServiceCase(unittest.TestCase):
    def fixture(self, s=None, **options):
        return Fixture(self, s, **options)

    def code(self, call):
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            call()
        return caught.exception.code

    def assert_same_data(self, actual, expected):
        self.assertEqual(canonical(actual), canonical(expected))

    def recorded_case(self, name, authenticate=None):
        """A copy of one case file the JavaScript wrote, with a service on it."""
        recorded = parse_json(FIXTURE.read_text())["cases"][name]
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        filename = os.path.join(folder.name, "authority.sqlite")
        database = sqlite3.connect(filename)
        database.executescript(recorded["dump"])
        database.close()
        store = ImpeachmentStore(filename)
        self.addCleanup(lambda: store.close())
        service = BootstrapImpeachmentService(
            event_store=store,
            authenticate=authenticate or (lambda command, credential: credential),
            sources=SimpleNamespace(capture=lambda *a: fail("NOT_USED"), validate_assignment=valid),
        )
        return recorded, store, service, filename


class ImpeachmentServiceTest(ServiceCase):
    def test_authenticated_commands_bind_payload_and_permission_replay_is_durable_and_changed_reuse_is_rejected(self):
        f = self.fixture()
        cmd = f.command("OPEN", accusedId="accused")
        forged = {"principalId": "clerk", "authentication": True, "signature": "fake"}
        self.assertEqual(self.code(lambda: f.service.execute(cmd, forged)), "UNAUTHORIZED")
        self.assertEqual(
            self.code(lambda: f.service.execute({**cmd, "accusedId": "other"}, f.credential(cmd))), "UNAUTHORIZED"
        )
        first = f.execute(cmd)
        f.restart()
        self.assertEqual(f.execute(cmd), first)
        self.assertEqual(self.code(lambda: f.execute({**cmd, "accusedId": "other"})), "COMMAND_ID_CONFLICT")
        self.assertEqual(
            self.code(lambda: f.run("COMMIT_SEED", expectedVersion=0, seedCommitment=seed_commitment("seed"))),
            "VERSION_CONFLICT",
        )

    def test_sqlite_history_rejects_update_delete_key_replacement_and_rowid_replacement(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        database = sqlite3.connect(f.filename)
        self.addCleanup(database.close)
        for statement in [
            "UPDATE impeachment_events SET body='{}'",
            "DELETE FROM impeachment_events",
            "INSERT OR REPLACE INTO impeachment_events VALUES ('case:case',1,'{}')",
            "INSERT OR REPLACE INTO impeachment_events(rowid,stream,version,body) VALUES (1,'else',5,'{}')",
        ]:
            with self.subTest(statement=statement), self.assertRaises(sqlite3.Error):
                database.execute(statement)

    def test_jon_261_p3_principal_values_must_be_plain_identifiers_before_they_are_frozen(self):
        # The service half of the JavaScript test; the calculator half is in test_bootstrap_impeachment.py.
        f = self.fixture(snapshot(8))
        f.run("OPEN", accusedId="accused")
        odd = BootstrapImpeachmentService(
            event_store=f.store, authenticate=lambda command, credential: {"id": " clerk "}, sources=f.sources
        )
        self.assertEqual(
            self.code(lambda: odd.execute({"type": "READ", "caseId": "case", "commandId": "c1"}, {})), "UNAUTHORIZED"
        )

    def test_9acf249_review_p3_command_ids_with_control_characters_are_refused(self):
        # The command half of the JavaScript test; the authority-name half needs COMMIT_SEED (part 2).
        f = self.fixture(snapshot(17))
        for extra in [
            {"caseId": "case\nX"},
            {"caseId": "case\u0000"},
            {"accusedId": "accu\u0000sed"},
            {"commandId": "c\r1"},
        ]:
            with self.subTest(extra=extra):
                cmd = {**f.command("OPEN", accusedId="accused"), **extra}
                self.assertEqual(self.code(lambda cmd=cmd: f.execute(cmd)), "INVALID_IDENTIFIER")
        self.assertEqual(f.store.load("case:case"), [])
        self.assertEqual(f.run("OPEN", accusedId="accused")["status"], "REPORTED")

    def test_s15_s18_persisted_stage_stays_frozen_across_staffing_conflict_changes_and_restart(self):
        # The last assertions: after restart a convicted case reads as CONVICTED and refuses CLOSE_STAGE. The case
        # is the one the JavaScript wrote (snapshot(8)); opening its file is the restart. The frozen-panel and
        # trial assertions before them need parts 2 and 3.
        clerk = command_authenticator({"clerk": {"key": KEY, "permissions": PERMISSIONS}})
        _, store, service, _ = self.recorded_case("convicted", authenticate=clerk)
        before = store.load("case:convicted")
        read = {"type": "READ", "caseId": "convicted", "commandId": "read"}
        self.assertEqual(service.execute(read, Fixture.credential(read))["status"], "CONVICTED")
        close = {"type": "CLOSE_STAGE", "caseId": "convicted", "commandId": "close", "expectedVersion": len(before)}
        self.assertEqual(self.code(lambda: service.execute(close, Fixture.credential(close))), "CASE_TERMINAL")
        self.assertEqual(store.load("case:convicted"), before)

    def f1_hold_refuses_fresh_commands_across_restart(self, stage, origin):
        # The part of "F1 <stage> <origin> discrepancy requires independent resolution across restart" before the
        # review: the hold the JavaScript journaled survives a restart and refuses a fresh commitment and stage
        # entry without writing. The RESOLVE_REVIEW assertions need part 2.
        name = f"f1-{stage.lower()}-{origin}"
        clerk = command_authenticator({"clerk": {"key": KEY, "permissions": PERMISSIONS}})
        _, store, service, _ = self.recorded_case(name, authenticate=clerk)
        history = store.load(f"case:{name}")
        read = {"type": "READ", "caseId": name, "commandId": "read"}
        self.assertEqual(service.execute(read, Fixture.credential(read))["status"], f"{stage}_INPUT_DISCREPANCY_REVIEW")
        for number, (kind, extra) in enumerate(
            [("COMMIT_SEED", {"seedCommitment": seed_commitment("fresh")}), ("ENTER_STAGE", {"seed": "initial"})]
        ):
            command = {"type": kind, "caseId": name, "commandId": f"fresh{number}", "expectedVersion": len(history)}
            command.update(extra)
            with self.subTest(kind=kind):
                self.assertEqual(
                    self.code(lambda c=command: service.execute(c, Fixture.credential(c))),
                    "INDEPENDENT_REVIEW_REQUIRED",
                )
                self.assertEqual(store.load(f"case:{name}"), history)

    def test_f1_accusation_capture_discrepancy_requires_independent_resolution_across_restart(self):
        self.f1_hold_refuses_fresh_commands_across_restart("ACCUSATION", "capture")

    def test_f1_accusation_plan_discrepancy_requires_independent_resolution_across_restart(self):
        self.f1_hold_refuses_fresh_commands_across_restart("ACCUSATION", "plan")

    def test_f1_trial_capture_discrepancy_requires_independent_resolution_across_restart(self):
        self.f1_hold_refuses_fresh_commands_across_restart("TRIAL", "capture")

    def test_f1_trial_plan_discrepancy_requires_independent_resolution_across_restart(self):
        self.f1_hold_refuses_fresh_commands_across_restart("TRIAL", "plan")

    def test_p2_an_unstamped_event_has_no_journal_reference_to_cite(self):
        # The last assertion of "P2 the journaled frozen panels attribute ACCUSED and prior participation to the
        # case events"; the rest needs ENTER_STAGE and CLOSE_STAGE (parts 2 and 3).
        state = replay_impeachment([{"type": "CASE_OPENED", "caseId": "case", "accusedId": "accused"}])
        self.assertNotIn("accusedSourceEventId", state)

    def test_missing_proof_malformed_ballots_and_post_freeze_replacement_cannot_invent_authority(self):
        # The replacement assertion, against an accusation panel the JavaScript empaneled (snapshot(8), as in the
        # JavaScript test); the post-freeze and ballot assertions need part 3.
        clerk = command_authenticator({"clerk": {"key": KEY, "permissions": PERMISSIONS}})
        recorded, store, service, _ = self.recorded_case("waiting", authenticate=clerk)
        self.assertEqual(recorded["state"]["status"], "ACCUSATION_EMPANELED")
        before = store.load("case:waiting")
        command = {
            "type": "REPLACE_PARTICIPANT",
            "caseId": "waiting",
            "commandId": "replace",
            "expectedVersion": len(before),
            "participantId": "p1",
        }
        self.assertEqual(self.code(lambda: service.execute(command, Fixture.credential(command))), "UNAUTHORIZED")
        self.assertEqual(store.load("case:waiting"), before)


def _planned(stage, status, version, **plan):
    return {
        "type": "STAGE_PLANNED",
        "stage": stage,
        "version": version,
        "actorId": "clerk",
        "plan": {"status": status, **plan},
    }


OPENED = {"type": "CASE_OPENED", "caseId": "case", "accusedId": "accused", "version": 1}


def any_command(command, credential):
    """Lets every command type through, so the service's own checks are reached."""
    return {"id": "clerk"}


class ImpeachmentServicePortTest(ServiceCase):
    def fixture(self, s=None, **options):
        return Fixture(self, s, **{"authenticate": any_command, **options})

    # --- construction --------------------------------------------------------------------------------------

    def test_the_constructor_requires_a_durable_store_an_authenticator_and_both_sources(self):
        f = self.fixture()
        good = {"event_store": f.store, "authenticate": f.authenticate, "sources": f.sources}
        bare_store = SimpleNamespace(transact=f.store.transact, load=f.store.load)
        for change, code in [
            ({"event_store": MISSING}, "DURABLE_STORE_REQUIRED"),
            ({"event_store": None}, "DURABLE_STORE_REQUIRED"),
            (
                {"event_store": {"transact": f.store.transact, "remember_source": f.store.remember_source}},
                "DURABLE_STORE_REQUIRED",
            ),
            ({"event_store": bare_store}, "DURABLE_STORE_REQUIRED"),
            ({"authenticate": MISSING}, "AUTHENTICATOR_REQUIRED"),
            ({"authenticate": "clerk"}, "AUTHENTICATOR_REQUIRED"),
            ({"sources": MISSING}, "AUTHORITATIVE_SOURCES_REQUIRED"),
            ({"sources": SimpleNamespace(capture=f.sources.capture)}, "AUTHORITATIVE_SOURCES_REQUIRED"),
            ({"sources": SimpleNamespace(capture=None, validate_assignment=valid)}, "AUTHORITATIVE_SOURCES_REQUIRED"),
            ({"event_store": None, "authenticate": None, "sources": None}, "DURABLE_STORE_REQUIRED"),
            ({"authenticate": None, "sources": None}, "AUTHENTICATOR_REQUIRED"),
        ]:
            with self.subTest(change=change):
                self.assertEqual(
                    self.code(lambda change=change: BootstrapImpeachmentService(**{**good, **change})), code
                )
        self.assertEqual(self.code(BootstrapImpeachmentService), "DURABLE_STORE_REQUIRED")
        # Ballots, evidence and review are optional until a command needs them.
        BootstrapImpeachmentService(**good)
        # As in JavaScript, the constructor does not ask for load; READ then fails.
        no_load = SimpleNamespace(transact=f.store.transact, remember_source=f.store.remember_source)
        reading = BootstrapImpeachmentService(**{**good, "event_store": no_load})
        with self.assertRaises(AttributeError):
            reading.execute({"type": "READ", "caseId": "case", "commandId": "r"}, {})

    # --- OPEN and READ -------------------------------------------------------------------------------------

    def test_open_journals_the_case_and_read_replays_it_without_writing(self):
        f = self.fixture()
        with mock.patch.object(impeachment_store, "_now", return_value=NOW):
            opened = f.run("OPEN", accusedId="accused", note="kept in the request, not the event")
        self.assertEqual(
            f.store.load("case:case"),
            [
                {
                    "type": "CASE_OPENED",
                    "caseId": "case",
                    "accusedId": "accused",
                    "actorId": "clerk",
                    "commandId": "command1",
                    "recordedAt": NOW,
                    "version": 1,
                }
            ],
        )
        expected = {
            "caseId": "case",
            "accusedId": "accused",
            "status": "REPORTED",
            "stage": "ACCUSATION",
            "panels": {},
            "commitments": {},
            "accusationParticipants": [],
            "version": 1,
            "decisions": [],
            "accusedSourceEventId": "impeachment-event:case:case:1",
        }
        self.assertEqual(opened, expected)
        self.assertEqual(list(opened), list(expected))
        # READ needs no expected version and writes nothing, not even a recorded answer.
        self.assertEqual(
            f.service.execute(read := {"type": "READ", "caseId": "case", "commandId": "r"}, f.credential(read)),
            expected,
        )
        self.assertEqual(f.store.load("case:case")[-1]["version"], 1)
        rows = sqlite3.connect(f.filename)
        self.addCleanup(rows.close)
        self.assertEqual(rows.execute("SELECT command_id FROM impeachment_commands").fetchall(), [("command1",)])

    def test_open_checks_the_case_before_the_accused_and_refuses_an_unusable_accused(self):
        f = self.fixture()
        for accused in [MISSING, None, "", " accused", "a\u0085b", 7, "\ud800"]:
            with self.subTest(accused=accused):
                extra = {} if accused is MISSING else {"accusedId": accused}
                self.assertEqual(self.code(lambda extra=extra: f.run("OPEN", **extra)), "INVALID_IDENTIFIER")
        self.assertEqual(f.store.load("case:case"), [])
        f.run("OPEN", accusedId="accused")
        self.assertEqual(self.code(lambda: f.run("OPEN", accusedId="accused")), "CASE_EXISTS")
        self.assertEqual(self.code(lambda: f.run("OPEN", accusedId=" bad")), "CASE_EXISTS")
        self.assertEqual(len(f.store.load("case:case")), 1)

    def test_cases_are_separate_streams(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        other = f.run("OPEN", caseId="other", accusedId="p1", expectedVersion=0)
        self.assertEqual((other["caseId"], other["accusedId"], other["version"]), ("other", "p1", 1))
        self.assertEqual(other["accusedSourceEventId"], "impeachment-event:case:other:1")
        self.assertEqual(len(f.store.load("case:case")), 1)

    def test_a_missing_case_is_not_found_and_nothing_is_written(self):
        f = self.fixture()
        self.assertEqual(self.code(lambda: f.run("READ")), "CASE_NOT_FOUND")
        for kind in ["COMMIT_SEED", "CLOSE_STAGE", "RESOLVE_REVIEW", "REPLACE_PARTICIPANT"]:
            with self.subTest(kind=kind):
                self.assertEqual(self.code(lambda kind=kind: f.run(kind)), "CASE_NOT_FOUND")
        self.assertEqual(f.store.load("case:case"), [])

    # --- authentication ------------------------------------------------------------------------------------

    def test_identifiers_are_checked_before_authentication_and_the_principal_after(self):
        calls = []

        def authenticate(command, credential):
            calls.append((command, credential))
            return credential

        f = self.fixture()
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=authenticate, sources=f.sources)
        for command in [{"type": "READ", "commandId": "c"}, {"type": "READ", "caseId": "case", "commandId": 1}]:
            self.assertEqual(
                self.code(lambda command=command: service.execute(command, {"id": "clerk"})), "INVALID_IDENTIFIER"
            )
        self.assertEqual(calls, [])
        with self.assertRaises(TypeError):
            service.execute(None, {"id": "clerk"})
        for principal in [
            None,
            MISSING,
            False,
            0,
            "",
            {},
            {"id": ""},
            {"id": " clerk"},
            {"id": 7},
            ["clerk"],
            "clerk",
            {"id": "\ud800"},
        ]:
            with self.subTest(principal=principal):
                command = {"type": "OPEN", "caseId": "case", "commandId": "c", "expectedVersion": 0, "accusedId": "a"}
                self.assertEqual(self.code(lambda p=principal, c=command: service.execute(c, p)), "UNAUTHORIZED")
        self.assertEqual(f.store.load("case:case"), [])
        # A credential left out reaches the authenticator as MISSING.
        calls.clear()
        self.assertEqual(
            self.code(lambda: service.execute({"type": "READ", "caseId": "case", "commandId": "c"})), "UNAUTHORIZED"
        )
        self.assertIs(calls[0][1], MISSING)

    def test_the_authenticator_sees_a_copy_and_its_refusal_or_error_propagates(self):
        seen = []

        def authenticate(command, credential):
            seen.append(command)
            command["accusedId"] = "changed by the authenticator"
            command["type"] = "READ"
            return {"id": "clerk", "roles": ["clerk"]}

        f = self.fixture()
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=authenticate, sources=f.sources)
        sent = {"type": "OPEN", "caseId": "case", "commandId": "c", "expectedVersion": 0, "accusedId": "accused"}
        before = copy.deepcopy(sent)
        state = service.execute(sent, {})
        self.assertEqual(sent, before)
        self.assertEqual((state["accusedId"], state["version"]), ("accused", 1))
        # The service works on its own copy: a caller's object changed during authentication does not count.
        callers = {"type": "OPEN", "caseId": "other", "commandId": "c", "expectedVersion": 0, "accusedId": "accused"}

        def change_callers_object(command, credential):
            callers.update(type="REPLACE_PARTICIPANT", accusedId="someone else")
            return {"id": "clerk"}

        changing = BootstrapImpeachmentService(
            event_store=f.store, authenticate=change_callers_object, sources=f.sources
        )
        self.assertEqual(changing.execute(callers, {})["accusedId"], "accused")
        # The request digest covers the whole principal the authenticator returned.
        prior = sqlite3.connect(f.filename)
        self.addCleanup(prior.close)
        stored = prior.execute(
            "SELECT digest FROM impeachment_commands WHERE stream='case:case' AND command_id='c'"
        ).fetchone()[0]
        self.assertEqual(
            stored,
            digest({"command": {**before, "stream": "case:case"}, "principal": {"id": "clerk", "roles": ["clerk"]}}),
        )

        def refuse(command, credential):
            raise RuntimeError("authenticator crashed")

        crashing = BootstrapImpeachmentService(event_store=f.store, authenticate=refuse, sources=f.sources)
        with self.assertRaisesRegex(RuntimeError, "crashed"):
            crashing.execute({"type": "READ", "caseId": "case", "commandId": "c"}, {})

    def test_an_awaitable_principal_is_refused_without_running_it(self):
        async def principal():
            return {"id": "clerk"}

        made = []

        def authenticate(command, credential):
            made.append(principal())
            return made[-1]

        f = self.fixture()
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=authenticate, sources=f.sources)
        command = {"type": "OPEN", "caseId": "case", "commandId": "c", "expectedVersion": 0, "accusedId": "a"}
        self.assertEqual(self.code(lambda: service.execute(command, {})), "UNAUTHORIZED")
        self.assertIsNone(made[0].cr_frame)  # closed, never run
        self.assertEqual(f.store.load("case:case"), [])

        # Any other awaitable is refused without being touched: not closed, not run.
        touched = []

        class Unclosable:
            def __await__(self):
                yield

            def close(self):
                touched.append("close")

        class CloseProperty:
            def __await__(self):
                yield

            @property
            def close(self):
                touched.append("close property")
                raise RuntimeError("close property failed")

        class NoClose:
            def __await__(self):
                yield

        async def started_coroutine():
            try:
                await asyncio.sleep(0)
            finally:
                touched.append("finally")

        async def inner():
            return {"id": "clerk"}

        class PosingAsCoroutine:
            """Claims to be an unstarted coroutine through attributes it supplies itself."""

            def __init__(self):
                self.inner = inner()

            @property
            def __class__(self):
                return types.CoroutineType

            def __await__(self):
                return self.inner.__await__()

            cr_running = cr_suspended = False

            @property
            def cr_frame(self):
                # The wrapped coroutine's real frame, so the value looks unstarted, not closed.
                return self.inner.cr_frame

            @property
            def close(self):
                touched.append("posing close")
                raise RuntimeError("close property failed")

        class ClassProperty:
            def __await__(self):
                yield

            @property
            def __class__(self):
                touched.append("__class__")
                raise RuntimeError("__class__ failed")

        @types.coroutine
        def generator_coroutine():
            yield

        posing = PosingAsCoroutine()
        self.addCleanup(posing.inner.close)
        generator = generator_coroutine()
        started = started_coroutine()
        started.send(None)
        self.addCleanup(started.close)
        for value in [Unclosable(), CloseProperty(), NoClose(), started, posing, ClassProperty(), generator]:
            with self.subTest(value=type(value).__name__):
                refusing = BootstrapImpeachmentService(
                    event_store=f.store, authenticate=lambda c, cr, v=value: v, sources=f.sources
                )
                self.assertEqual(self.code(lambda s=refusing: s.execute(command, {})), "UNAUTHORIZED")
        self.assertEqual(touched, [])
        self.assertEqual(f.store.load("case:case"), [])

    def test_only_a_plain_dict_principal_is_accepted(self):
        class Principal(dict):
            pass

        class HidingMeta(type):
            """Reports an inheritance list without the class that defines __await__."""

            @property
            def __mro__(cls):
                return (object,)

        class HiddenAwait(dict, metaclass=HidingMeta):
            def __await__(self):
                return iter(())

        class RaisingMeta(type):
            @property
            def __mro__(cls):
                raise RuntimeError("__mro__ failed")

        class Raising(dict, metaclass=RaisingMeta):
            pass

        later = Principal(id="clerk")
        values = [Principal(id="clerk"), later, HiddenAwait(id="clerk"), Raising(id="clerk")]
        f = self.fixture()
        for value in values:
            with self.subTest(value=type(value).__name__):
                service = BootstrapImpeachmentService(
                    event_store=f.store, authenticate=lambda c, cr, v=value: v, sources=f.sources
                )
                self.assertEqual(self.code(lambda s=service: s.execute(f.command("READ"), {})), "UNAUTHORIZED")
                command = f.command("OPEN", accusedId="accused")
                self.assertEqual(self.code(lambda s=service, c=command: s.execute(c, {})), "UNAUTHORIZED")
        # An __await__ added to a class after a first check changes nothing: the class itself is refused.
        Principal.__await__ = lambda self: iter(())
        late = BootstrapImpeachmentService(event_store=f.store, authenticate=lambda c, cr: later, sources=f.sources)
        self.assertEqual(self.code(lambda: late.execute(f.command("OPEN", accusedId="accused"), {})), "UNAUTHORIZED")
        rows = sqlite3.connect(f.filename)
        self.addCleanup(rows.close)
        self.assertEqual(rows.execute("SELECT COUNT(*) FROM impeachment_commands").fetchone()[0], 0)
        self.assertEqual(f.store.load("case:case"), [])
        # The same content as a plain dict is accepted.
        plain = BootstrapImpeachmentService(
            event_store=f.store, authenticate=lambda c, cr: {"id": "clerk"}, sources=f.sources
        )
        self.assertEqual(plain.execute(f.command("OPEN", accusedId="accused"), {})["version"], 1)

    def test_a_principal_without_permission_is_refused_by_the_stand_in(self):
        f = self.fixture()
        reader = command_authenticator({"reader": {"key": KEY, "permissions": ["READ"]}})
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=reader, sources=f.sources)
        command = f.command("OPEN", accusedId="accused")
        credential = {"principalId": "reader", "signature": _signature(KEY, command)}
        self.assertEqual(self.code(lambda: service.execute(command, credential)), "UNAUTHORIZED")
        # A permitted command with a malformed signature is refused, not an error.
        clerk = BootstrapImpeachmentService(
            event_store=f.store,
            authenticate=command_authenticator({"clerk": {"key": KEY, "permissions": PERMISSIONS}}),
            sources=f.sources,
        )
        for signature in ["\u00e9", "", None, 7, "fake"]:
            with self.subTest(signature=signature):
                odd = {"principalId": "clerk", "signature": signature}
                self.assertEqual(self.code(lambda o=odd: clerk.execute(command, o)), "UNAUTHORIZED")
        self.assertEqual(f.store.load("case:case"), [])

    # --- the checks every other command passes first ------------------------------------------------------

    def journal(self, *events):
        """A case whose journal holds exactly these event bodies, as a trusted writer would add them."""
        f = self.fixture()
        f.store.transact(
            {"stream": "case:case", "commandId": "seeded", "expectedVersion": 0},
            {"id": "clerk"},
            lambda history, database: [{k: v for k, v in e.items() if k != "version"} for e in events],
        )
        return f

    def test_terminal_cases_refuse_every_write(self):
        for outcome in ["CHARGE_REJECTED", "ACQUITTED", "CONVICTED"]:
            f = self.journal(OPENED, {"type": "STAGE_DECIDED", "stage": "ACCUSATION", "outcome": outcome})
            before = f.store.load("case:case")
            for kind in [
                "COMMIT_SEED",
                "ENTER_STAGE",
                "CLOSE_STAGE",
                "RESOLVE_REVIEW",
                "POST_FREEZE_WAIT",
                "UNKNOWN",
                7,
            ]:
                with self.subTest(outcome=outcome, kind=kind):
                    self.assertEqual(self.code(lambda kind=kind, f=f: f.run(kind)), "CASE_TERMINAL")
            self.assertEqual(f.store.load("case:case"), before)
            self.assertEqual(f.run("READ")["status"], outcome)

    def test_a_source_hold_refuses_every_write_but_resolution(self):
        for hold in [
            {"type": "INPUT_DISCREPANCY", "stage": "ACCUSATION", "reason": "STALE_SOURCE", "discrepancySources": []},
            _planned("ACCUSATION", "ACCUSATION_INPUT_DISCREPANCY_REVIEW", 2, reason="INVALID_PARTICIPATION"),
        ]:
            f = self.journal(OPENED, hold)
            before = f.store.load("case:case")
            for kind in ["COMMIT_SEED", "ENTER_STAGE", "CLOSE_STAGE", "POST_FREEZE_WAIT", "REPLACE_PARTICIPANT"]:
                with self.subTest(hold=hold["type"], kind=kind):
                    self.assertEqual(self.code(lambda kind=kind, f=f: f.run(kind)), "INDEPENDENT_REVIEW_REQUIRED")
            with self.assertRaises(NotImplementedError):
                f.run("RESOLVE_REVIEW")
            self.assertEqual(f.store.load("case:case"), before)

    def test_an_unknown_command_is_refused_and_later_commands_are_not_yet_ported(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        before = f.store.load("case:case")
        for kind in ["REPLACE_PARTICIPANT", "open", "Read", None, 1, ["OPEN"], {"type": "OPEN"}, MISSING]:
            with self.subTest(kind=kind):
                extra = {} if kind is MISSING else {"type": kind}
                command = {**f.command("X"), **extra}
                if kind is MISSING:
                    del command["type"]
                self.assertEqual(self.code(lambda command=command: f.execute(command)), "UNKNOWN_COMMAND")
        for kind in ["COMMIT_SEED", "ENTER_STAGE", "CLOSE_STAGE", "POST_FREEZE_WAIT", "RESOLVE_REVIEW"]:
            with self.subTest(kind=kind), self.assertRaisesRegex(NotImplementedError, "not yet ported"):
                f.run(kind)
        self.assertEqual(f.store.load("case:case"), before)
        rows = sqlite3.connect(f.filename)
        self.addCleanup(rows.close)
        self.assertEqual(rows.execute("SELECT COUNT(*) FROM impeachment_commands").fetchone()[0], 1)

    def test_the_store_checks_come_before_the_case_checks(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        # A stale expected version is refused before the command type is looked at.
        self.assertEqual(self.code(lambda: f.run("NOT_A_COMMAND", expectedVersion=0)), "VERSION_CONFLICT")
        self.assertEqual(self.code(lambda: f.run("OPEN", accusedId="accused", expectedVersion=0)), "VERSION_CONFLICT")
        # Non-JSON content is refused by the request digest before anything else.
        self.assertEqual(self.code(lambda: f.run("OPEN", accusedId="accused", extra=float("nan"))), "INVALID_JSON")
        self.assertEqual(self.code(lambda: f.run("NOT_A_COMMAND", extra=(1, 2))), "INVALID_JSON")
        # The request digest nests the command two levels down, so 62 levels of extra data is the most it takes.
        nested = "x"
        for _ in range(62):
            nested = [nested]
        self.assertEqual(self.code(lambda: f.run("NOT_A_COMMAND", extra=nested)), "UNKNOWN_COMMAND")
        self.assertEqual(self.code(lambda: f.run("NOT_A_COMMAND", extra=[nested])), "INVALID_JSON")
        self.assertEqual(len(f.store.load("case:case")), 1)

    def test_large_integers_match_javascript_only_when_read_with_parse_json(self):
        f = self.fixture()
        text = (
            '{"type":"OPEN","caseId":"case","commandId":"c","expectedVersion":0,'
            '"accusedId":"accused","meta":9007199254740993}'
        )
        self.assertEqual(self.code(lambda: f.service.execute(json.loads(text), {})), "INVALID_JSON")
        self.assertEqual(f.store.load("case:case"), [])
        self.assertEqual(f.service.execute(parse_json(text), {})["version"], 1)
        roster = (
            '[{"type":"CASE_OPENED"},{"type":"STAGE_PLANNED","stage":"ACCUSATION",'
            '"plan":{"status":"ACCUSATION_EMPANELED","roster":[9007199254740992,9007199254740993]}}]'
        )
        self.assertEqual(len(replay_impeachment(json.loads(roster))["accusationParticipants"]), 2)
        self.assertEqual(len(replay_impeachment(parse_json(roster))["accusationParticipants"]), 1)

    def test_the_authenticator_sees_the_keys_in_javascript_order(self):
        seen = []

        def authenticate(command, credential):
            seen.append((list(command), list(command["extra"]), list(command["extra"]["inner"])))
            return {"id": "clerk"} if next(iter(command)) == "1" else None

        f = self.fixture()
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=authenticate, sources=f.sources)
        text = (
            '{"type":"OPEN","caseId":"case","commandId":"c","expectedVersion":0,"accusedId":"accused",'
            '"extra":{"b":1,"10":2,"2":3,"inner":{"z":0,"0":1}},"2":0,"1":0}'
        )
        sent = parse_json(text)
        self.assertEqual(service.execute(sent, {})["version"], 1)
        self.assertEqual(
            seen,
            [
                (
                    ["1", "2", "type", "caseId", "commandId", "expectedVersion", "accusedId", "extra"],
                    ["2", "10", "b", "inner"],
                    ["0", "z"],
                )
            ],
        )
        # The caller's own object is not reordered.
        self.assertEqual(list(sent)[-2:], ["2", "1"])

    def test_the_credential_is_handed_over_unchanged_and_the_callers_values_are_never_changed(self):
        received = []

        def authenticate(command, credential):
            received.append(credential)
            return {"id": "clerk"}

        class SelfCopying(dict):
            """Not plain data: copying it gives the same object back."""

            def __deepcopy__(self, memo):
                return self

        f = self.fixture()
        service = BootstrapImpeachmentService(event_store=f.store, authenticate=authenticate, sources=f.sources)
        credential = parse_json('{"ordinary":true,"2":2,"1":1}')
        mapping = SelfCopying(ordinary=1)
        mapping.update({"2": 2, "1": 1})
        self.assertEqual(
            self.code(lambda: service.execute(f.command("READ", extra=mapping), credential)), "CASE_NOT_FOUND"
        )
        self.assertIs(received[0], credential)
        self.assertEqual(list(credential), ["ordinary", "2", "1"])
        self.assertEqual(list(mapping), ["ordinary", "2", "1"])

    def test_copying_keeps_shared_and_self_containing_values_and_has_no_depth_limit(self):
        seen = []
        f = self.fixture()
        service = BootstrapImpeachmentService(
            event_store=f.store, authenticate=lambda c, cr: seen.append(c) or {"id": "clerk"}, sources=f.sources
        )
        shared = {"b": 1, "1": 0}
        looped = []
        looped.append(looped)
        deep = "x"
        for _ in range(3000):
            deep = [deep]
        self.assertEqual(
            self.code(lambda: service.execute(f.command("READ", a=shared, b=shared, loop=looped, deep=deep), {})),
            "CASE_NOT_FOUND",
        )
        copied = seen[0]
        self.assertIs(copied["a"], copied["b"])
        self.assertIsNot(copied["a"], shared)
        self.assertEqual(list(copied["a"]), ["1", "b"])
        self.assertIs(copied["loop"][0], copied["loop"])
        # A write of the same command is refused by the store's JSON check, with nothing written.
        self.assertEqual(self.code(lambda: service.execute(f.command("NOT_A_COMMAND", deep=deep), {})), "INVALID_JSON")
        self.assertEqual(
            self.code(lambda: service.execute(f.command("NOT_A_COMMAND", loop=looped), {})), "INVALID_JSON"
        )
        self.assertEqual(f.store.load("case:case"), [])

    def test_a_value_javascript_could_not_copy_reaches_the_authenticator(self):
        calls = []
        f = self.fixture()
        service = BootstrapImpeachmentService(
            event_store=f.store, authenticate=lambda c, cr: calls.append(c) or {"id": "clerk"}, sources=f.sources
        )
        self.assertEqual(self.code(lambda: service.execute(f.command("READ", extra=print), {})), "CASE_NOT_FOUND")
        command = f.command("OPEN", accusedId="accused", extra=print)
        self.assertEqual(self.code(lambda: service.execute(command, {})), "INVALID_JSON")
        self.assertEqual(f.store.load("case:case"), [])
        self.assertEqual(len(calls), 2)
        # The stream field is replaced before the store hashes the command, so that write goes ahead.
        self.assertEqual(service.execute(f.command("OPEN", accusedId="accused", stream=print), {})["version"], 1)

    def test_the_discrepancy_review_fixture_is_called_as_the_service_calls_it(self):
        state = replay_impeachment(
            [OPENED, {"type": "INPUT_DISCREPANCY", "stage": "ACCUSATION", "reason": "X", "version": 2}]
        )
        receipt = discrepancy_review.assess(copy.deepcopy(state), "RESOLVE_REVIEW", None)
        self.assertEqual((receipt["discrepancyVersion"], receipt["reviewedStateVersion"]), (2, 2))

    # --- replay --------------------------------------------------------------------------------------------

    def test_replay_follows_every_event_type(self):
        empaneled = _planned("ACCUSATION", "ACCUSATION_EMPANELED", 4, roster=["p1", "p2", "p1"])
        events = [
            OPENED,
            {"type": "SEED_COMMITTED", "stage": "ACCUSATION", "seedCommitment": "c1", "version": 2},
            _planned("ACCUSATION", "WAITING_FOR_INDEPENDENT_PARTICIPANTS", 3),
            empaneled,
            {"type": "POST_FREEZE_WAIT", "sourceEventId": "lawful-review:1", "version": 5},
            {"type": "REVIEW_RESOLVED", "sourceEventId": "lawful-review:2", "version": 6},
            {"type": "STAGE_DECIDED", "stage": "ACCUSATION", "outcome": "CHARGED", "version": 7},
            {"type": "SEED_COMMITTED", "stage": "TRIAL", "seedCommitment": "c2", "version": 8},
            {"type": "INPUT_DISCREPANCY", "stage": "TRIAL", "reason": "STALE_SOURCE", "version": 9, "actorId": "clerk"},
        ]
        state = replay_impeachment(events)
        self.assertEqual(state["status"], "TRIAL_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["stage"], "TRIAL")
        self.assertEqual(state["review"], "lawful-review:1")
        self.assertEqual(state["accusationParticipants"], ["p1", "p2"])
        self.assertEqual(state["accusationPanelSourceEventId"], "impeachment-event:case:case:4")
        self.assertIs(state["panels"]["ACCUSATION"], empaneled["plan"])
        self.assertIs(state["lastAttempt"], empaneled)
        self.assertEqual(list(state["commitments"]), ["ACCUSATION", "TRIAL"])
        self.assertEqual(state["decisions"], [events[6]])
        self.assertEqual(state["discrepancy"], "STALE_SOURCE")
        self.assertEqual(
            state["inputDiscrepancy"],
            {"stage": "TRIAL", "reason": "STALE_SOURCE", "version": 9, "actorId": "clerk", "sources": []},
        )
        self.assertEqual(state["version"], 9)
        resolved = replay_impeachment(
            [*events, {"type": "INPUT_DISCREPANCY_RESOLVED", "stage": "TRIAL", "version": 10}]
        )
        self.assertEqual(resolved["status"], "CHARGED")
        self.assertNotIn("inputDiscrepancy", resolved)
        self.assertNotIn("discrepancy", resolved)
        self.assertEqual(list(resolved["commitments"]), ["ACCUSATION"])
        # The last attempt was the accusation's, so it stays.
        self.assertIs(resolved["lastAttempt"], empaneled)
        self.assertEqual(
            replay_impeachment([*events[:3], {"type": "CASE_OPENED"}])["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS"
        )

    def test_replay_of_a_planned_hold_and_its_resolution(self):
        hold = _planned(
            "ACCUSATION",
            "ACCUSATION_INPUT_DISCREPANCY_REVIEW",
            3,
            reason="INVALID_PARTICIPATION",
            discrepancySources=[{"authority": "participation", "snapshotId": "participation:1"}],
        )
        state = replay_impeachment([OPENED, {"type": "SEED_COMMITTED", "stage": "ACCUSATION", "version": 2}, hold])
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["inputDiscrepancy"]["sources"], hold["plan"]["discrepancySources"])
        self.assertEqual(state["panels"], {})
        resolved = replay_impeachment(
            [
                OPENED,
                {"type": "SEED_COMMITTED", "stage": "ACCUSATION", "version": 2},
                hold,
                {"type": "INPUT_DISCREPANCY_RESOLVED", "stage": "ACCUSATION", "version": 4},
            ]
        )
        self.assertEqual(resolved["status"], "REPORTED")
        self.assertEqual((resolved["commitments"], "lastAttempt" in resolved), ({}, False))
        for sources in [None, MISSING]:
            plan = {"reason": "X", **({} if sources is MISSING else {"discrepancySources": sources})}
            event = _planned("TRIAL", "TRIAL_INPUT_DISCREPANCY_REVIEW", 2, **plan)
            self.assertEqual(replay_impeachment([OPENED, event])["inputDiscrepancy"]["sources"], [])

    def test_replay_cites_only_stamped_events(self):
        for version, cited in [
            (1, "1"),
            (1.0, "1"),
            (-0.0, "0"),
            (2**53 - 1, str(2**53 - 1)),
            (1.5, None),
            (2**53, None),
            ("1", None),
            (True, None),
            (None, None),
            (MISSING, None),
        ]:
            with self.subTest(version=version):
                first = {"type": "CASE_OPENED", "caseId": "case", "accusedId": "accused"}
                if version is not MISSING:
                    first["version"] = version
                state = replay_impeachment([first])
                if cited is None:
                    self.assertNotIn("accusedSourceEventId", state)
                else:
                    self.assertEqual(state["accusedSourceEventId"], f"impeachment-event:case:case:{cited}")
        # Only a first CASE_OPENED event cites the accused; the case ID is written as JavaScript writes it.
        self.assertNotIn("accusedSourceEventId", replay_impeachment([{"type": "SEED_COMMITTED", "version": 1}]))
        for case_id, text in [
            (MISSING, "undefined"),
            (None, "null"),
            (7, "7"),
            (1.5, "1.5"),
            (["a", None, 2], "a,,2"),
            ({}, "[object Object]"),
        ]:
            first = {"type": "CASE_OPENED", "version": 1}
            if case_id is not MISSING:
                first["caseId"] = case_id
            state = replay_impeachment([first])
            self.assertEqual(state["accusedSourceEventId"], f"impeachment-event:case:{text}:1")
            self.assertIs(state["caseId"], case_id)

    def test_replay_keys_stages_as_javascript_text(self):
        for stage, key in [
            (None, "null"),
            (MISSING, "undefined"),
            (1, "1"),
            (2.0, "2"),
            (["A", "B"], "A,B"),
            ("__proto__", "__proto__"),
            (["__proto__"], "__proto__"),
        ]:
            with self.subTest(stage=stage):
                event = {"type": "SEED_COMMITTED"}
                if stage is not MISSING:
                    event["stage"] = stage
                self.assertEqual(list(replay_impeachment([OPENED, event])["commitments"]), [key])
        planned = _planned(None, "null_EMPANELED", 2, roster=[])
        self.assertEqual(list(replay_impeachment([OPENED, planned])["panels"]), ["null"])
        # Keys stay in the order the events added them (JavaScript lists index-like keys first, in numeric order).
        two_then_one = [OPENED, {"type": "SEED_COMMITTED", "stage": 2}, {"type": "SEED_COMMITTED", "stage": 1}]
        self.assertEqual(list(replay_impeachment(two_then_one)["commitments"]), ["2", "1"])

    def test_replay_deduplicates_accusation_participants_as_a_javascript_set(self):
        shared = {"id": 1}
        rosters = [["p1", 1, 1.0, True, 1, None, None], ["p1", shared, shared, {"id": 1}, -0.0, 0, "ab"]]
        events = [OPENED] + [
            _planned("ACCUSATION", "ACCUSATION_EMPANELED", i + 2, roster=r) for i, r in enumerate(rosters)
        ]
        participants = replay_impeachment(events)["accusationParticipants"]
        self.assertEqual(len(participants), 8)
        self.assertEqual(participants[:4], ["p1", 1, True, None])
        self.assertIs(participants[4], shared)
        self.assertEqual(participants[5], {"id": 1})
        self.assertIsNot(participants[5], shared)
        # JavaScript's Set stores -0 as 0, and 0 is then the same value.
        self.assertEqual(participants[6:], [0, "ab"])
        self.assertEqual(math.copysign(1, participants[6]), 1)
        # A text roster is spread into characters; a trial panel adds no participants.
        text = _planned("ACCUSATION", "ACCUSATION_EMPANELED", 2, roster="ab\U0001f600")
        self.assertEqual(replay_impeachment([OPENED, text])["accusationParticipants"], ["a", "b", "\U0001f600"])
        trial = _planned("TRIAL", "TRIAL_EMPANELED", 2, roster=["p9"])
        self.assertEqual(replay_impeachment([OPENED, trial])["accusationParticipants"], [])

    def test_replay_refuses_what_javascript_cannot_replay(self):
        self.assertEqual(self.code(lambda: replay_impeachment([])), "CASE_NOT_FOUND")
        self.assertEqual(self.code(lambda: replay_impeachment([OPENED, {"type": "SOMETHING"}])), "UNKNOWN_EVENT")
        for events in [[OPENED, {}], [OPENED, 7], [OPENED, "text"], [OPENED, []], [{"type": None}]]:
            with self.subTest(events=events):
                self.assertEqual(self.code(lambda events=events: replay_impeachment(events)), "UNKNOWN_EVENT")
        for events in [
            [None],
            [OPENED, None],
            [OPENED, {"type": "STAGE_PLANNED"}],
            [OPENED, {"type": "STAGE_PLANNED", "plan": None}],
            [OPENED, _planned("ACCUSATION", "ACCUSATION_EMPANELED", 2)],
            [OPENED, _planned("ACCUSATION", "ACCUSATION_EMPANELED", 2, roster=None)],
            [OPENED, _planned("ACCUSATION", "ACCUSATION_EMPANELED", 2, roster={"p1": True})],
            [OPENED, _planned("ACCUSATION", "ACCUSATION_EMPANELED", 2, roster=7)],
            [OPENED, {"type": "SEED_COMMITTED", "stage": {"toString": "x"}}],
            [OPENED, {"type": "INPUT_DISCREPANCY", "stage": {"toString": "x"}}],
            [{"type": "CASE_OPENED", "caseId": {"toString": 1}, "version": 1}],
            None,
            {},
            "events",
            (OPENED,),
        ]:
            with self.subTest(events=events), self.assertRaises(TypeError):
                replay_impeachment(events)
        # A plan that is not an object has no status; nothing is cited or frozen.
        for plan in [7, "plan", [], True]:
            state = replay_impeachment([OPENED, {"type": "STAGE_PLANNED", "stage": "ACCUSATION", "plan": plan}])
            self.assertIs(state["status"], MISSING)
            self.assertEqual(state["panels"], {})

    # --- journals written by the JavaScript ----------------------------------------------------------------

    def test_every_javascript_case_journal_replays_and_answers_its_recorded_commands(self):
        names = list(parse_json(FIXTURE.read_text())["cases"])
        self.assertEqual(
            names,
            [
                "opened",
                "convicted",
                "rejected",
                "waiting",
                "held",
                "resolved",
                "trial-hold",
                "post-freeze",
                "f1-accusation-capture",
                "f1-accusation-plan",
                "f1-trial-capture",
                "f1-trial-plan",
            ],
        )
        kinds = set()
        for name in names:
            with self.subTest(case=name):
                recorded, store, service, _ = self.recorded_case(name)
                events = store.load(f"case:{name}")
                kinds.update(event["type"] for event in events)
                self.assert_same_data(replay_impeachment(events), recorded["state"])
                read = {"type": "READ", "caseId": name, "commandId": f"{name}-read"}
                self.assert_same_data(service.execute(read, {"id": "clerk"}), recorded["state"])
                # A repeated command gets the recorded answer, whatever its type, before any reducer runs.
                for entry in recorded["commands"]:
                    state = service.execute(entry["command"], entry["principal"])
                    self.assertEqual(digest(state), entry["stateDigest"], entry["command"]["commandId"])
                self.assertEqual(store.load(f"case:{name}"), events)
        self.assertEqual(
            kinds,
            {
                "CASE_OPENED",
                "SEED_COMMITTED",
                "STAGE_PLANNED",
                "INPUT_DISCREPANCY",
                "INPUT_DISCREPANCY_RESOLVED",
                "STAGE_DECIDED",
                "POST_FREEZE_WAIT",
                "REVIEW_RESOLVED",
            },
        )

    def test_python_extends_a_javascript_journal_and_applies_the_same_checks(self):
        expected_refusals = {
            "opened": "UNKNOWN_COMMAND",
            "convicted": "CASE_TERMINAL",
            "rejected": "CASE_TERMINAL",
            "held": "INDEPENDENT_REVIEW_REQUIRED",
        }
        for name, code in expected_refusals.items():
            with self.subTest(case=name):
                recorded, store, service, filename = self.recorded_case(name)
                before = store.load(f"case:{name}")
                command = {
                    "type": "REPLACE_PARTICIPANT",
                    "caseId": name,
                    "commandId": "python-1",
                    "expectedVersion": len(before),
                }
                self.assertEqual(self.code(lambda s=service, c=command: s.execute(c, {"id": "clerk"})), code)
                self.assertEqual(store.load(f"case:{name}"), before)
                with mock.patch.object(impeachment_store, "_now", return_value=NOW):
                    opened = service.execute(
                        {
                            "type": "OPEN",
                            "caseId": "python-case",
                            "commandId": "python-2",
                            "expectedVersion": 0,
                            "accusedId": "p1",
                        },
                        {"id": "clerk"},
                    )
                self.assertEqual(opened["accusedSourceEventId"], "impeachment-event:case:python-case:1")
                # The JavaScript case is unchanged and still replays to the recorded state.
                self.assert_same_data(replay_impeachment(store.load(f"case:{name}")), recorded["state"])
                rows = sqlite3.connect(filename)
                self.addCleanup(rows.close)
                body = rows.execute("SELECT body FROM impeachment_events WHERE stream='case:python-case'").fetchone()[0]
                self.assertEqual(
                    body,
                    '{"accusedId":"p1","actorId":"clerk","caseId":"python-case","commandId":"python-2",'
                    f'"recordedAt":"{NOW}","type":"CASE_OPENED","version":1}}',
                )
        for name in ["waiting", "resolved", "trial-hold", "post-freeze"]:
            with self.subTest(case=name):
                recorded, store, service, _ = self.recorded_case(name)
                before = store.load(f"case:{name}")
                command = {
                    "type": "COMMIT_SEED",
                    "caseId": name,
                    "commandId": "python-1",
                    "expectedVersion": len(before),
                }
                with self.assertRaises(NotImplementedError):
                    service.execute(command, {"id": "clerk"})
                self.assertEqual(store.load(f"case:{name}"), before)


if __name__ == "__main__":
    unittest.main()
