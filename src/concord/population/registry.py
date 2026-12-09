"""The population registry, ported from ``src/population/registry.js``.

One SQLite database holds every identity and an append-only record of each
creation and each death or termination. No more than 300 identities may be
living at once; the database itself enforces that, whatever code writes to it.

The schema is ``migrations/001_population.sql``, a byte-for-byte copy of the
JavaScript one, so either language can open a database the other created.
``details`` is stored as the same JSON text JavaScript would write, and read
back as JavaScript would read it.

Records keep the JavaScript field names (``identityClass``, ``createdAt``).

Deliberate differences from the JavaScript version:

* Times must be text in the exact form ``YYYY-MM-DDTHH:MM:SS.mmmZ``.
  JavaScript accepted anything ``Date.parse`` could read and stored it as given.
* ``details`` must be plain JSON data: dicts with text keys, lists, text,
  finite numbers, true/false and None. JavaScript silently dropped or
  converted other values. Whole numbers given as ``int`` must fit JavaScript's
  exact range (up to 2**53 - 1).
  ``details`` nested more than 64 levels deep is refused.
* ``has_capacity`` takes an ``int``; JavaScript also accepted ``1.0``.
* Text holding half of a surrogate pair is refused. JavaScript accepted it
  and SQLite then stored a different character.
* ``identityClass`` and ``reason`` holding a NUL character are refused.
  JavaScript accepted them, and Node 22 then read the text back cut off at
  the NUL (``ordinary`` for ``ordinary<NUL>investigator``).
* The connection runs in SQLite's defensive mode, so journaling (and with it
  rollback) cannot be switched off through this connection.
* A change whose audit event was not actually written is rolled back.
  JavaScript committed it if a database trigger silently skipped the event.
* JavaScript's ``RangeError`` is ``ValueError`` here, and a missing living
  identity raises ``LookupError``. Database refusals raise ``sqlite3.Error``.
  Error wording is not part of the contract.

Known gaps, shared with the JavaScript version:

* In the schema: a writer with its own connection can replace an event row
  with ``INSERT OR REPLACE``, insert an identity below the ceiling with no
  event, or mark an identity terminal with no event.
* A change is committed before the identity is read back for the return
  value. If that final read fails, the caller sees an error although the
  change was saved.
* No code can rule out an interrupt (Ctrl-C) arriving in the instant between
  a failure and its rollback. If that happens the unfinished change stays
  uncommitted and this class undoes it before its next change; a caller who
  commits on the raw connection in between would save it.

Not yet built (accepted designs in ``docs/design/SEALED_CENSUS.md`` and
``docs/design/POPULATION_VOTING_BOUNDARIES.md``): identity classes with
authority, reserved places, the protected recovery place, sealed views.
"""

from __future__ import annotations

import json
import math
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from decimal import Decimal
from pathlib import Path
from typing import Any, Self

from concord.validation import (
    MAX_SAFE_INTEGER,
    attributable,
    blank,
    canonical_timestamp,
    is_safe_integer,
    well_formed,
)

POPULATION_CEILING = 300
MAX_DETAILS_DEPTH = 64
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
    if "\x00" in value:
        raise TypeError(f"{name} must not contain a NUL character")
    return value


def _required_id(value: Any, name: str) -> str:
    if not attributable(value):
        raise TypeError(f"{name} must be a plain identifier")
    return value


def _timestamp(value: Any, name: str) -> str:
    _required_string(value, name)
    if not canonical_timestamp(value):
        raise TypeError(f"{name} must be an ISO timestamp in the form 2026-09-16T12:00:00.000Z")
    return value


def _details_object(value: Any) -> dict:
    """The checks JavaScript also makes at this point: an object that does not contain itself."""
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise TypeError("details must be an object")
    pending: list[tuple[Any, tuple[int, ...]]] = [(value, ())]
    while pending:
        item, seen = pending.pop()
        if isinstance(item, (dict, list)):
            if id(item) in seen:
                raise TypeError("details must not contain itself")
            seen = (*seen, id(item))
            pending.extend((child, seen) for child in (item.values() if isinstance(item, dict) else item))
    return value


def _is_index_key(key: str) -> bool:
    """True for keys JavaScript treats as array indexes: "0", "7", "42", not "07"."""
    return (
        len(key) <= 10
        and key.isascii()
        and key.isdigit()
        and (key == "0" or key[0] != "0")
        and int(key) < 2**32 - 1
    )


def _javascript_number(value: float) -> str:
    """Write a decimal number the way JavaScript's ``String(number)`` does."""
    if value == 0:
        return "0"
    sign = "-" if value < 0 else ""
    _, digit_tuple, exponent = Decimal(float.__repr__(abs(value))).as_tuple()
    digits = "".join(map(str, digit_tuple)).rstrip("0")
    point = len(digit_tuple) + exponent  # the value is 0.<digits> x 10**point
    count = len(digits)
    if count <= point <= 21:
        return sign + digits + "0" * (point - count)
    if 0 < point <= 21:
        return sign + digits[:point] + "." + digits[point:]
    if -6 < point <= 0:
        return sign + "0." + "0" * -point + digits
    power = point - 1
    mantissa = digits if count == 1 else digits[0] + "." + digits[1:]
    return f"{sign}{mantissa}e{'+' if power > 0 else '-'}{abs(power)}"


