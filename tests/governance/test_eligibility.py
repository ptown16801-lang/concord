"""Eligibility tests carried over one for one from test/eligibility.test.js.

tests/PORT_MAP.csv lists each JavaScript test beside its Python counterpart.
"""

import unittest
from datetime import UTC, datetime, timedelta, timezone

from concord.governance.eligibility import EligibilityEventType as T
from concord.governance.eligibility import (
    EligibilityRegistry,
    EligibilityTransitionError,
)
from concord.javascript import to_string


def at(minute):
    return f"2026-09-16T10:{minute:02d}:00.000Z"


def register(registry, identity_id="ordinary-1"):
    return registry.apply({"type": T["IDENTITY_REGISTERED"], "identityId": identity_id, "effectiveAt": at(0)})


class EligibilityTest(unittest.TestCase):
    def assert_code(self, code, call, *args, **kwargs):
        with self.assertRaises(EligibilityTransitionError) as raised:
            call(*args, **kwargs)
        self.assertEqual(raised.exception.code, code)

    def test_allegation_is_audited_but_does_not_affect_eligibility(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply(
            {"type": T["ALLEGATION_RECORDED"], "identityId": "ordinary-1", "allegationId": "a-1", "effectiveAt": at(1)}
        )
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(2)), {"eligible": True, "reason": None})
        self.assertEqual(registry.state_at("ordinary-1")["allegationCount"], 1)

    def test_formal_proceedings_bar_new_ballots_while_retaining_an_accepted_ballot(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_OPENED"],
                "identityId": "ordinary-1",
                "proceedingId": "p-1",
                "effectiveAt": at(10),
            }
        )
        self.assertEqual(
            registry.can_cast_new_ballot("ordinary-1", at=at(11)), {"eligible": False, "reason": "FORMAL_PROCEEDING"}
        )
        status = registry.election_status("ordinary-1", closes_at=at(50), accepted_ballot_at=at(5), at=at(11))
        self.assertEqual(status["status"], "ACCEPTED")

    def test_pre_ballot_death_bars_voting_and_post_ballot_death_retains_acceptance(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply({"type": T["DEATH_RECORDED"], "identityId": "ordinary-1", "effectiveAt": at(10)})
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(11))["reason"], "DECEASED")
        self.assertEqual(
            registry.election_status("ordinary-1", closes_at=at(50), accepted_ballot_at=at(5), at=at(20)),
            {"status": "ACCEPTED", "retained": True, "acceptedBallotAt": at(5)},
        )
        self.assert_code(
            "TERMINAL_IDENTITY",
            registry.apply,
            {
                "type": T["FORMAL_PROCEEDING_OPENED"],
                "identityId": "ordinary-1",
                "proceedingId": "late",
                "effectiveAt": at(12),
            },
        )

    def test_capital_termination_is_a_distinct_final_state(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply({"type": T["CAPITAL_TERMINATION_RECORDED"], "identityId": "ordinary-1", "effectiveAt": at(4)})
        self.assertEqual(registry.state_at("ordinary-1")["terminalStatus"], "CAPITAL_TERMINATED")
        self.assert_code(
            "TERMINAL_IDENTITY",
            registry.apply,
            {
                "type": T["FELONY_CONVICTION_ENTERED"],
                "identityId": "ordinary-1",
                "convictionId": "f",
                "effectiveAt": at(5),
            },
        )

    def test_felony_conviction_creates_an_immediate_permanent_franchise_bar(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply(
            {
                "type": T["FELONY_CONVICTION_ENTERED"],
                "identityId": "ordinary-1",
                "convictionId": "f-1",
                "effectiveAt": at(10),
            }
        )
        self.assertIs(registry.can_cast_new_ballot("ordinary-1", at=at(9))["eligible"], True)
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(10))["reason"], "PERMANENT_FELONY_BAR")
        self.assert_code(
            "REPEATED_TRANSITION",
            registry.apply,
            {
                "type": T["FELONY_CONVICTION_ENTERED"],
                "identityId": "ordinary-1",
                "convictionId": "f-2",
                "effectiveAt": at(11),
            },
        )

    def test_authenticated_c4_creation_restricts_exactly_its_affected_identities_until_restoration(self):
        registry = EligibilityRegistry()
        register(registry, "ordinary-1")
        registry.apply({"type": T["IDENTITY_REGISTERED"], "identityId": "ordinary-2", "effectiveAt": at(0)})
        self.assert_code(
            "UNAUTHENTICATED_C4",
            registry.apply,
            {
                "type": T["C4_CREATION_EVENT_OPEN"],
                "proceedingId": "c4-1",
                "affectedIdentityIds": ["ordinary-1"],
                "effectiveAt": at(10),
            },
        )
        registry.apply(
            {
                "type": T["C4_CREATION_EVENT_OPEN"],
                "proceedingId": "c4-1",
                "affectedIdentityIds": ["ordinary-1"],
                "authentication": {"authorityId": "court-1", "signature": "evidence"},
                "effectiveAt": at(10),
            }
        )
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(11))["reason"], "C4_TEMPORARY_RESTRICTION")
        self.assertIs(registry.can_cast_new_ballot("ordinary-2", at=at(11))["eligible"], True)
        registry.apply(
            {
                "type": T["C4_RESTRICTION_CLOSED"],
                "identityId": "ordinary-1",
                "proceedingId": "c4-1",
                "effectiveAt": at(20),
            }
        )
        self.assertIs(registry.election_status("ordinary-1", closes_at=at(30), at=at(21))["eligible"], True)

    def test_restoration_after_close_does_not_reopen_the_election(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_OPENED"],
                "identityId": "ordinary-1",
                "proceedingId": "p-1",
                "effectiveAt": at(10),
            }
        )
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_CLOSED"],
                "identityId": "ordinary-1",
                "proceedingId": "p-1",
                "effectiveAt": at(40),
            }
        )
        status = registry.election_status("ordinary-1", closes_at=at(30), at=at(50))
        self.assertEqual(status["status"], "CLOSED")
        self.assertIs(status["eligible"], False)
        self.assertEqual(status["reason"], "FORMAL_PROCEEDING")

    def test_invalid_and_repeated_transitions_roll_back_an_entire_optimistic_batch(self):
        registry = EligibilityRegistry()
        register(registry)
        version = registry.version
        self.assert_code(
            "INVALID_TRANSITION",
            registry.apply_batch,
            [
                {
                    "type": T["ALLEGATION_RECORDED"],
                    "identityId": "ordinary-1",
                    "allegationId": "a-1",
                    "effectiveAt": at(5),
                },
                {
                    "type": T["FORMAL_PROCEEDING_CLOSED"],
                    "identityId": "ordinary-1",
                    "proceedingId": "missing",
                    "effectiveAt": at(6),
                },
            ],
            expected_version=version,
        )
        self.assertEqual(registry.version, version)
        self.assertEqual(registry.state_at("ordinary-1")["allegationCount"], 0)
        self.assert_code("REPEATED_TRANSITION", register, registry)
        self.assert_code(
            "VERSION_CONFLICT",
            registry.apply,
            {
                "type": T["ALLEGATION_RECORDED"],
                "identityId": "ordinary-1",
                "allegationId": "late",
                "effectiveAt": at(3),
            },
            expected_version=0,
        )

    def test_historical_version_reconstruction_is_auditable(self):
        registry = EligibilityRegistry()
        register(registry)
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_OPENED"],
                "identityId": "ordinary-1",
                "proceedingId": "p-1",
                "effectiveAt": at(10),
            }
        )
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_CLOSED"],
                "identityId": "ordinary-1",
                "proceedingId": "p-1",
                "effectiveAt": at(20),
            }
        )
        self.assertIs(registry.state_at("ordinary-1", version=2)["eligible"], False)
        self.assertIs(registry.state_at("ordinary-1", version=3)["eligible"], True)
        self.assertEqual([event["version"] for event in registry.audit_log()], [1, 2, 3])

    def test_jon_315_shared_id_policy_applies_to_all_transition_and_authority_fields(self):
        for bad in ["a\nb", "a\u0000b", "a\u0085b", "a\u009fb", " padded ", "x" * 257]:
            with self.subTest(bad=bad[:12]):
                registry = EligibilityRegistry()
                register(registry)
                cases = [
                    {"type": T["IDENTITY_REGISTERED"], "identityId": bad},
                    {"type": T["ALLEGATION_RECORDED"], "identityId": "ordinary-1", "allegationId": bad},
                    {"type": T["FELONY_CONVICTION_ENTERED"], "identityId": "ordinary-1", "convictionId": bad},
                    *[
                        {"type": T[kind], "identityId": "ordinary-1", "proceedingId": bad}
                        for kind in ("FORMAL_PROCEEDING_OPENED", "FORMAL_PROCEEDING_CLOSED", "C4_RESTRICTION_CLOSED")
                    ],
                    {
                        "type": T["C4_CREATION_EVENT_OPEN"],
                        "proceedingId": bad,
                        "affectedIdentityIds": ["ordinary-1"],
                        "authentication": {"authorityId": "court"},
                    },
                    {
                        "type": T["C4_CREATION_EVENT_OPEN"],
                        "proceedingId": "p",
                        "affectedIdentityIds": [bad],
                        "authentication": {"authorityId": "court"},
                    },
                ]
                for command in cases:
                    self.assert_code("INVALID_IDENTIFIER", registry.apply, {**command, "effectiveAt": at(1)})
                    self.assertEqual(registry.version, 1)
                self.assert_code(
                    "UNAUTHENTICATED_C4",
                    registry.apply,
                    {
                        "type": T["C4_CREATION_EVENT_OPEN"],
                        "proceedingId": "p",
                        "affectedIdentityIds": ["ordinary-1"],
                        "authentication": {"authorityId": bad},
                        "effectiveAt": at(1),
                    },
                )
                self.assert_code("INVALID_IDENTIFIER", registry.state_at, bad)


