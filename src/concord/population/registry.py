"""The population registry, ported from ``src/population/registry.js``.

One SQLite database holds every identity and an append-only record of each
creation and each death or termination. No more than 300 identities may be
living at once; the database itself enforces that, whatever code writes to it.

The schema is ``migrations/001_population.sql``, a byte-for-byte copy of the
JavaScript one, so either language can open a database the other created.

Records keep the JavaScript field names (``identityClass``, ``createdAt``).

Deliberate differences from the JavaScript version:

* Times must be text in the exact form ``YYYY-MM-DDTHH:MM:SS.mmmZ``.
  JavaScript accepted anything ``Date.parse`` could read and stored it as given.
* ``details`` must be plain JSON data: dicts with text keys, lists, text,
  finite numbers, true/false and None. JavaScript silently dropped or
  converted other values. Whole numbers must fit JavaScript's exact range
  (up to 2**53 - 1), so both languages read back the same value. A decimal
  such as ``1.0`` is stored as ``1.0`` where JavaScript stored ``1``.
* An identifier holding half of a surrogate pair is refused. JavaScript
  accepted it and SQLite then stored a different character.
* The connection runs in SQLite's defensive mode, so journaling (and with it
  rollback) cannot be switched off through this connection.
* A change whose audit event was not actually written is rolled back.
  JavaScript committed it if a database trigger silently skipped the event.
* JavaScript's ``RangeError`` is ``ValueError`` here, and a missing living
  identity raises ``LookupError``. Database refusals raise ``sqlite3.Error``.

Known gap, shared with the JavaScript version because it is in the schema:
a writer with its own connection can replace an event row with
``INSERT OR REPLACE``, or insert an identity below the ceiling with no event.

Not yet built (accepted designs in ``docs/design/SEALED_CENSUS.md`` and
``docs/design/POPULATION_VOTING_BOUNDARIES.md``): identity classes with
authority, reserved places, the protected recovery place, sealed views.
"""

from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path
from typing import Any, Self

from concord.validation import (
    attributable,
    blank,
    canonical_timestamp,
    is_safe_integer,
    well_formed,
)

POPULATION_CEILING = 300
CREATION_ROUTES = ("founding", "executive_authorization", "agent_petition")

_MIGRATION = (Path(__file__).parent / "migrations" / "001_population.sql").read_text(encoding="utf-8")

_IDENTITY_COLUMNS = """
    SELECT id, division, identity_class, creation_route, created_by,
      authority_reference, created_at, terminal_at, terminal_reason,
      terminal_by, terminal_reference
    FROM population_identities WHERE id = ?
"""


def _required_string(value: Any, name: str) -> str:
    if not isinstance(value, str) or blank(value):
        raise TypeError(f"{name} must be a non-empty string")
    if not well_formed(value):
        raise TypeError(f"{name} must be valid Unicode")
    return value


def _required_id(value: Any, name: str) -> str:
    if not attributable(value):
        raise TypeError(f"{name} must be a plain identifier")
    return value


def _timestamp(value: Any, name: str) -> str:
    if not canonical_timestamp(value):
        raise TypeError(f"{name} must be a timestamp like 2026-09-16T12:00:00.000Z")
    return value


def _assert_json(value: Any, seen: tuple[int, ...] = ()) -> None:
    """Refuse anything that would not survive a round trip through JSON."""
    if value is None or isinstance(value, bool):
        return
    if isinstance(value, int):
        if not is_safe_integer(value):
            raise TypeError("details whole numbers must be between -(2**53 - 1) and 2**53 - 1")
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise TypeError("details numbers must be finite")
        return
    if isinstance(value, str):
        if not well_formed(value):
            raise TypeError("details text must be valid Unicode")
        return
    if isinstance(value, (dict, list)):
        if id(value) in seen:
            raise TypeError("details must not contain itself")
        seen = (*seen, id(value))
        if isinstance(value, dict):
            for key, child in value.items():
                if not isinstance(key, str):
                    raise TypeError("details keys must be text")
                _assert_json(key)
                _assert_json(child, seen)
        else:
            for child in value:
                _assert_json(child, seen)
        return
    raise TypeError(f"details cannot hold a {type(value).__name__}")


