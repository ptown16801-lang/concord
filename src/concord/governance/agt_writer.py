"""Single-domain SQLite writer candidate. Trusted host API, not an agent API.

Only synthetic authority is implemented. No signed-policy installation, identity
authentication, process isolation or application integration is implied.
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
import json
import re
import sqlite3
import threading
import time

from concord.governance.agt_policy import evaluate_policy


class Refused(Exception):
    """Internal host diagnostic; do not forward details to untrusted clients."""


def _require(condition, code):
    if not condition:
        raise Refused(code)


def _name(value):
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9:._/-]{0,199}", value) is not None


def _integer(value):
    return type(value) is int and 0 <= value < 2**53 - 1


def _text(value):
    if type(value) is not str:
        return False
    try:
        return len(value.encode("utf-8")) <= 4096
    except UnicodeError:
        return False


def _canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False)


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _request(request):
    _require(type(request) is dict and set(request) == {
        "operation_id", "authorization_id", "action", "resource", "purpose",
        "arguments", "expected_version",
    }, "INVALID_REQUEST")
    _require(all(_name(request[k]) for k in (
        "operation_id", "authorization_id", "action", "resource", "purpose",
    )), "INVALID_REQUEST")
    _require(request["action"] == "sample.write" and _integer(request["expected_version"]), "INVALID_REQUEST")
    args = request["arguments"]
    _require(type(args) is dict and set(args) == {"value"} and _text(args["value"]), "INVALID_REQUEST")
    return json.loads(_canonical(request))


def _envelope(actor, domain, audience, request):
    _require(all(_name(v) for v in (actor, domain, audience)), "INVALID_CONTEXT")
    return {"actor": actor, "domain": domain, "audience": audience, "request": _request(request)}


@dataclass(frozen=True)
class _Grant:
    envelope: str
    expires_at: int
    evidence_id: str


class SyntheticAuthority:
    """Host-held test grants, never derived from agent roles or allow flags.

    The host must authenticate the actor before calling the writer. This object
    and the writer must never be handed to agent code.
    """

    def __init__(self, domain, audience, policy, *, clock=time.time):
        _require(_name(domain) and _name(audience), "INVALID_CONTEXT")
        self.domain, self.audience, self.policy = domain, audience, policy
        self.clock = clock
        self._grants = {}
        self._revoked = set()
        self._read_grants = {}
        self._lock = threading.RLock()

    def issue(self, actor, request, *, expires_at, evidence_id):
        envelope = _envelope(actor, self.domain, self.audience, request)
        _require(_integer(expires_at) and _name(evidence_id), "INVALID_GRANT")
        key = envelope["request"]["authorization_id"]
        with self._lock:
            _require(key not in self._grants, "AUTHORIZATION_EXISTS")
            self._grants[key] = _Grant(_canonical(envelope), expires_at, evidence_id)

    def revoke(self, authorization_id):
        with self._lock:
            self._revoked.add(authorization_id)

    def issue_result_access(self, actor, operation_id, *, expires_at):
        _require(_name(actor) and _name(operation_id) and _integer(expires_at), "INVALID_GRANT")
        with self._lock:
            self._read_grants[actor, operation_id] = expires_at

    def revoke_result_access(self, actor, operation_id):
        with self._lock:
            self._read_grants.pop((actor, operation_id), None)

    def _now(self):
        now = self.clock()
        _require(type(now) in (int, float) and 0 <= now < 2**53 - 1, "INVALID_CLOCK")
        return now

    def _grant(self, envelope):
        key = envelope["request"]["authorization_id"]
        grant = self._grants.get(key)
        _require(grant is not None and key not in self._revoked, "AUTHORITY_DENIED")
        _require(grant.envelope == _canonical(envelope) and self._now() < grant.expires_at, "AUTHORITY_DENIED")
        return grant


def _open(path):
    db = sqlite3.connect(path, isolation_level=None, timeout=5)
    db.execute("PRAGMA synchronous=FULL")
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA journal_mode=DELETE")
    db.setconfig(sqlite3.SQLITE_DBCONFIG_DEFENSIVE, True)
    return db


@contextmanager
def _transaction(db):
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
        if db.in_transaction:
            db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise


def _immutable(db, table, columns, conflicts):
    names = ",".join("NEW." + c for c in columns)
    # BEFORE INSERT catches REPLACE even with recursive_triggers disabled.
    db.executescript(f"""
        CREATE TRIGGER IF NOT EXISTS {table}_insert BEFORE INSERT ON {table}
        BEGIN
          SELECT CASE WHEN EXISTS(SELECT 1 FROM {table} WHERE {conflicts})
            THEN RAISE(ABORT,'immutable key') END;
          SELECT CASE WHEN writer_permits('{table}',{names}) != 1
            THEN RAISE(ABORT,'host writer required') END;
        END;
        CREATE TRIGGER IF NOT EXISTS {table}_update BEFORE UPDATE ON {table}
        BEGIN SELECT RAISE(ABORT,'immutable binding'); END;
        CREATE TRIGGER IF NOT EXISTS {table}_delete BEFORE DELETE ON {table}
        BEGIN SELECT RAISE(ABORT,'immutable evidence'); END;
    """)


class _Database:
    def __init__(self, path, domain, audience):
        self.db = _open(path)
        self._permission = None
        self.db.create_function("writer_permits", -1, lambda *row: int(row == self._permission))
        self.db.execute("""CREATE TABLE IF NOT EXISTS metadata (
            key TEXT PRIMARY KEY, value TEXT NOT NULL) WITHOUT ROWID""")
        _immutable(self.db, "metadata", ("key", "value"), "key=NEW.key")
        target = _canonical({"domain": domain, "audience": audience})
        try:
            with _transaction(self.db):
                previous = self.db.execute("SELECT value FROM metadata WHERE key='target'").fetchone()
                if previous:
                    _require(previous[0] == target, "DATABASE_DOMAIN_MISMATCH")
                else:
                    self.insert("metadata", ("target", target))
        except BaseException:
            self.db.close()
            raise

    def write(self, permission, sql, parameters):
        self._permission = permission
        try:
            return self.db.execute(sql, parameters)
        finally:
            self._permission = None

    def insert(self, table, row):
        return self.write((table, *row), f"INSERT INTO {table} VALUES ({','.join('?' for _ in row)})", row)

    def close(self):
        self.db.close()


class _Store(_Database):
    """Storage layer for already-verified host evidence, not an authorizer."""

    def __init__(self, path, domain, audience):
        super().__init__(path, domain, audience)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS records (
              resource TEXT PRIMARY KEY, version INTEGER NOT NULL, value TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE IF NOT EXISTS operations (
              operation_id TEXT PRIMARY KEY, authorization_id TEXT NOT NULL UNIQUE,
              envelope TEXT NOT NULL, evidence TEXT NOT NULL, binding TEXT NOT NULL,
              receipt TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE IF NOT EXISTS reservations (
              resource TEXT PRIMARY KEY, operation_id TEXT NOT NULL UNIQUE,
              version INTEGER NOT NULL, binding TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE IF NOT EXISTS outcomes (
              operation_id TEXT PRIMARY KEY, binding TEXT NOT NULL, receipt TEXT NOT NULL) WITHOUT ROWID;
            CREATE TABLE IF NOT EXISTS audit (
              operation_id TEXT NOT NULL, phase TEXT NOT NULL, body TEXT NOT NULL,
              PRIMARY KEY(operation_id,phase)) WITHOUT ROWID;
        """)
        specs = {
            "operations": (("operation_id", "authorization_id", "envelope", "evidence", "binding", "receipt"),
                           "operation_id=NEW.operation_id OR authorization_id=NEW.authorization_id"),
            "outcomes": (("operation_id", "binding", "receipt"), "operation_id=NEW.operation_id"),
            "audit": (("operation_id", "phase", "body"), "operation_id=NEW.operation_id AND phase=NEW.phase"),
        }
        for table, (columns, conflicts) in specs.items():
            _immutable(self.db, table, columns, conflicts)
        self.db.executescript("""
            CREATE TRIGGER IF NOT EXISTS records_insert BEFORE INSERT ON records BEGIN
              SELECT CASE WHEN EXISTS(SELECT 1 FROM records WHERE resource=NEW.resource)
                OR writer_permits('records',NEW.resource,NEW.version,NEW.value)!=1
                THEN RAISE(ABORT,'protected record') END;
            END;
            CREATE TRIGGER IF NOT EXISTS records_update BEFORE UPDATE ON records BEGIN
              SELECT CASE WHEN NEW.resource!=OLD.resource OR NEW.version!=OLD.version+1
                OR writer_permits('effect',NEW.resource,NEW.version,NEW.value)!=1
                THEN RAISE(ABORT,'protected effect') END;
            END;
            CREATE TRIGGER IF NOT EXISTS records_delete BEFORE DELETE ON records
              BEGIN SELECT RAISE(ABORT,'protected record'); END;
            CREATE TRIGGER IF NOT EXISTS reservations_insert BEFORE INSERT ON reservations BEGIN
              SELECT CASE WHEN EXISTS(SELECT 1 FROM reservations
                WHERE resource=NEW.resource OR operation_id=NEW.operation_id)
                OR writer_permits('reservations',NEW.resource,NEW.operation_id,NEW.version,NEW.binding)!=1
                THEN RAISE(ABORT,'protected reservation') END;
            END;
            CREATE TRIGGER IF NOT EXISTS reservations_update BEFORE UPDATE ON reservations
              BEGIN SELECT RAISE(ABORT,'immutable reservation'); END;
            CREATE TRIGGER IF NOT EXISTS reservations_delete BEFORE DELETE ON reservations BEGIN
              SELECT CASE WHEN NOT EXISTS(
                SELECT 1 FROM operations o JOIN outcomes c USING(operation_id)
                JOIN records r ON r.resource=OLD.resource
                WHERE o.operation_id=OLD.operation_id AND o.binding=OLD.binding
                  AND c.binding=o.binding AND c.receipt=o.receipt
                  AND r.version=OLD.version+1
                  AND writer_permits('release',OLD.resource,OLD.operation_id,
                                     OLD.version,OLD.binding,c.receipt)=1)
                THEN RAISE(ABORT,'matching commit required') END;
            END;
        """)

    def operation(self, operation_id):
        return self.db.execute("SELECT * FROM operations WHERE operation_id=?", (operation_id,)).fetchone()

    def approve(self, envelope, evidence, checkpoint):
        request = envelope["request"]
        op = request["operation_id"]
        text, proof = _canonical(envelope), _canonical(evidence)
        binding = _digest(_canonical({"envelope": envelope, "evidence": evidence}))
        receipt = _canonical({
            "phase": "committed", "operation_id": op, "binding": binding,
            "actor": envelope["actor"], "domain": envelope["domain"], "audience": envelope["audience"],
            "resource": request["resource"], "version": request["expected_version"] + 1,
            "value": request["arguments"]["value"],
        })
        with _transaction(self.db):
            previous = self.operation(op)
            if previous:
                _require(previous[2] == text, "OPERATION_REUSED")
                return
            _require(not self.db.execute("SELECT 1 FROM operations WHERE authorization_id=?",
                                        (request["authorization_id"],)).fetchone(), "AUTHORIZATION_USED")
            _require(not self.db.execute("SELECT 1 FROM reservations WHERE resource=?",
                                        (request["resource"],)).fetchone(), "RESOURCE_RESERVED")
            record = self.db.execute("SELECT version FROM records WHERE resource=?", (request["resource"],)).fetchone()
            _require(record is not None and record[0] == request["expected_version"], "VERSION_CONFLICT")
            self.insert("operations", (op, request["authorization_id"], text, proof, binding, receipt))
            checkpoint("after_redemption")
            self.insert("reservations", (request["resource"], op, request["expected_version"], binding))
            self.insert("audit", (op, "approved", _canonical({
                "phase": "approved", "operation_id": op, "binding": binding,
                "request_digest": _digest(text), "evidence_digest": _digest(proof),
            })))
            checkpoint("before_admission_commit")


