"""Tests for the bootstrap impeachment calculator.

``BootstrapImpeachmentCalculatorTest`` carries over, one for one, the tests in
``test/bootstrap-impeachment.test.js`` that exercise the calculator alone (see
``tests/PORT_MAP.csv``). ``BootstrapImpeachmentPortTest`` covers what the
JavaScript file reached only through the service, and the Python-only rules.
"""

import copy
import hashlib
import json
import unittest
from pathlib import Path

from concord.governance.bootstrap_impeachment import (
    ALGORITHM_VERSION,
    MISSING,
    SOURCE_NAMES,
    BootstrapImpeachmentError,
    accusation_threshold,
    bootstrap_panel_sizes,
    canonical,
    copy_source,
    digest,
    plan_bootstrap_stage,
    require_id,
    seed_commitment,
    source_data,
    source_reference,
    trial_threshold,
)
from concord.validation import attributable


def snapshot(n=17):
    people = [
        {
            "identityId": f"p{i}" if i else "accused",
            "alive": True,
            "citizen": True,
            "willing": True,
            "jailed": False,
            "disenfranchised": False,
            "divisionId": f"d{i % 4}",
        }
        for i in range(n + 1)
    ]
    return {
        "population": {"snapshotId": "population:1", "version": 1, "identities": people},
        "office": {"snapshotId": "office:1", "version": 1, "offices": []},
        "eligibility": {
            "snapshotId": "eligibility:1",
            "version": 1,
            "populationVersion": 1,
            "rulesetVersion": "r1",
            "validReasonCodes": [
                "DECEASED",
                "CAPITAL_TERMINATED",
                "PERMANENT_FELONY_BAR",
                "FORMAL_PROCEEDING",
                "C4_TEMPORARY_RESTRICTION",
            ],
            "roleEligibility": [
                {"identityId": p["identityId"], "accusation": True, "trial": True, "reasonCodes": []} for p in people
            ],
        },
        "conflicts": {
            "snapshotId": "conflicts:1",
            "version": 1,
            "caseId": "case",
            "knownInvestigators": [],
            "independentlyDisqualified": [],
            "sourceEventIds": ["conflict-check:1"],
        },
        "participation": {"snapshotId": "participation:1", "version": 1, "caseId": "case", "events": []},
        "assignmentValidation": {
            "snapshotId": "assignment:1",
            "version": 1,
            "validReasonCodes": ["NEW_VACANCY", "UNAVAILABLE"],
        },
        "rules": {
            "snapshotId": "rules:1",
            "version": 1,
            "HOUSE": {"quorum": 3, "threshold": 3, "denominator": 5},
            "SENATE": {"quorum": 3, "threshold": 3, "denominator": 4},
        },
    }


OMIT = object()  # leave the argument out, as JavaScript's undefined


def valid(identity_id, _stage=None):
    return {"valid": True, "sourceEventId": f"validation:{identity_id}"}


def plan(s, stage="ACCUSATION", **extra):
    arguments = {
        "snapshot": s,
        "case_id": "case",
        "accused_id": "accused",
        "stage": stage,
        "seed": "fixed-seed",
        "validate_assignment": valid,
        "accused_source_event_id": "impeachment-event:case:case:1",
        "accusation_panel_source_event_id": "impeachment-event:case:case:3",
    }
    merged = {**arguments, **extra}
    return plan_bootstrap_stage(**{name: value for name, value in merged.items() if value is not OMIT})


def office(s, identity_id, institution="HOUSE", **extra):
    s["office"]["offices"].append(
        {
            "officeId": f"{institution}:{identity_id}",
            "holderIdentityId": identity_id,
            "institution": institution,
            "serving": True,
            "permanentSeat": True,
            "recused": False,
            "sourceEventIds": {"serving": f"office-event:{institution}:{identity_id}"},
            **extra,
        }
    )


def person(s, identity_id):
    return next(p for p in s["population"]["identities"] if p["identityId"] == identity_id)


def role(s, identity_id):
    return next(r for r in s["eligibility"]["roleEligibility"] if r["identityId"] == identity_id)


def office_named(s, office_id):
    return next(o for o in s["office"]["offices"] if o["officeId"] == office_id)


def adverse():
    s = snapshot(20)
    office(s, "p1", "DISTRICT", sourceEventIds={"serving": "appointment:district"})
    office(s, "p1", "CIRCUIT", sourceEventIds={"serving": "appointment:circuit"})
    office(s, "p2", "SENATE", recused=True, sourceEventIds={"serving": "election:2", "recused": "recusal:2"})
    s["participation"]["events"] = [
        {"identityId": "p3", "stage": "ACCUSATION", "eventType": "BALLOT", "sourceEventId": "ballot-event:7"},
        {"identityId": "p3", "stage": "ACCUSATION", "eventType": "SERVED", "sourceEventId": "assign-event:2"},
        {"identityId": "p13", "stage": "ACCUSATION", "eventType": "SERVED", "sourceEventId": "assign-event:13"},
    ]
    s["conflicts"].update(
        knownInvestigators=["p5"],
        independentlyDisqualified=["p12"],
        sourceEventIds=["conflict-check:1", "investigation:5", "disqualification:12"],
        identitySourceEventIds={"p5": "investigation:5", "p12": "disqualification:12"},
    )
    person(s, "p6").update(alive=False, sourceEventIds={"alive": "population-event:30"})
    person(s, "p7").update(willing=False, sourceEventIds={"willing": "membership-event:7"})
    person(s, "p8").update(jailed=True, sourceEventIds={"jailed": "custody-event:8"})
    person(s, "p9").update(disenfranchised=True, sourceEventIds={"disenfranchised": "eligibility-event:40"})
    person(s, "p10").update(citizen=False, sourceEventIds={"citizen": "membership-event:10"})
    role(s, "p11").update(
        trial=False,
        reasonCodes=["FORMAL_PROCEEDING"],
        sourceEventIds={"trial": "eligibility-event:41"},
        reasonSourceEventIds={"FORMAL_PROCEEDING": "eligibility-event:41"},
    )
    return s


def trial_plan(s, **extra):
    return plan(s, "TRIAL", **{"accusation_participants": ["p4", "p13"], **extra})


