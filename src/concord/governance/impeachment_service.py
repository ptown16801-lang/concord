"""The bootstrap impeachment service, part 1 of 3, ported from
``src/governance/impeachment-service.js``.

A case is one journal stream, ``case:<caseId>``, in the impeachment store.
``replay_impeachment`` rebuilds a case's state from its events.
``BootstrapImpeachmentService.execute`` authenticates a command, then either
reads the case (``READ``) or answers the command inside one store transaction:
a repeated command gets its recorded answer, and every refusal leaves the
journal unchanged.

This part ports ``replayImpeachment`` for every event type, the service's
constructor checks, ``OPEN`` and ``READ``, the checks every other command
passes first (a case that exists, ``CASE_TERMINAL``, and the independent-review
hold), and ``UNKNOWN_COMMAND``. Not yet ported: ``COMMIT_SEED``,
``ENTER_STAGE``, source capture and resolving a source hold (part 2);
``CLOSE_STAGE``, ballot and evidence receipts, ``POST_FREEZE_WAIT`` and
post-freeze review (part 3). Such a command that passes the shared checks
raises ``NotImplementedError`` inside the transaction, so nothing is written;
a repeat of one the JavaScript already answered still gets the recorded
answer. ``createCommandAuthenticator`` is not ported: it needs a signature
library, which the owner has not chosen.

Records keep the JavaScript field names (``caseId``, ``accusedSourceEventId``),
and events are written as the JavaScript writes them, so either language can
replay and extend a journal the other wrote.

Deliberate differences from the JavaScript version:

* ``authenticate`` is an ordinary function returning the principal, and
  ``execute`` is not asynchronous. The principal must be a plain ``dict``;
  anything else, a ``dict`` subclass or an awaitable included, is refused as
  ``UNAUTHORIZED``. JavaScript took any object with an ``id``: a class
  instance could ``READ``, and a write then failed on it as ``INVALID_JSON``.
  Among JSON values only an object can have an ``id``, so this shape rule
  changes no answer for JSON input; the ID itself follows the shared rules
  (see the surrogate note below). The service runs none of an awaitable's
  code: a coroutine that has not started is closed (so Python does not warn
  that it was never awaited), and any other value is left as it is.
* A credential left out reaches ``authenticate`` as ``MISSING`` (JavaScript's
  ``undefined``); an explicit ``None`` is ``null``.
* The adapters are objects with methods named in Python style:
  ``event_store.transact``, ``load`` and ``remember_source``;
  ``sources.capture``, ``validate_assignment`` and
  ``assignment_reason_codes``; ``ballots.close``; ``evidence.assess``;
  ``review.assess``. A ``dict`` of functions is not an adapter. As in
  JavaScript, the constructor does not check for ``load``; without it,
  ``READ`` raises ``AttributeError`` (JavaScript: ``TypeError``).
* The service called with no arguments at all reports
  ``DURABLE_STORE_REQUIRED``; JavaScript raised ``TypeError`` when its options
  object was left out.
* ``replay_impeachment`` takes a ``list``; anything else raises ``TypeError``.
  JavaScript reported ``CASE_NOT_FOUND`` for empty text or an object without
  ``length``, and ``UNKNOWN_EVENT`` for other text (its characters are not
  events).
* A journal event whose ``stage`` converts to the text ``__proto__`` (the text
  itself, or a list holding only it) is kept under that key. In JavaScript the
  assignment can reach the inherited ``__proto__`` setter, which changes the
  hidden prototype of ``panels`` or ``commitments`` instead, so the event need
  not show in the replayed state.
* Key order. JavaScript lists an object's keys that look like array indexes
  (``"1"``, ``"2"``) first, in numeric order, then the rest as added. The
  service's copy of the command, and the copy handed to ``authenticate``, are
  put in that order here, so an authenticator sees the command's keys as
  JavaScript's does. Elsewhere Python's order stays: the credential is handed
  to ``authenticate`` unchanged, as in JavaScript, so its keys are in the
  order the caller built them (``parse_json`` keeps the order of the text);
  ``panels`` and ``commitments`` keep keys in the order events added them; and
  events read from the journal keep the order of the stored text (sorted as
  text). An authenticator that depends on the order of a credential's keys
  can therefore decide differently. Only the order of iteration differs;
  values, hashes and stored text are the same.
* A field the JavaScript would set to ``undefined`` (``caseId`` when the first
  event has none, say) is present with the value ``MISSING``.
* Input is plain JSON data, as everywhere in the Python port (see
  ``bootstrap_impeachment``). A value in the command that is not a ``dict`` or
  ``list`` is copied with ``copy.deepcopy``, so one JavaScript could not copy
  (a function, say) reaches ``authenticate`` here; JavaScript refused it with
  ``DataCloneError`` before authenticating. A ``READ`` is then answered. A
  write is refused as ``INVALID_JSON`` with nothing written, unless the value
  is the command's ``stream`` field, which the service replaces with
  ``case:<caseId>`` before the store hashes the command; that write goes
  ahead.
* An ``int`` beyond 2**53 - 1 in a command or principal that writes is refused
  as ``INVALID_JSON``, and ``replay_impeachment`` compares such ``int`` values
  exactly (two of them can be two accusation participants). JavaScript held
  each as a double, which can round it. Read JSON with
  ``concord.javascript.parse_json`` to get the values JavaScript sees; the
  store reads journals that way, so a stored journal replays as in JavaScript.
* A command that writes goes through ``canonical`` in the store, so a field
  nested more than 62 levels deep is refused as ``INVALID_JSON``; JavaScript
  accepted about 3,000 levels. Copying a command has no depth limit.
* An identifier holding half of a surrogate pair is refused as
  ``INVALID_IDENTIFIER`` (a principal's ID as ``UNAUTHORIZED``), as everywhere
  in the Python port; JavaScript accepted it.
* Error wording is not part of the contract; error codes are.
"""

