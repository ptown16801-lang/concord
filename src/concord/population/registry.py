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
  whole or finite decimal numbers, true/false and None. JavaScript silently
  dropped or converted other values. A decimal such as ``1.0`` is stored as
  ``1.0`` where JavaScript stored ``1``.
* JavaScript's ``RangeError`` is ``ValueError`` here, and a missing living
  identity raises ``LookupError``. Database refusals raise ``sqlite3.Error``.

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

from concord.validation import attributable, blank, canonical_timestamp, is_safe_integer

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
    if value is None or isinstance(value, (bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise TypeError("details numbers must be finite")
        return
    if isinstance(value, str):
        try:
            value.encode("utf-8")
        except UnicodeEncodeError:
            raise TypeError("details text must be valid Unicode") from None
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
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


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

        self.database.execute("BEGIN IMMEDIATE")
        try:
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
            self.database.execute(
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
        self.database.execute("BEGIN IMMEDIATE")
        try:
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
            self.database.execute(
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
                "details": json.loads(row[6]),
            }
            for row in rows
        ]

    def _rollback(self) -> None:
        # A failed statement can already have ended the transaction; rolling back
        # twice must not hide the original error.
        if self.database.in_transaction:
            self.database.execute("ROLLBACK")
