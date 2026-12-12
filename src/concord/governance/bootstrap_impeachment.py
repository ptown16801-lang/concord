"""The bootstrap impeachment panel calculator, ported from
``src/governance/bootstrap-impeachment.js``.

Given one frozen set of source snapshots (population, offices, eligibility,
conflicts, rules, participation, assignment validation), it decides who may sit
on an accusation or trial panel, how large the panel is, what vote it needs,
and draws the members in a repeatable order from a revealed seed. It stores
nothing and reads no clock. A defective source never shrinks a panel: the
result is a discrepancy review naming the responsible source.

Records keep the JavaScript field names (``snapshotId``, ``drawAudit``), and
``canonical`` and ``digest`` give the same text and the same SHA-256 hash as
the JavaScript, so a panel drawn in either language is the same panel.

Input is plain JSON data: ``dict`` with text keys, ``list``, ``str``, ``int``,
``float``, ``bool`` and ``None``. A key that is absent is JavaScript's
``undefined``; ``None`` is JavaScript's ``null``.

Deliberate differences from the JavaScript version:

* A whole number must be an ``int``. JavaScript has one number type, so it
  also accepted ``1.0`` as a version, quorum, threshold or denominator.
* An ``int`` outside JavaScript's exact range (beyond 2**53 - 1) is refused as
  ``INVALID_JSON``. JavaScript could not hold such a number at all.
* Data nested more than 64 levels deep is refused as ``INVALID_JSON``.
  JavaScript accepted nesting to about 3,000 levels, then failed with a stack
  error at a depth that varies by machine.
* A tuple, set or other non-JSON value is refused as ``INVALID_JSON``.
* JavaScript's sparse-array check has no Python counterpart: a ``list`` cannot
  have holes.
* An assignment validator that returns an awaitable (JavaScript: a promise) is
  refused the same way; the awaitable is closed, not run.
* If two different identities ever produced the same draw hash, JavaScript
  ordered them by its locale rules and this version by UTF-16 code units. That
  needs a SHA-256 collision.
* An identifier holding half of a surrogate pair is refused, as in the
  population registry. JavaScript accepted it, but such text cannot be stored
  or sent as UTF-8.
* Text holding a surrogate pair as two separate code points (which Python
  allows, and JSON read from UTF-8 text never produces) is refused as ``INVALID_JSON``.
  JavaScript cannot tell it from the character itself.
* ``plan_bootstrap_stage`` takes named arguments and refuses a name it does
  not know. JavaScript ignored unknown options.
* A source failure keeps its own reason only when that reason is text.
  JavaScript also kept a one-item list holding a reason code.
* Error wording is not part of the contract; error codes are.
"""

from __future__ import annotations

import copy
import hashlib
import inspect
import math
import re
from collections.abc import Callable
from types import MappingProxyType
from typing import Any, Final, NoReturn

from concord.javascript import is_index_key, javascript_number, javascript_string
from concord.validation import attributable, is_safe_integer, utf16_sort_key

ALGORITHM_VERSION = "bootstrap-stratified-v1"
MAX_DEPTH = 64

IMPEACHMENT_STAGE = MappingProxyType(
    {
        "WAITING": "WAITING_FOR_INDEPENDENT_PARTICIPANTS",
        "ACCUSATION": "ACCUSATION_EMPANELED",
        "TRIAL": "TRIAL_EMPANELED",
        "ACQUITTED": "ACQUITTED",
        "CONVICTED": "CONVICTED",
    }
)

# The sole list of versioned composition sources: capture, storage, commitments, panels and retries use it.
SOURCE_NAMES = (
    "population",
    "office",
    "eligibility",
    "conflicts",
    "rules",
    "participation",
    "assignmentValidation",
)

_JUDICIARY = frozenset({"DISTRICT", "CIRCUIT", "SUPREME_BOARD"})
_INSTITUTIONS = frozenset({"HOUSE", "SENATE"}) | _JUDICIARY
# A stable reason code (spec 5.3): capitals, digits and underscores, never free text (5.5).
_REASON_CODE = re.compile(r"[A-Z][A-Z0-9_]{0,63}", re.ASCII)
# Codes the planner derives itself under the spec. An authority may not list them: it cannot assert, say,
# SERVING_JUDICIARY for someone the office source does not show as a serving judge.
_CONCORD_CODES = frozenset(
    {
        "ACCUSED",
        "SERVING_JUDICIARY",
        "NOT_LIVING",
        "UNWILLING",
        "JAILED",
        "DISENFRANCHISED",
        "RECUSED",
        "ROLE_INELIGIBLE",
        "NOT_CIVILIAN_OR_MEMBER",
        "ACCUSATION_PARTICIPANT",
        "KNOWN_TRIAL_CONFLICT",
    }
)