from __future__ import annotations

import copy
import inspect
import math
import types
from collections.abc import Callable
from typing import Any

from concord.governance.bootstrap_impeachment import (
    MISSING,
    _entries,
    _get,
    _includes,
    _is_number,
    _same,
    _truthy,
    fail,
    require_id,
)
from concord.javascript import to_string
from concord.validation import MAX_SAFE_INTEGER, attributable

_TERMINAL = ("CHARGE_REJECTED", "ACQUITTED", "CONVICTED")
# Commands whose own steps are later parts of the port.
_NOT_YET_PORTED = ("COMMIT_SEED", "ENTER_STAGE", "CLOSE_STAGE", "POST_FREEZE_WAIT", "RESOLVE_REVIEW")


# --- JavaScript value rules used by replay ------------------------------------


def _text(value: Any) -> str:
    """``String(value)`` as a template literal or property key computes it; ``MISSING`` is ``"undefined"``."""
    return "undefined" if value is MISSING else to_string(value)


def _safe_integer(value: Any) -> bool:
    """``Number.isSafeInteger``: a whole number within 2**53 - 1, written as ``1`` or ``1.0``."""
    if isinstance(value, bool) or not _is_number(value):
        return False
    if isinstance(value, float) and not (math.isfinite(value) and value.is_integer()):
        return False
    return abs(value) <= MAX_SAFE_INTEGER


def _nullish(value: Any, default: Any) -> Any:
    """``value ?? default``."""
    return default if value is None or value is MISSING else value


def _spread(value: Any) -> list:
    """``[...value]``: the items of a list, or the characters of a text; anything else is not iterable."""
    if isinstance(value, list):
        return list(value)
    if isinstance(value, str):
        return list(value)
    raise TypeError(f"{value!r} is not iterable")


def _unique(values: list) -> list:
    """``[...new Set(values)]``: first occurrences, numbers by value, lists and dicts by identity.

    A set stores ``-0`` as ``0``, as JavaScript's does.
    """

    def key(value: Any) -> tuple:
        if isinstance(value, bool):
            return ("boolean", value)
        if _is_number(value):
            return ("nan",) if isinstance(value, float) and math.isnan(value) else ("number", value)
        if isinstance(value, str):
            return ("string", value)
        if value is None or value is MISSING:
            return ("null" if value is None else "undefined",)
        return ("object", id(value))

    seen: set = set()
    kept = []
    for value in values:
        marker = key(value)
        if marker not in seen:
            seen.add(marker)
            kept.append(0.0 if isinstance(value, float) and value == 0 else value)
    return kept


# --- replay -------------------------------------------------------------------