def _details(value: Any) -> str:
    if value is None:
        return "{}"
    if not isinstance(value, dict):
        raise TypeError("details must be an object")
    _assert_json(value)
    return json.dumps(_javascript_order(value), separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def _is_index_key(key: str) -> bool:
    """True for keys JavaScript treats as array indexes: "0", "7", "42", not "07"."""
    return key.isascii() and key.isdigit() and (key == "0" or key[0] != "0") and int(key) < 2**32 - 1


def _javascript_order(value: Any) -> Any:
    """Order dict keys as JavaScript does, so both languages store the same text.

    JavaScript lists index-like keys first, in numeric order, then the rest in
    the order they were added.
    """
    if isinstance(value, dict):
        indexes = sorted((key for key in value if _is_index_key(key)), key=int)
        others = [key for key in value if not _is_index_key(key)]
        return {key: _javascript_order(value[key]) for key in (*indexes, *others)}
    if isinstance(value, list):
        return [_javascript_order(child) for child in value]
    return value


def _parse_whole_number(text: str) -> int | float:
    # Python refuses to convert extremely long digit strings; JavaScript reads them as a
    # (possibly infinite) decimal. Stay readable instead of failing on such a stored value.
    return int(text) if len(text) <= 400 else float(text)


def _map_identity(row: tuple | None) -> dict | None:
    if row is None:
        return None
    return {
        "id": row[0],
        "division": row[1],
        "identityClass": row[2],
        "creationRoute": row[3],
        "createdBy": row[4],
        "authorityReference": row[5],
        "createdAt": row[6],
        "terminalAt": row[7],
        "terminalReason": row[8],
        "terminalBy": row[9],
        "terminalReference": row[10],
        "living": row[7] is None,
    }


class PopulationRegistry:
    """The single authority for who exists and how many are living."""

    def __init__(self, filename: str = ":memory:"):
        # isolation_level=None: this class opens and closes every transaction itself.
        self.database = sqlite3.connect(filename, timeout=5.0, isolation_level=None)
        try:
            # Match Node's SQLite: "text" in double quotes is a column name, never a string.
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DDL, False)
            # Defensive mode: this connection cannot turn journaling off, which would
            # stop a failed change from being rolled back.
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DEFENSIVE, True)
            self.database.execute("PRAGMA busy_timeout = 5000")
            self.database.executescript(_MIGRATION)
        except BaseException:
            self.database.close()
            raise

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        self.database.close()

    def get_population(self) -> dict:
        (living,) = self.database.execute(
            "SELECT COUNT(*) FROM population_identities WHERE terminal_at IS NULL"
        ).fetchone()
        return {"living": living, "ceiling": POPULATION_CEILING, "available": POPULATION_CEILING - living}

    def has_capacity(self, amount: int = 1) -> bool:
        if not is_safe_integer(amount) or amount < 0:
            raise ValueError("amount must be a non-negative safe integer")
        return self.get_population()["available"] >= amount

    def create_identity(self, creation: Any) -> dict:
        given = creation if isinstance(creation, dict) else {}
        identity = {
            "id": _required_id(given.get("id"), "id"),
            "division": _required_id(given.get("division"), "division"),
            "identityClass": _required_string(given.get("identityClass"), "identityClass"),
            "creationRoute": _required_string(given.get("creationRoute"), "creationRoute"),
            "createdBy": _required_id(given.get("createdBy"), "createdBy"),
            "authorityReference": _required_id(given.get("authorityReference"), "authorityReference"),
            "createdAt": _timestamp(given.get("createdAt"), "createdAt"),
            "details": _details(given.get("details")),
        }
        if identity["creationRoute"] not in CREATION_ROUTES:
            raise ValueError(f"creationRoute must be one of: {', '.join(CREATION_ROUTES)}")

        try:
            self.database.execute("BEGIN IMMEDIATE")
            # This early check gives callers a clear refusal. Safety does not rest
            # on it: the schema trigger enforces the ceiling independently.
            if not self.has_capacity():
                raise ValueError("population ceiling of 300 reached")
            self.database.execute(
                """
                INSERT INTO population_identities (
                  id, division, identity_class, creation_route, created_by,
                  authority_reference, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    identity["id"],
                    identity["division"],
                    identity["identityClass"],
                    identity["creationRoute"],
                    identity["createdBy"],
                    identity["authorityReference"],
                    identity["createdAt"],
                ),
            )
            recorded = self.database.execute(
                """
                INSERT INTO population_events (
                  identity_id, event_type, actor_id, authority_reference, occurred_at, details
                ) VALUES (?, 'created', ?, ?, ?, ?)
                """,
                (
                    identity["id"],
                    identity["createdBy"],
                    identity["authorityReference"],
                    identity["createdAt"],
                    identity["details"],
                ),
            )
            self._require_audit_event(recorded)
            self.database.execute("COMMIT")
        except BaseException:
            self._rollback()
            raise
        return self.get_identity(identity["id"])

    def mark_terminal(self, transition: Any) -> dict:
        given = transition if isinstance(transition, dict) else {}
        change = {
            "id": _required_id(given.get("id"), "id"),
            "reason": _required_string(given.get("reason"), "reason"),
            "actorId": _required_id(given.get("actorId"), "actorId"),
            "authorityReference": _required_id(given.get("authorityReference"), "authorityReference"),
            "occurredAt": _timestamp(given.get("occurredAt"), "occurredAt"),
            "details": _details(given.get("details")),
        }
        try:
            self.database.execute("BEGIN IMMEDIATE")
            updated = self.database.execute(
                """
                UPDATE population_identities
                SET terminal_at = ?, terminal_reason = ?, terminal_by = ?, terminal_reference = ?
                WHERE id = ? AND terminal_at IS NULL
                """,
                (
                    change["occurredAt"],
                    change["reason"],
                    change["actorId"],
                    change["authorityReference"],
                    change["id"],
                ),
            )
            if updated.rowcount != 1:
                raise LookupError(f"Living identity not found: {change['id']}")
            recorded = self.database.execute(
                """
                INSERT INTO population_events (
                  identity_id, event_type, actor_id, authority_reference, occurred_at, details
                ) VALUES (?, 'terminal', ?, ?, ?, ?)
                """,
                (
                    change["id"],
                    change["actorId"],
                    change["authorityReference"],
                    change["occurredAt"],
                    change["details"],
                ),
            )
            self._require_audit_event(recorded)
            self.database.execute("COMMIT")
        except BaseException:
            self._rollback()
            raise
        return self.get_identity(change["id"])

    def get_identity(self, identity_id: Any) -> dict | None:
        _required_id(identity_id, "id")
        return _map_identity(self.database.execute(_IDENTITY_COLUMNS, (identity_id,)).fetchone())

    def get_events(self, identity_id: Any) -> list[dict]:
        _required_id(identity_id, "id")
        rows = self.database.execute(
            """
            SELECT sequence, identity_id, event_type, actor_id, authority_reference, occurred_at, details
            FROM population_events WHERE identity_id = ? ORDER BY sequence
            """,
            (identity_id,),
        ).fetchall()
        return [
            {
                "sequence": row[0],
                "identityId": row[1],
                "eventType": row[2],
                "actorId": row[3],
                "authorityReference": row[4],
                "occurredAt": row[5],
                "details": json.loads(row[6], parse_int=_parse_whole_number),
            }
            for row in rows
        ]

    @staticmethod
    def _require_audit_event(recorded: sqlite3.Cursor) -> None:
        # A database trigger can silently skip an insert. No change commits without its event.
        if recorded.rowcount != 1:
            raise sqlite3.IntegrityError("population audit event was not recorded")

    def _rollback(self) -> None:
        # A failed statement can already have ended the transaction; rolling back
        # twice must not hide the original error.
        if self.database.in_transaction:
            self.database.execute("ROLLBACK")
