"""The bootstrap impeachment service, parts 1 and 2 of 3, ported from
``src/governance/impeachment-service.js``.

A case is one journal stream, ``case:<caseId>``, in the impeachment store.
``replay_impeachment`` rebuilds a case's state from its events.
``BootstrapImpeachmentService.execute`` authenticates a command, then either
reads the case (``READ``) or answers the command inside one store transaction:
a repeated command gets its recorded answer, and every refusal leaves the
journal unchanged.

Part 1 ported ``replayImpeachment`` for every event type, the service's
constructor checks, ``OPEN`` and ``READ``, the checks every other command
passes first (a case that exists, ``CASE_TERMINAL``, and the independent-review
hold), and ``UNKNOWN_COMMAND``. Part 2 adds ``COMMIT_SEED`` and
``ENTER_STAGE``: the source capture (seven named sources, the assignment
adapter's code list and any auxiliary fields, each remembered by the store,
per authority where a source is built from several), the seed commitment and
reveal, the panel calculator, the second capture that catches a change during
assignment, and the source hold (an ``INPUT_DISCREPANCY`` event) that a
discrepancy in any of these writes. It also adds ``RESOLVE_REVIEW`` while a
source hold is open, with the review adapter's receipt. Not yet ported (part
3): ``CLOSE_STAGE``, ballot and evidence receipts, ``POST_FREEZE_WAIT`` and
``RESOLVE_REVIEW`` with no source hold open (post-freeze review). Such a
command that passes the shared checks raises ``NotImplementedError`` inside
the transaction, so nothing is written; a repeat of one the JavaScript already
answered still gets the recorded answer. ``createCommandAuthenticator`` is not
ported: it needs a signature library, which the owner has not chosen.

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
  ``READ`` raises ``AttributeError`` (JavaScript: ``TypeError``). They are
  called as in JavaScript, inside the store's transaction, with that
  transaction's ``sqlite3.Connection`` as ``database``:
  ``capture(state, database)``, ``assignment_reason_codes(state, database)``,
  ``validate_assignment(identity_id, stage, snapshot, database)`` and
  ``review.assess(state, command_type, database)``, each given its own copy of
  the case state or snapshot.
* An adapter's answer is plain JSON data. The capture and a review receipt
  must each be a plain ``dict``: anything else, a ``dict`` subclass or an
  awaitable included, is refused as JavaScript refuses a promise or a value
  that is not an object (``SYNCHRONOUS_SNAPSHOT_REQUIRED``,
  ``INDEPENDENT_REVIEW_REQUIRED``). JavaScript also took a class instance as
  the capture and read its own fields. Python has no ``then``: what counts as
  JavaScript's promise is a plain ``dict`` whose ``then`` field is set (as in
  JavaScript) or a native coroutine. So a coroutine from
  ``assignment_reason_codes`` is ``MISSING_ASSIGNMENT_REASON_CODES``, as a
  promise is; any other awaitable there is not JSON data, so it is
  ``MALFORMED_SOURCE_SNAPSHOT`` (JavaScript: ``MISSING_ASSIGNMENT_REASON_CODES``
  for any object with a ``then``). The service runs none of an answer's code:
  a native coroutine that has not started is closed, and any other value is
  left as it is.
* A capture key that is not text is ``MALFORMED_SOURCE_SNAPSHOT``, attributed
  to ``compositionCapture``; a JavaScript object has only text keys.
* An auxiliary capture field named ``__proto__`` is an ordinary field here,
  hashed and handed on like any other. In JavaScript copying it into the
  snapshot reaches the inherited ``__proto__`` setter: an object or ``null``
  becomes the snapshot's hidden prototype (an object makes the command fail
  as ``INVALID_JSON`` when the snapshot is hashed; ``null`` and any other value
  are left out of the snapshot).
* Each named source and auxiliary field must be nested at most 63 levels deep
  (one fewer than ``canonical`` takes, as the whole snapshot is hashed with it
  one level down); a deeper one is ``MALFORMED_SOURCE_SNAPSHOT`` for its
  authority. A review receipt nested more than 64 levels deep is refused as
  ``INDEPENDENT_REVIEW_REQUIRED``. JavaScript took about 3,000 levels in both.
* Only a ``BootstrapImpeachmentError`` whose code is ``INPUT_DISCREPANCY``
  becomes a source hold. JavaScript took any thrown value with that ``code``;
  only an event store that is not ``ImpeachmentStore`` could throw another.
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
  put in that order here (for plain JSON data; see the copy note below), so an
  authenticator sees the command's keys as JavaScript's does; so are the
  copies of the case state and snapshot handed to the adapters. Elsewhere
  Python's order stays: the credential is handed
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
  ahead. The service's copies (of the command, and of the case state and
  snapshot it hands the adapters) are new throughout, in JavaScript's key
  order, and share nothing with the original only for plain JSON data.
  ``copy.deepcopy`` follows a value's own rules, so a ``dict`` or ``list``
  reached through some other kind of value can keep Python's order, be shared
  with the original, or be the original.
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
import re
import types
from collections.abc import Callable
from typing import Any

from concord.governance.bootstrap_impeachment import (
    ALGORITHM_VERSION,
    MISSING,
    SOURCE_NAMES,
    BootstrapImpeachmentError,
    _entries,
    _get,
    _includes,
    _is_number,
    _opt,
    _same,
    _truthy,
    canonical,
    copy_source,
    digest,
    fail,
    input_discrepancy,
    plan_bootstrap_stage,
    require_id,
    seed_commitment,
    source_data,
    source_reference,
)
from concord.governance.impeachment_store import _now
from concord.javascript import to_string
from concord.validation import MAX_SAFE_INTEGER, attributable

_TERMINAL = ("CHARGE_REJECTED", "ACQUITTED", "CONVICTED")
# Commands whose own steps are part 3 of the port. RESOLVE_REVIEW is ported only while a source hold is open.
_NOT_YET_PORTED = ("CLOSE_STAGE", "POST_FREEZE_WAIT", "RESOLVE_REVIEW")
_SEED_COMMITMENT = re.compile("[a-f0-9]{64}")
# Eligibility role decisions, conflicts and participation are case-specific.
_CASE_SCOPED = ("eligibility", "conflicts", "participation")
_RECEIPT_REFUSAL = {
    "ballots": "INVALID_BALLOT_RECEIPT",
    "evidence": "INVALID_EVIDENCE_ATTESTATION",
    "review": "INDEPENDENT_REVIEW_REQUIRED",
}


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
    """``structuredClone`` for the service: a private copy of plain JSON data.

    Every ``dict`` and ``list`` in the copy is new, and each ``dict`` gets JavaScript's key order (keys that look like
    array indexes first, by number, then the rest as added). A container shared, or nested inside itself, stays so in
    the copy. Anything else is copied with ``copy.deepcopy``, which follows that value's own rules: a ``dict`` or
    ``list`` reached through it can keep Python's order, be shared with the original, or be the original. The
    service never changes the value it copies. Not recursive, so depth costs no stack.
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


