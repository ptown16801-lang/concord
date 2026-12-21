"""Policy-only check using the Microsoft Agent Governance Toolkit Python engine.

This answers one narrow question: does a trusted policy permit this action on this
resource for this purpose? It grants nothing. Authorization, admission and execution
are separate steps that this module neither performs nor implies.
"""

from __future__ import annotations

import json
import re
import warnings

try:
    import yaml
except ModuleNotFoundError as exc:
    if exc.name != "yaml":
        raise
    yaml = None

try:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        from agentmesh.governance.policy import PolicyEngine
except ModuleNotFoundError as _missing:
    # Only an absent engine is tolerated; any other import failure is a broken install.
    if _missing.name != "agentmesh":
        raise
    PolicyEngine = None

ENGINE_AVAILABLE = PolicyEngine is not None and yaml is not None

API_VERSION = "governance.toolkit/v1"
MAX_POLICY_BYTES = 65536
MAX_RULES = 100
_MAX_DEPTH = 6
_MAX_EVENTS = 5000
_NAME = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9:._/-]{0,199}", re.ASCII)
_JSON_NUMBER = re.compile(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?", re.ASCII)
_REQUEST_FIELDS = frozenset(("action", "resource", "purpose"))


class _Invalid(Exception):
    pass


def _require(condition: bool) -> None:
    if not condition:
        raise _Invalid


def _is_name(value: object) -> bool:
    return type(value) is str and _NAME.fullmatch(value) is not None


def _scalar(event: yaml.ScalarEvent) -> object:
    if event.style is None or event.style == "":
        text = event.value
        if text in ("true", "false", "null", "") or _JSON_NUMBER.fullmatch(text):
            raise _Invalid
    return event.value


def _build(events, event, depth: int):
    _require(depth <= _MAX_DEPTH)
    _require(getattr(event, "anchor", None) is None and getattr(event, "tag", None) is None)
    if isinstance(event, yaml.ScalarEvent):
        return _scalar(event)
    if isinstance(event, yaml.SequenceStartEvent):
        items = []
        for inner in events:
            if isinstance(inner, yaml.SequenceEndEvent):
                return items
            items.append(_build(events, inner, depth + 1))
            _require(len(items) <= MAX_RULES)
        raise _Invalid
    if isinstance(event, yaml.MappingStartEvent):
        mapping: dict[str, object] = {}
        for key_event in events:
            if isinstance(key_event, yaml.MappingEndEvent):
                return mapping
            _require(isinstance(key_event, yaml.ScalarEvent))
            key = _build(events, key_event, depth + 1)
            _require(type(key) is str and key != "<<" and key not in mapping)
            mapping[key] = _build(events, next(events), depth + 1)
        raise _Invalid
    raise _Invalid  # aliases and anything unexpected


def _parse(policy_text: str) -> object:
    events = iter(yaml.parse(policy_text, Loader=yaml.SafeLoader))
    counted = (e for _, e in zip(range(_MAX_EVENTS + 1), events))
    _require(isinstance(next(counted), yaml.StreamStartEvent))
    start = next(counted)
    _require(isinstance(start, yaml.DocumentStartEvent) and start.version is None and not start.tags)
    root = _build(counted, next(counted), 0)
    _require(isinstance(next(counted), yaml.DocumentEndEvent))
    _require(isinstance(next(counted), yaml.StreamEndEvent))
    return root


def _shape(value: object, fields: tuple[str, ...]) -> dict:
    _require(type(value) is dict and set(value) == set(fields))
    return value


def _validate(policy_text: object) -> dict:
    _require(type(policy_text) is str and len(policy_text) <= MAX_POLICY_BYTES)
    _require(len(policy_text.encode("utf-8")) <= MAX_POLICY_BYTES)
    raw = _shape(_parse(policy_text), ("apiVersion", "name", "default_action", "rules"))
    _require(raw["apiVersion"] == API_VERSION and raw["default_action"] == "deny")
    _require(_is_name(raw["name"]))
    rules = raw["rules"]
    _require(type(rules) is list and 1 <= len(rules) <= MAX_RULES)
    seen: set[str] = set()
    for rule in rules:
        _shape(rule, ("name", "condition", "effect"))
        _require(_is_name(rule["name"]) and rule["name"] not in seen)
        seen.add(rule["name"])
        _require(rule["effect"] in ("allow", "deny"))
        condition = _shape(rule["condition"], ("action", "resource", "purpose"))
        _require(all(_is_name(v) for v in condition.values()))
    return raw


def _translate(raw: dict) -> str:
    rules = []
    for rule in raw["rules"]:
        c = rule["condition"]
        rules.append({
            "name": rule["name"],
            "condition": " and ".join(f"{k} == '{c[k]}'" for k in ("action", "resource", "purpose")),
            "action": rule["effect"],
        })
    return json.dumps({
        "apiVersion": API_VERSION,
        "name": raw["name"],
        "agents": ["*"],  # engine targeting only; this grants no authority
        "default_action": "deny",
        "rules": rules,
    })


def validate_policy(policy_text: str) -> bool:
    """True when the trusted policy text satisfies the closed schema."""
    try:
        _validate(policy_text)
        return True
    except Exception:
        return False


def evaluate_policy(policy_text: str, actor_id: str, request: dict) -> str:
    """Return 'invalid', 'denied' or 'allowed'.

    'invalid' means the input never reached the engine.
    """
    try:
        _require(ENGINE_AVAILABLE)
        _require(_is_name(actor_id))
        _require(type(request) is dict and set(request) == _REQUEST_FIELDS)
        context = request.copy()
        _require(all(_is_name(v) for v in context.values()))
        policy = _validate(policy_text)
        translated = _translate(policy)
    except Exception:
        return "invalid"
    try:
        engine = PolicyEngine(conflict_strategy="deny_overrides")
        engine.load_yaml(translated)
        decision = engine.evaluate(actor_id, context.copy())
        if (
            decision.allowed is True
            and decision.action == "allow"
            and isinstance(decision.matched_rule, str)
            and any(
                rule["name"] == decision.matched_rule
                and rule["effect"] == "allow"
                and rule["condition"] == context
                for rule in policy["rules"]
            )
        ):
            return "allowed"
    except Exception:
        pass
    return "denied"


def policy_allows(policy_text: str, actor_id: str, request: dict) -> bool:
    """True only when the real AGT engine returns an explicit allow from a named rule."""
    return evaluate_policy(policy_text, actor_id, request) == "allowed"
