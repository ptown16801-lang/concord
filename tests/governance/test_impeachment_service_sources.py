"""Tests for the bootstrap impeachment service, part 2: seed commitment, stage entry and source holds.

``SourceHoldTest`` carries over, one for one, the tests in
``test/bootstrap-impeachment.test.js`` that part 2 reaches through
``COMMIT_SEED``, ``ENTER_STAGE`` and ``RESOLVE_REVIEW`` (see
``tests/PORT_MAP.csv``); ``ServiceHalvesTest`` carries over the service halves
of tests whose calculator halves are in ``test_bootstrap_impeachment.py``;
``RegistrySourceTest`` carries over the ones that run the real population
registry, durable eligibility and ``capture_registry_inputs`` behind the
service. ``SourceCapturePortTest`` covers the Python-only rules.

``CLOSE_STAGE`` is part 3 of the port. Where a test needs a decided stage, the
fixture's ``close_stage`` stand-in journals the event the JavaScript writes
(see ``test_impeachment_service.stage_decided``).

JavaScript array holes have no Python counterpart: a ``MISSING`` item stands in
for one (both are refused as data that is not JSON), and ``2**64`` stands in
for a ``BigInt`` (an integer JavaScript could not hold as a number).
"""

import copy
import gc
import sqlite3
import unittest
import warnings
from types import SimpleNamespace

from concord.governance.bootstrap_impeachment import (
    MISSING,
    SOURCE_NAMES,
    canonical,
    digest,
    input_discrepancy,
    seed_commitment,
)
from concord.governance.impeachment_authorities import DurableEligibility, capture_registry_inputs
from concord.governance.impeachment_service import BootstrapImpeachmentService
from concord.population import PopulationRegistry
from tests.governance.test_bootstrap_impeachment import plan, role, snapshot, valid
from tests.governance.test_impeachment_service import (
    KEY,
    Fixture,
    ServiceCase,
    bump,
    command_authenticator,
    discrepancy_receipt,
    discrepancy_review,
    fixed_clock,
)

JAN_1 = "2026-01-01T00:00:00.000Z"
FEB_1 = "2026-02-01T00:00:00.000Z"
BIG = 2**64  # stands in for a JavaScript BigInt
FREE_TEXT = [
    "Private note: prior plea discussed with counsel",
    "Defendant saw the vote at the rally on Tuesday",
    "new_vacancy",
    "NEW VACANCY",
    "NEW-VACANCY",
    "1VACANCY",
    "X" * 65,
]


def validator(answer):
    """``sources.validate_assignment`` from a function of the identity alone, as the JavaScript tests write it."""
    return lambda identity_id, stage, snapshot, database: answer(identity_id)


def review_of(receipt):
    """A review adapter whose receipt is ``receipt(state)``."""
    return SimpleNamespace(assess=lambda state, command_type, database: receipt(state))


def reason_sources(panel, identity_id):
    return next(e for e in panel["exclusions"] if e["identityId"] == identity_id)["reasonSources"]