def _close_unstarted(value: Any) -> None:
    """Close a native coroutine that has not started: none of its code runs, and Python does not warn that it was
    never awaited. Only the value's actual type is looked at, never attributes it supplies."""
    if type(value) is types.CoroutineType and inspect.getcoroutinestate(value) == inspect.CORO_CREATED:
        value.close()


def _promise(value: Any) -> bool:
    """What stands for a JavaScript promise: a plain ``dict`` whose ``then`` field is set, or a native coroutine."""
    if type(value) is dict:
        return _truthy(value.get("then", MISSING))
    return type(value) is types.CoroutineType


def _require_principal(value: Any) -> dict:
    """The principal must be a plain ``dict`` with an attributable ``id``; anything else is ``UNAUTHORIZED``.

    Only the value's actual type is looked at, never attributes it supplies (``__class__``, ``__await__``,
    ``close``), so no other kind of value, awaitable or not, gets further.
    """
    _close_unstarted(value)
    if type(value) is not dict or not attributable(value.get("id", MISSING)):
        fail("UNAUTHORIZED")
    return value


def _adapter(owner: Any, name: str) -> Any:
    """``owner?.name``: the attribute, or ``MISSING`` when the owner or the attribute is absent."""
    if owner is None or owner is MISSING:
        return MISSING
    return getattr(owner, name, MISSING)


