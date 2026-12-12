"""Who may cast a new ballot, ported from ``src/governance/eligibility.js``.

The registry is an append-only event log. A batch of commands is applied to a
copy of the state and committed only if every command succeeds.

Records (commands, events, states, decisions) are plain dicts and keep the
JavaScript field names, such as ``identityId`` and ``effectiveAt``, because
those names are the stored and audited form.

Deliberate differences from the JavaScript version:

* Times are accepted only as a timezone-aware ``datetime`` or as text in the
  exact form ``YYYY-MM-DDTHH:MM:SS.mmmZ`` (ASCII digits, a real date, year 0001
  to 9999). JavaScript's ``new Date(value)`` also accepted numbers, loosely
  formatted text and the year 0000.
* An impossible date such as ``2025-02-30`` or ``24:00`` is refused as
  ``INVALID_TIME``. JavaScript rolled it over to the next valid moment.
* ``None`` for an optional argument means "not given". JavaScript treated an
  explicit ``null`` time as 1970-01-01 and an explicit ``null`` expected
  version as a conflict. ``closes_at`` of ``None`` (or left out) is
  ``INVALID_TIME``.
* Whole numbers must be ``int``; ``2.0`` and ``True`` are refused.
* An identifier holding half of a surrogate pair is refused as
  ``INVALID_IDENTIFIER``; JavaScript accepted it.
* ``EligibilityEventType`` is read by key (``EligibilityEventType["DEATH_RECORDED"]``).
  Results are ordinary dicts, not frozen objects; changing one does not touch
  the registry. A bad ``version`` raises ``ValueError`` where JavaScript raised
  ``RangeError``.
* In an event's ``authentication`` evidence, JavaScript lists integer-like keys
  first; Python keeps insertion order (equal values, and the journal text is
  sorted either way). Nesting beyond about 490 levels raises
  ``RecursionError`` before anything is committed; JavaScript allowed deeper.
* Error wording is not part of the contract; error codes are. As in
  JavaScript, a refusal whose message cannot be written (an object with a
  ``toString`` key as the type or expected version) raises ``TypeError``.
"""

from __future__ import annotations

import copy
import re
from collections.abc import Callable
from datetime import UTC, datetime
from types import MappingProxyType
from typing import Any

from concord.javascript import to_string
from concord.validation import (
    attributable,
    dense_array,
    is_safe_integer,
    utf16_sort_key,
)

EligibilityEventType = MappingProxyType(
    {
        name: name
        for name in (
            "IDENTITY_REGISTERED",
            "ALLEGATION_RECORDED",
            "FORMAL_PROCEEDING_OPENED",
            "FORMAL_PROCEEDING_CLOSED",
            "C4_CREATION_EVENT_OPEN",
            "C4_RESTRICTION_CLOSED",
            "DEATH_RECORDED",
            "CAPITAL_TERMINATION_RECORDED",
            "FELONY_CONVICTION_ENTERED",
        )
    }
)

_PROCEEDING_TYPES = frozenset({"FORMAL_PROCEEDING_OPENED", "FORMAL_PROCEEDING_CLOSED", "C4_RESTRICTION_CLOSED"})
_TIME_TEXT = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z", re.ASCII)