def _stringify(value: Any, seen: tuple[int, ...] = ()) -> str:
    """Write plain data as the exact text JavaScript's ``JSON.stringify`` produces.

    Anything that would not survive a round trip through JSON is refused.
    """
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, int):
        if not is_safe_integer(value):
            raise TypeError("details whole numbers must be between -(2**53 - 1) and 2**53 - 1")
        return int.__repr__(value)  # not str(): an enum member would write its name
    if isinstance(value, float):
        if not math.isfinite(value):
            raise TypeError("details numbers must be finite")
        return _javascript_number(float(value))
    if isinstance(value, str):
        if not well_formed(value):
            raise TypeError("details text must be valid Unicode")
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, (dict, list)):
        if id(value) in seen:
            raise TypeError("details must not contain itself")
        if len(seen) >= MAX_DETAILS_DEPTH:
            raise TypeError(f"details must not be nested more than {MAX_DETAILS_DEPTH} levels deep")
        seen = (*seen, id(value))
        if isinstance(value, list):
            return "[" + ",".join(_stringify(child, seen) for child in value) + "]"
        for key in value:
            if not isinstance(key, str):
                raise TypeError("details keys must be text")
        # JavaScript lists index-like keys first, in numeric order, then the rest as added.
        ordered = (*sorted(filter(_is_index_key, value), key=int), *(key for key in value if not _is_index_key(key)))
        return "{" + ",".join(f"{_stringify(key)}:{_stringify(value[key], seen)}" for key in ordered) + "}"
    raise TypeError(f"details cannot hold a {type(value).__name__}")


def _parse_whole_number(text: str) -> int | float:
    """Read a stored whole number as JavaScript would: exactly, or as the nearest decimal."""
    if text == "-0":
        return -0.0
    if len(text) <= 17:
        number = int(text)
        if -MAX_SAFE_INTEGER <= number <= MAX_SAFE_INTEGER:
            return number
    return float(text)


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
        self._own_transaction = False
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
        }
        details = _details_object(given.get("details"))
        if identity["creationRoute"] not in CREATION_ROUTES:
            raise ValueError(f"creationRoute must be one of: {', '.join(CREATION_ROUTES)}")
        details_text = _stringify(details)

        with self._transaction():
            # This early check gives callers a clear refusal. Safety does not rest
            # on it: the schema trigger enforces the ceiling independently.
            if not self.has_capacity():
                raise ValueError("population ceiling of 300 reached")
            self._change(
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
            self._record_event(
                identity["id"],
                "created",
                identity["createdBy"],
                identity["authorityReference"],
                identity["createdAt"],
                details_text,
            )
        return self.get_identity(identity["id"])

    def mark_terminal(self, transition: Any) -> dict:
        given = transition if isinstance(transition, dict) else {}
        change = {
            "id": _required_id(given.get("id"), "id"),
            "reason": _required_string(given.get("reason"), "reason"),
            "actorId": _required_id(given.get("actorId"), "actorId"),
            "authorityReference": _required_id(given.get("authorityReference"), "authorityReference"),
            "occurredAt": _timestamp(given.get("occurredAt"), "occurredAt"),
        }
        details_text = _stringify(_details_object(given.get("details")))

        with self._transaction():
            updated = self._change(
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
            if updated != 1:
                raise LookupError(f"Living identity not found: {change['id']}")
            self._record_event(
                change["id"],
                "terminal",
                change["actorId"],
                change["authorityReference"],
                change["occurredAt"],
                details_text,
            )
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

    @contextmanager
    def _transaction(self) -> Iterator[None]:
        """Run one all-or-nothing change. Never touches a transaction it did not start."""
        if self.database.in_transaction:
            if not self._own_transaction:
                raise sqlite3.OperationalError("cannot start a transaction within a transaction")
            # A previous change of ours was interrupted before it could be undone. Undo it now.
            self.database.execute("ROLLBACK")
        self._own_transaction = True
        try:
            self.database.execute("BEGIN IMMEDIATE")
            yield
            self.database.execute("COMMIT")
        except BaseException:
            # A failed statement can already have ended the transaction; rolling back
            # twice must not hide the original error.
            if self.database.in_transaction:
                self.database.execute("ROLLBACK")
            self._own_transaction = False
            raise
        self._own_transaction = False

    def _change(self, sql: str, parameters: tuple) -> int:
        """Run one insert or update and return how many rows it really changed."""
        # Asking SQLite directly is not thrown off by connection settings that make a
        # write return rows, and it does not count rows changed by triggers.
        self.database.execute(sql, parameters).fetchall()
        return self.database.execute("SELECT changes()").fetchone()[0]

    def _record_event(self, identity_id: str, event_type: str, actor_id: str, authority: str, at: str, details: str) -> None:
        recorded = self._change(
            """
            INSERT INTO population_events (
              identity_id, event_type, actor_id, authority_reference, occurred_at, details
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (identity_id, event_type, actor_id, authority, at, details),
        )
        # A database trigger can silently skip an insert. No change commits without its event.
        if recorded != 1:
            raise sqlite3.IntegrityError("population audit event was not recorded")
