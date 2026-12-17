"""Tests for the durable eligibility log and the registry capture.

``DurableEligibilityTest`` carries over, one for one, the tests in
``test/bootstrap-impeachment.test.js`` that exercise ``DurableEligibility``
without the impeachment service (see ``tests/PORT_MAP.csv``), with the
signed-command authenticator and a test key, as the JavaScript fixture uses.
``DurableEligibilityPortTest`` and ``CaptureRegistryInputsTest`` cover what the
JavaScript file reached only through the service, a database written by the
JavaScript, and the Python-only rules.
"""

import base64
import copy
import hashlib
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from nacl.signing import SigningKey

from concord.governance import impeachment_authorities, impeachment_store
from concord.governance.bootstrap_impeachment import (
    MISSING,
    BootstrapImpeachmentError,
    canonical,
    digest,
)
from concord.governance.eligibility import (
    EligibilityRegistry,
    EligibilityTransitionError,
)
from concord.governance.impeachment_authorities import (
    COMMAND_FIELDS,
    DurableEligibility,
    capture_registry_inputs,
)
from concord.governance.impeachment_service import create_command_authenticator
from concord.governance.impeachment_store import ImpeachmentStore
from concord.javascript import parse_json
from concord.population import PopulationRegistry
from concord.validation import is_safe_integer
from tests.governance.test_bootstrap_impeachment import plan as plan_stage
from tests.governance.test_bootstrap_impeachment import snapshot as base_snapshot

FIXTURE = Path(__file__).parent / "fixtures" / "durable_eligibility_javascript.json"
JAN_1 = "2026-01-01T00:00:00.000Z"
JAN_2 = "2026-01-02T00:00:00.000Z"
TIMES = {n: f"2026-01-0{n}T00:00:00.000Z" for n in range(1, 6)}


# Test keys, not secrets: one Ed25519 key per principal, made from its name.
KEYS = {
    name: SigningKey(hashlib.sha256(f"test key for {name}".encode()).digest())
    for name in ("clerk", "court", "someone-else")
}
authenticate = create_command_authenticator(
    {name: {"publicKey": key.verify_key, "permissions": ["ELIGIBILITY"]} for name, key in KEYS.items()}
)


def credential(command, principal_id="clerk"):
    signature = KEYS[principal_id].sign(canonical(command).encode("utf-8")).signature
    return {"principalId": principal_id, "signature": base64.b64encode(signature).decode("ascii")}


class DurableCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.filename = os.path.join(folder.name, "authority.sqlite")
        self.population = PopulationRegistry(self.filename)
        self.addCleanup(self.population.close)
        self.store = ImpeachmentStore(self.filename)
        self.addCleanup(lambda: self.store.close())
        self.durable = DurableEligibility(event_store=self.store, authenticate=authenticate)
        self.sequence = 0

    def populate(self, *identity_ids):
        for identity_id in identity_ids:
            self.population.create_identity(
                {
                    "id": identity_id,
                    "division": "d1",
                    "identityClass": "ordinary",
                    "creationRoute": "founding",
                    "createdBy": "owner",
                    "authorityReference": "founding:1",
                    "createdAt": JAN_1,
                }
            )

    def restart(self):
        self.store.close()
        self.store = ImpeachmentStore(self.filename)
        self.durable = DurableEligibility(event_store=self.store, authenticate=authenticate)

    def command(self, commands, **overrides):
        self.sequence += 1
        return {
            "type": "ELIGIBILITY",
            "commandId": f"e{self.sequence}",
            "expectedVersion": len(self.store.load("eligibility")),
            "commands": commands,
            **overrides,
        }

    def apply(self, commands, **overrides):
        command = self.command(commands, **overrides)
        return self.durable.apply(command, credential(command))

    def code(self, call):
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            call()
        return caught.exception.code

    def refused(self, commands, code, **overrides):
        before = self.store.load("eligibility")
        self.assertEqual(self.code(lambda: self.apply(commands, **overrides)), code)
        self.assertEqual(self.store.load("eligibility"), before)
        self.assertFalse(self.store.database.in_transaction)

    def register(self, *identity_ids):
        return self.apply(
            [{"type": "IDENTITY_REGISTERED", "identityId": i, "effectiveAt": JAN_1} for i in identity_ids]
        )