class EligibilityTransitionError(Exception):
    """A refused command. ``code`` is the stable, machine-readable reason."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


def _utc_now() -> datetime:
    return datetime.now(UTC)


class EligibilityRegistry:
    """Append-only, version-checked authority for franchise state."""

    def __init__(self, *, clock: Callable[[], Any] = _utc_now):
        self._events: list[dict] = []
        self._states: dict[str, dict] = {}
        self._clock = clock

    @property
    def version(self) -> int:
        return len(self._events)

    def apply(self, command: Any, *, expected_version: int | None = None) -> dict:
        return self.apply_batch([command], expected_version=expected_version)[0]

    def apply_batch(self, commands: Any, *, expected_version: int | None = None) -> list[dict]:
        if expected_version is None:
            expected_version = self.version
        if not is_safe_integer(expected_version) or expected_version != self.version:
            raise EligibilityTransitionError(
                "VERSION_CONFLICT",
                f"Expected version {to_string(expected_version)}; current version is {self.version}",
            )
        if not dense_array(commands) or not commands:
            raise EligibilityTransitionError("EMPTY_BATCH", "At least one transition is required")

        states = _clone_states(self._states)
        events: list[dict] = []
        last_time = self._events[-1]["effectiveAt"] if self._events else None
        for command in commands:
            given = command.get("effectiveAt") if isinstance(command, dict) else None
            effective_at = _timestamp(self._clock() if given is None else given, "effectiveAt")
            if last_time and effective_at < last_time:
                raise EligibilityTransitionError(
                    "NON_MONOTONIC_TIME",
                    "Transitions must not predate committed or earlier batch transitions",
                )
            for event in _reduce_command(states, command):
                events.append(
                    {
                        **event,
                        "version": self.version + len(events) + 1,
                        "effectiveAt": effective_at,
                        "recordedAt": _timestamp(self._clock(), "recordedAt"),
                    }
                )
            last_time = effective_at

        returned = copy.deepcopy(events)  # copy before committing: a failure here must leave nothing recorded
        self._states = states
        self._events.extend(events)
        return returned

    def audit_log(self, *, after_version: int = 0) -> list[dict]:
        if not is_safe_integer(after_version) or after_version < 0:
            raise TypeError("after_version must be a non-negative safe integer")
        return copy.deepcopy([event for event in self._events if event["version"] > after_version])

    def state_at(self, identity_id: Any, *, version: int | None = None, at: Any = None) -> dict | None:
        _require_id(identity_id, "identityId")
        if version is None:
            version = self.version
        if not is_safe_integer(version) or version < 0 or version > self.version:
            raise ValueError("version is outside the audit log")
        cutoff = None if at is None else _timestamp(at, "at")
        states: dict[str, dict] = {}
        for event in self._events:
            if event["version"] > version or (cutoff and event["effectiveAt"] > cutoff):
                continue
            _replay_event(states, event)
        state = states.get(identity_id)
        return _public_state(state, version, cutoff) if state else None

    def can_cast_new_ballot(self, identity_id: Any, *, at: Any = None) -> dict:
        moment = self._clock() if at is None else at  # read first, as JavaScript's default argument is
        _require_id(identity_id, "identityId")
        return _decision(self.state_at(identity_id, at=_timestamp(moment, "at")))

    def election_status(
        self, identity_id: Any, *, closes_at: Any = None, accepted_ballot_at: Any = None, at: Any = None
    ) -> dict:
        moment = self._clock() if at is None else at  # read first, as JavaScript's default argument is
        close = _timestamp(closes_at, "closesAt")
        observed = _timestamp(moment, "at")
        accepted = None if accepted_ballot_at is None else _timestamp(accepted_ballot_at, "acceptedBallotAt")
        if accepted and accepted > close:
            raise EligibilityTransitionError("BALLOT_AFTER_CLOSE", "An accepted ballot cannot postdate election close")
        if accepted:
            return {"status": "ACCEPTED", "retained": True, "acceptedBallotAt": accepted}
        if observed > close:
            return {"status": "CLOSED", "retained": False, **_decision(self.state_at(identity_id, at=close))}
        return {"status": "OPEN", "retained": False, **_decision(self.state_at(identity_id, at=observed))}


def _reduce_command(states: dict[str, dict], command: Any) -> list[dict]:
    if isinstance(command, list):
        # JavaScript lets an array through here and refuses it for its missing identityId.
        raise EligibilityTransitionError("INVALID_IDENTIFIER", "identityId must be a plain identifier")
    if not isinstance(command, dict):
        raise EligibilityTransitionError("INVALID_COMMAND", "Transition must be an object")
    kind = command.get("type")
    if kind == "C4_CREATION_EVENT_OPEN":
        proceeding_id = _require_id(command.get("proceedingId"), "proceedingId")
        authentication = command.get("authentication")
        if not isinstance(authentication, dict) or not attributable(authentication.get("authorityId")):
            raise EligibilityTransitionError(
                "UNAUTHENTICATED_C4", "C4 creation requires authenticated authority evidence"
            )
        affected = command.get("affectedIdentityIds")
        if not dense_array(affected) or not affected:
            raise EligibilityTransitionError("EMPTY_AFFECTED_LIST", "C4 creation requires an affected-identity list")
        ids = [_require_id(value, "affectedIdentityId") for value in affected]
        if len(set(ids)) != len(ids):
            raise EligibilityTransitionError("DUPLICATE_AFFECTED_IDENTITY", "C4 affected identities must be unique")
        for identity_id in ids:
            state = _existing_state(states, identity_id)
            _assert_living(state)
            if proceeding_id in state["c4"]:
                raise EligibilityTransitionError(
                    "REPEATED_TRANSITION",
                    f"C4 restriction {proceeding_id} is already open for {identity_id}",
                )
            state["c4"].add(proceeding_id)
        return [
            {
                "type": kind,
                "affectedIdentityIds": ids,
                "proceedingId": proceeding_id,
                "authentication": copy.deepcopy(authentication),
            }
        ]

    identity_id = _require_id(command.get("identityId"), "identityId")
    if kind == "IDENTITY_REGISTERED":
        if identity_id in states:
            raise EligibilityTransitionError("REPEATED_TRANSITION", f"{identity_id} is already registered")
        states[identity_id] = _initial_state(identity_id)
        return [{"type": kind, "identityId": identity_id}]

    state = _existing_state(states, identity_id)
    proceeding_id = (
        _require_id(command.get("proceedingId"), "proceedingId")
        if isinstance(kind, str) and kind in _PROCEEDING_TYPES
        else None
    )
    if kind == "ALLEGATION_RECORDED":
        state["allegations"] += 1
        return [
            {
                "type": kind,
                "identityId": identity_id,
                "allegationId": _require_id(command.get("allegationId"), "allegationId"),
            }
        ]
    if kind == "FORMAL_PROCEEDING_OPENED":
        _assert_living(state)
        if proceeding_id in state["formal"]:
            raise EligibilityTransitionError("REPEATED_TRANSITION", "Formal proceeding is already open")
        state["formal"].add(proceeding_id)
        return [{"type": kind, "identityId": identity_id, "proceedingId": proceeding_id}]
    if kind == "FORMAL_PROCEEDING_CLOSED":
        if proceeding_id not in state["formal"]:
            raise EligibilityTransitionError("INVALID_TRANSITION", "Formal proceeding is not open")
        state["formal"].remove(proceeding_id)
        return [{"type": kind, "identityId": identity_id, "proceedingId": proceeding_id}]
    if kind == "C4_RESTRICTION_CLOSED":
        if proceeding_id not in state["c4"]:
            raise EligibilityTransitionError("INVALID_TRANSITION", "C4 restriction is not open")
        state["c4"].remove(proceeding_id)
        return [{"type": kind, "identityId": identity_id, "proceedingId": proceeding_id}]
    if kind in ("DEATH_RECORDED", "CAPITAL_TERMINATION_RECORDED"):
        _assert_living(state)
        _apply_terminal(state, kind)
        return [{"type": kind, "identityId": identity_id}]
    if kind == "FELONY_CONVICTION_ENTERED":
        _assert_living(state)
        if state["felonyBar"]:
            raise EligibilityTransitionError("REPEATED_TRANSITION", "Permanent felony franchise bar already exists")
        state["felonyBar"] = True
        return [
            {
                "type": kind,
                "identityId": identity_id,
                "convictionId": _require_id(command.get("convictionId"), "convictionId"),
            }
        ]
    raise EligibilityTransitionError("UNKNOWN_TRANSITION", f"Unknown eligibility transition: {to_string(kind)}")


def _replay_event(states: dict[str, dict], event: dict) -> None:
    kind = event["type"]
    if kind == "IDENTITY_REGISTERED":
        states[event["identityId"]] = _initial_state(event["identityId"])
        return
    if kind == "C4_CREATION_EVENT_OPEN":
        for identity_id in event["affectedIdentityIds"]:
            _existing_state(states, identity_id)["c4"].add(event["proceedingId"])
        return
    state = _existing_state(states, event["identityId"])
    if kind == "ALLEGATION_RECORDED":
        state["allegations"] += 1
    elif kind == "FORMAL_PROCEEDING_OPENED":
        state["formal"].add(event["proceedingId"])
    elif kind == "FORMAL_PROCEEDING_CLOSED":
        state["formal"].discard(event["proceedingId"])
    elif kind == "C4_RESTRICTION_CLOSED":
        state["c4"].discard(event["proceedingId"])
    elif kind == "FELONY_CONVICTION_ENTERED":
        state["felonyBar"] = True
    elif kind in ("DEATH_RECORDED", "CAPITAL_TERMINATION_RECORDED"):
        _apply_terminal(state, kind)


def _apply_terminal(state: dict, kind: str) -> None:
    state["terminal"] = "DECEASED" if kind == "DEATH_RECORDED" else "CAPITAL_TERMINATED"
    state["formal"].clear()
    state["c4"].clear()


def _decision(state: dict | None) -> dict:
    """Decide from an internal state, or pass through a public state's decision."""
    if not state:
        return {"eligible": False, "reason": "NOT_REGISTERED"}
    if isinstance(state.get("eligible"), bool):
        return {"eligible": state["eligible"], "reason": state["reason"]}
    if state["terminal"]:
        return {"eligible": False, "reason": state["terminal"]}
    if state["felonyBar"]:
        return {"eligible": False, "reason": "PERMANENT_FELONY_BAR"}
    if state["formal"]:
        return {"eligible": False, "reason": "FORMAL_PROCEEDING"}
    if state["c4"]:
        return {"eligible": False, "reason": "C4_TEMPORARY_RESTRICTION"}
    return {"eligible": True, "reason": None}