class BootstrapImpeachmentCalculatorTest(unittest.TestCase):
    def test_s1_s4_exact_independent_capacity_sizes_and_all_threshold_cutovers(self):
        for r, a, t in [(7, 2, 5), (8, 2, 6), (9, 3, 6), (12, 4, 8), (15, 5, 10), (17, 5, 12), (300, 5, 12)]:
            self.assertEqual(bootstrap_panel_sizes(r), {"accusation": a, "trial": t})
            result = plan(snapshot(r))
            self.assertEqual(result["targetSize"], a)
            expected = "WAITING_FOR_INDEPENDENT_PARTICIPANTS" if r == 7 else "ACCUSATION_EMPANELED"
            self.assertEqual(result["status"], expected)
        self.assertEqual([accusation_threshold(n) for n in [2, 3, 4, 5]], [2, 2, 3, 3])
        self.assertEqual([trial_threshold(n) for n in [6, 7, 8, 9, 10, 11, 12]], [5, 6, 6, 6, 7, 8, 8])
        with self.assertRaises(BootstrapImpeachmentError):
            accusation_threshold(6)
        with self.assertRaises(BootstrapImpeachmentError):
            trial_threshold(5)

    def test_s5_all_three_serving_judicial_tiers_excluded_before_sizing_former_judges_may_qualify(self):
        s = snapshot(8)
        for i in range(1, 9):
            office(s, f"p{i}", ["DISTRICT", "CIRCUIT", "SUPREME_BOARD"][i % 3])
        result = plan(s)
        self.assertEqual(result["capacity"], 0)
        self.assertIs(type(result["capacity"]), int)
        self.assertEqual(len(result["roster"]), 0)
        self.assertEqual(sum("SERVING_JUDICIARY" in e["reasonCodes"] for e in result["exclusions"]), 8)
        for o in s["office"]["offices"]:
            o["serving"] = False
        self.assertEqual(len(plan(s)["roster"]), 2)

    def test_s6_joins_deduplicate_identities_and_offices_contradictory_duplicates_fail_closed(self):
        s = snapshot(8)
        s["population"]["identities"].append(copy.deepcopy(s["population"]["identities"][1]))
        office(s, "p1")
        office(s, "p1")
        self.assertEqual(plan(s)["capacity"], 8)
        s["population"]["identities"][-1]["alive"] = False
        self.assertEqual(plan(s)["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")

    def test_s7_separation_includes_every_served_deliberated_voting_accusation_identity(self):
        s = snapshot(17)
        s["participation"]["events"] = [
            {"identityId": f"p{i + 1}", "stage": "ACCUSATION", "eventType": event_type, "sourceEventId": f"event:{i}"}
            for i, event_type in enumerate(["SERVED", "DELIBERATED", "BALLOT"])
        ]
        p = plan(s, "TRIAL", accusation_participants=["p4"])
        self.assertTrue(all(i not in ["p1", "p2", "p3", "p4"] for i in p["roster"]))
        self.assertEqual(p["targetSize"], 12)
        # An explicit None from a direct caller is an empty accusation roster, not a crash.
        none = plan(snapshot(17), "TRIAL", accusation_participants=None)
        self.assertEqual(none["status"], "TRIAL_EMPANELED")
        self.assertEqual(none["capacity"], 17)

    def test_s8_stratification_uses_population_proportions_rather_than_equal_division_rotation(self):
        s = snapshot(17)
        for p in s["population"]["identities"]:
            p["divisionId"] = "minority" if p["identityId"] == "p17" else "majority"
        result = plan(s)
        self.assertEqual(len(result["roster"]), 5)
        self.assertEqual(result["roster"].count("p17"), 0)
        for p in s["population"]["identities"]:
            p["divisionId"] = None
        self.assertEqual(len(plan(s, "TRIAL")["roster"]), 12)

    def test_jon_317_recorded_divisions_alone_determine_balance_null_candidates_remain_eligible(self):
        s = snapshot(8)
        for p in s["population"]["identities"]:
            name = p["identityId"]
            p["divisionId"] = "a" if name in ["p5", "p6"] else "b" if name in ["p7", "p8"] else None
        # Spec 9.6: a and b each have proportion 2/8. At draw 0, a null choice has
        # deviation 1/2 (scaled 4), a recorded choice 1 (scaled 8). p1 hashes lowest
        # among the null choices. After p1, every remaining choice has deviation 1
        # (scaled 8), and p3 has the lowest draw-1 hash across all remaining choices.
        result = plan(s, "ACCUSATION", seed="s1")
        self.assertEqual(result["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(result["roster"], ["p1", "p3"])
        self.assertEqual([r["deviation"] for r in result["drawAudit"]], [4, 8])
        self.assertEqual(
            [r["hash"] for r in result["drawAudit"]],
            [
                "6501bbdc4a0a38c98b075a5b5014f6f34a74be1fa5fa7d3b9094005697444915",
                "20fe61a061c9ec6b8b81f50a24ada20321e93af575f03ffd9993aee36c4083ea",
            ],
        )
        self.assertEqual(result["algorithmVersion"], "bootstrap-stratified-v1")

    def test_jon_317_a_tier_with_no_recorded_divisions_draws_everyone_by_the_unchanged_hash_rule(self):
        s = snapshot(8)
        for p in s["population"]["identities"]:
            p["divisionId"] = None
        result = plan(s, "TRIAL", seed="s1")
        self.assertEqual(result["status"], "TRIAL_EMPANELED")
        # Independently computed SHA-256 minima for each draw index, removing each winner.
        self.assertEqual(result["roster"], ["p4", "p8", "p5", "p6", "p7", "p1", "p3", "p2"])
        self.assertEqual([r["deviation"] for r in result["drawAudit"]], [0] * 8)
        self.assertEqual({type(r["deviation"]) for r in result["drawAudit"]}, {int})
        self.assertEqual(result["algorithmVersion"], "bootstrap-stratified-v1")

    def test_s9_lawful_replacement_during_empanelment_records_reason_and_source_without_changing_target(self):
        s = snapshot(17)
        first = plan(s)["roster"][0]

        def validate(identity_id, _stage):
            if identity_id == first:
                return {"valid": False, "reasonCode": "NEW_VACANCY", "sourceEventId": "vacancy:1"}
            return valid(identity_id)

        result = plan(s, "ACCUSATION", validate_assignment=validate)
        self.assertEqual(len(result["roster"]), 5)
        self.assertEqual(result["affirmativeThreshold"], 3)
        self.assertNotIn(first, result["roster"])
        self.assertTrue(
            any(e.get("reasonCode") == "NEW_VACANCY" and e["sourceEventId"] == "vacancy:1" for e in result["drawAudit"])
        )

    def test_s10_exhausted_validation_draws_wait_never_publish_partial_panel_or_reduce_threshold(self):
        def validate(identity_id, _stage):
            if identity_id in ["p1", "p2", "p3"]:
                return {"valid": False, "reasonCode": "UNAVAILABLE", "sourceEventId": f"event:{identity_id}"}
            return valid(identity_id)

        result = plan(snapshot(8), "TRIAL", validate_assignment=validate)
        self.assertEqual(result["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        self.assertEqual(result["targetSize"], 8)
        self.assertEqual(result["affirmativeThreshold"], 6)
        self.assertEqual(result["roster"], [])

    def test_s11_s12_independent_ordinary_quorum_threshold_maturity_including_senate_below_six(self):
        s = snapshot(12)
        for identity_id in ["p1", "p2", "p3"]:
            office(s, identity_id)
        house = plan(s)
        self.assertEqual(house["mode"], "HOUSE_MATURE")
        self.assertEqual(house["denominator"], 5)
        self.assertEqual(plan(s, "TRIAL", accusation_participants=house["roster"])["mode"], "SENATE_BOOTSTRAP")
        for identity_id in ["p4", "p5", "p6"]:
            office(s, identity_id, "SENATE")
        senate = plan(s, "TRIAL", accusation_participants=house["roster"])
        self.assertEqual(senate["mode"], "SENATE_MATURE")
        self.assertEqual(senate["targetSize"], 3)
        self.assertEqual(senate["affirmativeThreshold"], 3)

    def test_permanent_members_have_priority_during_bootstrap_and_role_specific_trial_capacity_is_reserved(self):
        s = snapshot(8)
        office(s, "p1")
        self.assertEqual(plan(s)["roster"][0], "p1")
        for r in s["eligibility"]["roleEligibility"]:
            r["trial"] = r["identityId"] not in ["p1", "p2"]
        result = plan(s)
        self.assertEqual(set(result["roster"]), {"p1", "p2"})
        role(s, "p2").update(accusation=False, sourceEventIds={"accusation": "role-decision:p2"})
        self.assertEqual(plan(s)["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")

    def test_s13_s14_fresh_trial_eligibility_known_investigator_conflict_exclusion(self):
        s = snapshot(8)
        acc = plan(s)
        outsider = next(
            p["identityId"]
            for p in s["population"]["identities"]
            if p["identityId"] != "accused" and p["identityId"] not in acc["roster"]
        )
        s["conflicts"]["knownInvestigators"] = [outsider]
        s["conflicts"]["identitySourceEventIds"] = {outsider: "conflict-check:1"}
        trial = plan(s, "TRIAL", accusation_participants=acc["roster"])
        self.assertEqual(trial["targetSize"], 5)
        self.assertEqual(trial["status"], "WAITING_FOR_INDEPENDENT_PARTICIPANTS")
        self.assertEqual(len(acc["roster"]), 2)

    def test_s16_deterministic_order_is_independent_of_input_order_and_preserves_unique_disjoint_panels(self):
        for n in range(8, 51):
            s = snapshot(n)
            acc = plan(s, "ACCUSATION", seed=f"seed{n}")
            shuffled = copy.deepcopy(s)
            shuffled["population"]["identities"].reverse()
            shuffled["eligibility"]["roleEligibility"].reverse()
            self.assertEqual(plan(shuffled, "ACCUSATION", seed=f"seed{n}")["roster"], acc["roster"])
            trial = plan(s, "TRIAL", seed=f"seed{n}", accusation_participants=acc["roster"])
            self.assertEqual(len({*acc["roster"], *trial["roster"]}), len(acc["roster"]) + len(trial["roster"]))
            self.assertTrue(6 <= len(trial["roster"]) <= 12)

    def test_s17_contradictory_judiciary_and_missing_roles_ordinary_rules_are_discrepancies_not_small_pools(self):
        s = snapshot()
        office(s, "p1", "DISTRICT")
        s["population"]["identities"][1]["servingJudge"] = False
        self.assertEqual(plan(s)["reason"], "JUDICIAL_SOURCE_CONFLICT")
        del s["population"]["identities"][1]["servingJudge"]
        s["eligibility"]["roleEligibility"].pop()
        self.assertEqual(plan(s)["reason"], "MISSING_ROLE_ELIGIBILITY")
        other = snapshot()
        del other["rules"]["SENATE"]
        self.assertEqual(plan(other)["reason"], "INVALID_ORDINARY_RULES")

    def test_participation_requires_valid_identity_and_source_provenance_while_allowing_batch_source_events(self):
        s = snapshot(8)
        event = {
            "identityId": "p1",
            "stage": "ACCUSATION",
            "eventType": "SERVED",
            "sourceEventId": "participation-event:1",
        }
        s["participation"]["events"] = [event, dict(event)]
        duplicate = plan(s, "TRIAL")
        self.assertEqual(duplicate["status"], "TRIAL_EMPANELED")
        self.assertEqual(duplicate["capacity"], 8)
        self.assertEqual(len(duplicate["roster"]), 7)
        # One source event may legitimately assign several people. Do not invent a
        # one-person-per-source-event restriction on the authoritative ledger.
        s["participation"]["events"][1]["identityId"] = "p2"
        self.assertEqual(len(plan(s, "TRIAL")["roster"]), 6)
        changes = [
            {"sourceEventId": 42},
            {"sourceEventId": " "},
            {"identityId": ""},
            {"identityId": " "},
            {"identityId": "unknown"},
        ]
        for change in changes:
            with self.subTest(change=change):
                s["participation"]["events"] = [{**event, **change}]
                invalid = plan(s, "TRIAL")
                self.assertEqual(invalid["status"], "TRIAL_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(invalid["reason"], "INVALID_PARTICIPATION")
                self.assertEqual(invalid["roster"], [])
        s["participation"]["events"] = [None]
        self.assertEqual(plan(s, "TRIAL")["reason"], "INVALID_PARTICIPATION")

    def test_p2_every_exclusion_reason_in_the_panel_carries_exactly_one_source_event_independent_of_input_order(self):
        s = adverse()
        result = trial_plan(s)
        self.assertEqual(result["status"], "TRIAL_EMPANELED")
        self.assertEqual(len(result["roster"]), 7)

        def one(code, event):
            return {"reasonCode": code, "sourceEventId": event}

        self.assertEqual(
            {e["identityId"]: e["reasonSources"] for e in result["exclusions"]},
            {
                "accused": [one("ACCUSED", "impeachment-event:case:case:1")],
                "p1": [one("SERVING_JUDICIARY", "appointment:circuit")],
                "p2": [one("RECUSED", "recusal:2")],
                "p3": [one("ACCUSATION_PARTICIPANT", "assign-event:2")],
                "p4": [one("ACCUSATION_PARTICIPANT", "impeachment-event:case:case:3")],
                "p5": [one("KNOWN_TRIAL_CONFLICT", "investigation:5")],
                "p6": [one("NOT_LIVING", "population-event:30")],
                "p7": [one("UNWILLING", "membership-event:7")],
                "p8": [one("JAILED", "custody-event:8")],
                "p9": [one("DISENFRANCHISED", "eligibility-event:40")],
                "p10": [one("NOT_CIVILIAN_OR_MEMBER", "membership-event:10")],
                "p11": [
                    one("ROLE_INELIGIBLE", "eligibility-event:41"),
                    one("FORMAL_PROCEEDING", "eligibility-event:41"),
                ],
                "p12": [one("KNOWN_TRIAL_CONFLICT", "disqualification:12")],
                "p13": [one("ACCUSATION_PARTICIPANT", "assign-event:13")],
            },
        )
        for e in result["exclusions"]:
            self.assertEqual([x["reasonCode"] for x in e["reasonSources"]], e["reasonCodes"])
            self.assertEqual(
                e["sourceIds"],
                [
                    "population:1",
                    "office:1",
                    "eligibility:1",
                    "conflicts:1",
                    "rules:1",
                    "participation:1",
                    "assignment:1",
                ],
            )
        reordered = copy.deepcopy(s)
        reordered["participation"]["events"].reverse()
        reordered["office"]["offices"].reverse()
        self.assertEqual(trial_plan(reordered)["exclusions"], result["exclusions"])
        # The accusation stage reads the accusation role decision's own event.
        role(s, "p14").update(accusation=False, sourceEventIds={"accusation": "role-decision:14"})
        found = next(e for e in plan(s)["exclusions"] if e["identityId"] == "p14")
        self.assertEqual(found["reasonSources"], [one("ROLE_INELIGIBLE", "role-decision:14")])

    def test_p2_missing_or_unattributable_exclusion_provenance_fails_closed_nothing_is_invented(self):
        def drop(mapping, key):
            del mapping[key]

        cases = [
            ("accused", "MISSING_CASE_PROVENANCE", lambda s, extra: extra.update(accused_source_event_id=OMIT)),
            ("accused, null", "MISSING_CASE_PROVENANCE", lambda s, extra: extra.update(accused_source_event_id=None)),
            (
                "serving judiciary",
                "MISSING_OFFICE_PROVENANCE",
                lambda s, extra: drop(office_named(s, "CIRCUIT:p1"), "sourceEventIds"),
            ),
            (
                "recusal",
                "MISSING_OFFICE_PROVENANCE",
                lambda s, extra: drop(office_named(s, "SENATE:p2")["sourceEventIds"], "recused"),
            ),
            (
                "frozen roster",
                "MISSING_CASE_PROVENANCE",
                lambda s, extra: extra.update(accusation_panel_source_event_id=" "),
            ),
            (
                "conflict unmapped",
                "MISSING_CONFLICT_PROVENANCE",
                lambda s, extra: drop(s["conflicts"], "identitySourceEventIds"),
            ),
            (
                "conflict event outside the snapshot list",
                "MISSING_CONFLICT_PROVENANCE",
                lambda s, extra: s["conflicts"]["identitySourceEventIds"].update(p12="elsewhere:1"),
            ),
            ("not living", "MISSING_POPULATION_PROVENANCE", lambda s, extra: drop(person(s, "p6"), "sourceEventIds")),
            (
                "unwilling, non-string id",
                "MISSING_POPULATION_PROVENANCE",
                lambda s, extra: person(s, "p7")["sourceEventIds"].update(willing=7),
            ),
            (
                "jailed, empty id",
                "MISSING_POPULATION_PROVENANCE",
                lambda s, extra: person(s, "p8")["sourceEventIds"].update(jailed=""),
            ),
            (
                "disenfranchised",
                "MISSING_POPULATION_PROVENANCE",
                lambda s, extra: drop(person(s, "p9")["sourceEventIds"], "disenfranchised"),
            ),
            (
                "not citizen, only another fact sourced",
                "MISSING_POPULATION_PROVENANCE",
                lambda s, extra: person(s, "p10").update(sourceEventIds={"willing": "membership-event:10"}),
            ),
            (
                "not citizen, untrimmed id",
                "MISSING_POPULATION_PROVENANCE",
                lambda s, extra: person(s, "p10")["sourceEventIds"].update(citizen=" membership-event:10 "),
            ),
            (
                "role flag",
                "MISSING_ELIGIBILITY_PROVENANCE",
                lambda s, extra: drop(role(s, "p11")["sourceEventIds"], "trial"),
            ),
            (
                "eligibility reason",
                "MISSING_ELIGIBILITY_PROVENANCE",
                lambda s, extra: drop(role(s, "p11")["reasonSourceEventIds"], "FORMAL_PROCEEDING"),
            ),
        ]
        for name, code, mutate in cases:
            with self.subTest(name=name):
                s = adverse()
                extra = {}
                mutate(s, extra)
                result = trial_plan(s, **extra)
                self.assertEqual(result["status"], "TRIAL_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["reason"], code)
                self.assertEqual(result["roster"], [])

    def test_jon_314_p2_a_missing_or_malformed_authority_code_list_is_a_discrepancy_not_an_empty_list(self):
        # With no assignment source at all, the source itself is missing.
        none = snapshot(17)
        del none["assignmentValidation"]
        self.assertEqual(plan(none)["reason"], "MISSING_SNAPSHOT")

        def drop(mapping, key):
            del mapping[key]

        defects = [
            lambda s: drop(s["eligibility"], "validReasonCodes"),
            lambda s: drop(s["assignmentValidation"], "validReasonCodes"),
            lambda s: s["assignmentValidation"].update(validReasonCodes="NEW_VACANCY"),
            lambda s: s["eligibility"].update(validReasonCodes=["FORMAL_PROCEEDING", "free text"]),
            lambda s: s["assignmentValidation"].update(validReasonCodes=["NEW_VACANCY", "NEW_VACANCY"]),
            lambda s: s["eligibility"].update(validReasonCodes=[42]),
        ]
        for index, defect in enumerate(defects):
            with self.subTest(defect=index):
                s = snapshot(17)
                defect(s)
                result = plan(s)
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["reason"], "INVALID_REASON_CODE_LIST")
                self.assertEqual(result["roster"], [])

    def test_9acf249_review_p3_an_authority_list_naming_a_concord_code_or_repeated_codes_goes_to_review(self):
        defects = [
            lambda s: s["eligibility"]["validReasonCodes"].append("SERVING_JUDICIARY"),
            lambda s: s["eligibility"]["validReasonCodes"].append("ACCUSED"),
            lambda s: s["assignmentValidation"]["validReasonCodes"].append("RECUSED"),
            lambda s: s["assignmentValidation"]["validReasonCodes"].append("ROLE_INELIGIBLE"),
        ]
        for index, defect in enumerate(defects):
            with self.subTest(defect=index):
                s = snapshot(17)
                defect(s)
                result = plan(s)
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["reason"], "REASON_CODE_COLLISION")
                self.assertEqual(result["roster"], [])
        s = snapshot(17)
        role(s, "p1").update(
            accusation=False,
            reasonCodes=["FORMAL_PROCEEDING", "FORMAL_PROCEEDING"],
            sourceEventIds={"accusation": "role-decision:p1"},
            reasonSourceEventIds={"FORMAL_PROCEEDING": "eligibility-event:1"},
        )
        result = plan(s)
        self.assertEqual(result["reason"], "INVALID_ELIGIBILITY_REASON")
        self.assertEqual(result["exclusions"], [])


class BootstrapImpeachmentPortTest(unittest.TestCase):
    def test_canonical_text_and_hash_match_values_computed_by_the_javascript(self):
        # Expected text and hashes were produced by src/governance/bootstrap-impeachment.js.
        value = {"b": [1, 2.5, -0.0, 1e21, 1e-7, True, None], "a": {"z": "x", "A": "tab\there"}, "10": 1, "9": 2}
        self.assertEqual(
            canonical(value),
            '{"10":1,"9":2,"a":{"A":"tab\\there","z":"x"},"b":[1,2.5,0,1e+21,1e-7,true,null]}',
        )
        self.assertEqual(digest(value), JS_DIGEST)
        self.assertEqual(seed_commitment("fixed-seed"), JS_SEED_COMMITMENT)
        self.assertEqual(canonical(chr(0xD800)), '"\\ud800"')
        split = chr(0xD83D) + chr(0xDE00)  # one character held as two code points
        for value in [split, {split: 1}, {chr(0x1F600): 1, split: 2}, ["a" + split]]:
            with self.assertRaises(BootstrapImpeachmentError) as caught:
                canonical(value)
            self.assertEqual(caught.exception.code, "INVALID_JSON")
        self.assertEqual(ALGORITHM_VERSION, "bootstrap-stratified-v1")
        self.assertEqual(
            SOURCE_NAMES,
            ("population", "office", "eligibility", "conflicts", "rules", "participation", "assignmentValidation"),
        )

    def test_canonical_refuses_what_is_not_plain_json(self):
        loop = []
        loop.append(loop)
        deep = []
        for _ in range(70):
            deep = [deep]
        bad = [float("nan"), float("inf"), 2**53, (1, 2), {1: "x"}, {"s": {1, 2}}, loop, deep, MISSING, object()]
        for value in bad:
            with self.subTest(value=repr(value)[:40]), self.assertRaises(BootstrapImpeachmentError) as caught:
                canonical(value)
            self.assertEqual(caught.exception.code, "INVALID_JSON")
        shared = [1]
        self.assertEqual(canonical([shared, shared]), "[[1],[1]]")

    def test_identifiers_and_arguments_are_refused_with_stable_codes(self):
        for value in ["", " x", "x\n", "x" * 257, 42, None, "a\x00b", "a\x7fb"]:
            with self.subTest(value=value), self.assertRaises(BootstrapImpeachmentError) as caught:
                require_id(value)
            self.assertEqual(caught.exception.code, "INVALID_IDENTIFIER")
        for extra, code in [
            ({"case_id": " "}, "INVALID_IDENTIFIER"),
            ({"accused_id": None}, "INVALID_IDENTIFIER"),
            ({"seed": ""}, "INVALID_IDENTIFIER"),
            ({"stage": "APPEAL"}, "INVALID_STAGE"),
            ({"stage": ["TRIAL"]}, "INVALID_STAGE"),
            ({"validate_assignment": None}, "ASSIGNMENT_VALIDATOR_REQUIRED"),
        ]:
            with self.subTest(extra=extra), self.assertRaises(BootstrapImpeachmentError) as caught:
                plan(snapshot(), **extra)
            self.assertEqual(caught.exception.code, code)
        for bad in [-1, 1.0, True, "3", None]:
            with self.subTest(bad=bad), self.assertRaises(BootstrapImpeachmentError) as caught:
                bootstrap_panel_sizes(bad)
            self.assertEqual(caught.exception.code, "INVALID_NUMBER")

    def test_a_defective_source_names_that_source_and_never_leaks_its_content(self):
        s = snapshot()
        s["office"]["snapshotId"] = "bad\nid"
        result = plan(s)
        self.assertEqual(result["reason"], "MISSING_SNAPSHOT")
        self.assertEqual(
            result["discrepancySources"], [{"authority": "office", "snapshotId": None, "snapshotIdStatus": "INVALID"}]
        )
        missing = plan(None)
        self.assertEqual(missing["reason"], "MISSING_SNAPSHOT")
        self.assertEqual(
            missing["discrepancySources"],
            [{"authority": "population", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
        )
        s = snapshot()
        s["rules"]["note"] = float("nan")
        result = plan(s)
        self.assertEqual(result["reason"], "MALFORMED_SOURCE_SNAPSHOT")
        self.assertEqual(result["discrepancySources"], [{"authority": "rules", "snapshotId": "rules:1"}])
        s = snapshot()
        s["extra"] = {"private": (1, 2)}
        result = plan(s)
        self.assertEqual(result["reason"], "MALFORMED_SOURCE_SNAPSHOT")
        self.assertEqual(
            result["discrepancySources"],
            [{"authority": "compositionCapture", "snapshotId": None, "snapshotIdStatus": "MISSING"}],
        )
        self.assertEqual(
            source_reference("office", {"snapshotId": "office:9"}), {"authority": "office", "snapshotId": "office:9"}
        )

    def test_whole_numbers_must_be_ints_and_versions_must_agree(self):
        for name, value, reason in [
            ("population", 1.0, "INVALID_SOURCE_VERSION"),
            ("rules", -1, "INVALID_SOURCE_VERSION"),
            ("office", True, "INVALID_SOURCE_VERSION"),
            ("conflicts", "1", "INVALID_SOURCE_VERSION"),
        ]:
            with self.subTest(name=name):
                s = snapshot()
                s[name]["version"] = value
                self.assertEqual(plan(s)["reason"], reason)
        s = snapshot()
        s["eligibility"]["populationVersion"] = True
        self.assertEqual(plan(s)["reason"], "POPULATION_ELIGIBILITY_VERSION_MISMATCH")
        s = snapshot()
        s["rules"]["HOUSE"]["quorum"] = 3.0
        self.assertEqual(plan(s)["reason"], "INVALID_ORDINARY_RULES")
        s = snapshot()
        s["conflicts"]["caseId"] = "other"
        self.assertEqual(plan(s)["reason"], "WRONG_CASE")

    def test_contributing_authorities_keep_their_own_attribution(self):
        s = snapshot()
        s["eligibility"]["authoritySources"] = {"courts": {"snapshotId": "courts:4", "payload": float("inf")}}
        result = plan(s)
        self.assertEqual(result["reason"], "MALFORMED_SOURCE_SNAPSHOT")
        self.assertEqual(result["discrepancySources"], [{"authority": "courts", "snapshotId": "courts:4"}])
        s["eligibility"]["authoritySources"] = ["courts"]
        self.assertEqual(plan(s)["reason"], "INVALID_AUTHORITY_SOURCES")
        s["eligibility"]["authoritySources"] = {"bad\nname": {}}
        self.assertEqual(plan(s)["reason"], "INVALID_AUTHORITY_NAME")
        s["eligibility"]["authoritySources"] = None
        self.assertEqual(plan(s)["status"], "ACCUSATION_EMPANELED")
        original = {"snapshotId": "x:1", "rows": [{"a": 1}]}
        copied = copy_source("x", original)
        self.assertEqual(copied, original)
        self.assertIsNot(copied["rows"][0], original["rows"][0])
        self.assertIs(copy_source("x"), MISSING)

    def test_source_data_keeps_only_safe_references_from_a_narrower_failure(self):
        def narrower(references, reason="STALE_SOURCE"):
            def read():
                error = BootstrapImpeachmentError("INPUT_DISCREPANCY", reason)
                error.discrepancy_sources = references
                raise error

            return read

        def outcome(read):
            with self.assertRaises(BootstrapImpeachmentError) as caught:
                source_data("outer", {"snapshotId": "outer:1"}, read)
            return caught.exception.message, caught.exception.discrepancy_sources

        outer = [{"authority": "outer", "snapshotId": "outer:1"}]
        kept = [{"authority": "inner", "snapshotId": "inner:2", "secret": "dropped"}]
        self.assertEqual(outcome(narrower(kept)), ("STALE_SOURCE", [{"authority": "inner", "snapshotId": "inner:2"}]))
        unknown = [{"authority": "inner", "snapshotId": None, "snapshotIdStatus": "INVALID", "secret": 1}]
        self.assertEqual(
            outcome(narrower(unknown)),
            ("STALE_SOURCE", [{"authority": "inner", "snapshotId": None, "snapshotIdStatus": "INVALID"}]),
        )
        for unsafe in [
            [],
            [None],
            [{"authority": " ", "snapshotId": "x"}],
            [{"authority": "a", "snapshotId": None}],
            "x",
        ]:
            with self.subTest(unsafe=unsafe):
                self.assertEqual(outcome(narrower(unsafe)), ("STALE_SOURCE", outer))
        self.assertEqual(
            outcome(narrower(kept, "free text")),
            ("MALFORMED_SOURCE_SNAPSHOT", kept[:0] + [{"authority": "inner", "snapshotId": "inner:2"}]),
        )
        self.assertEqual(outcome(narrower(kept, "CODE\n"))[0], "MALFORMED_SOURCE_SNAPSHOT")

        def crash():
            raise RuntimeError("private detail")

        self.assertEqual(outcome(crash), ("MALFORMED_SOURCE_SNAPSHOT", outer))
        self.assertEqual(source_data("outer", None, lambda: 7), 7)

    def test_a_bad_assignment_validation_goes_to_review_and_never_into_the_draw_audit(self):
        async def later(_identity_id, _stage):
            return valid("x")

        def explode(_identity_id, _stage):
            raise RuntimeError("validator failed")

        bad_results = [
            (lambda i, s: None, "INVALID_ASSIGNMENT_VALIDATION"),
            (lambda i, s: {}, "INVALID_ASSIGNMENT_VALIDATION"),
            (lambda i, s: {"valid": 1, "sourceEventId": "e"}, "INVALID_ASSIGNMENT_VALIDATION"),
            (lambda i, s: {"valid": True, "sourceEventId": " e "}, "INVALID_ASSIGNMENT_VALIDATION"),
            (lambda i, s: {"valid": True, "sourceEventId": "e", "then": "x"}, "INVALID_ASSIGNMENT_VALIDATION"),
            (lambda i, s: {"valid": False, "sourceEventId": "e"}, "MISSING_REPLACEMENT_REASON"),
            (
                lambda i, s: {"valid": False, "sourceEventId": "e", "reasonCode": "ACCUSED"},
                "MISSING_REPLACEMENT_REASON",
            ),
            (
                lambda i, s: {"valid": False, "sourceEventId": "e", "reasonCode": ["NEW_VACANCY"]},
                "MISSING_REPLACEMENT_REASON",
            ),
            (lambda i, s: {"valid": True, "sourceEventId": "e", "note": float("nan")}, "MALFORMED_SOURCE_SNAPSHOT"),
            (lambda i, s: (True, "e"), "MALFORMED_SOURCE_SNAPSHOT"),
            (explode, "MALFORMED_SOURCE_SNAPSHOT"),
            (later, "INVALID_ASSIGNMENT_VALIDATION"),
        ]
        for index, (validate, reason) in enumerate(bad_results):
            with self.subTest(case=index):
                result = plan(snapshot(), validate_assignment=validate)
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["reason"], reason)
                self.assertEqual(
                    result["discrepancySources"], [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]
                )
                self.assertEqual(result["roster"], [])
                self.assertEqual(result["drawAudit"], [])

    def test_order_follows_javascript_text_order_not_python_text_order(self):
        # U+FF5E sorts before U+1F600 in Python but after it in JavaScript (UTF-16 units).
        s = snapshot(8)
        high, astral = chr(0xFF5E), chr(0x1F600)
        for name in (high, astral):
            s["population"]["identities"].append(
                {
                    **person(s, "p1"),
                    "identityId": name,
                    "alive": False,
                    "sourceEventIds": {"alive": f"death:{ord(name)}"},
                }
            )
            s["eligibility"]["roleEligibility"].append({**role(s, "p1"), "identityId": name})
        excluded = [e["identityId"] for e in plan(s)["exclusions"]]
        self.assertEqual(excluded, ["accused", astral, high])

    def test_recorded_javascript_results_are_reproduced(self):
        # The fixture holds inputs and the results the JavaScript gave for them.
        names = {
            "snapshot": "snapshot",
            "caseId": "case_id",
            "accusedId": "accused_id",
            "stage": "stage",
            "seed": "seed",
            "accusationParticipants": "accusation_participants",
            "accusedSourceEventId": "accused_source_event_id",
            "accusationPanelSourceEventId": "accusation_panel_source_event_id",
            "caseSnapshot": "case_snapshot",
        }
        fixture = json.loads((Path(__file__).parent / "fixtures" / "bootstrap_impeachment_cases.json").read_text())
        self.assertGreater(len(fixture["cases"]), 50)
        for index, case in enumerate(fixture["cases"]):
            given = copy.deepcopy(case["input"])
            answers = given.pop("validator")

            def validate(identity_id, _stage, answers=answers):
                return answers.get(identity_id, {"valid": True, "sourceEventId": f"validation:{identity_id}"})

            try:
                result = plan_bootstrap_stage(
                    **{names[key]: value for key, value in given.items()}, validate_assignment=validate
                )
                kind = f"{result['status']}:{result.get('reason')}"
                outcome = hashlib.sha256(canonical(result).encode()).hexdigest()
            except BootstrapImpeachmentError as error:
                kind = outcome = f"ERROR:{error.code}"
            with self.subTest(case=index, kind=case["kind"]):
                self.assertEqual(kind, case["kind"])
                self.assertEqual(outcome, case["javascript"])

    def test_declared_differences_fail_closed(self):
        lone = "x" + chr(0xD800)
        s = snapshot(8)
        s["office"]["snapshotId"] = lone
        result = plan(s)
        self.assertEqual(result["reason"], "MISSING_SNAPSHOT")
        self.assertEqual(
            result["discrepancySources"], [{"authority": "office", "snapshotId": None, "snapshotIdStatus": "INVALID"}]
        )
        result = plan(snapshot(8), validate_assignment=lambda i, _s: {"valid": True, "sourceEventId": lone})
        self.assertEqual(result["reason"], "INVALID_ASSIGNMENT_VALIDATION")
        self.assertEqual(result["drawAudit"], [])
        with self.assertRaises(BootstrapImpeachmentError) as caught:
            seed_commitment(lone)
        self.assertEqual(caught.exception.code, "INVALID_IDENTIFIER")
        s = snapshot(8)
        person(s, "p1")["note"] = chr(0xD83D) + chr(0xDE00)
        self.assertEqual(plan(s)["reason"], "MALFORMED_SOURCE_SNAPSHOT")
        with self.assertRaises(TypeError):
            plan(snapshot(8), note=True)

    def test_a_validator_that_changes_the_snapshot_cannot_crash_the_draw(self):
        s = snapshot(8)

        def validate(identity_id, _stage):
            s.pop("assignmentValidation", None)
            return valid(identity_id)

        result = plan(s, validate_assignment=validate)
        self.assertEqual(result["status"], "ACCUSATION_EMPANELED")
        self.assertEqual(result["reasonCodeSnapshotId"], "assignment:1")

    def test_control_characters_and_unlisted_codes_never_reach_a_panel(self):
        for bad in ["a\nb", "a\x00b", "a\x7fb", "a\x85b"]:
            for place, reason in [
                (lambda s, bad=bad: person(s, "p1").update(identityId=bad), "INVALID_IDENTITY_ROW"),
                (lambda s, bad=bad: person(s, "p1").update(divisionId=bad), "INVALID_DIVISION"),
                (lambda s, bad=bad: s["eligibility"].update(rulesetVersion=bad), "MISSING_RULESET"),
                (lambda s, bad=bad: s["conflicts"]["sourceEventIds"].append(bad), "MISSING_CONFLICT_PROVENANCE"),
                (lambda s, bad=bad: s["rules"].update(snapshotId=bad), "MISSING_SNAPSHOT"),
            ]:
                with self.subTest(bad=repr(bad), reason=reason):
                    s = snapshot(8)
                    place(s)
                    result = plan(s)
                    self.assertEqual(result["reason"], reason)
                    self.assertEqual(result["roster"], [])
        s = snapshot(17)
        s["eligibility"]["validReasonCodes"].append("LOCAL_RULE_7")
        role(s, "p1").update(
            accusation=False,
            reasonCodes=["LOCAL_RULE_7"],
            sourceEventIds={"accusation": "role:1"},
            reasonSourceEventIds={"LOCAL_RULE_7": "rule-event:7"},
        )
        found = next(e for e in plan(s)["exclusions"] if e["identityId"] == "p1")
        self.assertEqual(found["reasonCodes"], ["ROLE_INELIGIBLE", "LOCAL_RULE_7"])
        s["eligibility"]["validReasonCodes"].remove("LOCAL_RULE_7")
        self.assertEqual(plan(s)["reason"], "INVALID_ELIGIBILITY_REASON")
        for free_text in ["new_vacancy", "NEW VACANCY", "1VACANCY", "X" * 65, "CODE\n"]:
            with self.subTest(free_text=free_text):
                s = snapshot(17)
                s["assignmentValidation"]["validReasonCodes"].append(free_text)
                self.assertEqual(plan(s)["reason"], "INVALID_REASON_CODE_LIST")

    def test_the_inputs_are_not_changed(self):
        s = adverse()
        before = copy.deepcopy(s)
        trial_plan(s)
        plan(s)
        self.assertEqual(s, before)


FREE_TEXT = [
    "Private note: prior plea discussed with counsel",
    "Defendant saw the vote at the rally on Tuesday",
    "new_vacancy",
    "NEW VACANCY",
    "NEW-VACANCY",
    "1VACANCY",
    "X" * 65,
]


def js_key(value):
    """The property name JavaScript makes of a value used as a computed key."""
    if isinstance(value, dict):
        return "[object Object]"
    if isinstance(value, list):
        return ",".join(map(js_key, value))
    return {None: "null", True: "true", False: "false"}.get(value, str(value))


def review(result, reason):
    return result["status"] == "ACCUSATION_INPUT_DISCREPANCY_REVIEW" and result["reason"] == reason


class BootstrapImpeachmentCalculatorHalvesTest(unittest.TestCase):
    """The calculator-only assertions of tests in ``test/bootstrap-impeachment.test.js`` whose other
    assertions go through the impeachment service (``tests/PORT_MAP.csv`` marks them partly ported)."""

    def test_jon_279_p2_an_assignment_validation_with_a_blank_or_untrimmed_source_event_goes_to_review(self):
        s = snapshot(17)
        first = plan(s)["roster"][0]
        for source_event_id in ["   ", "\t", " vacancy:1 ", "", 7]:
            for accepted in [False, True]:

                def validate(identity_id, _stage, accepted=accepted, source_event_id=source_event_id):
                    if identity_id == first:
                        return {"valid": accepted, "reasonCode": "NEW_VACANCY", "sourceEventId": source_event_id}
                    return valid(identity_id)

                with self.subTest(source_event_id=source_event_id, accepted=accepted):
                    result = plan(s, "ACCUSATION", validate_assignment=validate)
                    self.assertTrue(review(result, "INVALID_ASSIGNMENT_VALIDATION"))
                    self.assertEqual(result["roster"], [])
                    self.assertEqual(result["drawAudit"], [])

    def test_jon_279_p2_malformed_eligibility_reason_codes_go_to_review_never_into_frozen_reason_codes(self):
        for code in [{"protected": "payload"}, ["FORMAL_PROCEEDING"], 42, None, True, "", "  ", " FORMAL_PROCEEDING "]:
            # The reason is rejected on an ineligible role and on one it would not (yet) exclude.
            for accusation in [False, True]:
                s = snapshot(17)
                role(s, "p1").update(
                    accusation=accusation,
                    reasonCodes=[code],
                    sourceEventIds={"accusation": "role-decision:p1"},
                    reasonSourceEventIds={js_key(code): "role-decision:p1"},
                )
                with self.subTest(code=code, accusation=accusation):
                    result = plan(s)
                    self.assertTrue(review(result, "INVALID_ELIGIBILITY_REASON"))
                    self.assertEqual(result["roster"], [])
                    self.assertEqual(result["exclusions"], [])
        # A well-formed reason is still recorded with its source.
        ok = snapshot(17)
        role(ok, "p1").update(
            accusation=False,
            reasonCodes=["FORMAL_PROCEEDING"],
            sourceEventIds={"accusation": "role-decision:p1"},
            reasonSourceEventIds={"FORMAL_PROCEEDING": "proceeding:1"},
        )
        found = next(e for e in plan(ok)["exclusions"] if e["identityId"] == "p1")
        self.assertEqual(
            found["reasonSources"],
            [
                {"reasonCode": "ROLE_INELIGIBLE", "sourceEventId": "role-decision:p1"},
                {"reasonCode": "FORMAL_PROCEEDING", "sourceEventId": "proceeding:1"},
            ],
        )

    def test_jon_312_p3_a_replacement_with_a_blank_or_untrimmed_reason_code_goes_to_review(self):
        s = snapshot(17)
        first = plan(s)["roster"][0]
        for reason_code in ["   ", " NEW_VACANCY ", "\t", "", 7, None]:

            def validate(identity_id, _stage, reason_code=reason_code):
                if identity_id == first:
                    return {"valid": False, "reasonCode": reason_code, "sourceEventId": "vacancy:1"}
                return valid(identity_id)

            with self.subTest(reason_code=reason_code):
                result = plan(s, "ACCUSATION", validate_assignment=validate)
                self.assertTrue(review(result, "MISSING_REPLACEMENT_REASON"))
                self.assertEqual(result["roster"], [])
                self.assertEqual(result["drawAudit"], [])

    def test_jon_261_p3_snapshot_ids_and_ruleset_versions_must_be_usable_strings(self):
        defects = [
            lambda s: s["office"].update(snapshotId=" x "),
            lambda s: s["rules"].update(snapshotId="   "),
            lambda s: s["office"].update(snapshotId="office\n"),
            lambda s: s["eligibility"].update(rulesetVersion=" r1 "),
            lambda s: s["eligibility"].update(rulesetVersion=5),
            lambda s: s["eligibility"].update(rulesetVersion="  "),
            lambda s: s["office"].update(snapshotId="x" * 5000),
            lambda s: s["eligibility"].update(rulesetVersion="x" * 5000),
        ]
        for index, defect in enumerate(defects):
            s = snapshot(17)
            defect(s)
            with self.subTest(defect=index):
                result = plan(s)
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["roster"], [])
                self.assertNotIn("snapshotIds", result)

    def test_jon_261_p3_identity_division_and_conflict_values_must_be_plain_identifiers(self):
        def padded(s):
            s["population"]["identities"][1]["identityId"] = " p1 "
            s["eligibility"]["roleEligibility"][1]["identityId"] = " p1 "

        for index, defect in enumerate(
            [
                padded,
                lambda s: s["population"]["identities"][1].update(divisionId="   "),
                lambda s: s["conflicts"].update(sourceEventIds=[" conflict-check:1 "]),
            ]
        ):
            s = snapshot(17)
            defect(s)
            with self.subTest(defect=index):
                self.assertEqual(plan(s)["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")

    def test_jon_314_p2_an_eligibility_reason_code_passes_only_when_well_formed_and_listed(self):
        def with_code(code, listed=None):
            s = snapshot(17)
            if listed is not None:
                s["eligibility"]["validReasonCodes"] = listed
            role(s, "p1").update(
                accusation=False,
                reasonCodes=[code],
                sourceEventIds={"accusation": "role-decision:p1"},
                reasonSourceEventIds={code: "eligibility-event:1"},
            )
            return s

        # A code the authority lists passes, including one Concord has never seen.
        for code, listed in [("FORMAL_PROCEEDING", None), ("INCOMPATIBLE_OFFICE", ["INCOMPATIBLE_OFFICE"])]:
            with self.subTest(code=code):
                result = plan(with_code(code, listed))
                self.assertEqual(result["status"], "ACCUSATION_EMPANELED")
                found = next(e for e in result["exclusions"] if e["identityId"] == "p1")
                self.assertEqual(found["reasonCodes"], ["ROLE_INELIGIBLE", code])
        # Unlisted for this snapshot, or free text even when the authority lists it: discrepancy review.
        for code, listed in [
            ("FORMAL_PROCEEDING", ["DECEASED"]),
            ("INCOMPATIBLE_OFFICE", None),
            *[(c, [c]) for c in FREE_TEXT],
        ]:
            with self.subTest(code=code, listed=listed):
                result = plan(with_code(code, listed))
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["exclusions"], [])
                self.assertEqual(result["roster"], [])

    def test_jon_314_p2_a_replacement_reason_passes_only_when_well_formed_and_listed(self):
        first = plan(snapshot(17))["roster"][0]

        def reject_first(reason_code):
            def validate(identity_id, _stage):
                if identity_id == first:
                    return {"valid": False, "reasonCode": reason_code, "sourceEventId": "validation:replace"}
                return valid(identity_id)

            return validate

        def with_list(listed=None):
            s = snapshot(17)
            if listed is not None:
                s["assignmentValidation"]["validReasonCodes"] = listed
            return s

        for code, listed in [
            ("NEW_VACANCY", None),
            ("UNAVAILABLE", None),
            ("TEMPORARILY_ABSENT", ["TEMPORARILY_ABSENT"]),
        ]:
            with self.subTest(code=code):
                result = plan(with_list(listed), "ACCUSATION", validate_assignment=reject_first(code))
                self.assertEqual(result["status"], "ACCUSATION_EMPANELED")
                self.assertTrue(any(e["result"] == "REJECTED" and e["reasonCode"] == code for e in result["drawAudit"]))
        for code, listed in [
            ("TEMPORARILY_ABSENT", None),
            ("NEW_VACANCY", ["UNAVAILABLE"]),
            *[(c, [c]) for c in FREE_TEXT],
        ]:
            with self.subTest(code=code, listed=listed):
                result = plan(with_list(listed), "ACCUSATION", validate_assignment=reject_first(code))
                self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                self.assertEqual(result["drawAudit"], [])

    def test_jon_314_p3_identifiers_with_control_characters_go_to_review_never_into_a_panel(self):
        for bad in ["a\nb", "a\x00b", "a\x7fb", "a\tb", "a\rb"]:
            for index, defect in enumerate(
                [
                    lambda s, bad=bad: s["office"].update(snapshotId=f"office{bad}"),
                    lambda s, bad=bad: s["eligibility"].update(rulesetVersion=f"r{bad}"),
                    lambda s, bad=bad: s["conflicts"].update(sourceEventIds=[f"conflict{bad}"]),
                    lambda s, bad=bad: s["population"]["identities"][1].update(divisionId=f"d{bad}"),
                ]
            ):
                s = snapshot(17)
                defect(s)
                with self.subTest(bad=bad, defect=index):
                    result = plan(s)
                    self.assertEqual(result["status"], "ACCUSATION_INPUT_DISCREPANCY_REVIEW")
                    self.assertEqual(result["roster"], [])
            result = plan(
                snapshot(17),
                "ACCUSATION",
                validate_assignment=lambda i, _s, bad=bad: {"valid": True, "sourceEventId": f"validation{bad}"},
            )
            self.assertEqual(result["reason"], "INVALID_ASSIGNMENT_VALIDATION")

    def test_jon_315_p3_shared_identifiers_reject_every_c0_del_and_c1_control_including_authority_names(self):
        for point in [*range(32), *range(127, 160)]:
            bad = f"a{chr(point)}b"
            with self.subTest(point=point):
                self.assertFalse(attributable(bad))
                with self.assertRaises(BootstrapImpeachmentError) as caught:
                    require_id(bad)
                self.assertEqual(caught.exception.code, "INVALID_IDENTIFIER")
        s = snapshot(17)
        s["population"]["authoritySources"] = {"role\x85metadata": {"snapshotId": "role:1", "version": 1}}
        result = plan(s)
        self.assertTrue(review(result, "INVALID_AUTHORITY_NAME"))
        self.assertEqual(result["discrepancySources"], [{"authority": "population", "snapshotId": "population:1"}])
        result = plan(
            snapshot(17), validate_assignment=lambda i, _s: {"valid": True, "sourceEventId": f"validation:{i}\x85event"}
        )
        self.assertTrue(review(result, "INVALID_ASSIGNMENT_VALIDATION"))
        self.assertEqual(
            result["discrepancySources"], [{"authority": "assignmentValidation", "snapshotId": "assignment:1"}]
        )
        self.assertEqual(result["roster"], [])


JS_DIGEST = "96bc4e4773fe9afb72eb344a7fcacf00432b363a55deae5a9d094b2019ede2c9"
JS_SEED_COMMITMENT = "cc40d77bb07cf35512fe4fe5d58298503caadb5d1daaf052743c79fe62c0528e"

if __name__ == "__main__":
    unittest.main()