class DurableEligibilityTest(DurableCase):
    def test_durable_eligibility_rejects_missing_proceeding_ids_retains_verified_attribution_and_retries_across_restart(
        self,
    ):
        self.populate("p1")
        reg = {
            "type": "ELIGIBILITY",
            "commandId": "reg",
            "expectedVersion": 0,
            "commands": [{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}],
        }
        self.durable.apply(reg, credential(reg))
        bad = {
            "type": "ELIGIBILITY",
            "commandId": "bad",
            "expectedVersion": 1,
            "commands": [{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p1", "effectiveAt": JAN_2}],
        }
        self.assertEqual(self.code(lambda: self.durable.apply(bad, credential(bad))), "INVALID_IDENTIFIER")
        self.assertEqual(self.durable.projection().version, 1)
        c4 = {
            "type": "ELIGIBILITY",
            "commandId": "c4",
            "expectedVersion": 1,
            "commands": [
                {
                    "type": "C4_CREATION_EVENT_OPEN",
                    "affectedIdentityIds": ["p1"],
                    "proceedingId": "proceeding",
                    "effectiveAt": JAN_2,
                    "authentication": {"authorityId": "forged"},
                }
            ],
        }
        saved = self.durable.apply(c4, credential(c4))
        self.assertEqual(saved[1]["commands"][0]["authentication"]["authorityId"], "clerk")
        self.restart()
        self.assertEqual(self.durable.apply(c4, credential(c4)), saved)
        self.assertEqual(self.durable.projection().can_cast_new_ballot("p1")["reason"], "C4_TEMPORARY_RESTRICTION")

    def test_jon_314_p3_an_eligibility_command_carrying_a_field_its_type_does_not_use_is_rejected_and_never_journaled(
        self,
    ):
        self.populate("p1")
        self.register("p1")
        at = JAN_2
        for command in [
            {"type": "DEATH_RECORDED", "identityId": "p1", "proceedingId": 0},
            {"type": "DEATH_RECORDED", "identityId": "p1", "proceedingId": "proceeding:1"},
            {"type": "IDENTITY_REGISTERED", "identityId": "p1", "convictionId": "conviction:1"},
            {
                "type": "FELONY_CONVICTION_ENTERED",
                "identityId": "p1",
                "convictionId": "conviction:1",
                "allegationId": "",
            },
            {
                "type": "FORMAL_PROCEEDING_OPENED",
                "identityId": "p1",
                "proceedingId": "proceeding:1",
                "affectedIdentityIds": ["p1"],
            },
        ]:
            with self.subTest(command=command):
                self.refused([{**command, "effectiveAt": at}], "UNEXPECTED_FIELD")
        # A field that belongs to its type is still kept.
        saved = self.apply(
            [
                {
                    "type": "FELONY_CONVICTION_ENTERED",
                    "identityId": "p1",
                    "convictionId": "conviction:1",
                    "effectiveAt": at,
                }
            ]
        )
        self.assertEqual(saved[-1]["commands"][0]["convictionId"], "conviction:1")

    def test_jon_315_p3_every_durable_eligibility_id_field_rejects_the_reviewed_newline_nul_cases_and_c1_controls_before_journaling(
        self,
    ):
        self.populate("p1")
        base = {"identityId": "p1", "effectiveAt": JAN_1}
        self.apply([{**base, "type": "IDENTITY_REGISTERED"}])
        bad_values = ["a\nb", "a\x00b", "a\x85b", "a\x9fb", " id ", "x" * 257]
        for kind, field in [
            ("ALLEGATION_RECORDED", "allegationId"),
            ("FELONY_CONVICTION_ENTERED", "convictionId"),
            ("FORMAL_PROCEEDING_OPENED", "proceedingId"),
            ("FORMAL_PROCEEDING_CLOSED", "proceedingId"),
            ("C4_RESTRICTION_CLOSED", "proceedingId"),
            ("IDENTITY_REGISTERED", "identityId"),
            ("DEATH_RECORDED", "identityId"),
            ("CAPITAL_TERMINATION_RECORDED", "identityId"),
        ]:
            for bad in bad_values:
                with self.subTest(kind=kind, field=field, bad=bad):
                    self.refused([{**base, "type": kind, field: bad}], "INVALID_IDENTIFIER")
        for field in ["proceedingId", "affectedIdentityIds"]:
            c4 = {
                "type": "C4_CREATION_EVENT_OPEN",
                "effectiveAt": base["effectiveAt"],
                "proceedingId": "valid",
                "affectedIdentityIds": ["p1"],
            }
            c4[field] = ["a\x85b"] if field == "affectedIdentityIds" else "a\x85b"
            self.refused([c4], "INVALID_IDENTIFIER")
        bad_principal = DurableEligibility(
            event_store=self.store, authenticate=lambda command, cred: {"id": "clerk\x85bad"}
        )
        command = {
            "type": "ELIGIBILITY",
            "commandId": "bad-principal",
            "expectedVersion": 1,
            "commands": [{**base, "type": "ALLEGATION_RECORDED", "allegationId": "a1"}],
        }
        self.assertEqual(self.code(lambda: bad_principal.apply(command)), "UNAUTHORIZED")


class DurableEligibilityPortTest(DurableCase):
    def test_the_journal_holds_normalized_commands_stamped_with_the_principal(self):
        self.populate("p1", "p2", "p3")
        with mock.patch.object(impeachment_store, "_now", return_value="2026-09-16T12:00:00.000Z"):
            first = self.register("p1", "p2", "p3")
            second = self.apply(
                [
                    {
                        "type": "FORMAL_PROCEEDING_OPENED",
                        "identityId": "p2",
                        "proceedingId": "f-1",
                        "effectiveAt": JAN_2,
                        "evidence": "never kept",
                        "authentication": {"authorityId": "never kept"},
                    },
                    {
                        "type": "ALLEGATION_RECORDED",
                        "identityId": "p3",
                        "allegationId": "a-1",
                        "effectiveAt": JAN_2,
                        "x": 1,
                    },
                ]
            )
        stamp = {"actorId": "clerk", "recordedAt": "2026-09-16T12:00:00.000Z"}
        self.assertEqual(
            first[0],
            {
                "type": "ELIGIBILITY_COMMANDS",
                "commands": [
                    {"type": "IDENTITY_REGISTERED", "effectiveAt": JAN_1, "identityId": i} for i in ["p1", "p2", "p3"]
                ],
                "commandId": "e1",
                "version": 1,
                **stamp,
            },
        )
        self.assertEqual(
            second[1]["commands"],
            [
                {"type": "FORMAL_PROCEEDING_OPENED", "effectiveAt": JAN_2, "identityId": "p2", "proceedingId": "f-1"},
                {"type": "ALLEGATION_RECORDED", "effectiveAt": JAN_2, "identityId": "p3", "allegationId": "a-1"},
            ],
        )
        self.assertEqual(self.store.load("eligibility"), second)
        projection = self.durable.projection()
        self.assertEqual(projection.version, 5)
        self.assertEqual(projection.state_at("p2")["reason"], "FORMAL_PROCEEDING")
        self.assertEqual(projection.state_at("p3")["allegationCount"], 1)
        self.restart()
        again = self.durable.projection()
        self.assertEqual(again.audit_log(), projection.audit_log())
        self.assertEqual({e["recordedAt"] for e in again.audit_log()}, {"2026-09-16T12:00:00.000Z"})

    def test_a_c4_command_records_the_authenticated_authority_not_the_callers_claim(self):
        self.populate("p1", "p2")
        self.register("p1", "p2")
        command = self.command(
            [
                {
                    "type": "C4_CREATION_EVENT_OPEN",
                    "affectedIdentityIds": ["p1", "p2"],
                    "proceedingId": "c4-1",
                    "effectiveAt": JAN_2,
                    "authentication": {"authorityId": "forged", "signature": "x"},
                }
            ]
        )
        saved = self.durable.apply(command, credential(command, "court"))
        self.assertEqual(
            saved[-1]["commands"],
            [
                {
                    "type": "C4_CREATION_EVENT_OPEN",
                    "effectiveAt": JAN_2,
                    "affectedIdentityIds": ["p1", "p2"],
                    "proceedingId": "c4-1",
                    "authentication": {"authorityId": "court"},
                }
            ],
        )
        self.assertEqual(saved[-1]["actorId"], "court")

    def test_each_refusal_has_its_code_in_the_javascript_order_and_changes_nothing(self):
        self.populate("p1", "p2", "dead")
        self.register("p1", "p2", "dead")
        self.apply([{"type": "DEATH_RECORDED", "identityId": "dead", "effectiveAt": JAN_2}])
        future = "2999-01-01T00:00:00.000Z"
        ok = {"identityId": "p1", "effectiveAt": JAN_2}
        cases = [
            ([], "EMPTY_BATCH"),
            (None, "EMPTY_BATCH"),
            ("text", "EMPTY_BATCH"),
            ([5], "UNKNOWN_TRANSITION"),
            ([{}], "UNKNOWN_TRANSITION"),
            ([{"type": ["DEATH_RECORDED"], **ok}], "UNKNOWN_TRANSITION"),
            ([{"type": "NOPE", **ok}], "UNKNOWN_TRANSITION"),
            ([{"type": "DEATH_RECORDED", "identityId": "p1", "proceedingId": "x"}], "UNEXPECTED_FIELD"),
            (
                [{"type": "DEATH_RECORDED", "identityId": "p1", "proceedingId": "x", "effectiveAt": "no"}],
                "UNEXPECTED_FIELD",
            ),
            ([{"type": "DEATH_RECORDED", "identityId": " "}], "INVALID_TIME"),
            ([{"type": "DEATH_RECORDED", "identityId": " ", "effectiveAt": 5}], "INVALID_TIME"),
            ([{"type": "DEATH_RECORDED", "identityId": "p1", "effectiveAt": None}], "INVALID_TIME"),
            ([{"type": "DEATH_RECORDED", "identityId": "p1", "effectiveAt": "2026-01-01T00:00:00Z"}], "INVALID_TIME"),
            ([{"type": "DEATH_RECORDED", "identityId": " ", "effectiveAt": future}], "FUTURE_TRANSITION"),
            ([{"type": "C4_CREATION_EVENT_OPEN", "proceedingId": "c", "effectiveAt": future}], "FUTURE_TRANSITION"),
            ([{"type": "C4_CREATION_EVENT_OPEN", "proceedingId": "c", "effectiveAt": JAN_2}], "MISSING_IDENTITIES"),
            (
                [
                    {
                        "type": "C4_CREATION_EVENT_OPEN",
                        "proceedingId": "c",
                        "affectedIdentityIds": [],
                        "effectiveAt": JAN_2,
                    }
                ],
                "MISSING_IDENTITIES",
            ),
            (
                [
                    {
                        "type": "C4_CREATION_EVENT_OPEN",
                        "proceedingId": "c",
                        "affectedIdentityIds": "p1",
                        "effectiveAt": JAN_2,
                    }
                ],
                "MISSING_IDENTITIES",
            ),
            ([{"type": "DEATH_RECORDED", "effectiveAt": JAN_2}], "INVALID_IDENTIFIER"),
            ([{"type": "DEATH_RECORDED", "identityId": None, "effectiveAt": JAN_2}], "INVALID_IDENTIFIER"),
            ([{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p1", "effectiveAt": JAN_2}], "INVALID_IDENTIFIER"),
            (
                [
                    {
                        "type": "C4_CREATION_EVENT_OPEN",
                        "proceedingId": " ",
                        "affectedIdentityIds": ["ghost"],
                        "effectiveAt": JAN_2,
                    }
                ],
                "INVALID_IDENTIFIER",
            ),
            ([{"type": "DEATH_RECORDED", "identityId": "ghost", "effectiveAt": JAN_2}], "UNKNOWN_POPULATION_IDENTITY"),
            (
                [
                    {
                        "type": "C4_CREATION_EVENT_OPEN",
                        "proceedingId": "c",
                        "affectedIdentityIds": ["p1", "ghost"],
                        "effectiveAt": JAN_2,
                    }
                ],
                "UNKNOWN_POPULATION_IDENTITY",
            ),
            ([{"type": "DEATH_RECORDED", "identityId": "p1", "effectiveAt": JAN_2}, None], None),
        ]
        for commands, code in cases:
            with self.subTest(commands=repr(commands)[:90]):
                if code is None:
                    with self.assertRaises(TypeError):
                        self.apply(commands)
                    self.assertEqual(len(self.store.load("eligibility")), 2)
                else:
                    self.refused(commands, code)
        self.assertEqual(self.durable.projection().state_at("p1")["living"], True)

    def test_the_reducers_own_refusals_pass_through_and_roll_the_whole_batch_back(self):
        self.populate("p1", "p2", "dead")
        self.register("p1", "dead")
        self.apply([{"type": "DEATH_RECORDED", "identityId": "dead", "effectiveAt": JAN_2}])
        before = self.store.load("eligibility")

        def reducer_code(commands):
            with self.assertRaises(EligibilityTransitionError) as caught:
                self.apply(commands)
            self.assertEqual(self.store.load("eligibility"), before)
            self.assertFalse(self.store.database.in_transaction)
            return caught.exception.code

        valid = {"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": JAN_2}
        for commands, code in [
            ([{"type": "DEATH_RECORDED", "identityId": "p2", "effectiveAt": JAN_2}], "UNKNOWN_IDENTITY"),
            ([{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_2}], "REPEATED_TRANSITION"),
            ([{"type": "DEATH_RECORDED", "identityId": "dead", "effectiveAt": TIMES[3]}], "TERMINAL_IDENTITY"),
            (
                [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": JAN_1}],
                "NON_MONOTONIC_TIME",
            ),
            (
                [
                    valid,
                    {"type": "FORMAL_PROCEEDING_CLOSED", "identityId": "p1", "proceedingId": "x", "effectiveAt": JAN_2},
                ],
                "INVALID_TRANSITION",
            ),
            (
                [
                    {
                        "type": "C4_CREATION_EVENT_OPEN",
                        "proceedingId": "c",
                        "affectedIdentityIds": ["p1", "p1"],
                        "effectiveAt": JAN_2,
                    }
                ],
                "DUPLICATE_AFFECTED_IDENTITY",
            ),
        ]:
            with self.subTest(code=code):
                self.assertEqual(reducer_code(commands), code)
        self.assertEqual(self.durable.projection().state_at("p1")["allegationCount"], 0)

    def test_commands_are_authenticated_before_anything_else_and_never_run_twice(self):
        self.populate("p1")
        self.register("p1")
        calls = []

        def recording(command, cred):
            calls.append((copy.deepcopy(command), cred))
            command["commands"].clear()  # a misbehaving authenticator cannot change what is journaled
            command["commandId"] = "changed"
            return {"id": "clerk"}

        durable = DurableEligibility(event_store=self.store, authenticate=recording)
        command = self.command(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": JAN_2}]
        )
        original = copy.deepcopy(command)
        saved = durable.apply(command, "the credential")
        self.assertEqual(command, original)
        self.assertEqual(calls, [(original, "the credential")])
        self.assertEqual(saved[-1]["commandId"], original["commandId"])
        self.assertEqual(len(saved[-1]["commands"]), 1)
        # An unknown or malformed command never reaches the authenticator.
        for bad in [{**original, "type": "OTHER"}, {**original, "type": None}, {"commandId": "x"}, ["x"], "text", 5]:
            with self.subTest(bad=repr(bad)[:40]):
                self.assertEqual(self.code(lambda bad=bad: durable.apply(bad)), "UNKNOWN_COMMAND")
        for bad_id in [None, "", " x", "a\nb", 5, ["x"]]:
            with self.subTest(bad_id=bad_id):
                self.assertEqual(
                    self.code(lambda bad_id=bad_id: durable.apply({**original, "commandId": bad_id})),
                    "INVALID_IDENTIFIER",
                )
        with self.assertRaises(TypeError):
            durable.apply(None)
        self.assertEqual(len(calls), 1)
        for principal in [None, {}, {"id": None}, {"id": 5}, {"id": " "}, "clerk", ["clerk"], 5, {"id": ["x"]}]:
            with self.subTest(principal=principal):
                refusing = DurableEligibility(event_store=self.store, authenticate=lambda c, cr, p=principal: p)
                self.assertEqual(self.code(lambda refusing=refusing: refusing.apply(original)), "UNAUTHORIZED")

        async def later(command, cred):
            return {"id": "clerk"}

        coroutine_users = DurableEligibility(event_store=self.store, authenticate=later)
        self.assertEqual(self.code(lambda: coroutine_users.apply(self.command([]))), "UNAUTHORIZED")
        self.assertEqual(len(self.store.load("eligibility")), 2)

    def test_a_credential_left_out_reaches_the_authenticator_as_missing_not_null(self):
        self.populate("p1")
        seen = []

        def spy(command, cred):
            seen.append(cred)
            return {"id": "clerk"}

        durable = DurableEligibility(event_store=self.store, authenticate=spy)
        command = self.command([{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}])
        durable.apply(command)
        second = self.command(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": JAN_2}]
        )
        durable.apply(second, None)
        self.assertIs(seen[0], MISSING)
        self.assertIsNone(seen[1])

    def test_hand_written_journal_rows_replay_as_javascript_reads_them(self):
        self.populate("p1")
        registration = {"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}

        def projection_after(body):
            self.store.close()
            self.population.close()
            os.remove(self.filename)
            self.population = PopulationRegistry(self.filename)
            self.addCleanup(self.population.close)
            self.populate("p1")
            raw = sqlite3.connect(self.filename)
            raw.execute(
                "CREATE TABLE IF NOT EXISTS impeachment_events (stream TEXT NOT NULL, version INTEGER NOT NULL, body TEXT NOT NULL, PRIMARY KEY(stream,version))"
            )
            raw.execute("INSERT INTO impeachment_events VALUES ('eligibility', 1, ?)", (body,))
            raw.commit()
            raw.close()
            self.store = ImpeachmentStore(self.filename)
            return DurableEligibility(event_store=self.store, authenticate=authenticate).projection()

        stamped_null = canonical({"type": "ELIGIBILITY_COMMANDS", "commands": [registration], "recordedAt": None})
        self.assertEqual(projection_after(stamped_null).audit_log()[0]["recordedAt"], "1970-01-01T00:00:00.000Z")
        unstamped = canonical({"type": "ELIGIBILITY_COMMANDS", "commands": [registration]})
        with self.assertRaises(EligibilityTransitionError) as caught:
            projection_after(unstamped)
        self.assertEqual(caught.exception.code, "INVALID_TIME")
        for body in [canonical({"type": "ELIGIBILITY_COMMANDS", "recordedAt": JAN_1}), "[1]", '"text"', "5"]:
            with self.subTest(body=body), self.assertRaises(EligibilityTransitionError) as caught:
                projection_after(body)
            self.assertEqual(caught.exception.code, "EMPTY_BATCH")
        with self.assertRaises(TypeError):
            projection_after("null")
        # A stamp JavaScript cannot convert fails as soon as it is read, before its batch is looked at.
        for commands in [[registration], MISSING]:
            body = {"type": "ELIGIBILITY_COMMANDS", "recordedAt": {"toString": None}}
            if commands is not MISSING:
                body["commands"] = commands
            with self.subTest(commands=commands), self.assertRaises(TypeError):
                projection_after(canonical(body))
        listed = canonical({"type": "ELIGIBILITY_COMMANDS", "commands": [registration], "recordedAt": [JAN_2]})
        self.assertEqual(projection_after(listed).audit_log()[0]["recordedAt"], JAN_2)

    def test_a_credential_that_does_not_match_the_command_is_refused_by_the_authenticator(self):
        self.populate("p1")
        command = self.command([{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}])
        for cred in [
            None,
            {},
            {"principalId": "clerk", "signature": "wrong"},
            credential({**command, "commandId": "other"}),
        ]:
            with self.subTest(cred=cred):
                self.assertEqual(self.code(lambda cred=cred: self.durable.apply(command, cred)), "UNAUTHORIZED")
        self.assertEqual(self.store.load("eligibility"), [])
        self.durable.apply(command, credential(command))

    def test_replay_and_conflicts_follow_the_stores_rules(self):
        self.populate("p1")
        command = self.command([{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}])
        first = self.durable.apply(command, credential(command))
        self.assertEqual(self.durable.apply(command, credential(command)), first)
        other = {**command, "commands": [{**command["commands"][0], "effectiveAt": JAN_2}]}
        self.assertEqual(self.code(lambda: self.durable.apply(other, credential(other))), "COMMAND_ID_CONFLICT")
        stale = self.command(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": JAN_2}],
            expectedVersion=0,
        )
        self.assertEqual(self.code(lambda: self.durable.apply(stale, credential(stale))), "VERSION_CONFLICT")
        by_other_principal = credential(command, "someone-else")
        self.assertEqual(self.code(lambda: self.durable.apply(command, by_other_principal)), "COMMAND_ID_CONFLICT")
        self.assertEqual(len(self.store.load("eligibility")), 1)

    def test_a_population_table_that_does_not_exist_is_a_database_error_not_a_guess(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        lonely = ImpeachmentStore(os.path.join(folder.name, "lonely.sqlite"))
        self.addCleanup(lonely.close)
        durable = DurableEligibility(event_store=lonely, authenticate=authenticate)
        command = self.command([{"type": "IDENTITY_REGISTERED", "identityId": "p1", "effectiveAt": JAN_1}])
        with self.assertRaises(sqlite3.OperationalError):
            durable.apply(command, credential(command))
        self.assertFalse(lonely.database.in_transaction)

    def test_a_transition_in_the_future_is_refused_and_the_clock_is_the_stores(self):
        self.populate("p1")
        self.register("p1")
        moment = "2026-06-01T00:00:00.000Z"
        with mock.patch.object(impeachment_authorities, "_now", return_value=moment):
            self.refused(
                [
                    {
                        "type": "ALLEGATION_RECORDED",
                        "identityId": "p1",
                        "allegationId": "a",
                        "effectiveAt": "2026-06-01T00:00:00.001Z",
                    }
                ],
                "FUTURE_TRANSITION",
            )
            saved = self.apply(
                [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "a", "effectiveAt": moment}]
            )
        self.assertEqual(saved[-1]["commands"][0]["effectiveAt"], moment)
        self.assertEqual(impeachment_authorities._now, impeachment_store._now)

    def test_every_command_type_has_its_field_list_and_a_journaled_form(self):
        self.assertEqual(
            {kind: fields for kind, fields in COMMAND_FIELDS.items()},
            {
                "IDENTITY_REGISTERED": ["identityId"],
                "ALLEGATION_RECORDED": ["identityId", "allegationId"],
                "FORMAL_PROCEEDING_OPENED": ["identityId", "proceedingId"],
                "FORMAL_PROCEEDING_CLOSED": ["identityId", "proceedingId"],
                "C4_CREATION_EVENT_OPEN": ["affectedIdentityIds", "proceedingId"],
                "C4_RESTRICTION_CLOSED": ["identityId", "proceedingId"],
                "DEATH_RECORDED": ["identityId"],
                "CAPITAL_TERMINATION_RECORDED": ["identityId"],
                "FELONY_CONVICTION_ENTERED": ["identityId", "convictionId"],
            },
        )

    def test_a_database_written_by_the_javascript_is_replayed_answered_and_extended(self):
        recorded = parse_json(FIXTURE.read_text())
        self.store.close()
        self.population.close()
        os.remove(self.filename)
        database = sqlite3.connect(self.filename)
        database.executescript(recorded["dump"])
        database.close()
        self.store = ImpeachmentStore(self.filename)
        self.population = PopulationRegistry(self.filename)
        self.durable = DurableEligibility(event_store=self.store, authenticate=lambda command, cred: cred)
        for entry in recorded["commands"]:
            self.assertEqual(
                canonical(self.durable.apply(entry["command"], entry["principal"])), canonical(entry["response"])
            )
        projection = self.durable.projection()
        self.assertEqual(projection.version, recorded["version"])
        self.assertEqual(canonical(projection.audit_log()).count("recordedAt"), len(recorded["log"]))
        self.assertEqual(canonical(projection.audit_log()), canonical(recorded["log"]))
        for identity_id, state in recorded["states"].items():
            self.assertEqual(canonical(projection.state_at(identity_id)), canonical(state), identity_id)
        extend = self.command(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p2", "allegationId": "a-python", "effectiveAt": TIMES[5]}]
        )
        saved = self.durable.apply(extend, {"id": "clerk"})
        self.assertEqual([event["version"] for event in saved], [1, 2, 3, 4, 5, 6])
        self.assertEqual(self.durable.projection().state_at("p2")["allegationCount"], 2)
        self.assertEqual(self.durable.projection().version, recorded["version"] + 1)


class CaptureRegistryInputsTest(DurableCase):
    IDS = ("p1", "p2", "p3", "p4", "p5", "p6")

    def roles(self, change=None, ids=None):
        rows = [
            {"identityId": i, "citizen": True, "willing": True, "jailed": False, "accusation": True, "trial": True}
            for i in (ids or self.IDS)
        ]
        if change:
            change(rows)
        return rows

    def capture(self, roles, version=1, ruleset="r1", eligibility=MISSING):
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        arguments = {}
        for name, value in [("role_metadata", roles), ("role_metadata_version", version), ("ruleset_version", ruleset)]:
            if value is not MISSING:
                arguments[name] = value
        return capture_registry_inputs(
            database, self.durable.projection() if eligibility is MISSING else eligibility, **arguments
        )

    def discrepancy(self, roles, **kwargs):
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.capture(roles, **kwargs)
        self.assertEqual(caught.exception.code, "INPUT_DISCREPANCY")
        return caught.exception.message, caught.exception.discrepancy_sources

    def prepare(self):
        self.populate(*self.IDS)
        self.register(*self.IDS)

    def test_a_journal_written_by_the_javascript_gives_the_same_snapshots_and_refusals(self):
        recorded = parse_json(FIXTURE.read_text())
        self.store.close()
        self.population.close()
        os.remove(self.filename)
        database = sqlite3.connect(self.filename)
        database.executescript(recorded["dump"])
        database.close()
        self.store = ImpeachmentStore(self.filename)
        self.durable = DurableEligibility(event_store=self.store, authenticate=lambda command, cred: cred)
        self.assertGreater(len(recorded["captured"]), 15)
        for case in recorded["captured"]:
            arguments = {
                name: MISSING if isinstance(case[key], dict) and case[key].get("absent") else case[key]
                for name, key in [
                    ("roles", "roleMetadata"),
                    ("version", "roleMetadataVersion"),
                    ("ruleset", "rulesetVersion"),
                ]
            }
            expected = case["expected"]
            with self.subTest(case=case["name"]):
                if "ok" in expected:
                    self.assertEqual(canonical(self.capture(**arguments)), canonical(expected["ok"]))
                else:
                    self.assertEqual(self.discrepancy(**arguments), (expected["message"], expected["sources"]))

    def test_the_snapshots_cite_real_records_and_carry_their_own_versions(self):
        self.prepare()
        self.apply([{"type": "ALLEGATION_RECORDED", "identityId": "p2", "allegationId": "a-1", "effectiveAt": JAN_2}])
        self.apply(
            [{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p3", "proceedingId": "f-1", "effectiveAt": JAN_2}]
        )
        self.apply(
            [{"type": "FELONY_CONVICTION_ENTERED", "identityId": "p1", "convictionId": "v-1", "effectiveAt": JAN_2}]
        )
        self.apply([{"type": "DEATH_RECORDED", "identityId": "p6", "effectiveAt": JAN_2}])
        self.population.mark_terminal(
            {"id": "p6", "reason": "death", "actorId": "owner", "authorityReference": "death:1", "occurredAt": JAN_2}
        )

        def cite(rows):
            rows[0]["sourceEventIds"] = {"citizen": "m:1", "accusation": "m:2", "bad": 5}

        roles = self.roles(cite)
        before = copy.deepcopy(roles)
        result = self.capture(roles, version=4, ruleset="r9")
        self.assertEqual(roles, before)
        population, eligibility = result["population"], result["eligibility"]
        self.assertEqual(population["snapshotId"], "population:p7.e10.r4")
        self.assertEqual(eligibility["snapshotId"], "eligibility:p7.e10.r4")
        self.assertEqual(population["version"], 21)
        self.assertEqual(eligibility["populationVersion"], 21)
        self.assertEqual(population["authorityVersions"], {"population": 7, "eligibility": 10, "roleMetadata": 4})
        self.assertIsNot(population["authorityVersions"], eligibility["authorityVersions"])
        self.assertEqual(eligibility["rulesetVersion"], "r9")
        self.assertEqual(
            eligibility["validReasonCodes"],
            ["DECEASED", "CAPITAL_TERMINATED", "PERMANENT_FELONY_BAR", "FORMAL_PROCEEDING", "C4_TEMPORARY_RESTRICTION"],
        )
        by_id = {row["identityId"]: row for row in population["identities"]}
        self.assertEqual(
            by_id["p1"],
            {
                "identityId": "p1",
                "alive": True,
                "divisionId": "d1",
                "citizen": True,
                "willing": True,
                "jailed": False,
                "disenfranchised": True,
                "sourceEventIds": {"citizen": "m:1", "disenfranchised": "eligibility-event:9"},
            },
        )
        self.assertEqual(by_id["p6"]["alive"], False)
        self.assertEqual(by_id["p6"]["sourceEventIds"], {"alive": "population-event:7"})
        roles_by_id = {row["identityId"]: row for row in eligibility["roleEligibility"]}
        self.assertEqual(
            roles_by_id["p3"],
            {
                "identityId": "p3",
                "accusation": False,
                "trial": False,
                "reasonCodes": ["FORMAL_PROCEEDING"],
                "sourceEventIds": {"accusation": "eligibility-event:8", "trial": "eligibility-event:8"},
                "reasonSourceEventIds": {"FORMAL_PROCEEDING": "eligibility-event:8"},
            },
        )
        self.assertEqual(roles_by_id["p2"]["reasonCodes"], [])
        self.assertEqual(roles_by_id["p2"]["sourceEventIds"], {})
        self.assertEqual(
            roles_by_id["p1"]["sourceEventIds"], {"accusation": "eligibility-event:9", "trial": "eligibility-event:9"}
        )
        self.assertEqual(roles_by_id["p1"]["reasonCodes"], ["PERMANENT_FELONY_BAR"])
        self.assertEqual(roles_by_id["p6"]["reasonCodes"], ["DECEASED"])
        sources = population["authoritySources"]
        self.assertEqual(sources["population"], {"snapshotId": "population:7", "version": 7})
        self.assertEqual(sources["eligibility"], {"snapshotId": "eligibility:10", "version": 10})
        self.assertEqual(sources["roleMetadata"]["snapshotId"], "roleMetadata:4")
        self.assertNotEqual(
            sources["roleMetadata"]["digest"], eligibility["authoritySources"]["roleMetadata"]["digest"]
        )
        # Changing only what the role authority asserts about willingness changes only the population digest.

        def willing_changed(rows):
            cite(rows)
            rows[2]["willing"] = False

        changed = self.capture(self.roles(willing_changed), version=4, ruleset="r9")
        self.assertEqual(changed["population"]["authoritySources"]["population"], sources["population"])
        self.assertNotEqual(
            changed["population"]["authoritySources"]["roleMetadata"]["digest"], sources["roleMetadata"]["digest"]
        )
        self.assertEqual(
            changed["eligibility"]["authoritySources"]["roleMetadata"]["digest"],
            eligibility["authoritySources"]["roleMetadata"]["digest"],
        )

    def test_each_defect_in_the_inputs_is_a_discrepancy_naming_its_authority(self):
        self.prepare()
        role = {"authority": "roleMetadata", "snapshotId": "roleMetadata:1"}
        unversioned = {"authority": "roleMetadata", "snapshotId": None, "snapshotIdStatus": "MISSING"}
        for version in [MISSING, None, -1, 1.5, True, "1", 2**53]:
            with self.subTest(version=version):
                self.assertEqual(
                    self.discrepancy(self.roles(), version=version), ("MISSING_ROLE_METADATA_VERSION", [unversioned])
                )
        for ruleset in [MISSING, None, "", " r", "a\nb", 5]:
            with self.subTest(ruleset=ruleset):
                self.assertEqual(self.discrepancy(self.roles(), ruleset=ruleset), ("MISSING_RULESET", [role]))
        for roles in [MISSING, None, {}, "x", 7, ()]:
            with self.subTest(roles=roles):
                self.assertEqual(self.discrepancy(roles), ("INCOMPLETE_ROLE_METADATA", [role]))
        row = self.roles()[0]
        for roles, reason in [
            ([*self.roles(), None], "INVALID_ROLE_METADATA"),
            ([*self.roles(), 5], "INVALID_ROLE_METADATA"),
            ([*self.roles(), "p1"], "INVALID_ROLE_METADATA"),
            ([*self.roles(), {"identityId": " p"}], "INVALID_ROLE_METADATA"),
            ([*self.roles()[1:], {"citizen": True}], "INVALID_ROLE_METADATA"),
            ([*self.roles(), row], "DUPLICATE_ROLE_METADATA"),
            (self.roles()[1:], "INCOMPLETE_ROLE_METADATA"),
            ([*self.roles()[1:], {**row, "identityId": "ghost"}], "MISSING_ELIGIBILITY_IDENTITY"),
            (self.roles(lambda r: r[1].update(citizen="yes")), "INCOMPLETE_ROLE_METADATA"),
            (self.roles(lambda r: r[1].update(trial=None)), "INCOMPLETE_ROLE_METADATA"),
            (self.roles(lambda r: r[1].update(jailed=0)), "INCOMPLETE_ROLE_METADATA"),
            (self.roles(lambda r: r[1].pop("willing")), "INCOMPLETE_ROLE_METADATA"),
        ]:
            with self.subTest(reason=reason, roles=repr(roles)[-60:]):
                self.assertEqual(self.discrepancy(roles), (reason, [role]))

    def test_a_population_and_eligibility_that_disagree_are_a_discrepancy(self):
        self.prepare()
        self.population.mark_terminal(
            {"id": "p2", "reason": "death", "actorId": "owner", "authorityReference": "d:1", "occurredAt": JAN_2}
        )
        self.assertEqual(
            self.discrepancy(self.roles()),
            (
                "POPULATION_ELIGIBILITY_LIFECYCLE_MISMATCH",
                [
                    {"authority": "population", "snapshotId": "population:7"},
                    {"authority": "eligibility", "snapshotId": "eligibility:6"},
                ],
            ),
        )

    def test_an_identity_the_eligibility_log_never_registered_is_a_discrepancy_naming_eligibility(self):
        self.populate(*self.IDS)
        self.register(*self.IDS[:-1])
        self.assertEqual(
            self.discrepancy(self.roles()),
            ("MISSING_ELIGIBILITY_IDENTITY", [{"authority": "eligibility", "snapshotId": "eligibility:5"}]),
        )

    def test_an_eligibility_source_that_cannot_be_read_is_a_malformed_source(self):
        self.prepare()

        class Broken:
            version = 3

            def audit_log(self):
                raise RuntimeError("private detail")

        self.assertEqual(
            self.discrepancy(self.roles(), eligibility=Broken()),
            ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "eligibility", "snapshotId": "eligibility:3"}]),
        )
        self.assertEqual(
            self.discrepancy(self.roles(), eligibility=None),
            (
                "INVALID_SOURCE_VERSION",
                [{"authority": "eligibility", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
            ),
        )
        registry = EligibilityRegistry()
        self.assertEqual(self.discrepancy(self.roles(), eligibility=registry)[0], "MISSING_ELIGIBILITY_IDENTITY")

    def test_a_missing_population_table_is_a_database_error(self):
        database = sqlite3.connect(":memory:")
        self.addCleanup(database.close)
        with self.assertRaises(sqlite3.OperationalError):
            capture_registry_inputs(
                database, EligibilityRegistry(), role_metadata=[], role_metadata_version=1, ruleset_version="r"
            )

    def test_a_population_sequence_beyond_the_exact_range_cannot_be_read_as_in_javascript(self):
        raw = sqlite3.connect(self.filename)
        raw.execute("INSERT INTO sqlite_sequence(name, seq) VALUES ('population_events', 9007199254740991)")
        raw.commit()
        raw.close()
        self.populate("p1")
        self.register("p1")
        with self.assertRaises(OverflowError):
            self.capture(self.roles(ids=["p1"]))

    def test_a_population_reference_javascript_leaves_undefined_cannot_be_hashed(self):
        raw = sqlite3.connect(self.filename)
        raw.execute(
            "INSERT INTO population_identities (id, division, identity_class, creation_route, created_by, authority_reference, created_at) VALUES ('p1', 'd1', 'ordinary', 'founding', 'owner', 'f:1', '2026-01-01T00:00:00.000Z')"
        )
        raw.execute(
            "INSERT INTO population_events (sequence, identity_id, event_type, actor_id, authority_reference, occurred_at, details) VALUES (-1, 'p1', 'created', 'owner', 'f:1', '2026-01-01T00:00:00.000Z', '{}')"
        )
        raw.commit()
        raw.close()
        self.register("p1")
        result = self.capture(self.roles(ids=["p1"]))
        self.assertIs(result["population"]["authoritySources"]["population"], MISSING)
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            digest(result["population"])
        self.assertEqual(caught.exception.code, "INVALID_JSON")

    def test_a_row_factory_on_the_connection_does_not_change_the_result(self):
        self.prepare()
        plain = self.capture(self.roles())
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        database.row_factory = sqlite3.Row
        also = capture_registry_inputs(
            database,
            self.durable.projection(),
            role_metadata=self.roles(),
            role_metadata_version=1,
            ruleset_version="r1",
        )
        self.assertEqual(canonical(also), canonical(plain))

    def test_a_sum_of_versions_beyond_the_exact_range_is_rounded_as_javascript_rounds_it(self):
        self.prepare()
        result = self.capture(self.roles(), version=2**53 - 1)
        self.assertEqual(result["population"]["version"], 9007199254741004.0)
        self.assertEqual(result["population"]["snapshotId"], f"population:p6.e6.r{2**53 - 1}")
        self.assertFalse(is_safe_integer(result["population"]["version"]))

    def test_the_first_sorted_open_proceeding_is_the_one_cited(self):
        self.prepare()
        self.apply(
            [{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p1", "proceedingId": "f-b", "effectiveAt": JAN_2}]
        )
        self.apply(
            [{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p1", "proceedingId": "f-a", "effectiveAt": JAN_2}]
        )
        row = next(r for r in self.capture(self.roles())["eligibility"]["roleEligibility"] if r["identityId"] == "p1")
        self.assertEqual(row["reasonSourceEventIds"], {"FORMAL_PROCEEDING": "eligibility-event:8"})
        # The last matching event is cited when a proceeding is reopened after closing.
        self.apply(
            [{"type": "FORMAL_PROCEEDING_CLOSED", "identityId": "p1", "proceedingId": "f-a", "effectiveAt": JAN_2}]
        )
        self.apply(
            [{"type": "FORMAL_PROCEEDING_OPENED", "identityId": "p1", "proceedingId": "f-a", "effectiveAt": JAN_2}]
        )
        row = next(r for r in self.capture(self.roles())["eligibility"]["roleEligibility"] if r["identityId"] == "p1")
        self.assertEqual(row["reasonSourceEventIds"], {"FORMAL_PROCEEDING": "eligibility-event:10"})

    def test_an_empty_population_gives_empty_snapshots(self):
        result = self.capture([], version=0)
        self.assertEqual(result["population"]["identities"], [])
        self.assertEqual(result["eligibility"]["roleEligibility"], [])
        self.assertEqual(result["population"]["snapshotId"], "population:p0.e0.r0")
        self.assertEqual(result["population"]["version"], 0)
        self.assertEqual(os.path.exists(self.filename), True)


FEB_1 = "2026-02-01T00:00:00.000Z"


class RegistryCaptureWithPlannerTest(DurableCase):
    """Registry-only parts of the JavaScript tests that run the capture through the impeachment service.

    The service is a later port, so each test calls the capture itself and, where the original read the
    frozen panel, runs the ported panel calculator on the captured snapshot instead.
    """

    def build(self, count, change=None):
        self.base = base_snapshot(count)
        ids = [p["identityId"] for p in self.base["population"]["identities"]]
        self.populate(*ids)
        self.register(*ids)
        self.metadata = [{**p, "accusation": True, "trial": True} for p in self.base["population"]["identities"]]
        if change:
            change(self.metadata)
        self.role_version = 1
        self.ruleset = "r1"

    def captured(self):
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        return capture_registry_inputs(
            database,
            self.durable.projection(),
            role_metadata=self.metadata,
            role_metadata_version=self.role_version,
            ruleset_version=self.ruleset,
        )

    def planned(self, stage="ACCUSATION", **extra):
        snapshot = {**copy.deepcopy(self.base), **self.captured()}
        return plan_stage(snapshot, stage, **extra)

    def sources(self, panel, identity_id):
        return next(e for e in panel["exclusions"] if e["identityId"] == identity_id)["reasonSources"]

    def test_registry_integration_uses_actual_accepted_population_and_durable_eligibility_across_restart(self):
        self.build(8)
        self.assertEqual(self.durable.projection().version, 9)
        self.restart()
        self.assertEqual(self.durable.projection().version, 9)
        panel = self.planned()
        self.assertEqual(panel["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(len(panel["roster"]), 2)
        # A partially observed cross-authority terminal transition must not guess a panel.
        self.population.mark_terminal(
            {"id": "p1", "reason": "death", "actorId": "owner", "authorityReference": "death:1", "occurredAt": FEB_1}
        )
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.captured()
        self.assertEqual(caught.exception.message, "POPULATION_ELIGIBILITY_LIFECYCLE_MISMATCH")
        self.assertEqual(
            caught.exception.discrepancy_sources,
            [
                {"authority": "population", "snapshotId": "population:10"},
                {"authority": "eligibility", "snapshotId": "eligibility:9"},
            ],
        )

    def test_a_felony_conviction_between_stages_gives_fresh_attributable_snapshots(self):
        self.build(17)
        before = self.captured()
        accusation = self.planned()
        convicted = next(
            p["identityId"]
            for p in self.metadata
            if p["identityId"] != "accused" and p["identityId"] not in accusation["roster"]
        )
        self.apply(
            [
                {
                    "type": "FELONY_CONVICTION_ENTERED",
                    "identityId": convicted,
                    "convictionId": "conviction:1",
                    "effectiveAt": FEB_1,
                }
            ]
        )
        after = self.captured()
        for name in ["population", "eligibility"]:
            self.assertNotEqual(after[name]["snapshotId"], before[name]["snapshotId"])
            self.assertGreater(after[name]["version"], before[name]["version"])
            self.assertEqual(
                before[name]["authorityVersions"], {"population": 18, "eligibility": 18, "roleMetadata": 1}
            )
            self.assertEqual(after[name]["authorityVersions"], {"population": 18, "eligibility": 19, "roleMetadata": 1})
        self.assertEqual(
            [
                before["population"]["snapshotId"],
                before["eligibility"]["snapshotId"],
                after["population"]["snapshotId"],
                after["eligibility"]["snapshotId"],
            ],
            ["population:p18.e18.r1", "eligibility:p18.e18.r1", "population:p18.e19.r1", "eligibility:p18.e19.r1"],
        )
        self.assertEqual(after["eligibility"]["populationVersion"], after["population"]["version"])
        trial = self.planned("TRIAL", accusation_participants=accusation["roster"])
        self.assertEqual(trial["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(trial["roster"]), 11)
        self.assertNotIn(convicted, trial["roster"])
        self.assertEqual(trial["snapshotIds"][:3], ["population:p18.e19.r1", "office:1", "eligibility:p18.e19.r1"])
        self.assertEqual(
            self.sources(trial, convicted),
            [
                {"reasonCode": "DISENFRANCHISED", "sourceEventId": "eligibility-event:19"},
                {"reasonCode": "ROLE_INELIGIBLE", "sourceEventId": "eligibility-event:19"},
                {"reasonCode": "PERMANENT_FELONY_BAR", "sourceEventId": "eligibility-event:19"},
            ],
        )

    def test_a_willingness_change_after_a_shortage_lets_the_retry_empanel(self):
        self.build(8, lambda m: m[1].update(willing=False, sourceEventIds={"willing": "membership-event:1"}))
        first = self.planned()
        self.assertEqual(first["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        self.remember(self.captured())
        self.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        self.role_version = 2
        self.remember(self.captured())  # the store accepts the new role version without a discrepancy
        self.assertEqual(self.planned()["status"], "ACCUSATION_EMPANELED")

    def test_a_role_eligibility_change_between_stages_gets_a_new_eligibility_snapshot_and_a_sourced_exclusion(self):
        self.build(17)
        before = self.captured()
        accusation = self.planned()
        row = next(
            p for p in self.metadata if p["identityId"] != "accused" and p["identityId"] not in accusation["roster"]
        )
        row.update(trial=False, sourceEventIds={"trial": "role-decision:7"})
        self.role_version = 2
        after = self.captured()
        self.assertGreater(after["eligibility"]["version"], before["eligibility"]["version"])
        self.assertEqual(after["eligibility"]["snapshotId"], "eligibility:p18.e18.r2")
        trial = self.planned("TRIAL", accusation_participants=accusation["roster"])
        self.assertEqual(trial["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(trial["roster"]), 11)
        self.assertEqual(
            self.sources(trial, row["identityId"]),
            [{"reasonCode": "ROLE_INELIGIBLE", "sourceEventId": "role-decision:7"}],
        )

    def test_role_metadata_versions_are_part_of_the_snapshot_and_a_missing_one_fails_closed(self):
        self.build(8)
        self.role_version = 5
        captured = self.captured()
        self.assertEqual(
            [
                captured["population"]["snapshotId"],
                captured["eligibility"]["snapshotId"],
                captured["population"]["version"],
                captured["eligibility"]["version"],
                captured["eligibility"]["populationVersion"],
            ],
            ["population:p9.e9.r5", "eligibility:p9.e9.r5", 23, 23, 23],
        )
        for version in [MISSING, None, "1", 1.5, -1]:
            self.role_version = version
            with self.subTest(version=version), self.assertRaises(BootstrapImpeachmentError) as caught:
                self.captured()
            self.assertEqual(caught.exception.message, "MISSING_ROLE_METADATA_VERSION")
            self.assertEqual(
                caught.exception.discrepancy_sources,
                [{"authority": "roleMetadata", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
            )

    def test_an_advance_in_one_authority_is_visible_in_every_version_and_id(self):
        self.build(8)
        self.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        self.role_version = 2
        self.apply(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p5", "allegationId": "allegation:1", "effectiveAt": FEB_1}]
        )
        captured = self.captured()
        self.assertEqual(captured["population"]["snapshotId"], "population:p9.e10.r2")
        self.assertEqual(captured["population"]["version"], 21)
        self.assertEqual(
            captured["population"]["authorityVersions"], {"population": 9, "eligibility": 10, "roleMetadata": 2}
        )
        # The same sum from other versions is a different snapshot id, so a rollback cannot hide behind an advance.
        self.role_version = 1
        self.assertEqual(self.captured()["population"]["snapshotId"], "population:p9.e10.r1")
        # What the role authority asserted is bound by a digest, so a change under one version is visible.
        first = self.captured()["population"]["authoritySources"]["roleMetadata"]["digest"]
        self.metadata[2]["willing"] = False
        self.assertNotEqual(self.captured()["population"]["authoritySources"]["roleMetadata"]["digest"], first)

    def test_the_registry_adapter_cites_real_population_and_eligibility_events_and_passes_role_events_through(self):
        self.build(20)
        row = {p["identityId"]: p for p in self.metadata}

        def proceeding(kind, identity_id, proceeding_id):
            return {
                "type": f"FORMAL_PROCEEDING_{kind}",
                "identityId": identity_id,
                "proceedingId": proceeding_id,
                "effectiveAt": FEB_1,
            }

        def terminal(identity_id, number):
            self.population.mark_terminal(
                {
                    "id": identity_id,
                    "reason": "death",
                    "actorId": "owner",
                    "authorityReference": f"death:{number}",
                    "occurredAt": FEB_1,
                }
            )

        # p1: a later proceeding has closed, so the open one is not the latest opening. p10: the open
        # proceeding was closed once and reopened.
        self.apply(
            [
                proceeding("OPENED", "p1", "proceeding:1"),
                proceeding("OPENED", "p1", "proceeding:0"),
                proceeding("CLOSED", "p1", "proceeding:0"),
            ]
        )
        self.apply(
            [
                {
                    "type": "C4_CREATION_EVENT_OPEN",
                    "affectedIdentityIds": ["p2", "p3"],
                    "proceedingId": "c4:1",
                    "effectiveAt": FEB_1,
                }
            ]
        )
        self.apply([{"type": "DEATH_RECORDED", "identityId": "p4", "effectiveAt": FEB_1}])
        terminal("p4", 1)
        self.apply(
            [
                {
                    "type": "FELONY_CONVICTION_ENTERED",
                    "identityId": "p7",
                    "convictionId": "conviction:7",
                    "effectiveAt": FEB_1,
                }
            ]
        )
        # p12: convicted, then deceased; its terminal row is the latest population event, p4's is not.
        self.apply(
            [
                {
                    "type": "FELONY_CONVICTION_ENTERED",
                    "identityId": "p12",
                    "convictionId": "conviction:12",
                    "effectiveAt": FEB_1,
                },
                {"type": "DEATH_RECORDED", "identityId": "p12", "effectiveAt": FEB_1},
            ]
        )
        terminal("p12", 2)
        self.apply(
            [
                proceeding("OPENED", "p10", "proceeding:10"),
                proceeding("CLOSED", "p10", "proceeding:10"),
                proceeding("OPENED", "p10", "proceeding:10"),
            ]
        )
        log = self.durable.projection().audit_log(after_version=21)
        self.assertEqual(
            [
                [e["version"], e["type"], e.get("identityId", e.get("affectedIdentityIds")), e.get("proceedingId")]
                for e in log
            ],
            [
                [22, "FORMAL_PROCEEDING_OPENED", "p1", "proceeding:1"],
                [23, "FORMAL_PROCEEDING_OPENED", "p1", "proceeding:0"],
                [24, "FORMAL_PROCEEDING_CLOSED", "p1", "proceeding:0"],
                [25, "C4_CREATION_EVENT_OPEN", ["p2", "p3"], "c4:1"],
                [26, "DEATH_RECORDED", "p4", None],
                [27, "FELONY_CONVICTION_ENTERED", "p7", None],
                [28, "FELONY_CONVICTION_ENTERED", "p12", None],
                [29, "DEATH_RECORDED", "p12", None],
                [30, "FORMAL_PROCEEDING_OPENED", "p10", "proceeding:10"],
                [31, "FORMAL_PROCEEDING_CLOSED", "p10", "proceeding:10"],
                [32, "FORMAL_PROCEEDING_OPENED", "p10", "proceeding:10"],
            ],
        )
        row["p5"].update(jailed=True, sourceEventIds={"jailed": "custody:5"})
        row["p6"].update(citizen=False, sourceEventIds={"citizen": "membership:6"})
        row["p8"].update(willing=False, sourceEventIds={"willing": "membership:8"})
        row["p9"].update(accusation=False, sourceEventIds={"accusation": "role-decision:9"})
        row["p10"].update(accusation=False, sourceEventIds={"accusation": "role-decision:10"})
        panel = self.planned()
        self.assertEqual(panel["status"], "ACCUSATION_EMPANELED", panel.get("reason"))

        def event(number):
            return f"eligibility-event:{number}"

        def source(code, event_id):
            return {"reasonCode": code, "sourceEventId": event_id}

        self.assertEqual(
            self.sources(panel, "p1"), [source("ROLE_INELIGIBLE", event(22)), source("FORMAL_PROCEEDING", event(22))]
        )
        for identity_id in ["p2", "p3"]:
            self.assertEqual(
                self.sources(panel, identity_id),
                [source("ROLE_INELIGIBLE", event(25)), source("C4_TEMPORARY_RESTRICTION", event(25))],
            )
        self.assertEqual(
            self.sources(panel, "p4"),
            [
                source("NOT_LIVING", "population-event:22"),
                source("ROLE_INELIGIBLE", event(26)),
                source("DECEASED", event(26)),
            ],
        )
        self.assertEqual(self.sources(panel, "p5"), [source("JAILED", "custody:5")])
        self.assertEqual(self.sources(panel, "p6"), [source("NOT_CIVILIAN_OR_MEMBER", "membership:6")])
        self.assertEqual(
            self.sources(panel, "p7"),
            [
                source("DISENFRANCHISED", event(27)),
                source("ROLE_INELIGIBLE", event(27)),
                source("PERMANENT_FELONY_BAR", event(27)),
            ],
        )
        # The conviction stays the source of disenfranchisement after death becomes the franchise reason.
        self.assertEqual(
            self.sources(panel, "p12"),
            [
                source("NOT_LIVING", "population-event:23"),
                source("DISENFRANCHISED", event(28)),
                source("ROLE_INELIGIBLE", event(29)),
                source("DECEASED", event(29)),
            ],
        )
        self.assertEqual(self.sources(panel, "p8"), [source("UNWILLING", "membership:8")])
        self.assertEqual(self.sources(panel, "p9"), [source("ROLE_INELIGIBLE", "role-decision:9")])
        self.assertEqual(
            self.sources(panel, "p10"),
            [source("ROLE_INELIGIBLE", "role-decision:10"), source("FORMAL_PROCEEDING", event(32))],
        )
        # The cited events exist in their authorities; an unaffected identity gets no source at all.
        self.assertEqual(
            [[e["sequence"], e["eventType"]] for e in self.population.get_events("p4")],
            [[5, "created"], [22, "terminal"]],
        )
        self.assertEqual(
            [[e["sequence"], e["eventType"]] for e in self.population.get_events("p12")],
            [[13, "created"], [23, "terminal"]],
        )
        captured = self.captured()
        self.assertEqual(
            next(p for p in captured["population"]["identities"] if p["identityId"] == "p4")["sourceEventIds"],
            {"alive": "population-event:22"},
        )
        self.assertEqual(
            next(p for p in captured["population"]["identities"] if p["identityId"] == "p11")["sourceEventIds"], {}
        )
        self.assertEqual(
            next(r for r in captured["eligibility"]["roleEligibility"] if r["identityId"] == "p11"),
            {
                "identityId": "p11",
                "accusation": True,
                "trial": True,
                "reasonCodes": [],
                "sourceEventIds": {},
                "reasonSourceEventIds": {},
            },
        )

    def remember(self, captured, case_id="case"):
        """Record a capture with the store the way the service does: each authority first, then the source."""
        for name in ("population", "eligibility"):
            scope = f"{case_id}:{name}" if name == "eligibility" else name
            for authority, own in captured[name]["authoritySources"].items():
                self.store.remember_source(f"{scope}/{authority}", own, authority)
            self.store.remember_source(scope, captured[name], name)

    def refused_by_store(self, captured):
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.remember(captured)
        self.assertEqual(caught.exception.code, "INPUT_DISCREPANCY")
        return caught.exception.message

    def test_the_store_refuses_a_lowered_masked_or_provenance_only_role_metadata_change(self):
        self.build(8)
        self.role_version = 5
        self.remember(self.captured())
        self.remember(self.captured())  # the same capture again is accepted
        self.role_version = 4
        self.assertEqual(self.refused_by_store(self.captured()), "STALE_SOURCE")
        # An equal sum from a different set of authority versions is not the same snapshot: the role record went back.
        self.apply(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "allegation:1", "effectiveAt": FEB_1}]
        )
        self.assertEqual(self.refused_by_store(self.captured()), "STALE_SOURCE")
        self.role_version = 5
        self.remember(self.captured())
        self.tearDownFile()
        self.build(8)
        self.remember(self.captured())
        self.metadata[1]["sourceEventIds"] = {"willing": "membership-event:9"}
        self.assertEqual(self.refused_by_store(self.captured()), "NON_IDEMPOTENT_SOURCE")

    def test_the_store_refuses_a_change_in_one_authority_hidden_behind_an_advance_in_another(self):
        def allegation(number):
            self.apply(
                [
                    {
                        "type": "ALLEGATION_RECORDED",
                        "identityId": "p5",
                        "allegationId": f"allegation:{number}",
                        "effectiveAt": FEB_1,
                    }
                ]
            )

        def fresh(version=1):
            self.tearDownFile()
            self.build(8, lambda m: m[1].update(willing=False, sourceEventIds={"willing": "membership-event:1"}))
            self.role_version = version
            self.remember(self.captured())

        # Control: both authorities advance and the role record carries its new version.
        fresh()
        self.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        self.role_version = 2
        allegation(1)
        self.remember(self.captured())
        # A role fact changed under the old version while an unrelated eligibility event arrived, then a role decision.
        fresh()
        self.metadata[1]["willing"] = True
        allegation(1)
        self.assertEqual(self.refused_by_store(self.captured()), "NON_IDEMPOTENT_SOURCE")
        fresh()
        self.metadata[2]["trial"] = False
        allegation(1)
        self.assertEqual(self.refused_by_store(self.captured()), "NON_IDEMPOTENT_SOURCE")
        # The ruleset is caller-supplied under the same counter.
        fresh()
        self.ruleset = "r2"
        allegation(1)
        self.assertEqual(self.refused_by_store(self.captured()), "NON_IDEMPOTENT_SOURCE")
        # An older role record offered after a newer one was used; two eligibility events make the sum larger.
        fresh(6)
        self.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        self.role_version = 5
        allegation(1)
        allegation(2)
        self.assertEqual(self.refused_by_store(self.captured()), "STALE_SOURCE")
        # A stale eligibility projection offered after a newer one was used, behind a larger role-metadata advance.
        fresh()
        stale = self.durable.projection()
        allegation(1)
        self.remember(self.captured())
        self.assertEqual(self.captured()["population"]["snapshotId"], "population:p9.e10.r1")
        self.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        self.role_version = 3
        database = sqlite3.connect(self.filename)
        self.addCleanup(database.close)
        old = capture_registry_inputs(
            database, stale, role_metadata=self.metadata, role_metadata_version=3, ruleset_version="r1"
        )
        self.assertEqual(self.refused_by_store(old), "STALE_SOURCE")

    def test_a_role_authority_fact_without_a_source_event_is_left_out_or_fails_closed(self):
        # A value that is not a string, including one canonical JSON cannot carry, is no source event.
        unusable = [float("nan"), float("inf"), 5, None]
        for change, reason in [
            ({"jailed": True}, "MISSING_POPULATION_PROVENANCE"),
            ({"accusation": False}, "MISSING_ELIGIBILITY_PROVENANCE"),
            *[
                item
                for bad in unusable
                for item in [
                    ({"jailed": True, "sourceEventIds": {"jailed": bad}}, "MISSING_POPULATION_PROVENANCE"),
                    ({"accusation": False, "sourceEventIds": {"accusation": bad}}, "MISSING_ELIGIBILITY_PROVENANCE"),
                ]
            ],
        ]:
            with self.subTest(change=repr(change)):
                self.tearDownFile()
                self.build(17, lambda rows, change=change: rows[1].update(change))
                panel = self.planned()
                self.assertEqual(panel["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(panel["reason"], reason)
        # On a fact that excludes nobody it is left out of the snapshot, never recorded or replaced.
        self.tearDownFile()
        self.build(
            17,
            lambda rows: rows[1].update(
                sourceEventIds={"willing": float("nan"), "citizen": 10**20, "trial": float("inf")}
            ),
        )
        panel = self.planned()
        self.assertEqual(panel["status"], "ACCUSATION_EMPANELED")
        captured = self.captured()
        self.assertEqual(
            next(p for p in captured["population"]["identities"] if p["identityId"] == "p1")["sourceEventIds"], {}
        )
        self.assertEqual(
            next(r for r in captured["eligibility"]["roleEligibility"] if r["identityId"] == "p1")["sourceEventIds"], {}
        )

    def test_the_registry_capture_names_the_role_authority_when_its_version_is_missing(self):
        self.build(17)
        self.role_version = MISSING
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            self.captured()
        self.assertEqual(
            caught.exception.discrepancy_sources,
            [{"authority": "roleMetadata", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
        )

    def tearDownFile(self):
        """Start a fresh database for the next case of a loop."""
        self.store.close()
        self.population.close()
        for suffix in ["", "-journal"]:
            if os.path.exists(self.filename + suffix):
                os.remove(self.filename + suffix)
        self.population = PopulationRegistry(self.filename)
        self.store = ImpeachmentStore(self.filename)
        self.durable = DurableEligibility(event_store=self.store, authenticate=authenticate)
        self.sequence = 0


if __name__ == "__main__":
    unittest.main()