# A surrogate pair held as two code points instead of the one character it stands for.
_SPLIT_PAIR = re.compile(f"[{chr(0xD800)}-{chr(0xDBFF)}][{chr(0xDC00)}-{chr(0xDFFF)}]")


class _Missing:
    """JavaScript's ``undefined``: the value of a key that is not there."""

    __slots__ = ()

    def __repr__(self) -> str:
        return "MISSING"

    def __bool__(self) -> bool:
        return False

    def __copy__(self) -> _Missing:
        return self

    def __deepcopy__(self, memo: dict) -> _Missing:
        return self


MISSING: Final = _Missing()


class BootstrapImpeachmentError(Exception):
    """A refusal with a stable ``code``. ``INPUT_DISCREPANCY`` also carries ``discrepancy_sources``."""

    def __init__(self, code: str, message: str | None = None):
        super().__init__(code if message is None else message)
        self.code = code
        self.message = code if message is None else message
        self.discrepancy_sources: Any = MISSING


def fail(code: str, message: str | None = None) -> NoReturn:
    raise BootstrapImpeachmentError(code, message)


def require_id(value: Any) -> str:
    if not attributable(value):
        fail("INVALID_IDENTIFIER")
    return value


# --- JavaScript value rules -------------------------------------------------


def _truthy(value: Any) -> bool:
    """JavaScript truthiness: an empty list or dict is true, unlike Python."""
    if value is None or value is MISSING or value is False:
        return False
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return not (value == 0 or (isinstance(value, float) and math.isnan(value)))
    return not (isinstance(value, str) and value == "")


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _same(left: Any, right: Any) -> bool:
    """JavaScript's ``===``: no conversion between kinds; lists and dicts only equal themselves."""
    if _is_number(left) and _is_number(right):
        return left == right
    if isinstance(left, str) and isinstance(right, str):
        return left == right
    return left is right


def _includes(items: list, value: Any) -> bool:
    return any(_same(item, value) for item in items)


def _get(base: Any, key: str) -> Any:
    """Read ``base[key]`` as JavaScript would; a missing key is ``MISSING``."""
    if base is None or base is MISSING:
        raise TypeError(f"cannot read {key!r} of {base!r}")
    if isinstance(base, dict):
        return base.get(key, MISSING)
    if isinstance(base, list):
        if key == "length":
            return len(base)
        if is_index_key(key) and int(key) < len(base):
            return base[int(key)]
    if isinstance(base, str):
        units = base.encode("utf-16-le", "surrogatepass")
        if key == "length":
            return len(units) // 2
        if is_index_key(key) and int(key) < len(units) // 2:
            return units[2 * int(key) : 2 * int(key) + 2].decode("utf-16-le", "surrogatepass")
    return MISSING


def _opt(base: Any, key: str) -> Any:
    """``base?.[key]``: ``MISSING`` when the base is ``None`` or missing."""
    return MISSING if base is None or base is MISSING else _get(base, key)


def _is_bool(value: Any) -> bool:
    return isinstance(value, bool)


def _is_list(value: Any) -> bool:
    return isinstance(value, list)


def _positive_integer(value: Any) -> bool:
    return is_safe_integer(value) and value > 0


# --- canonical text and hashes ----------------------------------------------


def canonical(value: Any) -> str:
    """The one JSON text for a value: keys sorted, no spaces. Hashes are taken over it."""

    def text(item: str) -> str:
        if _SPLIT_PAIR.search(item):
            fail("INVALID_JSON")
        return javascript_string(item)

    def encode(item: Any, ancestors: tuple[int, ...]) -> str:
        if item is None:
            return "null"
        if item is True:
            return "true"
        if item is False:
            return "false"
        if isinstance(item, str):
            return text(item)
        if isinstance(item, int):
            if not is_safe_integer(item):
                fail("INVALID_JSON")
            return int.__repr__(item)
        if isinstance(item, float):
            if not math.isfinite(item):
                fail("INVALID_JSON")
            return javascript_number(float(item))
        if not isinstance(item, (dict, list)) or id(item) in ancestors or len(ancestors) >= MAX_DEPTH:
            fail("INVALID_JSON")
        inside = (*ancestors, id(item))
        if isinstance(item, list):
            return "[" + ",".join(encode(child, inside) for child in item) + "]"
        if not all(isinstance(key, str) for key in item):
            fail("INVALID_JSON")
        keys = sorted(item, key=utf16_sort_key)
        return "{" + ",".join(f"{text(key)}:{encode(item[key], inside)}" for key in keys) + "}"

    return encode(value, ())


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def seed_commitment(seed: Any) -> str:
    require_id(seed)
    return digest([ALGORITHM_VERSION, seed])


