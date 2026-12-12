"""The durable eligibility log and the registry capture, ported from
``src/governance/impeachment-authorities.js``.

``DurableEligibility`` puts the eligibility reducer (``eligibility.py``) behind
the impeachment journal: every command is authenticated, checked against the
population registry, written to the journal with its answer, and replayed from
the journal on restart. ``capture_registry_inputs`` reads the population
registry and the eligibility projection and builds the population and
eligibility source snapshots the panel calculator takes as input.

Records keep the JavaScript field names (``identityId``, ``sourceEventIds``),
and the journal text and snapshot hashes are the same, so either language can
replay a journal the other wrote.

Deliberate differences from the JavaScript version:

* ``authenticate`` is an ordinary function returning the principal, and
  ``apply`` is not asynchronous. The signed-command authenticator and the
  service that awaits it are a later port. A function that returns an
  awaitable is refused as ``UNAUTHORIZED``.
* A credential left out reaches ``authenticate`` as ``MISSING`` (JavaScript's
  ``undefined``); an explicit ``None`` is ``null``.
* A batch of about 120,000 commands or more is accepted here. In JavaScript
  the same batch fails with ``RangeError`` (an argument list too long), so a
  journal written by Python with such a batch cannot be replayed there.
* ``effectiveAt`` must be text in the exact form ``YYYY-MM-DDTHH:MM:SS.mmmZ``
  (the form stored in the journal). JavaScript also accepted any text
  ``Date.parse`` could read and wrote it back in that form.
* ``effectiveAt`` years run from 0001 to 9999 and an impossible date such as
  ``2020-02-30`` is refused. JavaScript rolled it over, and also accepted the
  year 0000 and years beyond 9999 (``+010000-...`` is ``FUTURE_TRANSITION``
  there and ``INVALID_TIME`` here). A journal the JavaScript wrote with such a
  time cannot be replayed here.
* A journaled ``recordedAt`` must be text in the same form. JavaScript also
  replayed a number or a loose date there; the store always writes the form.
  A hand-written row with a ``null`` stamp replays at 1970-01-01, and one with
  no stamp or no ``commands`` fails as in JavaScript; the store cannot write
  such rows.
* A journal the JavaScript wrote with a lone-surrogate identifier cannot be
  replayed (``INVALID_IDENTIFIER``), nor one with a time outside 0001 to 9999
  (``INVALID_TIME``): every later ``apply`` and capture on it fails closed.
* ``capture_registry_inputs`` replays the log once per identity, as the
  JavaScript does, and is a few times slower (about 1.4 s for 300 identities
  and 3,100 events).
* Records are plain data: ``dict`` with text keys, ``list``, ``str``, ``int``,
  ``float``, ``bool`` and ``None``. A tuple is not a list. A role-metadata
  version must be an ``int`` (JavaScript also accepted ``1.0`` and ``-0``); the
  journal's expected version accepts ``0.0`` as JavaScript does. An ``int``
  beyond 2**53 - 1 anywhere in a command or principal is refused as
  ``INVALID_JSON`` (JavaScript held it as a rounded number); read JSON with
  ``concord.javascript.parse_json`` to get the same value.
* Everything journaled goes through ``canonical``, so nesting deeper than about
  60 levels in a command or principal (extra fields included) is refused as
  ``INVALID_JSON``, and beyond about 490 levels ``RecursionError`` is raised
  before anything is written. JavaScript accepted about 3,000 levels. A retry
  of a command the JavaScript answered with such extras gets ``INVALID_JSON``
  instead of the recorded answer.
* An identifier holding half of a surrogate pair is refused, as everywhere in
  the Python port; JavaScript accepted it.
* The check for sparse arrays has no Python counterpart: a ``list`` cannot
  have holes. Nor is there a depth limit on ``roleMetadata``: JavaScript
  refused very deep nesting at a machine-dependent depth.
* ``capture_registry_inputs`` takes a real ``EligibilityRegistry``. JavaScript
  also took any object with ``version``, ``auditLog`` and ``stateAt``, and
  turned an odd answer from one into odd output; that is not reproduced.
* ``capture_registry_inputs`` called without ``role_metadata_version`` reports
  ``MISSING_ROLE_METADATA_VERSION``. JavaScript raised a ``TypeError`` when its
  options object was left out altogether.
* A missing population table raises ``sqlite3.OperationalError``, and a
  population row holding an integer beyond 2**53 - 1 raises ``OverflowError``;
  JavaScript raised its own SQLite error and ``RangeError`` there.
* Error wording is not part of the contract; error codes are.
"""