def replay_impeachment(events: list) -> dict:
    """The state of one case, rebuilt from its journal events in order."""
    if not isinstance(events, list):
        raise TypeError("events must be a list")
    if not events:
        fail("CASE_NOT_FOUND")
    first = events[0]
    state: dict = {
        "caseId": _get(first, "caseId"),
        "accusedId": _get(first, "accusedId"),
        "status": "REPORTED",
        "stage": "ACCUSATION",
        "panels": {},
        "commitments": {},
        "accusationParticipants": [],
        "version": len(events),
        "decisions": [],
    }

    def cite(key: str, event: Any) -> None:
        # Cite a journal event only when it is stamped; an absent reference makes the planner fail closed.
        version = _get(event, "version")
        if _safe_integer(version):
            state[key] = f"impeachment-event:case:{_text(state['caseId'])}:{_text(version)}"

    if _same(_get(first, "type"), "CASE_OPENED"):
        cite("accusedSourceEventId", first)
    for event in events:
        kind = _get(event, "type")
        if _same(kind, "SEED_COMMITTED"):
            state["commitments"][_text(_get(event, "stage"))] = event
        elif _same(kind, "STAGE_PLANNED"):
            state["lastAttempt"] = event
            status = _get(_get(event, "plan"), "status")
            state["status"] = status
            stage = _get(event, "stage")
            if _same(status, f"{_text(stage)}_INPUT_DISCREPANCY_REVIEW"):
                plan = _get(event, "plan")
                state["discrepancy"] = _get(plan, "reason")
                state["inputDiscrepancy"] = {
                    "stage": stage,
                    "reason": _get(plan, "reason"),
                    "version": _get(event, "version"),
                    "actorId": _get(event, "actorId"),
                    "sources": _nullish(_get(plan, "discrepancySources"), []),
                }
            if _same(_get(_get(event, "plan"), "status"), f"{_text(stage)}_EMPANELED"):
                plan = _get(event, "plan")
                state["panels"][_text(stage)] = plan
                if _same(stage, "ACCUSATION"):
                    state["accusationParticipants"] = _unique(
                        [*state["accusationParticipants"], *_spread(_get(plan, "roster"))]
                    )
                    cite("accusationPanelSourceEventId", event)
        elif _same(kind, "INPUT_DISCREPANCY"):
            stage = _get(event, "stage")
            state["status"] = f"{_text(stage)}_INPUT_DISCREPANCY_REVIEW"
            state["discrepancy"] = _get(event, "reason")
            state["inputDiscrepancy"] = {
                "stage": stage,
                "reason": _get(event, "reason"),
                "version": _get(event, "version"),
                "actorId": _get(event, "actorId"),
                "sources": _nullish(_get(event, "discrepancySources"), []),
            }
        elif _same(kind, "INPUT_DISCREPANCY_RESOLVED"):
            stage = _get(event, "stage")
            state["status"] = "REPORTED" if _same(stage, "ACCUSATION") else "CHARGED"
            state.pop("inputDiscrepancy", None)
            state.pop("discrepancy", None)
            state["commitments"].pop(_text(stage), None)
            if "lastAttempt" in state and _same(_get(state["lastAttempt"], "stage"), stage):
                del state["lastAttempt"]
        elif _same(kind, "STAGE_DECIDED"):
            state["decisions"].append(event)
            outcome = _get(event, "outcome")
            state["status"] = outcome
            if _same(outcome, "CHARGED"):
                state["stage"] = "TRIAL"
        elif _same(kind, "POST_FREEZE_WAIT"):
            state["status"] = "POST_FREEZE_REVIEW"
            state["review"] = _get(event, "sourceEventId")
        elif _same(kind, "REVIEW_RESOLVED"):
            state["status"] = f"{state['stage']}_EMPANELED"
        elif not _same(kind, "CASE_OPENED"):
            fail("UNKNOWN_EVENT")
    return state


# --- the service ----------------------------------------------------------------