class SQLiteCollector:
    """Independent local evidence database; not a distributed audit service."""

    def __init__(self, path, domain, audience):
        self._store = _Database(path, domain, audience)
        self.db = self._store.db
        self._availability_lock = threading.Lock()
        self._available = True
        self.db.execute("""CREATE TABLE IF NOT EXISTS receipts (
            operation_id TEXT NOT NULL, phase TEXT NOT NULL, body TEXT NOT NULL,
            PRIMARY KEY(operation_id,phase)) WITHOUT ROWID""")
        _immutable(self.db, "receipts", ("operation_id", "phase", "body"),
                   "operation_id=NEW.operation_id AND phase=NEW.phase")

    @property
    def available(self):
        with self._availability_lock:
            return self._available

    @available.setter
    def available(self, value):
        with self._availability_lock:
            self._available = value is True

    @contextmanager
    def hold_availability(self):
        """Order local outage changes against the domain commit under the receipt guard."""
        with self._availability_lock:
            _require(self._available and self.db.in_transaction, "COLLECTOR_UNAVAILABLE")
            yield

    def _compatible(self, op, phase, body):
        previous = self.db.execute("SELECT body FROM receipts WHERE operation_id=? AND phase=?", (op, phase)).fetchone()
        _require(previous is None or previous[0] == body, "AUDIT_CONFLICT")
        return previous is not None

    def _record(self, op, phase, body):
        if not self._compatible(op, phase, body):
            self._store.insert("receipts", (op, phase, body))

    def collect(self, op, phase, body):
        _require(self.available, "COLLECTOR_UNAVAILABLE")
        with _transaction(self.db):
            self._record(op, phase, body)

    @contextmanager
    def guard(self, op, approved, receipt):
        _require(self.available, "COLLECTOR_UNAVAILABLE")
        with _transaction(self.db):
            _require(self._compatible(op, "approved", approved), "APPROVAL_NOT_COLLECTED")
            self._compatible(op, "committed", receipt)
            yield
            _require(self.available, "COLLECTOR_UNAVAILABLE")
            self._record(op, "committed", receipt)

    def close(self):
        self._store.close()


