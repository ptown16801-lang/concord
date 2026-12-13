"""The impeachment journal, ported from ``src/governance/impeachment-store.js``.

One SQLite file holds three append-only tables: the events of each stream
(a case, or the eligibility history), the commands already answered, and the
source snapshots already seen. A command either adds its events and its
recorded answer together or changes nothing. Repeating a command returns the
recorded answer; reusing its ID for different content is refused.

The tables and triggers are the ones the JavaScript creates, and event text
and hashes are written the same way, so either language can open, read and
extend a file the other wrote.

Deliberate differences from the JavaScript version:

* A source version must be an ``int``; JavaScript also accepted ``1.0``.
* Each event a reducer returns must be a ``dict``; anything else is refused
  as ``INVALID_EVENT``. JavaScript spread a list or text into numbered fields
  and journaled the result.
* The connection runs in SQLite's defensive mode, as the population registry
  does, so journaling (and with it rollback) cannot be switched off through it.
* A stored event or answer that is not text is refused when read. JavaScript
  converted it to text first.
* A stream or scope name must be text. JavaScript also took a number, which
  SQLite then matched against a different stored name than Python would
  (``1`` found ``"1.0"``), and read an unusable value as "no rows".
* A name holding half of a surrogate pair is refused as ``INVALID_IDENTIFIER``.
  Node stores every such name as the same replacement character, so a stream
  the JavaScript created that way cannot be read or replayed here.
* A snapshot ID holding half of a surrogate pair is refused as a discrepancy,
  ``INVALID_SNAPSHOT_ID``, and nothing is stored. JavaScript stored it under
  the replacement character.
* ``close`` may be called twice. JavaScript raised an error the second time.
* The connection never commits on its own (``autocommit=True``), and the
  store reads rows through its own cursors. So an adapter handed the
  connection inside a transaction can run a script without ending the
  transaction, or set a ``row_factory`` without changing the store's rows, as
  with JavaScript's SQLite. In turn, Python's ``commit()`` and ``rollback()``
  do nothing on it: a caller that opens its own transaction on
  ``database`` ends it with SQL ``COMMIT`` or ``ROLLBACK``, as in JavaScript.
* The limits of ``canonical`` apply to everything journaled (see
  ``bootstrap_impeachment``). A stream holding a JavaScript event nested more
  than 62 levels deep can be read but not extended (the recorded answer adds
  two levels around each event's fields).
* A wrong kind of argument raises ``TypeError``; a database refusal raises
  ``sqlite3.Error``. Error wording is not part of the contract; codes are.

Known gaps, shared with the JavaScript version:

* Keep the file private to trusted writers: a writer with its own connection
  can add rows directly, though it cannot change, delete or replace one.
* ``remember_source`` opens no transaction of its own. Called inside a
  reducer it is part of that command; called outside one, each call stands
  alone.
"""

from __future__ import annotations

import math
import sqlite3
import time
from collections.abc import Callable
from typing import Any, Self

from concord.governance.bootstrap_impeachment import (
    MISSING,
    canonical,
    digest,
    fail,
    input_discrepancy,
    require_id,
    source_data,
    source_reference,
)
from concord.javascript import parse_json
from concord.validation import attributable, is_safe_integer, well_formed

_TABLES = ("impeachment_events", "impeachment_commands", "impeachment_sources")

_SCHEMA = """
PRAGMA busy_timeout=5000; PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS impeachment_events (
  stream TEXT NOT NULL, version INTEGER NOT NULL, body TEXT NOT NULL,
  PRIMARY KEY(stream,version));
CREATE TABLE IF NOT EXISTS impeachment_commands (
  stream TEXT NOT NULL, command_id TEXT NOT NULL, digest TEXT NOT NULL, response TEXT NOT NULL,
  PRIMARY KEY(stream,command_id));
CREATE TABLE IF NOT EXISTS impeachment_sources (
  scope TEXT NOT NULL, version INTEGER NOT NULL, snapshot_id TEXT NOT NULL, digest TEXT NOT NULL,
  PRIMARY KEY(scope,version), UNIQUE(scope,snapshot_id));
"""

_APPEND_ONLY = """
CREATE TRIGGER IF NOT EXISTS {table}_no_update BEFORE UPDATE ON {table}
BEGIN SELECT RAISE(ABORT,'append-only journal'); END;
CREATE TRIGGER IF NOT EXISTS {table}_no_delete BEFORE DELETE ON {table}
BEGIN SELECT RAISE(ABORT,'append-only journal'); END;
CREATE TRIGGER IF NOT EXISTS {table}_no_replace BEFORE INSERT ON {table}
WHEN EXISTS (SELECT 1 FROM {table} WHERE rowid=NEW.rowid)
BEGIN SELECT RAISE(ABORT,'append-only journal'); END;
"""