from __future__ import annotations

import copy
import inspect
import sqlite3
from collections.abc import Callable
from datetime import UTC, datetime
from typing import Any

from concord.governance.bootstrap_impeachment import (
    MISSING,
    _get,
    _is_list,
    _opt,
    _truthy,
    digest,
    fail,
    input_discrepancy,
    require_id,
    source_data,
    source_reference,
)
from concord.governance.eligibility import EligibilityEventType, EligibilityRegistry
from concord.governance.impeachment_store import ImpeachmentStore, _now
from concord.javascript import to_string
from concord.validation import (
    MAX_SAFE_INTEGER,
    attributable,
    canonical_timestamp,
    dense_array,
    is_safe_integer,
)

_T = EligibilityEventType
# The fields each eligibility command type uses. A field outside its type's list is rejected, never journaled.
COMMAND_FIELDS = {
    _T["IDENTITY_REGISTERED"]: ["identityId"],
    _T["ALLEGATION_RECORDED"]: ["identityId", "allegationId"],
    _T["FORMAL_PROCEEDING_OPENED"]: ["identityId", "proceedingId"],
    _T["FORMAL_PROCEEDING_CLOSED"]: ["identityId", "proceedingId"],
    _T["C4_CREATION_EVENT_OPEN"]: ["affectedIdentityIds", "proceedingId"],
    _T["C4_RESTRICTION_CLOSED"]: ["identityId", "proceedingId"],
    _T["DEATH_RECORDED"]: ["identityId"],
    _T["CAPITAL_TERMINATION_RECORDED"]: ["identityId"],
    _T["FELONY_CONVICTION_ENTERED"]: ["identityId", "convictionId"],
}
_ID_FIELDS = ("identityId", "affectedIdentityIds", "proceedingId", "allegationId", "convictionId")