# --- panel sizes and thresholds ---------------------------------------------


def _integer(value: Any, minimum: int = 0) -> None:
    if not is_safe_integer(value) or value < minimum:
        fail("INVALID_NUMBER")


def bootstrap_panel_sizes(capacity: Any) -> dict:
    _integer(capacity)
    accusation = min(5, max(2, capacity // 3))
    return {"accusation": accusation, "trial": min(12, max(0, capacity - accusation))}


def accusation_threshold(size: Any) -> int:
    _integer(size, 2)
    if size > 5:
        fail("INVALID_BOOTSTRAP_SIZE")
    if size == 2:
        return 2
    return -(-2 * size // 3) if size <= 4 else 3


def trial_threshold(size: Any) -> int:
    _integer(size, 6)
    if size > 12:
        fail("INVALID_BOOTSTRAP_SIZE")
    return -(-3 * size // 4) if size <= 8 else -(-2 * size // 3)


# --- source attribution -----------------------------------------------------


def source_reference(authority: Any, source: Any) -> dict:
    """Never copy a malformed ID or source payload into the public composition journal."""
    snapshot_id = _opt(source, "snapshotId")
    if attributable(snapshot_id):
        return {"authority": authority, "snapshotId": snapshot_id}
    status = "MISSING" if snapshot_id is MISSING else "INVALID"
    return {"authority": authority, "snapshotId": None, "snapshotIdStatus": status}


def input_discrepancy(reason: str, references: Any) -> NoReturn:
    error = BootstrapImpeachmentError("INPUT_DISCREPANCY", reason)
    error.discrepancy_sources = references
    raise error


def _safe_reference(reference: Any) -> bool:
    if not _truthy(reference) or not attributable(_get(reference, "authority")):
        return False
    snapshot_id = _get(reference, "snapshotId")
    if attributable(snapshot_id):
        return True
    return snapshot_id is None and _includes(["MISSING", "INVALID"], _get(reference, "snapshotIdStatus"))


def source_data(authority: Any, source: Any, read: Callable[[], Any]) -> Any:
    """Run ``read``; any failure becomes a discrepancy attributed to ``authority``."""
    try:
        return read()
    except Exception as error:  # noqa: BLE001 - JavaScript's bare catch: every failure is a defective source
        # Preserve narrower attribution from a composed adapter, but retain only reference fields.
        references = getattr(error, "discrepancy_sources", MISSING)
        safe = _is_list(references) and len(references) > 0 and all(_safe_reference(r) for r in references)
        message = getattr(error, "message", MISSING)
        named = (
            getattr(error, "code", MISSING) == "INPUT_DISCREPANCY"
            and isinstance(message, str)
            and _REASON_CODE.fullmatch(message) is not None
        )
        reason = message if named else "MALFORMED_SOURCE_SNAPSHOT"
        if not safe:
            input_discrepancy(reason, [source_reference(authority, source)])
        kept = [
            {
                "authority": r["authority"],
                "snapshotId": None,
                "snapshotIdStatus": r["snapshotIdStatus"],
            }
            if r["snapshotId"] is None
            else {"authority": r["authority"], "snapshotId": r["snapshotId"]}
            for r in references
        ]
        input_discrepancy(reason, kept)


def _entries(value: dict) -> list[tuple[Any, Any]]:
    """A dict's entries in JavaScript's order: index-like keys first, by number, then as added."""
    text_keys = [key for key in value if isinstance(key, str)]
    indexes = sorted((key for key in text_keys if is_index_key(key)), key=int)
    rest = [key for key in value if not (isinstance(key, str) and is_index_key(key))]
    return [(key, value[key]) for key in (*indexes, *rest)]


def copy_source(authority: Any, raw: Any = MISSING) -> Any:
    """Check one source snapshot is plain data and return a private copy of it."""

    def read() -> Any:
        contributors = _opt(raw, "authoritySources")
        if contributors is not MISSING and contributors is not None:
            if not isinstance(contributors, dict):
                input_discrepancy("INVALID_AUTHORITY_SOURCES", [source_reference(authority, raw)])
            for name, own in _entries(contributors):
                if not attributable(name):
                    input_discrepancy("INVALID_AUTHORITY_NAME", [source_reference(authority, raw)])
                source_data(name, own, lambda own=own: canonical(own))
        if raw is not MISSING:
            canonical(raw)
        return copy.deepcopy(raw)

    return source_data(authority, raw, read)


Check = Callable[..., None]


def _checks_for(snapshot: Any, additional: dict) -> Check:
    def check(condition: Any, reason: str, *authorities: str) -> None:
        if not _truthy(condition):
            names = authorities if authorities else SOURCE_NAMES
            input_discrepancy(
                reason,
                [
                    source_reference(
                        name,
                        additional[name] if name in additional else _opt(snapshot, name),
                    )
                    for name in names
                ],
            )

    return check


def _reason_code(value: Any) -> bool:
    return isinstance(value, str) and _REASON_CODE.fullmatch(value) is not None


def _code_list(codes: Any, check: Check) -> frozenset:
    """Reason codes from an authority must be listed by that authority in the same snapshot; Concord does
    not hard-code them. A missing or malformed list is a defective source, not an empty one."""
    check(
        _is_list(codes) and all(_reason_code(code) for code in codes) and len(set(codes)) == len(codes),
        "INVALID_REASON_CODE_LIST",
    )
    check(not any(code in _CONCORD_CODES for code in codes), "REASON_CODE_COLLISION")
    return frozenset(codes)


def _unique(rows: Any, key: str, check: Check) -> dict:
    check(_is_list(rows), "MISSING_ROWS")
    found: dict = {}
    for row in rows:
        check(_truthy(row) and attributable(_get(row, key)), "INVALID_IDENTITY_ROW")
        name = _get(row, key)
        if name in found:
            check(canonical(found[name]) == canonical(row), "CONTRADICTORY_DUPLICATE")
        found[name] = row
    return found


def _by_identity(people: dict) -> list:
    return sorted(people.values(), key=lambda person: utf16_sort_key(person["identityId"]))


def _validate_snapshot(
    snapshot: Any,
    case_id: str,
    accusation_participants: Any,
    accusation_panel_source_event_id: Any,
    case_snapshot: Any,
) -> tuple[dict, dict, dict, dict, dict, frozenset]:
    check = _checks_for(snapshot, {"caseJournal": case_snapshot})
    for source in SOURCE_NAMES:
        s = _opt(snapshot, source)
        check(
            _truthy(s) and attributable(_get(s, "snapshotId")),
            "MISSING_SNAPSHOT",
            source,
        )
        check(
            is_safe_integer(_get(s, "version")) and _get(s, "version") >= 0,
            "INVALID_SOURCE_VERSION",
            source,
        )
        copy_source(source, s)
    source_data("compositionCapture", snapshot, lambda: canonical(snapshot))
    population, office, eligibility = (
        snapshot["population"],
        snapshot["office"],
        snapshot["eligibility"],
    )
    conflicts, participation, rules = (
        snapshot["conflicts"],
        snapshot["participation"],
        snapshot["rules"],
    )
    assignment = snapshot["assignmentValidation"]
    check(
        _same(_get(eligibility, "populationVersion"), _get(population, "version")),
        "POPULATION_ELIGIBILITY_VERSION_MISMATCH",
        "population",
        "eligibility",
    )
    check(
        attributable(_get(eligibility, "rulesetVersion")),
        "MISSING_RULESET",
        "eligibility",
    )
    for name in ("conflicts", "participation"):
        check(_same(_get(snapshot[name], "caseId"), case_id), "WRONG_CASE", name)

    def eligibility_check(condition: Any, reason: str) -> None:
        check(condition, reason, "eligibility")

    def assignment_check(condition: Any, reason: str) -> None:
        check(condition, reason, "assignmentValidation")

    eligibility_codes = _code_list(_get(eligibility, "validReasonCodes"), eligibility_check)
    replacement_codes = _code_list(_get(assignment, "validReasonCodes"), assignment_check)
    people = _unique(
        _get(population, "identities"),
        "identityId",
        lambda c, r: check(c, r, "population"),
    )
    offices = _unique(_get(office, "offices"), "officeId", lambda c, r: check(c, r, "office"))
    roles = _unique(_get(eligibility, "roleEligibility"), "identityId", eligibility_check)
    for p in _by_identity(people):
        facts = [_get(p, name) for name in ("alive", "citizen", "willing", "jailed", "disenfranchised")]
        check(all(_is_bool(fact) for fact in facts), "INCOMPLETE_POPULATION", "population")
        division = _get(p, "divisionId")
        check(division is None or attributable(division), "INVALID_DIVISION", "population")
        role = roles.get(p["identityId"], MISSING)
        eligibility_check(
            _truthy(role)
            and _is_bool(_get(role, "accusation"))
            and _is_bool(_get(role, "trial"))
            and _is_list(_get(role, "reasonCodes")),
            "MISSING_ROLE_ELIGIBILITY",
        )
        # Reason codes are frozen into panel records; anything but a plain code is defective eligibility metadata.
        codes = role["reasonCodes"]
        eligibility_check(
            all(isinstance(code, str) and code in eligibility_codes for code in codes)
            and len(set(codes)) == len(codes),
            "INVALID_ELIGIBILITY_REASON",
        )
    for identity_id in roles:
        eligibility_check(identity_id in people, "UNKNOWN_ELIGIBILITY_IDENTITY")
    for o in offices.values():
        institution = _get(o, "institution")
        flags = [_get(o, name) for name in ("serving", "permanentSeat", "recused")]
        check(
            isinstance(institution, str) and institution in _INSTITUTIONS and all(_is_bool(flag) for flag in flags),
            "INVALID_OFFICE",
            "office",
        )
        holder = _get(o, "holderIdentityId")
        check(attributable(holder) and holder in people, "UNKNOWN_OFFICE_HOLDER", "office")
    for key in ("knownInvestigators", "independentlyDisqualified"):
        listed = _get(conflicts, key)
        check(
            _is_list(listed) and all(attributable(x) and x in people for x in listed),
            "INVALID_CONFLICTS",
            "conflicts",
        )
    source_event_ids = _get(conflicts, "sourceEventIds")
    check(
        _is_list(source_event_ids) and len(source_event_ids) > 0 and all(attributable(x) for x in source_event_ids),
        "MISSING_CONFLICT_PROVENANCE",
        "conflicts",
    )
    events = _get(participation, "events")
    check(_is_list(events), "MISSING_PARTICIPATION_LEDGER", "participation")
    participants = [] if accusation_participants is None else accusation_participants
    source_data("caseJournal", case_snapshot, lambda: canonical(participants))
    check(
        _is_list(participants) and all(attributable(x) for x in participants),
        "INVALID_PARTICIPATION",
        "caseJournal",
    )
    # identityId -> source event: the ledger's own event (smallest when several), else the case's frozen
    # accusation panel event.
    historical = dict.fromkeys(participants, accusation_panel_source_event_id)
    historical_authorities = dict.fromkeys(historical, "caseJournal")
    ledger: dict = {}
    for e in events:
        check(
            _truthy(e)
            and attributable(_get(e, "identityId"))
            and _get(e, "identityId") in people
            and attributable(_get(e, "sourceEventId"))
            and _includes(["ACCUSATION", "TRIAL"], _get(e, "stage"))
            and _includes(["SERVED", "DELIBERATED", "BALLOT"], _get(e, "eventType")),
            "INVALID_PARTICIPATION",
            "participation",
        )
        if e["stage"] == "ACCUSATION":
            earlier = ledger.get(e["identityId"])
            if earlier is None or utf16_sort_key(earlier) > utf16_sort_key(e["sourceEventId"]):
                ledger[e["identityId"]] = e["sourceEventId"]
    for identity_id, source_event_id in ledger.items():
        historical[identity_id] = source_event_id
        historical_authorities[identity_id] = "participation"
    for institution in ("HOUSE", "SENATE"):
        r = _get(rules, institution)
        check(
            _truthy(r)
            and all(_positive_integer(_get(r, name)) for name in ("quorum", "threshold", "denominator"))
            and r["quorum"] <= r["denominator"]
            and r["threshold"] <= r["denominator"],
            "INVALID_ORDINARY_RULES",
            "rules",
        )
    return people, offices, roles, historical, historical_authorities, replacement_codes


def _is_awaitable(value: Any) -> bool:
    if not inspect.isawaitable(value):
        return False
    close = getattr(value, "close", None)
    if callable(close):
        close()
    return True


def plan_bootstrap_stage(
    *,
    snapshot: Any = None,
    case_id: Any = None,
    accused_id: Any = None,
    stage: Any = None,
    seed: Any = None,
    accusation_participants: Any = None,
    accused_source_event_id: Any = None,
    accusation_panel_source_event_id: Any = None,
    case_snapshot: Any = None,
    validate_assignment: Any = None,
) -> dict:
    """Plan one stage. The provisional trial capacity is never an assigned roster."""
    require_id(case_id)
    require_id(accused_id)
    require_id(seed)
    if not (isinstance(stage, str) and stage in ("ACCUSATION", "TRIAL")):
        fail("INVALID_STAGE")
    if not callable(validate_assignment):
        fail("ASSIGNMENT_VALIDATOR_REQUIRED")
    exclusions: list = []
    draw_audit: list = []
    check = _checks_for(snapshot, {"caseJournal": case_snapshot})
    try:
        return _plan(
            snapshot=snapshot,
            case_id=case_id,
            accused_id=accused_id,
            stage=stage,
            seed=seed,
            accusation_participants=accusation_participants,
            accused_source_event_id=accused_source_event_id,
            accusation_panel_source_event_id=accusation_panel_source_event_id,
            case_snapshot=case_snapshot,
            validate_assignment=validate_assignment,
            exclusions=exclusions,
            draw_audit=draw_audit,
            check=check,
        )
    except BootstrapImpeachmentError as error:
        if error.code != "INPUT_DISCREPANCY":
            raise
        return {
            "status": f"{stage}_INPUT_DISCREPANCY_REVIEW",
            "reason": error.message,
            "discrepancySources": error.discrepancy_sources,
            "roster": [],
            "exclusions": exclusions,
            "drawAudit": draw_audit,
        }


def _plan(
    *,
    snapshot: Any,
    case_id: str,
    accused_id: str,
    stage: str,
    seed: str,
    accusation_participants: Any,
    accused_source_event_id: Any,
    accusation_panel_source_event_id: Any,
    case_snapshot: Any,
    validate_assignment: Callable[[str, str], Any],
    exclusions: list,
    draw_audit: list,
    check: Check,
) -> dict:
    people, offices, roles, historical, historical_authorities, replacement_codes = _validate_snapshot(
        snapshot,
        case_id,
        accusation_participants,
        accusation_panel_source_event_id,
        case_snapshot,
    )
    check(accused_id in people, "UNKNOWN_ACCUSED", "population", "caseJournal")
    accusation = stage == "ACCUSATION"
    institution = "HOUSE" if accusation else "SENATE"
    conflicts = snapshot["conflicts"]
    snapshot_ids = [snapshot[name]["snapshotId"] for name in SOURCE_NAMES]
    candidates: list = []
    trial_ids: list = []  # unique, in the order found
    for p in _by_identity(people):
        identity_id = p["identityId"]
        held = sorted(
            (o for o in offices.values() if o["holderIdentityId"] == identity_id and o["serving"]),
            key=lambda o: utf16_sort_key(o["officeId"]),
        )
        judge = any(o["institution"] in _JUDICIARY for o in held)
        if "servingJudge" in p:
            check(
                p["servingJudge"] is judge,
                "JUDICIAL_SOURCE_CONFLICT",
                "population",
                "office",
            )
        reasons: list = []
        reason_sources: list = []

        # One attributable source event per recorded reason; a missing one is a discrepancy, never invented.
        def exclude(
            reason_code: str,
            source_event_id: Any,
            missing: str,
            authority: str,
            reasons: list = reasons,
            reason_sources: list = reason_sources,
        ) -> None:
            check(attributable(source_event_id), missing, authority)
            reasons.append(reason_code)
            reason_sources.append({"reasonCode": reason_code, "sourceEventId": source_event_id})

        own_events = _get(p, "sourceEventIds")
        if identity_id == accused_id:
            exclude(
                "ACCUSED",
                accused_source_event_id,
                "MISSING_CASE_PROVENANCE",
                "caseJournal",
            )
        if judge:
            bench = next(o for o in held if o["institution"] in _JUDICIARY)
            exclude(
                "SERVING_JUDICIARY",
                _opt(_get(bench, "sourceEventIds"), "serving"),
                "MISSING_OFFICE_PROVENANCE",
                "office",
            )
        if not p["alive"]:
            exclude(
                "NOT_LIVING",
                _opt(own_events, "alive"),
                "MISSING_POPULATION_PROVENANCE",
                "population",
            )
        if not p["willing"]:
            exclude(
                "UNWILLING",
                _opt(own_events, "willing"),
                "MISSING_POPULATION_PROVENANCE",
                "population",
            )
        if p["jailed"]:
            exclude(
                "JAILED",
                _opt(own_events, "jailed"),
                "MISSING_POPULATION_PROVENANCE",
                "population",
            )
        if p["disenfranchised"]:
            exclude(
                "DISENFRANCHISED",
                _opt(own_events, "disenfranchised"),
                "MISSING_POPULATION_PROVENANCE",
                "population",
            )
        if any(o["recused"] for o in held):
            recused = next(o for o in held if o["recused"])
            exclude(
                "RECUSED",
                _opt(_get(recused, "sourceEventIds"), "recused"),
                "MISSING_OFFICE_PROVENANCE",
                "office",
            )
        r = roles[identity_id]
        acc_permanent = any(o["institution"] == "HOUSE" and o["permanentSeat"] and not o["recused"] for o in held)
        trial_permanent = any(o["institution"] == "SENATE" and o["permanentSeat"] and not o["recused"] for o in held)
        trial_conflict = (
            identity_id in historical
            or identity_id in conflicts["knownInvestigators"]
            or identity_id in conflicts["independentlyDisqualified"]
        )
        acc_eligible = not reasons and r["accusation"] and (acc_permanent or p["citizen"])
        trial_eligible = not reasons and r["trial"] and not trial_conflict and (trial_permanent or p["citizen"])
        if trial_eligible:
            trial_ids.append(identity_id)
        eligible = acc_eligible if accusation else trial_eligible
        permanent_here = acc_permanent if accusation else trial_permanent
        if not eligible:
            flag = "accusation" if accusation else "trial"
            if not r[flag]:
                exclude(
                    "ROLE_INELIGIBLE",
                    _opt(_get(r, "sourceEventIds"), flag),
                    "MISSING_ELIGIBILITY_PROVENANCE",
                    "eligibility",
                )
                for code in r["reasonCodes"]:
                    exclude(
                        code,
                        _opt(_get(r, "reasonSourceEventIds"), code),
                        "MISSING_ELIGIBILITY_PROVENANCE",
                        "eligibility",
                    )
            if not p["citizen"] and not permanent_here:
                exclude(
                    "NOT_CIVILIAN_OR_MEMBER",
                    _opt(own_events, "citizen"),
                    "MISSING_POPULATION_PROVENANCE",
                    "population",
                )
            if not accusation and trial_conflict:
                conflict_event = _opt(_get(conflicts, "identitySourceEventIds"), identity_id)
                if identity_id in historical:
                    exclude(
                        "ACCUSATION_PARTICIPANT",
                        historical[identity_id],
                        "MISSING_CASE_PROVENANCE",
                        historical_authorities[identity_id],
                    )
                else:
                    listed = isinstance(conflict_event, str) and conflict_event in conflicts["sourceEventIds"]
                    exclude(
                        "KNOWN_TRIAL_CONFLICT",
                        conflict_event if listed else MISSING,
                        "MISSING_CONFLICT_PROVENANCE",
                        "conflicts",
                    )
            exclusions.append(
                {
                    "identityId": identity_id,
                    "reasonCodes": reasons,
                    "reasonSources": reason_sources,
                    "sourceIds": list(snapshot_ids),
                }
            )
        if eligible:
            candidates.append(
                {
                    "identityId": identity_id,
                    "divisionId": p["divisionId"],
                    "permanent": permanent_here,
                }
            )

    permanent = [c for c in candidates if c["permanent"]]
    ordinary = snapshot["rules"][institution]
    check(
        len(permanent) <= ordinary["denominator"],
        "OFFICE_SEAT_OVERFLOW",
        "office",
        "rules",
    )
    mature = len(permanent) >= ordinary["quorum"] and len(permanent) >= ordinary["threshold"]
    mode = f"{institution}_{'MATURE' if mature else 'BOOTSTRAP'}"
    if accusation:
        capacity = len({c["identityId"] for c in candidates} | set(trial_ids))
    else:
        capacity = len(historical) + len(candidates)
    if mature:
        size = len(permanent)
        threshold = ordinary["threshold"]
    elif accusation:
        size = bootstrap_panel_sizes(capacity)["accusation"]
        threshold = accusation_threshold(size)
    else:
        size = min(12, len(candidates))
        threshold = trial_threshold(size) if size >= 6 else None
    common = {
        "mode": mode,
        "targetSize": size,
        "affirmativeThreshold": threshold,
        "denominator": ordinary["denominator"] if mature else size,
        "capacity": capacity,
        "snapshotIds": list(snapshot_ids),
        "sourceVersions": {name: snapshot[name]["version"] for name in SOURCE_NAMES},
        "rulesetVersion": snapshot["eligibility"]["rulesetVersion"],
        "reasonCodeSnapshotId": snapshot["assignmentValidation"]["snapshotId"],
        "revealedSeed": seed,
        "seedCommitment": seed_commitment(seed),
        "algorithmVersion": ALGORITHM_VERSION,
        "exclusions": exclusions,
        "drawAudit": draw_audit,
    }

    def waiting(reason: str) -> dict:
        return {
            **common,
            "status": IMPEACHMENT_STAGE["WAITING"],
            "reason": reason,
            "roster": [],
            "alternates": [],
        }

    if not mature:
        if accusation:
            short = len(trial_ids) < 6 or capacity - size < 6 or len(candidates) < size
        else:
            short = size < 6
        if short:
            return waiting("INSUFFICIENT_DISJOINT_POOL")
    selected: list = []
    alternates: list = []
    tiers = [permanent] if mature else [permanent, [c for c in candidates if not c["permanent"]]]
    draw_index = 0
    for tier in tiers:
        remaining = list(tier)
        counts: dict = {}
        drawn: dict = {}
        # Only recorded divisions contribute to balance; null candidates stay in the tier.
        for c in tier:
            if c["divisionId"] is not None:
                counts[c["divisionId"]] = counts.get(c["divisionId"], 0) + 1
        accepted = 0
        while remaining:
            ranked = {}
            for c in remaining:
                deviation = 0
                for division, n in counts.items():
                    after = drawn.get(division, 0) + (1 if c["divisionId"] == division else 0)
                    deviation += abs(after * len(tier) - n * (accepted + 1))
                draw_hash = digest(
                    [
                        seed,
                        case_id,
                        stage,
                        c["identityId"],
                        draw_index,
                        ALGORITHM_VERSION,
                    ]
                )
                ranked[c["identityId"]] = (
                    deviation,
                    draw_hash,
                    utf16_sort_key(c["identityId"]),
                )
            candidate = min(remaining, key=lambda c, ranked=ranked: ranked[c["identityId"]])
            deviation, draw_hash, _ = ranked[candidate["identityId"]]
            remaining.remove(candidate)
            record = {
                "identityId": candidate["identityId"],
                "tier": "PERMANENT" if candidate["permanent"] else "CIVILIAN",
                "drawIndex": draw_index,
                "hash": draw_hash,
                "deviation": deviation,
            }
            draw_index += 1
            if len(selected) == size:
                alternates.append(candidate["identityId"])
                continue
            if not mature and accusation:
                used = {*selected, candidate["identityId"]}
                if sum(1 for identity_id in trial_ids if identity_id not in used) < 6:
                    draw_audit.append({**record, "result": "RESERVED_TRIAL_CAPACITY"})
                    continue

            def validate(identity_id: str = candidate["identityId"]) -> Any:
                result = validate_assignment(identity_id, stage)
                if _is_awaitable(result):
                    return MISSING
                if _truthy(result) and not _truthy(_get(result, "then")):
                    canonical(result)
                return result

            validation = source_data("assignmentValidation", _opt(snapshot, "assignmentValidation"), validate)
            check(
                _truthy(validation)
                and not _truthy(_get(validation, "then"))
                and _is_bool(_get(validation, "valid"))
                and attributable(_get(validation, "sourceEventId")),
                "INVALID_ASSIGNMENT_VALIDATION",
                "assignmentValidation",
            )
            if not validation["valid"]:
                reason_code = _get(validation, "reasonCode")
                check(
                    isinstance(reason_code, str) and reason_code in replacement_codes,
                    "MISSING_REPLACEMENT_REASON",
                    "assignmentValidation",
                )
                draw_audit.append(
                    {
                        **record,
                        "result": "REJECTED",
                        "reasonCode": reason_code,
                        "sourceEventId": validation["sourceEventId"],
                    }
                )
                continue
            selected.append(candidate["identityId"])
            accepted += 1
            if candidate["divisionId"] is not None:
                drawn[candidate["divisionId"]] = drawn.get(candidate["divisionId"], 0) + 1
            draw_audit.append(
                {
                    **record,
                    "result": "ASSIGNED",
                    "sourceEventId": validation["sourceEventId"],
                }
            )
    if len(selected) != size:
        return waiting("DRAW_EXHAUSTED")
    return {
        **common,
        "status": f"{stage}_EMPANELED",
        "roster": selected,
        "alternates": alternates,
    }