def _public_state(state: dict, version: int, at: str | None) -> dict:
    return {
        "identityId": state["identityId"],
        "version": version,
        "at": at,
        "living": not state["terminal"],
        "terminalStatus": state["terminal"],
        "permanentlyDisenfranchised": state["felonyBar"],
        "openFormalProceedingIds": sorted(state["formal"], key=utf16_sort_key),
        "openC4RestrictionIds": sorted(state["c4"], key=utf16_sort_key),
        "allegationCount": state["allegations"],
        **_decision(state),
    }


def _initial_state(identity_id: str) -> dict:
    return {
        "identityId": identity_id,
        "terminal": None,
        "felonyBar": False,
        "allegations": 0,
        "formal": set(),
        "c4": set(),
    }


def _clone_states(states: dict[str, dict]) -> dict[str, dict]:
    return {
        identity_id: {**state, "formal": set(state["formal"]), "c4": set(state["c4"])}
        for identity_id, state in states.items()
    }


def _existing_state(states: dict[str, dict], identity_id: str) -> dict:
    state = states.get(identity_id)
    if state is None:
        raise EligibilityTransitionError("UNKNOWN_IDENTITY", f"{identity_id} is not registered")
    return state


def _assert_living(state: dict) -> None:
    if state["terminal"]:
        raise EligibilityTransitionError("TERMINAL_IDENTITY", "Death or capital termination is final")


def _require_id(value: Any, field: str) -> str:
    if not attributable(value):
        raise EligibilityTransitionError("INVALID_IDENTIFIER", f"{field} must be a plain identifier")
    return value


def _timestamp(value: Any, field: str) -> str:
    """Return the time as ``YYYY-MM-DDTHH:MM:SS.mmmZ``, which sorts as text."""
    if isinstance(value, datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            raise EligibilityTransitionError("INVALID_TIME", f"{field} must carry a timezone")
        try:
            moment = value.astimezone(UTC)
        except (OverflowError, ValueError):
            raise EligibilityTransitionError("INVALID_TIME", f"{field} must be a valid date") from None
    elif isinstance(value, str) and _TIME_TEXT.fullmatch(value):
        try:
            moment = datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=UTC)
        except ValueError:
            raise EligibilityTransitionError("INVALID_TIME", f"{field} must be a valid date") from None
    else:
        raise EligibilityTransitionError("INVALID_TIME", f"{field} must be a valid date")
    return f"{moment.year:04d}-{moment:%m-%dT%H:%M:%S}.{moment.microsecond // 1000:03d}Z"