class DurableEligibility:
    """Durable command log around the eligibility reducer, using the same identifier policy."""

    def __init__(self, *, event_store: ImpeachmentStore, authenticate: Callable[[dict, Any], Any]):
        self._store = event_store
        self._authenticate = authenticate

    def projection(self) -> EligibilityRegistry:
        """The registry rebuilt by replaying every journaled command batch, each at its recorded time."""
        replaying = False
        replay_time: Any = MISSING

        def clock() -> Any:
            if not replaying:
                return datetime.now(UTC)
            # JavaScript reads the stamp with new Date(): null is 1970-01-01, a missing stamp is no date.
            return _EPOCH if replay_time is None else replay_time

        registry = EligibilityRegistry(clock=clock)
        for event in self._store.load("eligibility"):
            replaying = True
            replay_time = _replay_stamp(_get(event, "recordedAt"))
            registry.apply_batch(_get(event, "commands"))
        replaying = False
        return registry

    def apply(self, command_input: Any, credential: Any = MISSING) -> list:
        command = copy.deepcopy(command_input)
        if _get(command, "type") != "ELIGIBILITY":
            fail("UNKNOWN_COMMAND")
        require_id(_get(command, "commandId"))
        principal = self._authenticate(copy.deepcopy(command), credential)
        if _is_awaitable(principal):
            fail("UNAUTHORIZED")
        if not attributable(_opt(principal, "id")):
            fail("UNAUTHORIZED")

        def reducer(history: list, database: sqlite3.Connection) -> list:
            commands = _get(command, "commands")
            if not dense_array(commands) or not commands:
                fail("EMPTY_BATCH")
            normalized = [self._normalize(c, principal, database) for c in commands]
            self.projection().apply_batch(normalized)
            return [{"type": "ELIGIBILITY_COMMANDS", "commands": normalized}]

        return self._store.transact({**command, "stream": "eligibility"}, principal, reducer)

    @staticmethod
    def _normalize(c: Any, principal: Any, database: sqlite3.Connection) -> dict:
        kind = _get(c, "type")
        if not (isinstance(kind, str) and kind in COMMAND_FIELDS):
            fail("UNKNOWN_TRANSITION")
        fields = COMMAND_FIELDS[kind]
        for key in _ID_FIELDS:
            if key in c and key not in fields:
                fail("UNEXPECTED_FIELD")
        effective_at = _get(c, "effectiveAt")
        if not canonical_timestamp(effective_at):
            fail("INVALID_TIME")
        if effective_at > _now():
            fail("FUTURE_TRANSITION")
        ids = _get(c, "affectedIdentityIds") if kind == _T["C4_CREATION_EVENT_OPEN"] else [_get(c, "identityId")]
        if not dense_array(ids) or not ids:
            fail("MISSING_IDENTITIES")
        # Every scalar field in the command schema is an ID; none bypasses the shared policy.
        for key in fields:
            if key != "affectedIdentityIds":
                require_id(_get(c, key))
        for identity_id in ids:
            require_id(identity_id)
            if database.execute("SELECT id FROM population_identities WHERE id=?", (identity_id,)).fetchone() is None:
                fail("UNKNOWN_POPULATION_IDENTITY")
        # Never persist caller authentication assertions or arbitrary substantive evidence.
        result = {"type": kind, "effectiveAt": effective_at}
        for key in fields:
            if key in c:
                result[key] = c[key]
        if kind == _T["C4_CREATION_EVENT_OPEN"]:
            result["authentication"] = {"authorityId": principal["id"]}
        return result


def _is_awaitable(value: Any) -> bool:
    if not inspect.isawaitable(value):
        return False
    close = getattr(value, "close", None)
    if callable(close):
        close()
    return True


_EPOCH = "1970-01-01T00:00:00.000Z"


def _replay_stamp(stamp: Any) -> Any:
    """What JavaScript's ``new Date(stamp)`` sees, computed when the event is read, as there.

    A list or object is converted to text at once, so one JavaScript cannot convert (an
    object with a ``toString`` key) raises ``TypeError`` before its batch is looked at.
    """
    if isinstance(stamp, (dict, list)):
        return to_string(stamp)
    return stamp


def _rows(cursor: sqlite3.Cursor, sql: str, parameters: tuple = ()) -> list:
    """Read rows as node:sqlite does: an integer beyond JavaScript's exact range cannot be read."""
    rows = cursor.execute(sql, parameters).fetchall()
    for row in rows:
        for value in row:
            if isinstance(value, int) and not is_safe_integer(value):
                raise OverflowError("an SQLite integer is beyond JavaScript's exact range")
    return rows


_FRANCHISE_EVENTS = {
    "DECEASED": "DEATH_RECORDED",
    "CAPITAL_TERMINATED": "CAPITAL_TERMINATION_RECORDED",
    "PERMANENT_FELONY_BAR": "FELONY_CONVICTION_ENTERED",
    "FORMAL_PROCEEDING": "FORMAL_PROCEEDING_OPENED",
    "C4_TEMPORARY_RESTRICTION": "C4_CREATION_EVENT_OPEN",
}


def _sourced(values: dict) -> dict:
    """Keep only facts that name a source event. ``canonical`` rejects a missing value, so none gets a key."""
    return {key: value for key, value in values.items() if isinstance(value, str)}


def _eligibility_event(log: list, identity_id: str, kind: str, proceeding_id: Any = MISSING) -> str | None:
    for event in reversed(log):
        affected = event.get("affectedIdentityIds")
        if (
            event["type"] == kind
            and (event.get("identityId") == identity_id or (isinstance(affected, list) and identity_id in affected))
            and (proceeding_id is MISSING or event.get("proceedingId") == proceeding_id)
        ):
            return f"eligibility-event:{event['version']}"
    return None