# BEFORE INSERT guards are needed even when recursive_triggers is disabled.
_KEYS = """
CREATE TRIGGER IF NOT EXISTS impeachment_event_key BEFORE INSERT ON impeachment_events
WHEN EXISTS (SELECT 1 FROM impeachment_events WHERE stream=NEW.stream AND version=NEW.version)
BEGIN SELECT RAISE(ABORT,'duplicate event'); END;
CREATE TRIGGER IF NOT EXISTS impeachment_command_key BEFORE INSERT ON impeachment_commands
WHEN EXISTS (SELECT 1 FROM impeachment_commands WHERE stream=NEW.stream AND command_id=NEW.command_id)
BEGIN SELECT RAISE(ABORT,'duplicate command'); END;
CREATE TRIGGER IF NOT EXISTS impeachment_source_key BEFORE INSERT ON impeachment_sources
WHEN EXISTS (SELECT 1 FROM impeachment_sources WHERE scope=NEW.scope
  AND (version=NEW.version OR snapshot_id=NEW.snapshot_id))
BEGIN SELECT RAISE(ABORT,'duplicate source'); END;
"""


def _now() -> str:
    """The current time as JavaScript's ``new Date().toISOString()`` writes it."""
    milliseconds = time.time_ns() // 1_000_000
    seconds, fraction = divmod(milliseconds, 1000)
    return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(seconds)) + f".{fraction:03d}Z"


def _stored_json(text: Any) -> Any:
    if not isinstance(text, str):
        raise TypeError("a stored journal entry is not JSON text")
    return parse_json(text)


def _field(record: Any, name: str) -> Any:
    """``record[name]`` as JavaScript reads it: missing when absent, an error on ``None``."""
    if record is None or record is MISSING:
        raise TypeError(f"cannot read {name!r} of {record!r}")
    return record.get(name, MISSING) if isinstance(record, dict) else MISSING