class EligibilityPortTest(unittest.TestCase):
    """Behaviour the port pins down that the JavaScript tests did not cover."""

    def assert_code(self, code, call, *args, **kwargs):
        with self.assertRaises(EligibilityTransitionError) as raised:
            call(*args, **kwargs)
        self.assertEqual(raised.exception.code, code)

    def test_a_command_that_is_a_list_is_refused_for_its_missing_identifier_as_javascript_does(self):
        registry = EligibilityRegistry()
        for command in [[], ["x"]]:
            with self.subTest(command=command):
                self.assert_code("INVALID_IDENTIFIER", registry.apply_batch, [command])
        for command in [None, 5, "text"]:
            with self.subTest(command=command):
                self.assert_code("INVALID_COMMAND", registry.apply_batch, [command])
        self.assertEqual(registry.version, 0)

    def test_the_clock_is_read_on_entry_and_every_clock_value_is_checked(self):
        ticks = []

        def clock():
            ticks.append(1)
            return datetime(2026, 9, 16, 10, len(ticks), tzinfo=UTC)

        registry = EligibilityRegistry(clock=clock)
        register(registry)
        before = len(ticks)
        self.assert_code("INVALID_TIME", registry.election_status, "ordinary-1", closes_at="garbage")
        self.assertEqual(len(ticks), before + 1)
        self.assert_code("INVALID_TIME", registry.election_status, "ordinary-1")
        self.assert_code("INVALID_IDENTIFIER", registry.can_cast_new_ballot, " bad ")
        broken = EligibilityRegistry(clock=lambda: None)
        self.assert_code("INVALID_TIME", broken.can_cast_new_ballot, "ordinary-1")
        far = datetime(9999, 12, 31, 23, tzinfo=timezone(timedelta(hours=-5)))
        self.assert_code("INVALID_TIME", registry.state_at, "ordinary-1", at=far)
        for impossible in ["2025-02-30T00:00:00.000Z", "2025-04-31T00:00:00.000Z", "2025-01-01T24:00:00.000Z"]:
            with self.subTest(impossible=impossible):
                self.assert_code("INVALID_TIME", registry.state_at, "ordinary-1", at=impossible)

    def test_times_are_strict_and_written_in_one_form(self):
        registry = EligibilityRegistry()
        for bad in [
            "2026-09-16",
            "2026-09-16T10:00:00Z",
            "2026-09-16T10:00:00.000+00:00",
            "2026-13-01T00:00:00.000Z",
            "0000-01-01T00:00:00.000Z",
            "\u0662\u0660\u0662\u0666-09-16T10:00:00.000Z",
            "2026-09-16T10:00:00.000Z\n",
            0,
            1789000000000,
            True,
            datetime(2026, 9, 16, 10, 0),  # noqa: DTZ001 - refused on purpose
        ]:
            with self.subTest(bad=bad):
                self.assert_code(
                    "INVALID_TIME",
                    registry.apply,
                    {"type": T["IDENTITY_REGISTERED"], "identityId": "ordinary-1", "effectiveAt": bad},
                )
        self.assertEqual(registry.version, 0)
        offset = datetime(2026, 9, 16, 12, 0, 0, 123999, tzinfo=timezone(timedelta(hours=2)))
        event = registry.apply({"type": T["IDENTITY_REGISTERED"], "identityId": "ordinary-1", "effectiveAt": offset})
        self.assertEqual(event["effectiveAt"], "2026-09-16T10:00:00.123Z")

    def test_clock_supplies_missing_times_and_time_cannot_go_backwards(self):
        ticks = iter(datetime(2026, 9, 16, 10, minute, tzinfo=UTC) for minute in range(60))
        registry = EligibilityRegistry(clock=lambda: next(ticks))
        event = registry.apply({"type": T["IDENTITY_REGISTERED"], "identityId": "ordinary-1"})
        self.assertEqual((event["effectiveAt"], event["recordedAt"]), (at(0), at(1)))
        self.assert_code(
            "NON_MONOTONIC_TIME",
            registry.apply,
            {
                "type": T["ALLEGATION_RECORDED"],
                "identityId": "ordinary-1",
                "allegationId": "a",
                "effectiveAt": "2026-09-16T09:59:59.999Z",
            },
        )

    def test_returned_records_cannot_change_the_registry(self):
        registry = EligibilityRegistry()
        register(registry)
        authentication = {"authorityId": "court-1", "evidence": ["sealed"]}
        event = registry.apply(
            {
                "type": T["C4_CREATION_EVENT_OPEN"],
                "proceedingId": "c4-1",
                "affectedIdentityIds": ["ordinary-1"],
                "authentication": authentication,
                "effectiveAt": at(1),
            }
        )
        authentication["evidence"].append("tampered")
        event["affectedIdentityIds"].append("ordinary-2")
        registry.audit_log()[0]["identityId"] = "someone-else"
        log = registry.audit_log()
        self.assertEqual(log[0]["identityId"], "ordinary-1")
        self.assertEqual(log[1]["affectedIdentityIds"], ["ordinary-1"])
        self.assertEqual(log[1]["authentication"], {"authorityId": "court-1", "evidence": ["sealed"]})

    def test_open_proceeding_ids_are_listed_in_javascript_string_order(self):
        registry = EligibilityRegistry()
        register(registry)
        for number, proceeding in enumerate(["\uffff", "\U00010000", "b", "a"], start=1):
            registry.apply(
                {
                    "type": T["FORMAL_PROCEEDING_OPENED"],
                    "identityId": "ordinary-1",
                    "proceedingId": proceeding,
                    "effectiveAt": at(number),
                }
            )
        self.assertEqual(registry.state_at("ordinary-1")["openFormalProceedingIds"], ["a", "b", "\U00010000", "\uffff"])

    def test_c4_and_formal_proceedings_follow_the_precedence_and_clearing_rules(self):
        registry = EligibilityRegistry()
        register(registry)
        c4 = {
            "type": T["C4_CREATION_EVENT_OPEN"],
            "proceedingId": "c4-1",
            "affectedIdentityIds": ["ordinary-1"],
            "authentication": {"authorityId": "court"},
            "effectiveAt": at(1),
        }
        registry.apply(c4)
        self.assert_code("REPEATED_TRANSITION", registry.apply, {**c4, "effectiveAt": at(2)})
        self.assert_code(
            "INVALID_TRANSITION",
            registry.apply,
            {
                "type": T["C4_RESTRICTION_CLOSED"],
                "identityId": "ordinary-1",
                "proceedingId": "other",
                "effectiveAt": at(3),
            },
        )
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(4))["reason"], "C4_TEMPORARY_RESTRICTION")
        registry.apply(
            {
                "type": T["FORMAL_PROCEEDING_OPENED"],
                "identityId": "ordinary-1",
                "proceedingId": "f-1",
                "effectiveAt": at(5),
            }
        )
        self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(6))["reason"], "FORMAL_PROCEEDING")
        registry.apply({"type": T["DEATH_RECORDED"], "identityId": "ordinary-1", "effectiveAt": at(7)})
        state = registry.state_at("ordinary-1")
        self.assertEqual((state["openFormalProceedingIds"], state["openC4RestrictionIds"]), ([], []))
        self.assertEqual(state["reason"], "DECEASED")
        # The earlier state is still reconstructable.
        self.assertEqual(registry.state_at("ordinary-1", version=3)["openC4RestrictionIds"], ["c4-1"])

    def test_deeply_nested_evidence_either_succeeds_or_leaves_nothing_recorded(self):
        def nested(depth):
            value = []
            for _ in range(depth):
                value = [value]
            return value

        for depth in [10, 100, 200, 300, 400, 450, 480, 490, 495, 500, 600]:
            registry = EligibilityRegistry()
            register(registry)
            command = {
                "type": T["C4_CREATION_EVENT_OPEN"],
                "proceedingId": "c4",
                "affectedIdentityIds": ["ordinary-1"],
                "authentication": {"authorityId": "court", "evidence": nested(depth)},
                "effectiveAt": at(1),
            }
            with self.subTest(depth=depth):
                try:
                    registry.apply(command)
                except RecursionError:
                    self.assertEqual(registry.version, 1)
                    self.assertEqual(registry.can_cast_new_ballot("ordinary-1", at=at(2))["eligible"], True)
                else:
                    self.assertEqual(registry.version, 2)

    def test_a_message_javascript_cannot_write_is_a_type_error_as_in_javascript(self):
        registry = EligibilityRegistry()
        register(registry)
        unwritable = {"toString": None}
        with self.assertRaises(TypeError):
            registry.apply({"type": unwritable, "identityId": "ordinary-1", "effectiveAt": at(1)})
        with self.assertRaises(TypeError):
            registry.apply_batch([], expected_version=unwritable)
        with self.assertRaises(TypeError):
            registry.apply({"type": [{"toString": 1}], "identityId": "ordinary-1", "effectiveAt": at(1)})
        for writable in [{"valueOf": None}, {"a": 1}, [1, None, [2]], None, 1.5, True]:
            with self.subTest(writable=writable):
                self.assert_code(
                    "UNKNOWN_TRANSITION",
                    registry.apply,
                    {"type": writable, "identityId": "ordinary-1", "effectiveAt": at(1)},
                )
        self.assertEqual(registry.version, 1)
        self.assertEqual(
            [to_string(v) for v in [None, True, 1, 1.5, -0.0, "x", [1, None, [2, {"a": 1}]], {"valueOf": 1}]],
            ["null", "true", "1", "1.5", "0", "x", "1,,2,[object Object]", "[object Object]"],
        )

    def test_versions_that_are_booleans_are_refused_everywhere(self):
        registry = EligibilityRegistry()
        register(registry)
        self.assertRaises(TypeError, registry.audit_log, after_version=True)
        self.assertRaises(ValueError, registry.state_at, "ordinary-1", version=True)
        self.assertRaises(TypeError, registry.audit_log, after_version=1.0)
        self.assertRaises(ValueError, registry.state_at, "ordinary-1", version=1.0)

    def test_remaining_refusal_codes(self):
        registry = EligibilityRegistry()
        register(registry)
        base = {"identityId": "ordinary-1", "effectiveAt": at(1)}
        self.assert_code("EMPTY_BATCH", registry.apply_batch, [])
        self.assert_code("EMPTY_BATCH", registry.apply_batch, ({**base, "type": T["DEATH_RECORDED"]},))
        self.assert_code("INVALID_COMMAND", registry.apply, "DEATH_RECORDED")
        self.assert_code("UNKNOWN_TRANSITION", registry.apply, {**base, "type": "PARDON"})
        for odd in [None, 7, ["DEATH_RECORDED"], {"type": "DEATH_RECORDED"}]:
            self.assert_code("UNKNOWN_TRANSITION", registry.apply, {**base, "type": odd})
        self.assert_code(
            "UNKNOWN_IDENTITY", registry.apply, {**base, "identityId": "stranger", "type": T["DEATH_RECORDED"]}
        )
        self.assert_code(
            "VERSION_CONFLICT", registry.apply, {**base, "type": T["DEATH_RECORDED"]}, expected_version=True
        )
        c4 = {
            "type": T["C4_CREATION_EVENT_OPEN"],
            "proceedingId": "c4",
            "authentication": {"authorityId": "court"},
            "effectiveAt": at(1),
        }
        self.assert_code("EMPTY_AFFECTED_LIST", registry.apply, {**c4, "affectedIdentityIds": []})
        self.assert_code(
            "DUPLICATE_AFFECTED_IDENTITY", registry.apply, {**c4, "affectedIdentityIds": ["ordinary-1", "ordinary-1"]}
        )
        self.assert_code(
            "BALLOT_AFTER_CLOSE",
            registry.election_status,
            "ordinary-1",
            closes_at=at(5),
            accepted_ballot_at=at(6),
            at=at(7),
        )
        self.assertEqual(registry.version, 1)
        self.assertEqual(
            registry.can_cast_new_ballot("stranger", at=at(2)), {"eligible": False, "reason": "NOT_REGISTERED"}
        )
        with self.assertRaises(ValueError):
            registry.state_at("ordinary-1", version=2)
        with self.assertRaises(TypeError):
            registry.audit_log(after_version=-1)


if __name__ == "__main__":
    unittest.main()