def capture_registry_inputs(
    database: sqlite3.Connection,
    eligibility: EligibilityRegistry,
    *,
    role_metadata: Any = MISSING,
    role_metadata_version: Any = MISSING,
    ruleset_version: Any = MISSING,
) -> dict:
    """Read the accepted population tables and the eligibility projection inside one journal transaction.

    Membership, office and conflict authorities must supply explicit role metadata; ``identityClass`` never
    silently becomes citizenship or role eligibility. ``role_metadata_version`` is one authority-wide, monotonic
    counter (the population scope is shared by every case); it must advance on any change to the role metadata,
    including its ``sourceEventIds``, or to the ruleset version. Source events are cited from real records only.
    ``authoritySources`` gives each authority's own record, so the store can also reject a rollback or unversioned
    change in one authority that an advance in another would otherwise hide.
    """
    # A plain cursor, so a row factory the caller set on the connection cannot change the shape of the rows.
    cursor = database.cursor()
    cursor.row_factory = None
    rows = _rows(cursor, "SELECT id, division, terminal_at FROM population_identities ORDER BY id")
    population_version = _rows(cursor, "SELECT COALESCE(MAX(sequence),0) FROM population_events")[0][0]
    authority_versions = {
        "population": population_version,
        "eligibility": getattr(eligibility, "version", MISSING),
        "roleMetadata": role_metadata_version,
    }

    def own(name: str) -> dict | None:
        value = authority_versions[name]
        if is_safe_integer(value) and value >= 0:
            return {"snapshotId": f"{name}:{value}", "version": value}
        return None

    def reject(reason: str, *names: str) -> None:
        input_discrepancy(
            reason, [source_reference(name, MISSING if own(name) is None else own(name)) for name in names]
        )

    # Every contributing authority has its own attributable reference, even when another input is defective.
    if own("roleMetadata") is None:
        reject("MISSING_ROLE_METADATA_VERSION", "roleMetadata")
    if own("eligibility") is None:
        reject("INVALID_SOURCE_VERSION", "eligibility")
    if not attributable(ruleset_version):
        reject("MISSING_RULESET", "roleMetadata")
    if not _is_list(role_metadata):
        reject("INCOMPLETE_ROLE_METADATA", "roleMetadata")
    # JavaScript adds doubles: above 2**53 the sum is rounded, and the store then refuses it as a source version.
    total = (
        float(authority_versions["population"])
        + float(authority_versions["eligibility"])
        + float(role_metadata_version)
    )
    version = int(total) if total <= MAX_SAFE_INTEGER else total
    tag = f"p{authority_versions['population']}.e{authority_versions['eligibility']}.r{authority_versions['roleMetadata']}"
    terminal = {
        identity_id: f"population-event:{sequence}"
        for identity_id, sequence in _rows(
            cursor, "SELECT identity_id, sequence FROM population_events WHERE event_type='terminal'"
        )
    }
    log = source_data("eligibility", own("eligibility"), eligibility.audit_log)
    by_id: dict = {}
    for row in role_metadata:
        if not _truthy(row) or not attributable(_get(row, "identityId")):
            reject("INVALID_ROLE_METADATA", "roleMetadata")
        if row["identityId"] in by_id:
            reject("DUPLICATE_ROLE_METADATA", "roleMetadata")
        by_id[row["identityId"]] = row
    if len(by_id) != len(rows):
        reject("INCOMPLETE_ROLE_METADATA", "roleMetadata")
    role_eligibility: list = []
    identities: list = []
    asserted: dict = {"population": [], "eligibility": []}
    for identity_id, division, terminal_at in rows:
        role = by_id.get(identity_id)
        franchise = eligibility.state_at(identity_id)
        if role is None:
            reject("MISSING_ELIGIBILITY_IDENTITY", "roleMetadata")
        if franchise is None:
            reject("MISSING_ELIGIBILITY_IDENTITY", "eligibility")
        alive = terminal_at is None
        if franchise["living"] is not alive:
            reject("POPULATION_ELIGIBILITY_LIFECYCLE_MISMATCH", "population", "eligibility")
        flags = [_get(role, name) for name in ("citizen", "willing", "jailed", "accusation", "trial")]
        if not all(isinstance(flag, bool) for flag in flags):
            reject("INCOMPLETE_ROLE_METADATA", "roleMetadata")
        citizen, willing, jailed, accusation, trial = flags
        given = _get(role, "sourceEventIds")
        given = {} if given is None or given is MISSING else given
        cited = {name: _get(given, name) for name in ("citizen", "willing", "jailed", "accusation", "trial")}
        # What the role authority itself asserts in each snapshot, kept under its own version.
        asserted["population"].append(
            [identity_id, citizen, willing, jailed, _sourced({k: cited[k] for k in ("citizen", "willing", "jailed")})]
        )
        asserted["eligibility"].append(
            [identity_id, accusation, trial, _sourced({k: cited[k] for k in ("accusation", "trial")})]
        )
        # The franchise event behind the projection's reason; a stage flag the role authority set false cites
        # that authority instead.
        franchise_event = None
        reason = franchise["reason"]
        if reason:
            proceeding = {
                "FORMAL_PROCEEDING": (franchise["openFormalProceedingIds"] or [MISSING])[0],
                "C4_TEMPORARY_RESTRICTION": (franchise["openC4RestrictionIds"] or [MISSING])[0],
            }.get(reason, MISSING)
            franchise_event = _eligibility_event(log, identity_id, _FRANCHISE_EVENTS[reason], proceeding)
        felony_event = (
            _eligibility_event(log, identity_id, "FELONY_CONVICTION_ENTERED")
            if franchise["permanentlyDisenfranchised"]
            else None
        )
        identities.append(
            {
                "identityId": identity_id,
                "alive": alive,
                "divisionId": division,
                "citizen": citizen,
                "willing": willing,
                "jailed": jailed,
                "disenfranchised": franchise["permanentlyDisenfranchised"],
                "sourceEventIds": _sourced(
                    {
                        "alive": None if alive else terminal.get(identity_id),
                        "citizen": cited["citizen"],
                        "willing": cited["willing"],
                        "jailed": cited["jailed"],
                        "disenfranchised": felony_event,
                    }
                ),
            }
        )
        role_eligibility.append(
            {
                "identityId": identity_id,
                "accusation": accusation and franchise["eligible"],
                "trial": trial and franchise["eligible"],
                "reasonCodes": [reason] if reason else [],
                "sourceEventIds": _sourced(
                    {
                        "accusation": franchise_event if accusation else cited["accusation"],
                        "trial": franchise_event if trial else cited["trial"],
                    }
                ),
                "reasonSourceEventIds": _sourced({reason: franchise_event} if reason else {}),
            }
        )

    # The population and eligibility logs are fixed by their version; role metadata only by what it asserted.
    def authority_sources(role_facts: Any) -> dict:
        return {
            # A reference JavaScript leaves undefined stays missing here, so hashing it fails as there.
            "population": MISSING if own("population") is None else own("population"),
            "eligibility": own("eligibility"),
            "roleMetadata": {**own("roleMetadata"), "digest": digest(role_facts)},
        }

    return {
        "population": {
            "snapshotId": f"population:{tag}",
            "version": version,
            "authorityVersions": dict(authority_versions),
            "authoritySources": authority_sources(asserted["population"]),
            "identities": identities,
        },
        "eligibility": {
            "snapshotId": f"eligibility:{tag}",
            "version": version,
            "authorityVersions": dict(authority_versions),
            "authoritySources": authority_sources([ruleset_version, asserted["eligibility"]]),
            # The eligibility authority's own reason codes: the franchise reasons its projection can report.
            "populationVersion": version,
            "rulesetVersion": ruleset_version,
            "validReasonCodes": list(_FRANCHISE_EVENTS),
            "roleEligibility": role_eligibility,
        },
    }