def _auxiliary_digest(snapshot: dict) -> str:
    """Auxiliary capture data belongs to the capture boundary, not the seven named authorities."""
    return digest({name: value for name, value in _entries(snapshot) if name not in SOURCE_NAMES})


def _changed_source_references(snapshot: dict, previous: Any, previous_capture_digest: Any) -> list:
    """The sources whose content differs from the digests recorded before; the capture itself when its auxiliary
    data changed, when nothing named changed, or when there is no record to compare with."""
    if not _truthy(previous):
        return [source_reference("compositionCapture", MISSING)]
    references = [
        source_reference(name, snapshot[name])
        for name in SOURCE_NAMES
        if not _same(_get(previous, name), digest(snapshot[name]))
    ]
    if (
        previous_capture_digest is not MISSING and not _same(previous_capture_digest, _auxiliary_digest(snapshot))
    ) or not references:
        references.append(source_reference("compositionCapture", MISSING))
    return references


def _nested_once(value: Any) -> Any:
    """Check ``value`` as it sits one level inside the snapshot, which is hashed whole."""
    canonical([value])
    return value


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
            if _same(kind, "COMMIT_SEED") or _same(kind, "ENTER_STAGE"):
                # New source versions cannot authorize release of an independent-review hold.
                if _truthy(state["panels"].get(state["stage"], MISSING)):
                    fail("PANEL_FROZEN")
                try:
                    return self._enter(command, state, database, principal)
                except BootstrapImpeachmentError as error:
                    if error.code != "INPUT_DISCREPANCY":
                        raise
                    return [
                        {
                            "type": "INPUT_DISCREPANCY",
                            "stage": state["stage"],
                            "reason": error.message,
                            "discrepancySources": error.discrepancy_sources,
                        }
                    ]
            if _same(kind, "RESOLVE_REVIEW") and _truthy(state.get("inputDiscrepancy", MISSING)):
                return self._resolve_source_hold(state, database, kind)
            if _includes(list(_NOT_YET_PORTED), kind):
                raise NotImplementedError(
                    f"{kind} is not yet ported to Python (CON-100); the JavaScript service answers it"
                )
            fail("UNKNOWN_COMMAND")

        history = self._store.transact({**command, "stream": stream}, principal, reducer)
        return replay_impeachment(history)

    def _receipt(self, authority: str, read: Callable[[], Any]) -> Any:
        """Receipts authorize a command result, not panel composition. Every failure rolls back."""
        try:
            receipt = read()
            _close_unstarted(receipt)
            if type(receipt) is dict and not _promise(receipt):
                canonical(receipt)
            return receipt
        except Exception:  # noqa: BLE001 - JavaScript's bare catch: any failure is a refused receipt
            fail(_RECEIPT_REFUSAL[authority])

    def _resolve_source_hold(self, state: dict, database: Any, kind: Any) -> list:
        if not callable(_adapter(self._review, "assess")):
            fail("INDEPENDENT_REVIEW_REQUIRED")
        receipt = self._receipt("review", lambda: self._review.assess(_javascript_copy(state), kind, database))
        hold = state["inputDiscrepancy"]
        panel = state["panels"].get(state["stage"], MISSING)
        if (
            type(receipt) is not dict
            or _promise(receipt)
            or not _same(receipt.get("caseId", MISSING), state["caseId"])
            or not _same(receipt.get("stage", MISSING), state["stage"])
            or ("panelDigest" in receipt and (not _truthy(panel) or not _same(receipt["panelDigest"], digest(panel))))
            or not _same(receipt.get("discrepancyVersion", MISSING), hold["version"])
            or not _same(receipt.get("reviewedStateVersion", MISSING), state["version"])
            or not _same(receipt.get("resolution", MISSING), "RESUME")
            or receipt.get("independentlyAuthorized", MISSING) is not True
            or receipt.get("competent", MISSING) is not True
            or not attributable(receipt.get("reviewerId", MISSING))
            or not attributable(receipt.get("authorityReference", MISSING))
            or not attributable(receipt.get("sourceEventId", MISSING))
            or _same(receipt["reviewerId"], hold["actorId"])
            or _same(receipt["reviewerId"], state["accusedId"])
        ):
            fail("INDEPENDENT_REVIEW_REQUIRED")
        # Only the trusted adapter supplies the receipt. Caller payload cannot attest
        # independence or competence. Persist its attribution separately from actorId.
        return [
            {
                "type": "INPUT_DISCREPANCY_RESOLVED",
                "stage": state["stage"],
                "receipt": {
                    "caseId": receipt["caseId"],
                    "stage": receipt["stage"],
                    "discrepancyVersion": receipt["discrepancyVersion"],
                    "reviewedStateVersion": receipt["reviewedStateVersion"],
                    "resolution": receipt["resolution"],
                    "reviewerId": receipt["reviewerId"],
                    "authorityReference": receipt["authorityReference"],
                    "sourceEventId": receipt["sourceEventId"],
                    "independentlyAuthorized": True,
                    "competent": True,
                },
            }
        ]

    def _capture(self, state: dict, database: Any) -> dict:
        captured = source_data(
            "compositionCapture", MISSING, lambda: self._sources.capture(_javascript_copy(state), database)
        )
        if type(captured) is not dict or _promise(captured):
            _close_unstarted(captured)
            seen = captured if type(captured) is dict else MISSING
            input_discrepancy("SYNCHRONOUS_SNAPSHOT_REQUIRED", [source_reference("compositionCapture", seen)])

        def reason_codes() -> Any:
            # ``sources.assignmentReasonCodes?.(...)``: no method gives no list.
            method = _adapter(self._sources, "assignment_reason_codes")
            if method is None or method is MISSING:
                return MISSING
            return method(_javascript_copy(state), database)

        snapshot: dict = {}
        for name in SOURCE_NAMES:
            # The assignment adapter owns this source; a similarly named field in capture is not authoritative.
            if name == "assignmentValidation":
                raw = source_data(name, MISSING, reason_codes)
                if not _truthy(raw) or _promise(raw):
                    _close_unstarted(raw)
                    seen = MISSING if type(raw) is types.CoroutineType else raw
                    input_discrepancy("MISSING_ASSIGNMENT_REASON_CODES", [source_reference(name, seen)])
            else:
                raw = captured.get(name, MISSING)
            copied = copy_source(name, raw)
            # A source left out stays out, as JavaScript's undefined; the store then refuses it.
            snapshot[name] = copied if copied is MISSING else source_data(name, raw, lambda c=copied: _nested_once(c))
        # Unknown auxiliary fields are not silently exempt from source-data validation.
        for name, value in _entries(captured):
            if isinstance(name, str) and name in SOURCE_NAMES:
                continue

            def auxiliary(name: Any = name, value: Any = value) -> Any:
                if not isinstance(name, str):
                    fail("INVALID_JSON")
                return copy.deepcopy(_nested_once(value))

            snapshot[name] = source_data("compositionCapture", captured, auxiliary)
        for name in SOURCE_NAMES:
            scope = f"{_text(state['caseId'])}:{name}" if name in _CASE_SCOPED else name
            source = snapshot[name]
            # A source built from several authorities is first remembered per authority: a rollback or
            # unversioned change in one must not pass because another advanced.
            contributors = _opt(source, "authoritySources")
            for authority, own in [] if contributors is None or contributors is MISSING else _entries(contributors):
                if not attributable(authority):
                    input_discrepancy("INVALID_AUTHORITY_NAME", [source_reference(name, source)])
                self._store.remember_source(f"{scope}/{authority}", own, authority)
            self._store.remember_source(scope, source, name)
        return snapshot

    def _enter(self, command: dict, state: dict, database: Any, principal: dict) -> list:
        snapshot = self._capture(state, database)
        versions = {name: _get(snapshot[name], "version") for name in SOURCE_NAMES}
        source_digests = {name: digest(snapshot[name]) for name in SOURCE_NAMES}
        capture_digest = _auxiliary_digest(snapshot)
        current = state["commitments"].get(state["stage"], MISSING)
        last = state.get("lastAttempt", MISSING)

        def unchanged() -> bool:
            # A retry of the same stage needs at least one new source version.
            return _same(_opt(last, "stage"), state["stage"]) and canonical(versions) == canonical(
                _get(last, "sourceVersions")
            )

        if _same(_get(command, "type"), "COMMIT_SEED"):
            commitment = _get(command, "seedCommitment")
            if not isinstance(commitment, str) or _SEED_COMMITMENT.fullmatch(commitment) is None:
                fail("INVALID_SEED_COMMITMENT")
            if _truthy(current) and _same(_get(current, "snapshotDigest"), digest(snapshot)):
                fail("SEED_ALREADY_COMMITTED")
            if unchanged():
                fail("SOURCE_VERSION_UNCHANGED")
            return [
                {
                    "type": "SEED_COMMITTED",
                    "stage": state["stage"],
                    "seedCommitment": commitment,
                    "snapshotDigest": digest(snapshot),
                    "sourceDigests": source_digests,
                    "captureDigest": capture_digest,
                    "snapshotIds": [_get(snapshot[name], "snapshotId") for name in SOURCE_NAMES],
                    "sourceVersions": versions,
                    "algorithmVersion": ALGORITHM_VERSION,
                }
            ]
        if not _truthy(current):
            fail("SEED_NOT_COMMITTED")
        seed = _get(command, "seed")
        if not _same(_get(current, "seedCommitment"), seed_commitment(seed)):
            fail("SEED_MISMATCH")
        if not _same(_get(current, "snapshotDigest"), digest(snapshot)):
            input_discrepancy(
                "STALE_COMMITTED_SNAPSHOT",
                _changed_source_references(snapshot, _get(current, "sourceDigests"), _get(current, "captureDigest")),
            )
        if unchanged():
            fail("SOURCE_VERSION_UNCHANGED")
        plan = plan_bootstrap_stage(
            snapshot=snapshot,
            case_id=state["caseId"],
            accused_id=state["accusedId"],
            stage=state["stage"],
            seed=seed,
            accusation_participants=state["accusationParticipants"],
            accused_source_event_id=state.get("accusedSourceEventId", MISSING),
            accusation_panel_source_event_id=state.get("accusationPanelSourceEventId", MISSING),
            case_snapshot={"snapshotId": f"case:{_text(state['caseId'])}:{_text(state['version'])}"},
            validate_assignment=lambda identity_id, stage: self._sources.validate_assignment(
                identity_id, stage, _javascript_copy(snapshot), database
            ),
        )
        after = self._capture(state, database)
        if digest(after) != digest(snapshot):
            input_discrepancy(
                "SOURCE_CHANGED_DURING_ASSIGNMENT", _changed_source_references(after, source_digests, capture_digest)
            )
        plan["createdBy"] = principal["id"]
        plan["createdAt"] = _now()
        return [{"type": "STAGE_PLANNED", "stage": state["stage"], "sourceVersions": versions, "plan": plan}]