class DomainWriter:
    """Trusted host entry point for one synthetic sample.write domain."""

    def __init__(self, path, *, domain, audience, collector, authority=None, checkpoint=None):
        _require(_name(domain) and _name(audience), "INVALID_CONTEXT")
        self.domain, self.audience = domain, audience
        self._check_collector(collector)
        _require(authority is None or self._authority_matches(authority), "AUTHORITY_DOMAIN_MISMATCH")
        self.authority, self.collector = authority, collector
        self.checkpoint = checkpoint or (lambda phase: None)
        self._store = _Store(path, domain, audience)

    def _check_collector(self, collector):
        _require(type(collector) is SQLiteCollector, "COLLECTOR_REQUIRED")
        target = _canonical({"domain": self.domain, "audience": self.audience})
        row = collector.db.execute("SELECT value FROM metadata WHERE key='target'").fetchone()
        _require(row == (target,), "COLLECTOR_DOMAIN_MISMATCH")

    def _authority_matches(self, authority):
        return (type(authority) is SyntheticAuthority
                and authority.domain == self.domain and authority.audience == self.audience)

    def seed(self, resource, value):
        """Host bootstrap only. Cannot overwrite or reset an existing record."""
        _require(_name(resource) and _text(value), "INVALID_RECORD")
        self._store.insert("records", (resource, 0, value))

    def admit(self, actor, request):
        """No result disclosure, including on exact retries. Fail closed."""
        try:
            envelope = _envelope(actor, self.domain, self.audience, request)
            authority = self.authority
            _require(self._authority_matches(authority), "AUTHORITY_DOMAIN_MISMATCH")
            with authority._lock:
                grant = authority._grant(envelope)
                policy = authority.policy
                r = envelope["request"]
                _require(evaluate_policy(policy, actor, {k: r[k] for k in ("action", "resource", "purpose")})
                         == "allowed", "POLICY_DENIED")
                grant = authority._grant(envelope)
                evidence = {
                    "kind": "synthetic-host-authority/v1", "authorization_id": r["authorization_id"],
                    "evidence_id": grant.evidence_id, "expires_at": grant.expires_at,
                    "approved_at": authority._now(), "policy": policy, "policy_result": "allowed",
                    "authorized_envelope": json.loads(grant.envelope),
                }
                # The final freshness check runs inside BEGIN IMMEDIATE after lock waiting.
                def checkpoint(phase):
                    self.checkpoint(phase)
                    if phase == "before_admission_commit":
                        authority._grant(envelope)
                        _require(authority.policy == policy, "POLICY_CHANGED")
                self._store.approve(envelope, evidence, checkpoint)
            return {"status": "approved"}
        except (Refused, sqlite3.Error, ValueError, TypeError):
            return {"status": "denied"}

    def resume(self, operation_id):
        """Internal recovery, not a result-read API; current grants cannot widen it."""
        _require(_name(operation_id), "INVALID_OPERATION")
        try:
            with _transaction(self._store.db):
                operation = self._store.operation(operation_id)
                _require(operation is not None, "UNKNOWN_OPERATION")
                op, _, text, proof, binding, receipt = operation
                envelope = json.loads(text)
                request = envelope["request"]
                _require(_digest(_canonical({"envelope": envelope, "evidence": json.loads(proof)})) == binding,
                         "EVIDENCE_CONFLICT")
                approved = self._store.db.execute(
                    "SELECT body FROM audit WHERE operation_id=? AND phase='approved'", (op,)).fetchone()[0]
                # Bind both audit phases to one checked collector, including after replacement.
                collector = self.collector
                self._check_collector(collector)
                collector.collect(op, "approved", approved)
                self.checkpoint("after_approval_collection")
                with collector.guard(op, approved, receipt):
                    self.checkpoint("under_collector_guard")
                    _require(collector.available, "COLLECTOR_UNAVAILABLE")
                    outcome = self._store.db.execute("SELECT binding,receipt FROM outcomes WHERE operation_id=?",
                                                     (op,)).fetchone()
                    if outcome is None:
                        hold = self._store.db.execute("SELECT * FROM reservations WHERE operation_id=?", (op,)).fetchone()
                        _require(hold == (request["resource"], op, request["expected_version"], binding), "HOLD_CONFLICT")
                        record = self.record(request["resource"])
                        _require(record is not None and record["version"] == request["expected_version"], "VERSION_CONFLICT")
                        result = json.loads(receipt)
                        self._store.write(("effect", result["resource"], result["version"], result["value"]),
                                          "UPDATE records SET version=?,value=? WHERE resource=?",
                                          (result["version"], result["value"], result["resource"]))
                        self.checkpoint("after_effect")
                        self._store.insert("outcomes", (op, binding, receipt))
                        self._store.insert("audit", (op, "committed", receipt))
                        self._store.write(("release", *hold, receipt),
                                          "DELETE FROM reservations WHERE operation_id=?", (op,))
                        self.checkpoint("after_release")
                    else:
                        _require(outcome == (binding, receipt), "OUTCOME_CONFLICT")
                    # The domain commit precedes collector delivery. A crash here
                    # leaves an outbox row, never a success receipt for rollback.
                    with collector.hold_availability():
                        _require(self.collector is collector, "COLLECTOR_CHANGED")
                        self._store.db.execute("COMMIT")
                    self.checkpoint("after_domain_commit")
            return {"status": "committed"}
        except (Refused, sqlite3.Error) as exc:
            return {"status": "waiting", "reason": str(exc) if isinstance(exc, Refused) else "STORAGE_UNAVAILABLE"}

    def recover(self):
        """Reconcile all durable operations, including undelivered outcomes."""
        return {op: self.resume(op) for (op,) in
                self._store.db.execute("SELECT operation_id FROM operations ORDER BY operation_id").fetchall()}

    def result(self, actor, operation_id):
        """Fresh host-held disclosure permission is separate from internal recovery."""
        authority = self.authority
        if not self._authority_matches(authority):
            return {"status": "denied"}
        with authority._lock:
            try:
                _require(authority._now() < authority._read_grants.get((actor, operation_id), -1), "DISCLOSURE_DENIED")
                operation = self._store.operation(operation_id)
                _require(operation is not None and json.loads(operation[2])["actor"] == actor, "DISCLOSURE_DENIED")
                row = self._store.db.execute("SELECT receipt FROM outcomes WHERE operation_id=?", (operation_id,)).fetchone()
                _require(row is not None, "RESULT_UNAVAILABLE")
                return {"status": "committed", "receipt": json.loads(row[0])}
            except (Refused, TypeError):
                return {"status": "denied"}

    def record(self, resource):
        """Internal host inspection, not an authorized reader."""
        row = self._store.db.execute("SELECT version,value FROM records WHERE resource=?", (resource,)).fetchone()
        return None if row is None else {"version": row[0], "value": row[1]}

    def close(self):
        self._store.close()