def _name(value: Any, kind: str) -> None:
    if not isinstance(value, str):
        raise TypeError(f"{kind} must be text")
    if not well_formed(value):
        fail("INVALID_IDENTIFIER")


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class ImpeachmentStore:
    """Shared local transaction boundary. Keep the file private to trusted writers."""

    def __init__(self, filename: Any):
        require_id(filename)
        if filename == ":memory:":
            fail("DURABLE_STORE_REQUIRED")
        # autocommit=True: this class opens and closes every transaction itself, and the driver never commits on its
        # own, so a statement or script an adapter runs on this connection inside a transaction cannot end it early.
        self.database = sqlite3.connect(filename, timeout=5.0, autocommit=True)
        self._running = False  # a transact call is in progress
        self._unfinished = False  # a failed transact was interrupted before its rollback
        try:
            # Match Node's SQLite: "text" in double quotes is a column name, never a string.
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DDL, False)
            self.database.setconfig(sqlite3.SQLITE_DBCONFIG_DEFENSIVE, True)
            self.database.executescript(_SCHEMA)
            for table in _TABLES:
                self.database.executescript(_APPEND_ONLY.format(table=table))
            self.database.executescript(_KEYS)
        except BaseException:
            self.database.close()
            raise

    def _execute(self, sql: str, parameters: tuple = ()) -> sqlite3.Cursor:
        """Run one statement on a cursor of the store's own, whose rows are plain tuples whatever row_factory an
        adapter set on the connection."""
        cursor = self.database.cursor()
        cursor.row_factory = None
        return cursor.execute(sql, parameters)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        self.database.close()

    def load(self, stream: Any) -> list:
        """Every event of one stream, oldest first."""
        _name(stream, "stream")
        rows = self._execute(
            "SELECT body FROM impeachment_events WHERE stream=? ORDER BY version", (stream,)
        ).fetchall()
        return [_stored_json(row[0]) for row in rows]

    def transact(self, command: Any, principal: Any, reducer: Callable[[list, sqlite3.Connection], Any]) -> list:
        """Answer one command: add the reducer's events and the recorded answer, or change nothing."""
        stream = require_id(_field(command, "stream"))
        command_id = require_id(_field(command, "commandId"))
        request_digest = digest({"command": command, "principal": principal})
        if self._running:
            # JavaScript's SQLite refuses the nested BEGIN the same way.
            raise sqlite3.OperationalError("cannot start a transaction within a transaction")
        if self._unfinished and self.database.in_transaction:
            self._execute("ROLLBACK")
        self._unfinished = False
        self._running = True
        try:
            return self._transact(command, principal, reducer, stream, command_id, request_digest)
        finally:
            self._running = False

    def _transact(
        self,
        command: Any,
        principal: Any,
        reducer: Callable[[list, sqlite3.Connection], Any],
        stream: str,
        command_id: str,
        request_digest: str,
    ) -> list:
        # A transaction the caller opened on this connection is not ours to undo.
        callers_own = self.database.in_transaction
        try:
            self._execute("BEGIN IMMEDIATE")
            prior = self._execute(
                "SELECT digest,response FROM impeachment_commands WHERE stream=? AND command_id=?",
                (stream, command_id),
            ).fetchone()
            if prior is not None:
                if prior[0] != request_digest:
                    fail("COMMAND_ID_CONFLICT")
                self._execute("COMMIT")
                return _stored_json(prior[1])
            history = self.load(stream)
            expected = _field(command, "expectedVersion")
            if not (_is_number(expected) and expected == len(history)):
                fail("VERSION_CONFLICT")
            events = reducer(history, self.database)
            if not isinstance(events, list) or not events:
                fail("EMPTY_TRANSACTION")
            actor_id = _field(principal, "id")
            stamped = []
            for index, event in enumerate(events):
                if not isinstance(event, dict):
                    fail("INVALID_EVENT")
                stamped.append(
                    {
                        **event,
                        "actorId": actor_id,
                        "commandId": command_id,
                        "recordedAt": _now(),
                        "version": len(history) + index + 1,
                    }
                )
            for event in stamped:
                self._execute(
                    "INSERT INTO impeachment_events(stream,version,body) VALUES (?,?,?)",
                    (stream, event["version"], canonical(event)),
                )
            response = [*history, *stamped]
            self._execute(
                "INSERT INTO impeachment_commands VALUES (?,?,?,?)",
                (stream, command_id, request_digest, canonical(response)),
            )
            self._execute("COMMIT")
            return response
        except BaseException:
            # A failed statement can already have ended the transaction; rolling back
            # twice must not hide the original error. If an interrupt lands before the
            # rollback, the next transact undoes the leftover first.
            if callers_own:
                raise
            self._unfinished = True
            if self.database.in_transaction:
                self._execute("ROLLBACK")
            self._unfinished = False
            raise

    def remember_source(self, scope: Any, source: Any, authority: Any = MISSING) -> None:
        """Record one source snapshot; refuse a rollback or changed content under a known version or ID."""
        _name(scope, "scope")
        if authority is MISSING:
            authority = scope

        def reject(reason: str) -> None:
            input_discrepancy(reason, [source_reference(authority, source)])

        version = MISSING if source is None or source is MISSING else _field(source, "version")
        if not is_safe_integer(version) or version < 0 or not _truthy(_field(source, "snapshotId")):
            reject("INVALID_SOURCE_VERSION")
        snapshot_id = source["snapshotId"]
        # Only a plain string can be bound, compared and frozen as an ID; anything else is a defective
        # source, not a database error.
        if not attributable(snapshot_id):
            reject("INVALID_SNAPSHOT_ID")
        source_hash = source_data(authority, source, lambda: digest(source))
        latest = "SELECT MAX(version) FROM impeachment_sources WHERE scope=?"
        newest = self._execute(latest, (scope,)).fetchone()[0]
        if newest is not None and version < newest:
            reject("STALE_SOURCE")
        existing = self._execute(
            "SELECT scope,version,snapshot_id,digest FROM impeachment_sources"
            " WHERE scope=? AND (version=? OR snapshot_id=?)",
            (scope, version, snapshot_id),
        ).fetchall()
        if existing:
            if len(existing) != 1 or existing[0][1:] != (version, snapshot_id, source_hash):
                reject("NON_IDEMPOTENT_SOURCE")
            return
        newest = self._execute(latest, (scope,)).fetchone()[0]
        if newest is not None and version < newest:
            reject("STALE_SOURCE")
        self._execute("INSERT INTO impeachment_sources VALUES (?,?,?,?)", (scope, version, snapshot_id, source_hash))


def _truthy(value: Any) -> bool:
    """JavaScript truthiness for a snapshot ID: empty text, zero, ``None`` and missing are false."""
    if value is None or value is MISSING or value is False or value == "":
        return False
    return not (_is_number(value) and (value == 0 or (isinstance(value, float) and math.isnan(value))))