class SourceHoldTest(ServiceCase):
    def test_waiting_retries_require_changed_source_versions_and_a_new_pre_reveal_commitment(self):
        f = self.fixture(snapshot(7))
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel()["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="seed")), "SOURCE_VERSION_UNCHANGED")
        self.assertEqual(
            self.code(lambda: f.run("COMMIT_SEED", seedCommitment=seed_commitment("reroll"))), "SEED_ALREADY_COMMITTED"
        )
        following = snapshot(8)
        following["population"]["version"] = 2
        following["population"]["snapshotId"] = "population:2"
        following["eligibility"]["populationVersion"] = 2
        bump(following, "eligibility")
        f.s.update(following)
        self.assertEqual(f.empanel("next")["status"], "ACCUSATION_EMPANELED")

    def test_seed_reveal_is_bound_to_a_prior_commitment_and_source_snapshot_stale_capture_fails_closed(self):
        f = self.fixture(snapshot(), review=discrepancy_review)
        f.run("OPEN", accusedId="accused")
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="seed")), "SEED_NOT_COMMITTED")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="other")), "SEED_MISMATCH")
        bump(f.s, "office")
        result = f.run("ENTER_STAGE", seed="seed")
        self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(result["discrepancy"], "STALE_COMMITTED_SNAPSHOT")
        self.assertEqual(self.code(lambda: f.empanel("fresh")), "INDEPENDENT_REVIEW_REQUIRED")
        f.run("RESOLVE_REVIEW")
        self.assertEqual(f.empanel("fresh")["status"], "ACCUSATION_EMPANELED")

    def test_non_idempotent_sources_and_rollback_versions_produce_attributable_discrepancies(self):
        f = self.fixture(snapshot(), review=discrepancy_review)
        f.run("OPEN", accusedId="accused")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        f.s["population"]["identities"][1]["alive"] = False
        self.assertEqual(f.run("ENTER_STAGE", seed="seed")["discrepancy"], "NON_IDEMPOTENT_SOURCE")
        f.s["population"]["identities"][1]["alive"] = True
        bump(f.s, "office")
        f.run("RESOLVE_REVIEW")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("fresh"))
        f.s["office"]["version"] = 1
        f.s["office"]["snapshotId"] = "office:1"
        self.assertEqual(f.run("ENTER_STAGE", seed="fresh")["discrepancy"], "STALE_SOURCE")

    def test_source_changes_during_assignment_are_caught_before_freezing_a_panel(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        changed = []

        def validate(identity_id):
            if not changed:
                bump(f.s, "office")
                changed.append(True)
            return valid(identity_id)

        f.sources.validate_assignment = validator(validate)
        state = f.run("ENTER_STAGE", seed="seed")
        self.assertEqual(state["discrepancy"], "SOURCE_CHANGED_DURING_ASSIGNMENT")
        self.assertEqual(state["panels"], {})

    def test_f1_resolution_rejects_unbound_incompetent_unattributable_and_unauthorized_receipts(self):
        alter = [lambda r: r]
        review = review_of(lambda state: alter[0](discrepancy_receipt(state)))
        f = self.fixture(snapshot(), review=review)
        f.run("OPEN", accusedId="accused")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        bump(f.s, "office")
        f.run("ENTER_STAGE", seed="seed")
        before = f.store.load("case:case")
        for change in [
            {"caseId": "other"},
            {"stage": "TRIAL"},
            {"discrepancyVersion": 0},
            {"reviewedStateVersion": 0},
            {"resolution": "DENY"},
            {"reviewerId": ""},
            {"reviewerId": "clerk"},
            {"reviewerId": "accused"},
            {"authorityReference": " "},
            {"sourceEventId": 42},
            {"independentlyAuthorized": False},
            {"competent": False},
        ]:
            with self.subTest(change=change):
                alter[0] = lambda r, change=change: {**r, **change}
                self.assertEqual(self.code(lambda: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")
                self.assertEqual(f.store.load("case:case"), before)

        # JavaScript's Promise.resolve(receipt): a coroutine, which the service closes without running.
        async def later(receipt):
            return receipt

        alter[0] = later
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            self.assertEqual(self.code(lambda: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")
            gc.collect()
        alter[0] = lambda r: r
        # A valid credential whose principal may commit and enter, but not resolve.
        limited = command_authenticator({"clerk": {"key": KEY, "permissions": ["COMMIT_SEED", "ENTER_STAGE"]}})
        service = BootstrapImpeachmentService(
            event_store=f.store, authenticate=limited, sources=f.sources, review=review
        )
        cmd = f.command("RESOLVE_REVIEW")
        self.assertEqual(self.code(lambda: service.execute(cmd, Fixture.credential(cmd))), "UNAUTHORIZED")
        self.assertEqual(f.store.load("case:case"), before)
        old_receipt = discrepancy_receipt(f.run("READ"))
        f.run("RESOLVE_REVIEW")
        # A further discrepancy needs its own bound decision; an old receipt cannot clear it.
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("fresh"))
        bump(f.s, "office")
        f.run("ENTER_STAGE", seed="fresh")
        review.assess = lambda state, command_type, database: old_receipt
        self.assertEqual(self.code(lambda: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")

    def test_f1_genuine_trial_waiting_still_retries_changed_sources_without_a_reviewer(self):
        f = self.fixture(snapshot(8))
        f.run("OPEN", accusedId="accused")
        accusation = f.empanel("accusation")
        f.close_stage()
        candidate = next(
            p
            for p in f.s["population"]["identities"]
            if p["identityId"] != "accused" and p["identityId"] not in accusation["panels"]["ACCUSATION"]["roster"]
        )
        candidate["willing"] = False
        candidate["sourceEventIds"] = {"willing": "membership-event:1"}
        bump(f.s, "population")
        bump(f.s, "eligibility")
        f.s["eligibility"]["populationVersion"] = f.s["population"]["version"]
        self.assertEqual(f.empanel("trial")["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        candidate["willing"] = True
        bump(f.s, "population")
        bump(f.s, "eligibility")
        f.s["eligibility"]["populationVersion"] = f.s["population"]["version"]
        self.assertEqual(f.empanel("retry")["status"], "TRIAL_EMPANELED")

    def test_jon_279_p2_a_malformed_authoritative_snapshot_is_journaled_for_independent_review(self):
        for malformed in [MISSING, float("nan"), BIG]:
            with self.subTest(malformed=malformed):
                review = SimpleNamespace()
                f = self.fixture(snapshot(17), review=review)
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                f.s["population"]["identities"][1]["sourceEventIds"] = {"willing": malformed}
                blocked = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(blocked["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(blocked["discrepancy"], "MALFORMED_SOURCE_SNAPSHOT")
                self.assertEqual(blocked["panels"], {})
                held = f.store.load("case:case")
                last = held[-1]
                self.assertEqual(
                    [len(held), last["type"], last["stage"], last["actorId"], last["version"]],
                    [3, "INPUT_DISCREPANCY", "ACCUSATION", "clerk", 3],
                )
                # Repairing the source does not release the hold: the same committed seed still needs the review.
                del f.s["population"]["identities"][1]["sourceEventIds"]
                f.restart()
                for kind, extra in [
                    ("ENTER_STAGE", {"seed": "seed"}),
                    ("COMMIT_SEED", {"seedCommitment": seed_commitment("fresh")}),
                ]:
                    self.assertEqual(
                        self.code(lambda kind=kind, extra=extra, f=f: f.run(kind, **extra)),
                        "INDEPENDENT_REVIEW_REQUIRED",
                    )
                    self.assertEqual(f.store.load("case:case"), held)
                review.assess = lambda state, command_type, database: discrepancy_receipt(state)
                resolved = f.run("RESOLVE_REVIEW")
                self.assertEqual(resolved["status"], "REPORTED")
                self.assertNotIn("ACCUSATION", resolved["commitments"])
                self.assertEqual(f.store.load("case:case")[-1]["receipt"]["discrepancyVersion"], 3)
                self.assertEqual(self.code(lambda f=f: f.run("ENTER_STAGE", seed="seed")), "SEED_NOT_COMMITTED")
                self.assertEqual(f.empanel("fresh")["status"], "ACCUSATION_EMPANELED")
        # The same holds when the malformed snapshot is first seen at seed commitment.
        f = self.fixture(snapshot(17))
        f.run("OPEN", accusedId="accused")
        f.s["office"]["offices"] = [MISSING]
        blocked = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(blocked["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(blocked["discrepancy"], "MALFORMED_SOURCE_SNAPSHOT")
        self.assertEqual(blocked["commitments"], {})

    def test_jon_312_p2_a_source_whose_snapshot_id_is_not_a_usable_string_is_journaled_for_independent_review(self):
        defects = [
            lambda s: s["office"].update(snapshotId={"forged": "id"}),
            lambda s: s["office"].update(snapshotId=["office:1"]),
            lambda s: s["population"].update(
                authoritySources={"roleMetadata": {"snapshotId": {"forged": "id"}, "version": 1}}
            ),
        ]
        for number, defect in enumerate(defects):
            with self.subTest(defect=number):
                f = self.fixture(snapshot(17), review=discrepancy_review)
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                sound = copy.deepcopy(f.s)
                defect(f.s)
                blocked = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(blocked["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(blocked["discrepancy"], "INVALID_SNAPSHOT_ID")
                self.assertEqual(blocked["panels"], {})
                held = f.store.load("case:case")
                self.assertEqual([len(held), held[-1]["type"], held[-1]["actorId"]], [3, "INPUT_DISCREPANCY", "clerk"])
                # Removing the defect does not release the hold.
                for key in list(f.s):
                    f.s[key] = sound[key]
                self.assertEqual(
                    self.code(lambda f=f: f.run("ENTER_STAGE", seed="seed")), "INDEPENDENT_REVIEW_REQUIRED"
                )
                self.assertEqual(f.store.load("case:case"), held)
                f.run("RESOLVE_REVIEW")
                self.assertEqual(self.code(lambda f=f: f.run("ENTER_STAGE", seed="seed")), "SEED_NOT_COMMITTED")
                self.assertEqual(f.empanel("fresh")["status"], "ACCUSATION_EMPANELED")
        # Other unusable IDs reach review as well, whatever the reason recorded.
        for snapshot_id in [5, True, "", None]:
            with self.subTest(snapshot_id=snapshot_id):
                f = self.fixture(snapshot(17))
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                f.s["office"]["snapshotId"] = snapshot_id
                self.assertEqual(f.run("ENTER_STAGE", seed="seed")["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")

    def test_9acf249_review_p2_the_assignment_code_list_is_a_versioned_source(self):
        # A changed list under the same version, or a rollback, goes to review. The trial stage is reached through
        # the CLOSE_STAGE stand-in.
        def narrowed(codes):
            codes["validReasonCodes"] = ["NEW_VACANCY"]

        def rolled_back(codes):
            codes["version"] = 0
            codes["snapshotId"] = "assignment:0"

        for change, reason in [(narrowed, "NON_IDEMPOTENT_SOURCE"), (rolled_back, "STALE_SOURCE")]:
            with self.subTest(reason=reason):
                f = self.fixture(snapshot(17))
                f.run("OPEN", accusedId="accused")
                accusation = f.empanel("accusation")
                self.assertEqual(accusation["panels"]["ACCUSATION"]["reasonCodeSnapshotId"], "assignment:1")
                f.close_stage()
                change(f.s["assignmentValidation"])
                blocked = f.run("COMMIT_SEED", seedCommitment=seed_commitment("trial"))
                self.assertEqual(blocked["status"], "TRIAL_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(blocked["discrepancy"], reason)
                self.assertNotIn("TRIAL", blocked["commitments"])

    def test_9acf249_review_p2_the_code_list_comes_from_the_assignment_adapter_never_from_capture(self):
        # No adapter method: discrepancy review, not an empty list.
        s = snapshot(17)
        f = self.fixture(
            s,
            sources=SimpleNamespace(
                capture=lambda state, database: copy.deepcopy(s), validate_assignment=validator(valid)
            ),
        )
        f.run("OPEN", accusedId="accused")
        blocked = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(blocked["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(blocked["discrepancy"], "MISSING_ASSIGNMENT_REASON_CODES")
        # A list placed in the captured snapshot is replaced by the adapter's own.
        first = plan(snapshot(17))["roster"][0]
        forged = snapshot(17)
        forged["assignmentValidation"]["validReasonCodes"] = ["FORGED_REASON"]
        g = self.fixture(
            forged,
            sources=SimpleNamespace(
                capture=lambda state, database: copy.deepcopy(forged),
                assignment_reason_codes=lambda state, database: copy.deepcopy(snapshot(17)["assignmentValidation"]),
                validate_assignment=validator(
                    lambda i: (
                        {"valid": False, "reasonCode": "FORGED_REASON", "sourceEventId": "v:1"}
                        if i == first
                        else valid(i)
                    )
                ),
            ),
        )
        g.run("OPEN", accusedId="accused")
        self.assertEqual(g.empanel("fixed-seed")["discrepancy"], "MISSING_REPLACEMENT_REASON")

    def test_jon_315_p2_every_source_rejects_sparse_arrays_before_hashing_and_retains_an_attributed_review_hold(
        self,
    ):
        # A MISSING item stands in for an array hole, which a Python list cannot have.
        def assign(path, value):
            def mutate(s):
                target = s
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value

            return mutate

        def reason_hole(s):
            role(s, "p1").update(
                accusation=False,
                reasonCodes=[MISSING],
                sourceEventIds={"accusation": "role:1"},
                reasonSourceEventIds={"undefined": "eligibility:1"},
            )

        mutations = [
            ("eligibility", assign(["eligibility", "validReasonCodes"], [MISSING])),
            ("assignmentValidation", assign(["assignmentValidation", "validReasonCodes"], [MISSING])),
            ("eligibility", reason_hole),
            ("population", assign(["population", "identities", 1], MISSING)),
            ("office", assign(["office", "offices"], [MISSING])),
            ("conflicts", assign(["conflicts", "knownInvestigators"], [MISSING])),
            ("conflicts", assign(["conflicts", "independentlyDisqualified"], [MISSING])),
            ("conflicts", assign(["conflicts", "sourceEventIds"], [MISSING])),
            ("participation", assign(["participation", "events"], [MISSING])),
            *[(name, assign([name, "unused"], {"nested": [[MISSING]]})) for name in SOURCE_NAMES],
        ]
        for number, (authority, mutate) in enumerate(mutations):
            with self.subTest(number=number, authority=authority):
                s = snapshot()
                expected_id = s[authority]["snapshotId"]
                f = self.fixture(s)
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                sound = copy.deepcopy(s)
                mutate(s)
                direct = plan(s)
                self.assertEqual(direct["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(direct["discrepancySources"], [{"authority": authority, "snapshotId": expected_id}])
                held = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(held["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(
                    held["inputDiscrepancy"]["sources"], [{"authority": authority, "snapshotId": expected_id}]
                )
                self.assertEqual(held["panels"], {})
                s.update(sound)
                f.restart()
                self.assertEqual(
                    self.code(lambda f=f: f.run("ENTER_STAGE", seed="seed")), "INDEPENDENT_REVIEW_REQUIRED"
                )
                self.assertEqual(f.run("READ")["inputDiscrepancy"], held["inputDiscrepancy"])
        self.assertEqual(self.code(lambda: canonical({"nested": [MISSING]})), "INVALID_JSON")
        self.assertEqual(self.code(lambda: digest([["ok", MISSING, "bad"]])), "INVALID_JSON")

    def test_jon_315_p2_sparse_assignment_receipts_enter_review_instead_of_reaching_journal_serialization(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        f.sources.validate_assignment = validator(lambda i: {**valid(i), "unused": {"nested": [MISSING]}})
        state = f.empanel()
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(
            state["inputDiscrepancy"]["sources"], [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]
        )
        self.assertEqual(state["panels"], {})

    def test_jon_315_p2_a_changed_assignment_source_alone_permits_a_fresh_waiting_retry(self):
        # ... while all sources share one version list.
        f = self.fixture()
        f.sources.validate_assignment = validator(
            lambda i: {"valid": False, "reasonCode": "UNAVAILABLE", "sourceEventId": f"unavailable:{i}"}
        )
        f.run("OPEN", accusedId="accused")
        waiting = f.empanel("first")
        self.assertEqual(waiting["lastAttempt"]["plan"]["reason"], "DRAW_EXHAUSTED")
        self.assertEqual(list(waiting["lastAttempt"]["sourceVersions"]), list(SOURCE_NAMES))
        self.assertEqual(waiting["lastAttempt"]["sourceVersions"]["assignmentValidation"], 1)
        bump(f.s, "assignmentValidation")
        f.s["assignmentValidation"]["validReasonCodes"].append("TEMPORARILY_ABSENT")
        f.sources.validate_assignment = validator(valid)
        committed = f.run("COMMIT_SEED", seedCommitment=seed_commitment("retry"))
        self.assertEqual(committed["commitments"]["ACCUSATION"]["sourceVersions"]["assignmentValidation"], 2)
        state = f.run("ENTER_STAGE", seed="retry")
        self.assertEqual(state["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(list(state["panels"]["ACCUSATION"]["sourceVersions"]), list(SOURCE_NAMES))
        self.assertEqual(len(state["panels"]["ACCUSATION"]["snapshotIds"]), len(SOURCE_NAMES))

    def test_jon_315_p2_malformed_missing_contradictory_and_stale_source_holds_retain_the_responsible_authority(self):
        # ... and snapshot.
        cases = [
            ("eligibility", lambda s: s["eligibility"].update(validReasonCodes="bad-shape")),
            ("assignmentValidation", lambda s: s["assignmentValidation"].update(validReasonCodes="bad-shape")),
            ("office", lambda s: s["office"].update(offices=None)),
            (
                "population",
                lambda s: s["population"]["identities"].append({**s["population"]["identities"][1], "alive": False}),
            ),
            ("conflicts", lambda s: s["conflicts"].update(caseId="another-case")),
            ("participation", lambda s: s["participation"].update(events=[None])),
            ("rules", lambda s: s["rules"].update(SENATE=None)),
        ]
        for authority, mutate in cases:
            with self.subTest(authority=authority):
                s = snapshot()
                mutate(s)
                f = self.fixture(s)
                f.run("OPEN", accusedId="accused")
                state = f.empanel()
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(
                    state["inputDiscrepancy"]["sources"],
                    [{"authority": authority, "snapshotId": s[authority]["snapshotId"]}],
                )
                event = f.store.load("case:case")[-1]
                recorded = (
                    event["discrepancySources"]
                    if "discrepancySources" in event
                    else event["plan"]["discrepancySources"]
                )
                self.assertEqual(recorded, state["inputDiscrepancy"]["sources"])
        for number, (defect, expected) in enumerate(
            [
                (lambda s: s.pop("office"), {"authority": "office", "snapshotId": None, "snapshotIdStatus": "MISSING"}),
                (
                    lambda s: s["office"].update(snapshotId={"private": "do-not-journal"}),
                    {"authority": "office", "snapshotId": None, "snapshotIdStatus": "INVALID"},
                ),
            ]
        ):
            with self.subTest(defect=number):
                s = snapshot()
                defect(s)
                f = self.fixture(s)
                f.run("OPEN", accusedId="accused")
                state = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                self.assertEqual(state["inputDiscrepancy"]["sources"], [expected])
                self.assertNotIn("do-not-journal", canonical(f.store.load("case:case")))
        for number, mutate in enumerate(
            [
                lambda s: s["office"]["offices"].append({"invalid": True}),
                lambda s: s["office"].update(version=0, snapshotId="office:0"),
            ]
        ):
            with self.subTest(change=number):
                f = self.fixture()
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                mutate(f.s)
                state = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(
                    state["inputDiscrepancy"]["sources"],
                    [{"authority": "office", "snapshotId": f.s["office"]["snapshotId"]}],
                )
        s = snapshot()
        s["eligibility"]["populationVersion"] = 0
        f = self.fixture(s)
        f.run("OPEN", accusedId="accused")
        self.assertEqual(
            f.empanel()["inputDiscrepancy"]["sources"],
            [
                {"authority": "population", "snapshotId": "population:1"},
                {"authority": "eligibility", "snapshotId": "eligibility:1"},
            ],
        )

    def test_jon_316_invalid_review_receipts_cannot_replace_an_unresolved_source_hold(self):
        alter = [lambda r: r]
        f = self.fixture(snapshot(), review=review_of(lambda state: alter[0](discrepancy_receipt(state))))
        f.run("OPEN", accusedId="accused")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        f.s["office"]["offices"] = None
        held = f.run("ENTER_STAGE", seed="seed")
        journal = f.store.load("case:case")
        for number, mutation in enumerate(
            [
                lambda r: {**r, "unused": [MISSING], "snapshotId": "undeclared:1"},
                lambda r: {**r, "unused": BIG},
                lambda r: {**r, "caseId": "wrong"},
                lambda r: {**r, "discrepancyVersion": held["version"] + 1},
                lambda r: {},
            ]
        ):
            with self.subTest(mutation=number):
                alter[0] = mutation
                self.assertEqual(self.code(lambda: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")
                self.assertEqual(f.store.load("case:case"), journal)
                self.assertEqual(f.run("READ")["inputDiscrepancy"], held["inputDiscrepancy"])
                f.restart()
                self.assertEqual(f.run("READ")["inputDiscrepancy"], held["inputDiscrepancy"])
        f.s["office"]["offices"] = []
        alter[0] = lambda r: r
        f.run("RESOLVE_REVIEW")
        self.assertEqual(f.empanel("fresh")["status"], "ACCUSATION_EMPANELED")

    def test_jon_316_auxiliary_snapshot_changes_identify_composition_capture_at_both_checks(self):
        # Both the stale-commit check and the mid-assignment check.
        for during in [False, True]:
            for named_too in [False, True]:
                with self.subTest(during=during, named_too=named_too):
                    f = self.fixture()
                    f.s["auxiliary"] = {"value": 1}
                    f.run("OPEN", accusedId="accused")
                    f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))

                    def change(f=f, named_too=named_too):
                        f.s["auxiliary"]["value"] = 2
                        if named_too and f.s["office"]["version"] == 1:
                            bump(f.s, "office")

                    if during:
                        f.sources.validate_assignment = validator(lambda i, change=change: (change(), valid(i))[1])
                    else:
                        change()
                    held = f.run("ENTER_STAGE", seed="seed")
                    self.assertEqual(
                        held["discrepancy"],
                        "SOURCE_CHANGED_DURING_ASSIGNMENT" if during else "STALE_COMMITTED_SNAPSHOT",
                    )
                    self.assertEqual(
                        held["inputDiscrepancy"]["sources"],
                        [
                            *([{"authority": "office", "snapshotId": "office:2"}] if named_too else []),
                            {"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"},
                        ],
                    )


class ServiceHalvesTest(ServiceCase):
    """The service halves of JavaScript tests whose calculator halves are in ``test_bootstrap_impeachment.py``."""

    def test_jon_279_p2_an_assignment_validation_with_a_blank_or_untrimmed_source_event_goes_to_review(self):
        # Through the service the replacement is held for review instead of freezing a whitespace-only ID.
        s = snapshot(17)
        first = plan(s)["roster"][0]
        sources = SimpleNamespace(
            capture=lambda state, database: copy.deepcopy(s),
            assignment_reason_codes=lambda state, database: copy.deepcopy(s["assignmentValidation"]),
            validate_assignment=validator(
                lambda i: (
                    {"valid": False, "reasonCode": "NEW_VACANCY", "sourceEventId": "   "} if i == first else valid(i)
                )
            ),
        )
        f = self.fixture(s, sources=sources)
        f.run("OPEN", accusedId="accused")
        state = f.empanel("fixed-seed")
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["discrepancy"], "INVALID_ASSIGNMENT_VALIDATION")
        self.assertEqual(state["panels"], {})
        self.assertTrue(all('"   "' not in canonical(e) for e in f.store.load("case:case")))
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="fixed-seed")), "INDEPENDENT_REVIEW_REQUIRED")

    def test_jon_279_p2_malformed_eligibility_reason_codes_go_to_review_never_into_frozen_reason_codes(self):
        # Through the service nothing of the arbitrary object reaches the journal, and no panel is frozen.
        s = snapshot(17)
        role(s, "p1").update(
            accusation=False,
            reasonCodes=[{"protected": "payload"}],
            sourceEventIds={"accusation": "role-decision:p1"},
            reasonSourceEventIds={"[object Object]": "role-decision:p1"},
        )
        f = self.fixture(s)
        f.run("OPEN", accusedId="accused")
        state = f.empanel()
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["discrepancy"], "INVALID_ELIGIBILITY_REASON")
        self.assertEqual(state["panels"], {})
        self.assertTrue(all("payload" not in canonical(e) for e in f.store.load("case:case")))
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="seed")), "INDEPENDENT_REVIEW_REQUIRED")

    def test_jon_312_p3_a_replacement_with_a_blank_or_untrimmed_reason_code_goes_to_review(self):
        s = snapshot(17)
        first = plan(s)["roster"][0]
        sources = SimpleNamespace(
            capture=lambda state, database: copy.deepcopy(s),
            assignment_reason_codes=lambda state, database: copy.deepcopy(s["assignmentValidation"]),
            validate_assignment=validator(
                lambda i: (
                    {"valid": False, "reasonCode": " NEW_VACANCY ", "sourceEventId": "vacancy:1"}
                    if i == first
                    else valid(i)
                )
            ),
        )
        f = self.fixture(s, sources=sources)
        f.run("OPEN", accusedId="accused")
        state = f.empanel("fixed-seed")
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["discrepancy"], "MISSING_REPLACEMENT_REASON")
        self.assertEqual(state["panels"], {})
        self.assertTrue(all(" NEW_VACANCY " not in canonical(e) for e in f.store.load("case:case")))

    def test_jon_261_p3_snapshot_ids_and_ruleset_versions_must_be_usable_strings(self):
        # An oversized value is not a plain identifier or code either. A bad snapshot ID is caught when the seed
        # is committed; a bad ruleset version when the stage is planned.
        long = "x" * 5000
        for number, defect in enumerate(
            [lambda s: s["office"].update(snapshotId=long), lambda s: s["eligibility"].update(rulesetVersion=long)]
        ):
            with self.subTest(defect=number):
                f = self.fixture(snapshot(17))
                f.run("OPEN", accusedId="accused")
                defect(f.s)
                state = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                if state["status"] != "ACCUSATION_INPUT_DISCREPANCY_REVIEW":
                    state = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(state["panels"], {})
                self.assertTrue(all(long not in canonical(e) for e in f.store.load("case:case")))

    def test_jon_314_p2_an_eligibility_reason_code_passes_only_when_well_formed_and_listed(self):
        s = snapshot(17)
        role(s, "p1").update(
            accusation=False,
            reasonCodes=[FREE_TEXT[0]],
            sourceEventIds={"accusation": "role-decision:p1"},
            reasonSourceEventIds={FREE_TEXT[0]: "eligibility-event:1"},
        )
        f = self.fixture(s)
        f.run("OPEN", accusedId="accused")
        state = f.empanel()
        self.assertEqual(state["discrepancy"], "INVALID_ELIGIBILITY_REASON")
        self.assertEqual(state["panels"], {})
        self.assertTrue(all("plea" not in canonical(e) for e in f.store.load("case:case")))

    def test_jon_314_p2_a_replacement_reason_passes_only_when_well_formed_and_listed(self):
        first = plan(snapshot(17))["roster"][0]
        s = snapshot(17)
        sources = SimpleNamespace(
            capture=lambda state, database: copy.deepcopy(s),
            assignment_reason_codes=lambda state, database: copy.deepcopy(s["assignmentValidation"]),
            validate_assignment=validator(
                lambda i: (
                    {"valid": False, "reasonCode": FREE_TEXT[1], "sourceEventId": "validation:replace"}
                    if i == first
                    else valid(i)
                )
            ),
        )
        f = self.fixture(s, sources=sources)
        f.run("OPEN", accusedId="accused")
        state = f.empanel("fixed-seed")
        self.assertEqual(state["discrepancy"], "MISSING_REPLACEMENT_REASON")
        self.assertEqual(state["panels"], {})
        self.assertTrue(all("rally" not in canonical(e) for e in f.store.load("case:case")))

    def test_jon_314_p3_identifiers_with_control_characters_go_to_review_never_into_a_panel(self):
        f = self.fixture(snapshot(17))
        f.run("OPEN", accusedId="accused")
        f.s["office"]["snapshotId"] = "office\u00001"
        state = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["commitments"], {})

    def test_jon_315_p3_shared_identifiers_reject_controls_including_authority_names_and_assignment_event_ids(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        f.s["population"]["authoritySources"] = {"role\u0085metadata": {"snapshotId": "role:1", "version": 1}}
        held = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(held["discrepancy"], "INVALID_AUTHORITY_NAME")
        self.assertEqual(
            held["inputDiscrepancy"]["sources"], [{"authority": "population", "snapshotId": "population:1"}]
        )
        g = self.fixture()
        g.run("OPEN", accusedId="accused")
        g.sources.validate_assignment = validator(
            lambda i: {"valid": True, "sourceEventId": f"validation:{i}\u0085event"}
        )
        blocked = g.empanel()
        self.assertEqual(blocked["discrepancy"], "INVALID_ASSIGNMENT_VALIDATION")
        self.assertEqual(blocked["panels"], {})
        self.assertEqual(
            blocked["inputDiscrepancy"]["sources"],
            [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}],
        )


class RegistryFixture(Fixture):
    """The JavaScript test's ``registry(t, n, mutate)``: the real population registry and durable eligibility in
    the case file, behind a capture that adds ``capture_registry_inputs`` to the fixture's other sources."""

    def __init__(self, case, n=17, mutate=None):
        super().__init__(case, snapshot(n))
        self.population = PopulationRegistry(self.filename)
        case.addCleanup(self.population.close)
        for p in self.s["population"]["identities"]:
            self.population.create_identity(
                {
                    "id": p["identityId"],
                    "division": p["divisionId"],
                    "identityClass": "ordinary",
                    "creationRoute": "founding",
                    "createdBy": "owner",
                    "authorityReference": "founding:1",
                    "createdAt": JAN_1,
                }
            )
        self.durable = DurableEligibility(event_store=self.store, authenticate=self.authenticate)
        self.applied = 0
        self.eligibility(
            [
                {"type": "IDENTITY_REGISTERED", "identityId": p["identityId"], "effectiveAt": JAN_1}
                for p in self.s["population"]["identities"]
            ]
        )
        self.metadata = [{**p, "accusation": True, "trial": True} for p in self.s["population"]["identities"]]
        if mutate:
            mutate(self.metadata)
        self.role_metadata_version = 1
        self.ruleset_version = "r1"
        self.projection = self.durable.projection
        self.last = MISSING
        self.sources.capture = self.capture

    def eligibility(self, commands):
        command = {
            "type": "ELIGIBILITY",
            "commandId": f"eligibility{self.applied}",
            "expectedVersion": self.applied,
            "commands": commands,
        }
        self.applied += 1
        return self.durable.apply(command, self.credential(command))

    def capture(self, state, database):
        captured = {
            **copy.deepcopy(self.s),
            "conflicts": {**copy.deepcopy(self.s["conflicts"]), "caseId": state["caseId"]},
            "participation": {**copy.deepcopy(self.s["participation"]), "caseId": state["caseId"]},
            **capture_registry_inputs(
                database,
                self.projection(),
                role_metadata=self.metadata,
                ruleset_version=self.ruleset_version,
                role_metadata_version=self.role_metadata_version,
            ),
        }
        self.last = captured
        return captured

    def outside_accusation(self, state):
        roster = state["panels"]["ACCUSATION"]["roster"]
        return next(p for p in self.metadata if p["identityId"] != "accused" and p["identityId"] not in roster)


class RegistrySourceTest(ServiceCase):
    def registry(self, n=17, mutate=None):
        return RegistryFixture(self, n, mutate)

    def test_registry_integration_uses_actual_accepted_population_and_durable_eligibility_across_restart(self):
        # The JavaScript test's own fixture: the capture adds the registry inputs to the fixture's sources; the
        # accusation is closed through the CLOSE_STAGE stand-in.
        f = self.fixture(snapshot(8))
        population = PopulationRegistry(f.filename)
        self.addCleanup(population.close)
        for p in f.s["population"]["identities"]:
            population.create_identity(
                {
                    "id": p["identityId"],
                    "division": p["divisionId"],
                    "identityClass": "ordinary",
                    "creationRoute": "founding",
                    "createdBy": "owner",
                    "authorityReference": "founding:1",
                    "createdAt": JAN_1,
                }
            )
        durable = DurableEligibility(event_store=f.store, authenticate=f.authenticate)
        registration = {
            "type": "ELIGIBILITY",
            "commandId": "registration",
            "expectedVersion": 0,
            "commands": [
                {"type": "IDENTITY_REGISTERED", "identityId": p["identityId"], "effectiveAt": JAN_1}
                for p in f.s["population"]["identities"]
            ],
        }
        durable.apply(registration, f.credential(registration))
        f.restart()
        durable = DurableEligibility(event_store=f.store, authenticate=f.authenticate)
        self.assertEqual(durable.projection().version, 9)
        metadata = [{**p, "accusation": True, "trial": True} for p in f.s["population"]["identities"]]
        f.sources.capture = lambda state, database: {
            **copy.deepcopy(f.s),
            **capture_registry_inputs(
                database, durable.projection(), role_metadata=metadata, ruleset_version="r1", role_metadata_version=1
            ),
        }
        f.run("OPEN", accusedId="accused")
        self.assertEqual(len(f.empanel()["panels"]["ACCUSATION"]["roster"]), 2)
        # A partially observed cross-authority terminal transition must not guess a panel.
        population.mark_terminal(
            {"id": "p1", "reason": "death", "actorId": "owner", "authorityReference": "death:1", "occurredAt": FEB_1}
        )
        f.close_stage()
        result = f.run("COMMIT_SEED", seedCommitment=seed_commitment("trial"))
        self.assertEqual(result["discrepancy"], "POPULATION_ELIGIBILITY_LIFECYCLE_MISMATCH")

    def test_p1_felony_conviction_between_accusation_and_trial_gives_fresh_attributable_snapshots(self):
        # ... and a trial panel, not discrepancy review. The accusation is closed through the CLOSE_STAGE stand-in.
        f = self.registry()
        f.run("OPEN", accusedId="accused")
        accusation = f.empanel("accusation")
        before = copy.deepcopy(f.last)
        f.close_stage()
        convicted = f.outside_accusation(accusation)["identityId"]
        f.eligibility(
            [
                {
                    "type": "FELONY_CONVICTION_ENTERED",
                    "identityId": convicted,
                    "convictionId": "conviction:1",
                    "effectiveAt": FEB_1,
                }
            ]
        )
        committed = f.run("COMMIT_SEED", seedCommitment=seed_commitment("trial"))
        self.assertNotIn("discrepancy", committed)
        self.assertEqual(committed["status"], "CHARGED")
        trial = f.run("ENTER_STAGE", seed="trial")
        self.assertEqual(trial["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(trial["panels"]["TRIAL"]["roster"]), 11)
        self.assertNotIn(convicted, trial["panels"]["TRIAL"]["roster"])
        for name in ["population", "eligibility"]:
            self.assertNotEqual(f.last[name]["snapshotId"], before[name]["snapshotId"])
            self.assertGreater(f.last[name]["version"], before[name]["version"])
            self.assertEqual(
                before[name]["authorityVersions"], {"population": 18, "eligibility": 18, "roleMetadata": 1}
            )
            self.assertEqual(
                f.last[name]["authorityVersions"], {"population": 18, "eligibility": 19, "roleMetadata": 1}
            )
        self.assertEqual(
            [
                before["population"]["snapshotId"],
                before["eligibility"]["snapshotId"],
                f.last["population"]["snapshotId"],
                f.last["eligibility"]["snapshotId"],
            ],
            ["population:p18.e18.r1", "eligibility:p18.e18.r1", "population:p18.e19.r1", "eligibility:p18.e19.r1"],
        )
        self.assertEqual(f.last["eligibility"]["populationVersion"], f.last["population"]["version"])
        self.assertEqual(
            trial["panels"]["TRIAL"]["snapshotIds"][:3],
            ["population:p18.e19.r1", "office:1", "eligibility:p18.e19.r1"],
        )
        self.assertEqual(
            reason_sources(trial["panels"]["TRIAL"], convicted),
            [
                {"reasonCode": "DISENFRANCHISED", "sourceEventId": "eligibility-event:19"},
                {"reasonCode": "ROLE_INELIGIBLE", "sourceEventId": "eligibility-event:19"},
                {"reasonCode": "PERMANENT_FELONY_BAR", "sourceEventId": "eligibility-event:19"},
            ],
        )

    def test_p2_registry_adapter_cites_real_population_and_eligibility_events_and_passes_role_authority_events_through(
        self,
    ):
        f = self.registry(20)
        row = {p["identityId"]: p for p in f.metadata}
        f.run("OPEN", accusedId="accused")

        def proceeding(kind, identity_id, proceeding_id):
            return {
                "type": f"FORMAL_PROCEEDING_{kind}",
                "identityId": identity_id,
                "proceedingId": proceeding_id,
                "effectiveAt": FEB_1,
            }

        def terminal(identity_id, number):
            f.population.mark_terminal(
                {
                    "id": identity_id,
                    "reason": "death",
                    "actorId": "owner",
                    "authorityReference": f"death:{number}",
                    "occurredAt": FEB_1,
                }
            )

        # p1: a later proceeding has closed, so the open one is not the latest opening. p10: the open proceeding was
        # closed once and reopened.
        f.eligibility(
            [
                proceeding("OPENED", "p1", "proceeding:1"),
                proceeding("OPENED", "p1", "proceeding:0"),
                proceeding("CLOSED", "p1", "proceeding:0"),
            ]
        )
        f.eligibility(
            [
                {
                    "type": "C4_CREATION_EVENT_OPEN",
                    "affectedIdentityIds": ["p2", "p3"],
                    "proceedingId": "c4:1",
                    "effectiveAt": FEB_1,
                }
            ]
        )
        f.eligibility([{"type": "DEATH_RECORDED", "identityId": "p4", "effectiveAt": FEB_1}])
        terminal("p4", 1)
        f.eligibility(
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
        f.eligibility(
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
        f.eligibility(
            [
                proceeding("OPENED", "p10", "proceeding:10"),
                proceeding("CLOSED", "p10", "proceeding:10"),
                proceeding("OPENED", "p10", "proceeding:10"),
            ]
        )
        self.assertEqual(
            [
                [e["version"], e["type"], e.get("identityId", e.get("affectedIdentityIds")), e.get("proceedingId")]
                for e in f.projection().audit_log(after_version=21)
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
        state = f.empanel("accusation")
        self.assertEqual(state["status"], "ACCUSATION_EMPANELED", state.get("discrepancy"))
        panel = state["panels"]["ACCUSATION"]

        def event(number):
            return f"eligibility-event:{number}"

        def source(code, event_id):
            return {"reasonCode": code, "sourceEventId": event_id}

        self.assertEqual(
            reason_sources(panel, "p1"), [source("ROLE_INELIGIBLE", event(22)), source("FORMAL_PROCEEDING", event(22))]
        )
        for identity_id in ["p2", "p3"]:
            self.assertEqual(
                reason_sources(panel, identity_id),
                [source("ROLE_INELIGIBLE", event(25)), source("C4_TEMPORARY_RESTRICTION", event(25))],
            )
        self.assertEqual(
            reason_sources(panel, "p4"),
            [
                source("NOT_LIVING", "population-event:22"),
                source("ROLE_INELIGIBLE", event(26)),
                source("DECEASED", event(26)),
            ],
        )
        self.assertEqual(reason_sources(panel, "p5"), [source("JAILED", "custody:5")])
        self.assertEqual(reason_sources(panel, "p6"), [source("NOT_CIVILIAN_OR_MEMBER", "membership:6")])
        self.assertEqual(
            reason_sources(panel, "p7"),
            [
                source("DISENFRANCHISED", event(27)),
                source("ROLE_INELIGIBLE", event(27)),
                source("PERMANENT_FELONY_BAR", event(27)),
            ],
        )
        # The conviction stays the source of disenfranchisement after death becomes the franchise reason.
        self.assertEqual(
            reason_sources(panel, "p12"),
            [
                source("NOT_LIVING", "population-event:23"),
                source("DISENFRANCHISED", event(28)),
                source("ROLE_INELIGIBLE", event(29)),
                source("DECEASED", event(29)),
            ],
        )
        self.assertEqual(reason_sources(panel, "p8"), [source("UNWILLING", "membership:8")])
        self.assertEqual(reason_sources(panel, "p9"), [source("ROLE_INELIGIBLE", "role-decision:9")])
        self.assertEqual(
            reason_sources(panel, "p10"),
            [source("ROLE_INELIGIBLE", "role-decision:10"), source("FORMAL_PROCEEDING", event(32))],
        )
        # The cited events exist in their authorities; an unaffected identity gets no source at all.
        self.assertEqual(
            [[e["sequence"], e["eventType"]] for e in f.population.get_events("p4")], [[5, "created"], [22, "terminal"]]
        )
        self.assertEqual(
            [[e["sequence"], e["eventType"]] for e in f.population.get_events("p12")],
            [[13, "created"], [23, "terminal"]],
        )
        identities = {p["identityId"]: p for p in f.last["population"]["identities"]}
        self.assertEqual(identities["p4"]["sourceEventIds"], {"alive": "population-event:22"})
        self.assertEqual(identities["p11"]["sourceEventIds"], {})
        self.assertEqual(
            next(r for r in f.last["eligibility"]["roleEligibility"] if r["identityId"] == "p11"),
            {
                "identityId": "p11",
                "accusation": True,
                "trial": True,
                "reasonCodes": [],
                "sourceEventIds": {},
                "reasonSourceEventIds": {},
            },
        )

    def test_p1_willingness_change_after_a_shortage_wait_lets_the_retry_empanel_without_a_reviewer(self):
        def unwilling(metadata):
            metadata[1].update(willing=False, sourceEventIds={"willing": "membership-event:1"})

        f = self.registry(8, unwilling)
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel("first")["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        f.metadata[1].update(willing=True, sourceEventIds={"willing": "membership-event:2"})
        f.role_metadata_version = 2
        retry = f.run("COMMIT_SEED", seedCommitment=seed_commitment("retry"))
        self.assertNotIn("discrepancy", retry)
        self.assertEqual(f.run("ENTER_STAGE", seed="retry")["status"], "ACCUSATION_EMPANELED")

    def test_p1_role_eligibility_change_between_stages_gets_a_new_eligibility_snapshot_and_a_sourced_exclusion(self):
        # The accusation is closed through the CLOSE_STAGE stand-in.
        f = self.registry()
        f.run("OPEN", accusedId="accused")
        accusation = f.empanel("accusation")
        before = copy.deepcopy(f.last)
        f.close_stage()
        row = f.outside_accusation(accusation)
        row.update(trial=False, sourceEventIds={"trial": "role-decision:7"})
        f.role_metadata_version = 2
        committed = f.run("COMMIT_SEED", seedCommitment=seed_commitment("trial"))
        self.assertNotIn("discrepancy", committed)
        trial = f.run("ENTER_STAGE", seed="trial")
        self.assertEqual(trial["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(trial["panels"]["TRIAL"]["roster"]), 11)
        self.assertGreater(f.last["eligibility"]["version"], before["eligibility"]["version"])
        self.assertEqual(f.last["eligibility"]["snapshotId"], "eligibility:p18.e18.r2")
        self.assertEqual(
            reason_sources(trial["panels"]["TRIAL"], row["identityId"]),
            [{"reasonCode": "ROLE_INELIGIBLE", "sourceEventId": "role-decision:7"}],
        )

    def test_p1_a_second_case_after_a_role_metadata_change_captures_the_shared_population_scope(self):
        # ... without discrepancy. The first case's accusation is closed through the CLOSE_STAGE stand-in.
        f = self.registry()
        f.run("OPEN", accusedId="accused")
        first = f.empanel("first-accusation")
        f.close_stage()
        f.outside_accusation(first).update(willing=False, sourceEventIds={"willing": "membership-event:2"})
        f.role_metadata_version = 2

        def other(kind, **extra):
            return f.run(kind, caseId="other-case", expectedVersion=len(f.store.load("case:other-case")), **extra)

        other("OPEN", accusedId="accused")
        committed = other("COMMIT_SEED", seedCommitment=seed_commitment("other"))
        self.assertNotIn("discrepancy", committed)
        self.assertEqual(other("ENTER_STAGE", seed="other")["status"], "ACCUSATION_EMPANELED")
        # The first case then reads the same shared population snapshot for its trial.
        trial = f.empanel("first-trial")
        self.assertEqual(trial["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(trial["panels"]["TRIAL"]["roster"]), 11)

    def test_p1_guard_changed_content_under_unchanged_authority_versions_is_still_non_idempotent_source(self):
        for change in [
            {"jailed": True, "sourceEventIds": {"jailed": "custody-event:1"}},
            {"trial": False, "sourceEventIds": {"trial": "role-decision:1"}},
        ]:
            with self.subTest(change=change):
                f = self.registry(8)
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                f.metadata[1].update(change)
                state = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(state["discrepancy"], "NON_IDEMPOTENT_SOURCE")
                self.assertEqual(state["panels"], {})

    def test_p1_guard_lowered_masked_provenance_only_and_missing_role_metadata_versions_fail_closed(self):
        def committed(version):
            f = self.registry(8)
            f.role_metadata_version = version
            f.run("OPEN", accusedId="accused")
            return f, f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))

        lowered, _ = committed(5)
        last = lowered.last
        self.assertEqual(
            [
                last["population"]["snapshotId"],
                last["eligibility"]["snapshotId"],
                last["population"]["version"],
                last["eligibility"]["version"],
                last["eligibility"]["populationVersion"],
            ],
            ["population:p9.e9.r5", "eligibility:p9.e9.r5", 23, 23, 23],
        )
        lowered.role_metadata_version = 4
        self.assertEqual(lowered.run("ENTER_STAGE", seed="seed")["discrepancy"], "STALE_SOURCE")
        # An equal sum from a different set of authority versions is not the same snapshot: the role record went back.
        masked, _ = committed(5)
        masked.eligibility(
            [{"type": "ALLEGATION_RECORDED", "identityId": "p1", "allegationId": "allegation:1", "effectiveAt": FEB_1}]
        )
        masked.role_metadata_version = 4
        self.assertEqual(masked.run("ENTER_STAGE", seed="seed")["discrepancy"], "STALE_SOURCE")
        provenance, _ = committed(1)
        provenance.metadata[1]["sourceEventIds"] = {"willing": "membership-event:9"}
        self.assertEqual(provenance.run("ENTER_STAGE", seed="seed")["discrepancy"], "NON_IDEMPOTENT_SOURCE")
        for version in [MISSING, None, "1", 1.5, -1]:
            with self.subTest(version=version):
                f, state = committed(version)
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(state["discrepancy"], "MISSING_ROLE_METADATA_VERSION")
                self.assertEqual(state["commitments"], {})
                self.assertIs(f.last, MISSING)

    def test_p1_guard_an_advance_in_one_authority_cannot_hide_a_rollback_or_unversioned_change_in_another(self):
        unwilling = {"willing": False, "sourceEventIds": {"willing": "membership-event:1"}}
        willing = {"willing": True, "sourceEventIds": {"willing": "membership-event:2"}}

        def allegation(f, n):
            f.eligibility(
                [
                    {
                        "type": "ALLEGATION_RECORDED",
                        "identityId": "p5",
                        "allegationId": f"allegation:{n}",
                        "effectiveAt": FEB_1,
                    }
                ]
            )

        # Every scenario starts from a shortage wait, so the next accepted snapshot would decide a panel.
        def waiting(version=1):
            f = self.registry(8, lambda m: m[1].update(unwilling))
            f.role_metadata_version = version
            f.run("OPEN", accusedId="accused")
            self.assertEqual(f.empanel("first")["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
            return f

        def retry(f, seed="retry"):
            state = f.run("COMMIT_SEED", seedCommitment=seed_commitment(seed))
            if "discrepancy" in state:
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(state["panels"], {})
                return state["discrepancy"]
            return f.run("ENTER_STAGE", seed=seed)["status"]

        # Control: both authorities advance and the role record carries its new version.
        versioned = waiting()
        versioned.metadata[1].update(willing)
        versioned.role_metadata_version = 2
        allegation(versioned, 1)
        self.assertEqual(retry(versioned), "ACCUSATION_EMPANELED")
        population = versioned.last["population"]
        self.assertEqual(
            [population["snapshotId"], population["version"], population["authorityVersions"]],
            ["population:p9.e10.r2", 21, {"population": 9, "eligibility": 10, "roleMetadata": 2}],
        )
        # A role fact (population scope), then a role decision (case scope), changed under the old version while
        # an unrelated eligibility event arrived.
        unversioned = waiting()
        unversioned.metadata[1]["willing"] = True
        allegation(unversioned, 1)
        self.assertEqual(retry(unversioned), "NON_IDEMPOTENT_SOURCE")
        decision = waiting()
        decision.metadata[2]["trial"] = False
        allegation(decision, 1)
        self.assertEqual(retry(decision), "NON_IDEMPOTENT_SOURCE")
        # The ruleset is caller-supplied under the same counter.
        ruleset = waiting()
        ruleset.ruleset_version = "r2"
        allegation(ruleset, 1)
        self.assertEqual(retry(ruleset), "NON_IDEMPOTENT_SOURCE")
        # An older role record offered after a newer one was used; two eligibility events make the sum larger.
        rolled_back = waiting(6)
        rolled_back.metadata[1].update(willing)
        rolled_back.role_metadata_version = 5
        allegation(rolled_back, 1)
        allegation(rolled_back, 2)
        self.assertEqual(retry(rolled_back), "STALE_SOURCE")
        # A stale eligibility projection offered after a newer one was used, behind a larger role-metadata advance.
        stale = waiting()
        projection = stale.projection()
        allegation(stale, 1)
        self.assertEqual(retry(stale, "second"), "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        self.assertEqual(stale.last["population"]["snapshotId"], "population:p9.e10.r1")
        stale.projection = lambda: projection
        stale.metadata[1].update(willing)
        stale.role_metadata_version = 3
        self.assertEqual(retry(stale, "third"), "STALE_SOURCE")

    def test_p2_a_role_authority_fact_without_a_source_event_fails_closed_through_the_service(self):
        # A value that is not a string, including one canonical JSON cannot carry, is no source event: same review,
        # not a rejected command. (2**64 stands in for JavaScript's 10n.)
        unusable = [
            pair
            for value in [float("nan"), float("inf"), BIG, 5, None]
            for pair in [
                ({"jailed": True, "sourceEventIds": {"jailed": value}}, "MISSING_POPULATION_PROVENANCE"),
                ({"accusation": False, "sourceEventIds": {"accusation": value}}, "MISSING_ELIGIBILITY_PROVENANCE"),
            ]
        ]
        for change, code in [
            ({"jailed": True}, "MISSING_POPULATION_PROVENANCE"),
            ({"accusation": False}, "MISSING_ELIGIBILITY_PROVENANCE"),
            *unusable,
        ]:
            with self.subTest(change=change):
                f = self.registry(17, lambda m, change=change: m[1].update(change))
                f.run("OPEN", accusedId="accused")
                state = f.empanel("accusation")
                self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(state["discrepancy"], code)
                self.assertEqual(state["panels"], {})
        # On a fact that excludes nobody it is left out of the snapshot, never recorded or replaced.
        f = self.registry(
            17, lambda m: m[1].update(sourceEventIds={"willing": float("nan"), "citizen": BIG, "trial": float("inf")})
        )
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel("accusation")["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(
            next(p for p in f.last["population"]["identities"] if p["identityId"] == "p1")["sourceEventIds"], {}
        )
        self.assertEqual(
            next(r for r in f.last["eligibility"]["roleEligibility"] if r["identityId"] == "p1")["sourceEventIds"], {}
        )

    def test_jon_315_p2_registry_capture_and_every_composed_authority_retain_their_own_discrepancy_references(self):
        # The JavaScript test's first case, a hole in unused role metadata, has no Python counterpart: a list has no
        # holes, and the registry capture keeps only the role facts it uses (see impeachment_authorities).
        missing = self.registry()
        missing.role_metadata_version = MISSING
        missing.run("OPEN", accusedId="accused")
        self.assertEqual(
            missing.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))["inputDiscrepancy"]["sources"],
            [{"authority": "roleMetadata", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
        )

        def rolled_back(own):
            own["version"] = 0
            own["snapshotId"] = "role:0"

        def changed(own):
            own["fact"] = "changed"

        for change in [rolled_back, changed]:
            with self.subTest(change=change.__name__):
                f = self.fixture()
                f.s["population"]["authoritySources"] = {"roleMetadata": {"snapshotId": "role:1", "version": 1}}
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                change(f.s["population"]["authoritySources"]["roleMetadata"])
                held = f.run("ENTER_STAGE", seed="seed")
                self.assertEqual(
                    held["inputDiscrepancy"]["sources"],
                    [
                        {
                            "authority": "roleMetadata",
                            "snapshotId": f.s["population"]["authoritySources"]["roleMetadata"]["snapshotId"],
                        }
                    ],
                )
        bumped = self.fixture()
        bumped.run("OPEN", accusedId="accused")
        bumped.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        bump(bumped.s, "office")
        self.assertEqual(
            bumped.run("ENTER_STAGE", seed="seed")["inputDiscrepancy"]["sources"],
            [{"authority": "office", "snapshotId": "office:2"}],
        )
        during = self.fixture()
        during.run("OPEN", accusedId="accused")

        def validate(identity_id):
            if during.s["office"]["version"] == 1:
                bump(during.s, "office")
            return valid(identity_id)

        during.sources.validate_assignment = validator(validate)
        self.assertEqual(
            during.empanel()["inputDiscrepancy"]["sources"], [{"authority": "office", "snapshotId": "office:2"}]
        )


def deep(levels, inner="x"):
    """``levels`` lists, each holding the next."""
    for _ in range(levels):
        inner = [inner]
    return inner


class Awaitable:
    closed: list = []

    def __await__(self):
        yield

    def close(self):
        Awaitable.closed.append(self)


class AwaitableDict(dict):
    """Awaitable, with the fields of a plain answer."""

    def __await__(self):
        yield

    def close(self):
        Awaitable.closed.append(self)


class HostileKey:
    """A key that hashes like "then" and fails when compared: a lookup in a dict holding it would run its code."""

    hashed = 0

    def __hash__(self):
        HostileKey.hashed += 1
        return hash("then")

    def __eq__(self, other):
        raise RuntimeError("compared")


class Hostile:
    """An object whose attribute lookups fail: only its type may be looked at."""

    @property
    def __class__(self):
        raise RuntimeError("looked at")

    def __await__(self):
        yield


class SourceCapturePortTest(ServiceCase):
    """What the JavaScript tests reach only indirectly, and the Python-only rules."""

    def held(self, f, kind="COMMIT_SEED", **extra):
        if kind == "COMMIT_SEED":
            extra = {"seedCommitment": seed_commitment("seed"), **extra}
        state = f.run(kind, **extra)
        self.assertEqual(state["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
        return state["discrepancy"], state["inputDiscrepancy"]["sources"]

    def test_a_capture_that_is_not_a_plain_dict_needs_a_synchronous_snapshot(self):
        class Snapshot(dict):
            pass

        async def coroutine():
            return snapshot()

        missing = [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        for answer, sources in [
            (lambda: None, missing),
            (lambda: [], missing),
            (lambda: "snapshot", missing),
            (lambda: 0, missing),
            (coroutine, missing),
            (Awaitable, missing),
            (lambda: Snapshot(snapshot()), missing),
            (
                lambda: {**snapshot(), "then": 1, "snapshotId": "capture:1"},
                [{"authority": "compositionCapture", "snapshotId": "capture:1"}],
            ),
        ]:
            with self.subTest(answer=answer):
                f = self.fixture()
                f.sources.capture = lambda state, database, answer=answer: answer()
                f.run("OPEN", accusedId="accused")
                with warnings.catch_warnings():
                    warnings.simplefilter("error")
                    self.assertEqual(self.held(f), ("SYNCHRONOUS_SNAPSHOT_REQUIRED", sources))
                    gc.collect()
        # A then field that JavaScript reads as false is ordinary auxiliary data.
        f = self.fixture()
        f.s["then"] = 0
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel()["status"], "ACCUSATION_EMPANELED")

    def test_a_capture_that_fails_is_a_discrepancy_with_its_own_references_when_they_are_usable(self):
        def fails():
            raise RuntimeError("down")

        def names(reason, references):
            def answer():
                input_discrepancy(reason, references)

            return answer

        own = [{"authority": "roleMetadata", "snapshotId": "role:1"}]
        missing = [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        for answer, expected in [
            (fails, ("MALFORMED_SOURCE_SNAPSHOT", missing)),
            (names("ROLE_METADATA_GAP", own), ("ROLE_METADATA_GAP", own)),
            (names("free text", own), ("MALFORMED_SOURCE_SNAPSHOT", own)),
            (names("ROLE_METADATA_GAP", [{"authority": " x", "snapshotId": None}]), ("ROLE_METADATA_GAP", missing)),
        ]:
            with self.subTest(expected=expected):
                f = self.fixture()
                f.sources.capture = lambda state, database, answer=answer: answer()
                f.run("OPEN", accusedId="accused")
                self.assertEqual(self.held(f), expected)

    def test_the_assignment_code_list_comes_only_from_its_adapter_and_a_promise_is_no_list(self):
        async def coroutine():
            return snapshot()["assignmentValidation"]

        def fails():
            raise RuntimeError("down")

        missing = [{"authority": "assignmentValidation", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        for adapter, expected in [
            (MISSING, ("MISSING_ASSIGNMENT_REASON_CODES", missing)),
            (None, ("MISSING_ASSIGNMENT_REASON_CODES", missing)),
            (lambda state, database: None, ("MISSING_ASSIGNMENT_REASON_CODES", missing)),
            (lambda state, database: "", ("MISSING_ASSIGNMENT_REASON_CODES", missing)),
            (lambda state, database: coroutine(), ("MISSING_ASSIGNMENT_REASON_CODES", missing)),
            (
                lambda state, database: {"then": True, "snapshotId": "assignment:9"},
                (
                    "MISSING_ASSIGNMENT_REASON_CODES",
                    [{"authority": "assignmentValidation", "snapshotId": "assignment:9"}],
                ),
            ),
            (lambda state, database: Awaitable(), ("MALFORMED_SOURCE_SNAPSHOT", missing)),
            (
                lambda state, database: AwaitableDict(snapshot()["assignmentValidation"]),
                ("MALFORMED_SOURCE_SNAPSHOT", missing),
            ),
            (lambda state, database: Hostile(), ("MALFORMED_SOURCE_SNAPSHOT", missing)),
            (5, ("MALFORMED_SOURCE_SNAPSHOT", missing)),
            (lambda state, database: fails(), ("MALFORMED_SOURCE_SNAPSHOT", missing)),
        ]:
            with self.subTest(adapter=adapter):
                f = self.fixture()
                if adapter is MISSING:
                    del f.sources.assignment_reason_codes
                else:
                    f.sources.assignment_reason_codes = adapter
                f.run("OPEN", accusedId="accused")
                with warnings.catch_warnings():
                    warnings.simplefilter("error")
                    self.assertEqual(self.held(f), expected)
                    gc.collect()
                self.assertEqual(len(f.store.load("case:case")), 2)
        self.assertEqual(Awaitable.closed, [])

    def test_an_answer_that_is_not_plain_json_is_refused_as_javascript_refuses_a_class_instance(self):
        # JavaScript's canonical refuses an object that is not a plain object or array; so does the service, looking
        # only at actual types and calling nothing on the answer.
        class Plain(dict):
            pass

        office = snapshot()["office"]
        own = [{"authority": "office", "snapshotId": "office:1"}]
        capture = [{"authority": "compositionCapture", "snapshotId": "capture:1"}]
        for change, expected in [
            (
                lambda s: s.update(office=Plain(office)),
                [{"authority": "office", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
            ),
            (lambda s: s["office"].update(unused=[Plain()]), own),
            (lambda s: s["office"].update(unused={"x": Hostile()}), own),
            (lambda s: s["office"].update(unused=(1, 2)), own),
            (lambda s: s["office"].update(offices=type("Offices", (list,), {})()), own),
            # Inside a contributing authority, the refusal names that authority, as JavaScript's canonical does there.
            (
                lambda s: s["office"].update(
                    authoritySources={"staffing": {"snapshotId": "staffing:1", "version": 1, "x": Plain()}}
                ),
                [{"authority": "staffing", "snapshotId": "staffing:1"}],
            ),
            (
                lambda s: s["office"].update(authoritySources={"staffing": {"snapshotId": MISSING, "version": 1}}),
                [{"authority": "staffing", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
            ),
            (
                lambda s: s["office"].update(snapshotId=Hostile()),
                [{"authority": "office", "snapshotId": None, "snapshotIdStatus": "INVALID"}],
            ),
            (lambda s: s.update(snapshotId="capture:1", auxiliary=Plain()), capture),
            (lambda s: s.update(snapshotId="capture:1", auxiliary=[Hostile()]), capture),
            (
                lambda s: s.update(snapshotId=Hostile(), auxiliary=AwaitableDict()),
                [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "INVALID"}],
            ),
        ]:
            with self.subTest(expected=expected):
                f = self.fixture()
                change(f.s)
                f.sources.capture = lambda state, database, f=f: dict(f.s)
                f.run("OPEN", accusedId="accused")
                self.assertEqual(self.held(f), ("MALFORMED_SOURCE_SNAPSHOT", expected))
                self.assertEqual(len(f.store.load("case:case")), 2)

        # An assignment validation must be plain data too; a promise is no answer.
        async def coroutine():
            return valid("p1")

        codes = [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]
        for answer, expected in [
            (lambda i: Plain(valid(i)), ("MALFORMED_SOURCE_SNAPSHOT", codes)),
            (lambda i: {**valid(i), "unused": [Plain()]}, ("MALFORMED_SOURCE_SNAPSHOT", codes)),
            (lambda i: AwaitableDict(valid(i)), ("MALFORMED_SOURCE_SNAPSHOT", codes)),
            (lambda i: Awaitable(), ("MALFORMED_SOURCE_SNAPSHOT", codes)),
            (lambda i: Hostile(), ("MALFORMED_SOURCE_SNAPSHOT", codes)),
            (lambda i: {**valid(i), "then": Hostile()}, ("INVALID_ASSIGNMENT_VALIDATION", codes)),
            (lambda i: coroutine(), ("INVALID_ASSIGNMENT_VALIDATION", codes)),
        ]:
            with self.subTest(answer=answer):
                f = self.fixture()
                f.sources.validate_assignment = validator(answer)
                f.run("OPEN", accusedId="accused")
                f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
                with warnings.catch_warnings():
                    warnings.simplefilter("error")
                    self.assertEqual(self.held(f, "ENTER_STAGE", seed="seed"), expected)
                    gc.collect()
                self.assertEqual(f.run("READ")["panels"], {})
        self.assertEqual(Awaitable.closed, [])
        # A review receipt holding data that is not plain JSON is refused.
        for extra in [{"unused": Plain()}, {"unused": [Hostile()]}, {"then": Hostile()}]:
            with self.subTest(extra=list(extra)):
                f = self.fixture(review=review_of(lambda state, extra=extra: {**discrepancy_receipt(state), **extra}))
                f.run("OPEN", accusedId="accused")
                f.s["office"]["offices"] = None
                f.empanel()
                before = f.store.load("case:case")
                self.assertEqual(self.code(lambda f=f: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")
                self.assertEqual(f.store.load("case:case"), before)

    def test_a_key_in_an_answer_is_never_hashed_or_compared_and_the_hold_is_still_journaled(self):
        # A key that is not text cannot occur in JavaScript. Here no lookup touches it, so it cannot make the command
        # fail before the hold is written: the defect is journaled and later sources need the review. Each answer is
        # built once, so any hashing during a command would be the service's.
        key = HostileKey()

        def untouched(call):
            before = HostileKey.hashed
            result = call()
            self.assertEqual(HostileKey.hashed, before)
            return result

        capture = {**snapshot(), key: 1}
        f = self.fixture()
        f.sources.capture = lambda state, database: capture
        f.run("OPEN", accusedId="accused")
        missing = [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        self.assertEqual(untouched(lambda: self.held(f)), ("MALFORMED_SOURCE_SNAPSHOT", missing))
        f.sources.capture = lambda state, database: copy.deepcopy(f.s)
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="seed")), "INDEPENDENT_REVIEW_REQUIRED")

        codes = {**snapshot()["assignmentValidation"], key: 1}
        g = self.fixture()
        g.sources.assignment_reason_codes = lambda state, database: codes
        g.run("OPEN", accusedId="accused")
        self.assertEqual(
            untouched(lambda: self.held(g)),
            ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]),
        )

        h = self.fixture()
        population = {**snapshot()["population"], "authoritySources": {key: {"snapshotId": "role:1", "version": 1}}}
        with_population = {**snapshot(), "population": population}
        h.sources.capture = lambda state, database: with_population
        h.run("OPEN", accusedId="accused")
        self.assertEqual(
            untouched(lambda: self.held(h)),
            ("INVALID_AUTHORITY_NAME", [{"authority": "population", "snapshotId": "population:1"}]),
        )

        answer = {**valid("p1"), key: 1}
        v = self.fixture()
        v.sources.validate_assignment = validator(lambda i: answer)
        v.run("OPEN", accusedId="accused")
        v.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(
            untouched(lambda: self.held(v, "ENTER_STAGE", seed="seed")),
            ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]),
        )

        receipt = {}
        r = self.fixture(review=review_of(lambda state: receipt))
        r.run("OPEN", accusedId="accused")
        r.s["office"]["offices"] = None
        held = r.empanel()
        receipt.update({**discrepancy_receipt(held), key: 1})
        before = r.store.load("case:case")
        self.assertEqual(untouched(lambda: self.code(lambda: r.run("RESOLVE_REVIEW"))), "INDEPENDENT_REVIEW_REQUIRED")
        self.assertEqual(r.store.load("case:case"), before)

    def test_a_key_added_to_the_capture_by_a_later_adapter_is_still_a_journaled_hold(self):
        # JavaScript reads the auxiliary keys after the code-list adapter has run, so the service checks them then.
        for key in [7, HostileKey()]:
            with self.subTest(key=type(key).__name__):
                capture = snapshot()
                f = self.fixture()
                f.sources.capture = lambda state, database, capture=capture: capture

                def codes(state, database, capture=capture, key=key):
                    capture[key] = 1
                    return snapshot()["assignmentValidation"]

                f.sources.assignment_reason_codes = codes
                f.run("OPEN", accusedId="accused")
                missing = [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
                self.assertEqual(self.held(f), ("MALFORMED_SOURCE_SNAPSHOT", missing))
                f.sources.capture = lambda state, database, f=f: copy.deepcopy(f.s)
                f.sources.assignment_reason_codes = lambda state, database, f=f: copy.deepcopy(
                    f.s["assignmentValidation"]
                )
                self.assertEqual(
                    self.code(lambda f=f: f.run("COMMIT_SEED", seedCommitment=seed_commitment("x"))),
                    "INDEPENDENT_REVIEW_REQUIRED",
                )

    def test_authority_sources_that_are_a_list_fail_the_shape_check_as_in_javascript(self):
        class Rows(list):
            pass

        for contributors in [[], Rows(), "x", 5]:
            with self.subTest(contributors=type(contributors).__name__):
                f = self.fixture()
                f.s["population"]["authoritySources"] = contributors
                f.run("OPEN", accusedId="accused")
                self.assertEqual(
                    self.held(f),
                    ("INVALID_AUTHORITY_SOURCES", [{"authority": "population", "snapshotId": "population:1"}]),
                )

    def test_what_an_adapter_runs_on_the_connection_cannot_end_the_transaction_or_change_the_stores_rows(self):
        # The adapters get the transaction's connection, as in JavaScript. A script cannot commit part of a command,
        # and a row factory cannot change the rows the store reads.
        def rows(f):
            database = sqlite3.connect(f.filename)
            try:
                return [
                    database.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                    for table in ("impeachment_events", "impeachment_commands", "impeachment_sources")
                ]
            finally:
                database.close()

        f = self.fixture()
        capture = f.sources.capture

        def scripted(state, database):
            database.executescript("SELECT 1;")
            return capture(state, database)

        f.sources.capture = scripted
        f.run("OPEN", accusedId="accused")
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed="seed")), "SEED_NOT_COMMITTED")
        self.assertEqual(rows(f), [1, 1, 0])
        committed = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(committed["commitments"]["ACCUSATION"]["seedCommitment"], seed_commitment("seed"))
        self.assertEqual(rows(f), [2, 2, 7])
        self.assertFalse(f.store.database.in_transaction)

        g = self.fixture()
        capture = g.sources.capture

        def dictionaries(state, database):
            database.row_factory = lambda cursor, row: {
                d[0]: value for d, value in zip(cursor.description, row, strict=True)
            }
            return capture(state, database)

        g.sources.capture = dictionaries
        g.run("OPEN", accusedId="accused")
        self.assertEqual(g.empanel()["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(g.run("READ")["status"], "ACCUSATION_EMPANELED")

    def test_a_capture_key_that_is_not_text_is_a_malformed_capture(self):
        f = self.fixture()
        f.sources.capture = lambda state, database: {**copy.deepcopy(f.s), 7: "seven", "snapshotId": "capture:7"}
        f.run("OPEN", accusedId="accused")
        self.assertEqual(
            self.held(f),
            ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "compositionCapture", "snapshotId": "capture:7"}]),
        )

    def test_an_auxiliary_proto_field_is_ordinary_auxiliary_data(self):
        f = self.fixture()
        f.s["__proto__"] = {"x": 1}
        f.run("OPEN", accusedId="accused")
        committed = f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        f.s["__proto__"] = None
        stale = f.run("ENTER_STAGE", seed="seed")
        self.assertNotEqual(committed["commitments"]["ACCUSATION"]["captureDigest"], digest({}))
        self.assertEqual(stale["discrepancy"], "STALE_COMMITTED_SNAPSHOT")
        self.assertEqual(
            stale["inputDiscrepancy"]["sources"],
            [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
        )

    def test_each_source_and_auxiliary_field_is_nested_at_most_63_levels_deep(self):
        # The whole snapshot is hashed with each source one level down, so a source takes one level fewer than
        # canonical does on its own.
        f = self.fixture()
        f.s["office"]["unused"] = deep(62)
        f.s["auxiliary"] = deep(63)
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel()["status"], "ACCUSATION_EMPANELED")
        g = self.fixture()
        g.s["office"]["unused"] = deep(63)
        canonical(g.s["office"])
        g.run("OPEN", accusedId="accused")
        self.assertEqual(
            self.held(g), ("MALFORMED_SOURCE_SNAPSHOT", [{"authority": "office", "snapshotId": "office:1"}])
        )
        h = self.fixture()
        h.s["auxiliary"] = deep(64)
        h.run("OPEN", accusedId="accused")
        self.assertEqual(
            self.held(h),
            (
                "MALFORMED_SOURCE_SNAPSHOT",
                [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
            ),
        )

    def test_the_adapters_get_their_own_copies(self):
        seen = []

        def capture(state, database):
            seen.append(list(state))
            state["caseId"] = "changed"
            state["commitments"]["ACCUSATION"] = "forged"
            return copy.deepcopy(f.s)

        def validate(identity_id, stage, given, database):
            given["population"]["identities"].clear()
            given["rules"] = None
            return valid(identity_id)

        f = self.fixture()
        f.sources.capture = capture
        f.sources.validate_assignment = validate
        f.run("OPEN", accusedId="accused")
        state = f.empanel()
        self.assertEqual(state["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(len(state["panels"]["ACCUSATION"]["roster"]), 5)
        self.assertEqual(seen[0][:4], ["caseId", "accusedId", "status", "stage"])

        def assess(state, command_type, database):
            seen.append(command_type)
            receipt = discrepancy_receipt(state)
            state["inputDiscrepancy"]["version"] = 99
            return receipt

        g = self.fixture(review=SimpleNamespace(assess=assess))
        g.run("OPEN", accusedId="accused")
        g.s["office"]["offices"] = None
        g.empanel()
        g.s["office"]["offices"] = []
        self.assertEqual(g.run("RESOLVE_REVIEW")["status"], "REPORTED")
        self.assertEqual(seen[-1], "RESOLVE_REVIEW")

    def test_sources_are_remembered_per_authority_and_per_case_and_earlier_ones_stay_with_a_hold(self):
        f = self.fixture()
        f.s["population"]["authoritySources"] = {"roleMetadata": {"snapshotId": "role:1", "version": 1}}
        f.run("OPEN", accusedId="accused")
        f.run("OPEN", caseId="other", accusedId="accused", expectedVersion=0)
        f.s["conflicts"]["snapshotId"] = " conflicts"
        self.assertEqual(self.held(f)[0], "INVALID_SNAPSHOT_ID")
        rows = sqlite3.connect(f.filename)
        self.addCleanup(rows.close)

        def scopes():
            return [r[0] for r in rows.execute("SELECT scope FROM impeachment_sources ORDER BY rowid")]

        # The sources before the defective one were remembered, and stay with the hold.
        self.assertEqual(scopes(), ["population/roleMetadata", "population", "office", "case:eligibility"])
        f.s["conflicts"]["snapshotId"] = "conflicts:1"
        other = f.run("COMMIT_SEED", caseId="other", expectedVersion=1, seedCommitment=seed_commitment("seed"))
        self.assertEqual(other["status"], "REPORTED")
        self.assertEqual(
            scopes()[4:],
            ["other:eligibility", "other:conflicts", "rules", "other:participation", "assignmentValidation"],
        )

    def test_checks_come_in_the_javascript_order(self):
        calls = []
        f = self.fixture()
        capture = f.sources.capture
        f.sources.capture = lambda state, database: (calls.append("capture"), capture(state, database))[1]
        f.run("OPEN", accusedId="accused")
        # The capture comes first: a defective source is a hold even with a bad commitment or seed.
        f.s["office"]["offices"] = [MISSING]
        for kind, extra in [
            ("COMMIT_SEED", {"seedCommitment": "NOT-A-COMMITMENT"}),
            ("ENTER_STAGE", {"seed": " bad"}),
        ]:
            with self.subTest(kind=kind):
                before = len(f.store.load("case:case"))
                self.assertEqual(self.held(f, kind, **extra)[0], "MALFORMED_SOURCE_SNAPSHOT")
                self.assertEqual(len(f.store.load("case:case")), before + 1)
                f.review = discrepancy_review
                f.service = f.make()
                f.run("RESOLVE_REVIEW")
        f.s["office"]["offices"] = []
        bump(f.s, "office")
        for commitment in ["A" * 64, "a" * 63, "a" * 64 + "\n", 7, MISSING]:
            with self.subTest(commitment=commitment):
                extra = {} if commitment is MISSING else {"seedCommitment": commitment}
                self.assertEqual(
                    self.code(lambda extra=extra: f.run("COMMIT_SEED", **extra)), "INVALID_SEED_COMMITMENT"
                )
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed=" bad")), "SEED_NOT_COMMITTED")
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        self.assertEqual(self.code(lambda: f.run("ENTER_STAGE", seed=" bad")), "INVALID_IDENTIFIER")
        f.run("ENTER_STAGE", seed="seed")
        # A frozen panel is refused before any source is read.
        calls.clear()
        self.assertEqual(self.code(lambda: f.run("COMMIT_SEED", seedCommitment=seed_commitment("x"))), "PANEL_FROZEN")
        self.assertEqual(calls, [])

    def test_a_plan_is_attributed_to_the_principal_at_the_services_clock(self):
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        with fixed_clock("2030-01-02T03:04:05.006Z"):
            state = f.empanel()
        plan_written = f.store.load("case:case")[-1]
        self.assertEqual(plan_written["recordedAt"], "2030-01-02T03:04:05.006Z")
        self.assertEqual(state["panels"]["ACCUSATION"]["createdAt"], "2030-01-02T03:04:05.006Z")
        self.assertEqual(state["panels"]["ACCUSATION"]["createdBy"], "clerk")
        self.assertEqual(list(plan_written["sourceVersions"]), sorted(SOURCE_NAMES))
        self.assertEqual(list(state["lastAttempt"]["sourceVersions"]), list(SOURCE_NAMES))

    def test_resolving_a_source_hold_needs_a_plain_receipt_from_a_review_adapter(self):
        class Receipt(dict):
            pass

        async def coroutine(state):
            return discrepancy_receipt(state)

        def fails(state):
            raise RuntimeError("down")

        refusals = [
            MISSING,
            SimpleNamespace(),
            SimpleNamespace(assess=5),
            review_of(lambda state: Receipt(discrepancy_receipt(state))),
            review_of(coroutine),
            review_of(fails),
            review_of(lambda state: {**discrepancy_receipt(state), "then": 1}),
            review_of(lambda state: {**discrepancy_receipt(state), "panelDigest": digest({})}),
            review_of(lambda state: {**discrepancy_receipt(state), "unused": deep(64)}),
            review_of(lambda state: {**discrepancy_receipt(state), "independentlyAuthorized": 1}),
            review_of(lambda state: {**discrepancy_receipt(state), "discrepancyVersion": 3.5}),
        ]
        for review in refusals:
            with self.subTest(review=review):
                f = self.fixture(review=review)
                f.run("OPEN", accusedId="accused")
                f.s["office"]["offices"] = None
                f.empanel()
                before = f.store.load("case:case")
                with warnings.catch_warnings():
                    warnings.simplefilter("error")
                    self.assertEqual(self.code(lambda f=f: f.run("RESOLVE_REVIEW")), "INDEPENDENT_REVIEW_REQUIRED")
                    gc.collect()
                self.assertEqual(f.store.load("case:case"), before)
        # Only the receipt's own fields are journaled; a version written 3.0 is the same number.
        f = self.fixture(
            review=review_of(lambda state: {**discrepancy_receipt(state), "discrepancyVersion": 3.0, "note": "private"})
        )
        f.run("OPEN", accusedId="accused")
        f.s["office"]["offices"] = None
        held = f.empanel()
        self.assertEqual(held["inputDiscrepancy"]["version"], 3)
        f.run("RESOLVE_REVIEW")
        written = f.store.load("case:case")[-1]
        self.assertNotIn("private", canonical(written))
        self.assertEqual(written["receipt"]["discrepancyVersion"], 3)
        # With no hold open, RESOLVE_REVIEW is post-freeze review: part 3 of the port.
        with self.assertRaises(NotImplementedError):
            f.run("RESOLVE_REVIEW")

    def test_only_an_input_discrepancy_error_becomes_a_hold(self):
        class Refusal(Exception):
            code = "INPUT_DISCREPANCY"
            message = "STALE_SOURCE"
            discrepancy_sources = []

        f = self.fixture()
        store = f.store

        class Store:
            transact = store.transact
            load = store.load

            def remember_source(self, *args):
                raise Refusal()

        service = BootstrapImpeachmentService(event_store=Store(), authenticate=f.authenticate, sources=f.sources)
        f.run("OPEN", accusedId="accused")
        command = f.command("COMMIT_SEED", seedCommitment=seed_commitment("seed"))
        with self.assertRaises(Refusal):
            service.execute(command, Fixture.credential(command))
        self.assertEqual(len(f.store.load("case:case")), 1)

    def trusted(self, f, *events):
        """Add events to the case journal as a trusted writer would (no service checks)."""
        f.store.transact(
            {
                "stream": "case:case",
                "commandId": f"trusted{len(f.store.load('case:case'))}",
                "expectedVersion": len(f.store.load("case:case")),
            },
            {"id": "clerk"},
            lambda history, database: list(events),
        )

    def test_a_retry_needs_a_new_source_version_even_when_unversioned_data_changed(self):
        f = self.fixture(snapshot(7))
        f.run("OPEN", accusedId="accused")
        self.assertEqual(f.empanel()["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        before = f.store.load("case:case")
        f.s["auxiliary"] = {"value": 1}
        self.assertEqual(
            self.code(lambda: f.run("COMMIT_SEED", seedCommitment=seed_commitment("retry"))), "SOURCE_VERSION_UNCHANGED"
        )
        self.assertEqual(f.store.load("case:case"), before)

    def test_a_commitment_without_capture_or_source_digests_names_the_capture(self):
        # The JavaScript compares captureDigest only when the commitment has one, and names the capture whenever
        # no named source changed or there are no source digests to compare with.
        capture = [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}]
        for leave_out in ["captureDigest", "sourceDigests"]:
            with self.subTest(leave_out=leave_out):
                f = self.fixture()
                f.run("OPEN", accusedId="accused")
                commitment = {
                    "type": "SEED_COMMITTED",
                    "stage": "ACCUSATION",
                    "seedCommitment": seed_commitment("seed"),
                    "snapshotDigest": "0" * 64,
                    "sourceDigests": {name: digest(f.s[name]) for name in SOURCE_NAMES},
                    "captureDigest": digest({}),
                }
                del commitment[leave_out]
                self.trusted(f, commitment)
                self.assertEqual(self.held(f, "ENTER_STAGE", seed="seed"), ("STALE_COMMITTED_SNAPSHOT", capture))

    def test_a_review_adapter_whose_assess_cannot_be_read_fails_before_any_receipt(self):
        class Review:
            @property
            def assess(self):
                raise RuntimeError("unreadable")

        f = self.fixture(review=Review())
        f.run("OPEN", accusedId="accused")
        f.s["office"]["offices"] = None
        f.empanel()
        before = f.store.load("case:case")
        with self.assertRaisesRegex(RuntimeError, "unreadable"):
            f.run("RESOLVE_REVIEW")
        self.assertEqual(f.store.load("case:case"), before)

    def test_a_malformed_case_journal_is_attributed_to_the_case_snapshot(self):
        # A frozen accusation roster with an unusable identifier, written by a trusted writer, reaches the trial
        # planner as the case journal's defect, cited by the case's version when the stage is entered.
        f = self.fixture()
        f.run("OPEN", accusedId="accused")
        self.trusted(
            f,
            {
                "type": "STAGE_PLANNED",
                "stage": "ACCUSATION",
                "plan": {"status": "ACCUSATION_EMPANELED", "roster": [" p1"]},
            },
            {"type": "STAGE_DECIDED", "stage": "ACCUSATION", "outcome": "CHARGED"},
        )
        f.run("COMMIT_SEED", seedCommitment=seed_commitment("trial"))
        state = f.run("ENTER_STAGE", seed="trial")
        self.assertEqual(state["status"], "TRIAL_INPUT_DISCREPANCY_REVIEW")
        self.assertEqual(state["discrepancy"], "INVALID_PARTICIPATION")
        self.assertEqual(
            state["inputDiscrepancy"]["sources"], [{"authority": "caseJournal", "snapshotId": "case:case:4"}]
        )


if __name__ == "__main__":
    unittest.main()