def _javascript_copy(value: Any) -> Any:
    """``structuredClone`` for the service: a private copy whose every ``dict`` and ``list`` is new.

    Each ``dict`` gets JavaScript's key order (keys that look like array indexes first, by number, then the rest as
    added). A container shared, or nested inside itself, stays so in the copy. Anything else is copied with
    ``copy.deepcopy``. The caller's value is never changed. Not recursive, so depth costs no stack.
    """
    memo: dict[int, Any] = {}
    pending: list = []

    def copy_of(item: Any) -> Any:
        kind = type(item)
        if kind is not dict and kind is not list:
            return copy.deepcopy(item, memo)
        if id(item) not in memo:
            memo[id(item)] = {} if kind is dict else []
            pending.append(item)
        return memo[id(item)]

    root = copy_of(value)
    while pending:
        item = pending.pop()
        made = memo[id(item)]
        if type(item) is dict:
            for key, child in _entries(item):
                made[key] = copy_of(child)
        else:
            made.extend(copy_of(child) for child in item)
    return root


def _require_principal(value: Any) -> dict:
    """The principal must be a plain ``dict`` with an attributable ``id``; anything else is ``UNAUTHORIZED``.

    Only the value's actual type is looked at, never attributes it supplies (``__class__``, ``__await__``,
    ``close``), so no other kind of value, awaitable or not, gets further. A real coroutine that has not started is
    closed first, which runs none of its code and stops Python warning that it was never awaited.
    """
    kind = type(value)
    if kind is types.CoroutineType and inspect.getcoroutinestate(value) == inspect.CORO_CREATED:
        value.close()
    if kind is not dict or not attributable(value.get("id", MISSING)):
        fail("UNAUTHORIZED")
    return value


def _adapter(owner: Any, name: str) -> Any:
    """``owner?.name``: the attribute, or ``MISSING`` when the owner or the attribute is absent."""
    if owner is None or owner is MISSING:
        return MISSING
    return getattr(owner, name, MISSING)


class BootstrapImpeachmentService:
    """Providers are trusted synchronous adapters inside the shared SQLite transaction.

    No provider defaults authorize, attest evidence, invent ordinary rules, or grant office powers.
    """

    def __init__(
        self,
        *,
        event_store: Any = MISSING,
        authenticate: Any = MISSING,
        sources: Any = MISSING,
        ballots: Any = MISSING,
        evidence: Any = MISSING,
        review: Any = MISSING,
    ):
        if not _truthy(_adapter(event_store, "transact")) or not _truthy(_adapter(event_store, "remember_source")):
            fail("DURABLE_STORE_REQUIRED")
        if not callable(authenticate):
            fail("AUTHENTICATOR_REQUIRED")
        if not _truthy(_adapter(sources, "capture")) or not _truthy(_adapter(sources, "validate_assignment")):
            fail("AUTHORITATIVE_SOURCES_REQUIRED")
        self._store = event_store
        self._authenticate: Callable[[Any, Any], Any] = authenticate
        self._sources = sources
        self._ballots = ballots
        self._evidence = evidence
        self._review = review

    def execute(self, command_input: Any, credential: Any = MISSING) -> dict:
        """Authenticate one command and answer it; the result is the case state after it."""
        command = _javascript_copy(command_input)
        case_id = require_id(_get(command, "caseId"))
        require_id(_get(command, "commandId"))
        principal = _require_principal(self._authenticate(_javascript_copy(command), credential))
        kind = _get(command, "type")
        stream = f"case:{case_id}"
        if _same(kind, "READ"):
            return replay_impeachment(self._store.load(stream))

        def reducer(events: list, database: Any) -> list:
            if _same(kind, "OPEN"):
                if events:
                    fail("CASE_EXISTS")
                require_id(_get(command, "accusedId"))
                return [{"type": "CASE_OPENED", "caseId": command["caseId"], "accusedId": command["accusedId"]}]
            state = replay_impeachment(events)
            if _includes(list(_TERMINAL), state["status"]):
                fail("CASE_TERMINAL")
            if _truthy(state.get("inputDiscrepancy", MISSING)) and not _same(kind, "RESOLVE_REVIEW"):
                fail("INDEPENDENT_REVIEW_REQUIRED")
            if _includes(list(_NOT_YET_PORTED), kind):
                raise NotImplementedError(
                    f"{kind} is not yet ported to Python (CON-100); the JavaScript service answers it"
                )
            fail("UNKNOWN_COMMAND")

        history = self._store.transact({**command, "stream": stream}, principal, reducer)
        return replay_impeachment(history)
