import copy
import importlib.metadata
from pathlib import Path
import unittest
from unittest import mock

from concord.governance import agt_policy
from concord.governance.agt_policy import evaluate_policy, policy_allows, validate_policy

ENGINE = unittest.skipUnless(agt_policy.ENGINE_AVAILABLE, "AGT Python engine not installed")

YAML = unittest.skipUnless(agt_policy.yaml is not None, "Optional PyYAML dependency missing")

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = (ROOT / "policies/test/admission.yaml").read_text(encoding="utf-8")

READ = {"action": "sample.read", "resource": "sample/one", "purpose": "test"}
WRITE = {**READ, "action": "sample.write"}


def policy(*rules, name="p"):
    out = f"apiVersion: governance.toolkit/v1\nname: {name}\ndefault_action: deny\nrules:\n"
    for rule_name, action, effect in rules:
        out += (
            f"  - name: {rule_name}\n    condition:\n      action: {action}\n"
            f"      resource: sample/one\n      purpose: test\n    effect: {effect}\n"
        )
    return out


@ENGINE
class ReferenceDecisions(unittest.TestCase):
    def assert_engine_denial(self, text, request, expected_rule):
        # The adapter also blocks on exceptions. Require a completed engine decision.
        original = agt_policy.PolicyEngine.evaluate
        decisions = []

        def observe(engine, actor, context):
            decision = original(engine, actor, context)
            decisions.append((decision.allowed, decision.action, decision.matched_rule))
            return decision

        with mock.patch.object(agt_policy.PolicyEngine, "evaluate", observe):
            self.assertFalse(policy_allows(text, "agent-1", request))
        self.assertEqual(decisions, [(False, "deny", expected_rule)])

    def test_positive_negative_and_no_match(self):
        self.assertTrue(policy_allows(REFERENCE, "agent-1", READ))
        self.assert_engine_denial(REFERENCE, WRITE, "deny-sample-write")
        self.assertEqual(evaluate_policy(REFERENCE, "agent-1", WRITE), "denied")
        for field, value in (("action", "sample.other"), ("resource", "sample/two"), ("purpose", "other")):
            with self.subTest(field=field):
                self.assert_engine_denial(REFERENCE, {**READ, field: value}, None)

    def test_conflict_is_order_independent_and_deny_wins(self):
        a = policy(("allow-it", "sample.read", "allow"), ("deny-it", "sample.read", "deny"))
        b = policy(("deny-it", "sample.read", "deny"), ("allow-it", "sample.read", "allow"))
        for text in (a, b):
            with self.subTest(policy=text):
                self.assert_engine_denial(text, READ, "deny-it")

    def test_real_engine_is_called(self):
        self.assertEqual(importlib.metadata.version("agent-governance-toolkit-core"), "4.1.0")
        from agentmesh.governance.policy import PolicyEngine

        original = PolicyEngine.evaluate
        with mock.patch.object(PolicyEngine, "evaluate", autospec=True, side_effect=original) as spy:
            self.assertTrue(policy_allows(REFERENCE, "agent-1", READ))
            self.assertEqual(spy.call_count, 1)
            self.assertEqual(spy.call_args.args[1], "agent-1")
            self.assertEqual(spy.call_args.args[2], READ)

    def test_engine_uses_deny_overrides_and_closed_translation(self):
        from agentmesh.governance.policy import PolicyEngine

        seen = {}
        original = PolicyEngine.__init__

        def init(self, *a, **k):
            seen["args"] = (a, k)
            original(self, *a, **k)

        with mock.patch.object(PolicyEngine, "__init__", init):
            self.assertTrue(policy_allows(REFERENCE, "agent-1", READ))
        self.assertEqual(seen["args"], ((), {"conflict_strategy": "deny_overrides"}))

    def test_allow_requires_named_allow_rule(self):
        from agentmesh.governance.policy import PolicyDecision, PolicyEngine

        for decision in (
            PolicyDecision(allowed=True, action="allow", matched_rule=None),
            PolicyDecision(allowed=True, action="allow", matched_rule="unknown"),
            PolicyDecision(allowed=True, action="allow", matched_rule="deny-sample-write"),
            PolicyDecision(allowed=True, action="warn", matched_rule="x"),
            PolicyDecision(allowed=False, action="allow", matched_rule="x"),
        ):
            with mock.patch.object(PolicyEngine, "evaluate", return_value=decision):
                self.assertFalse(policy_allows(REFERENCE, "agent-1", READ))
        with mock.patch.object(PolicyEngine, "evaluate", side_effect=RuntimeError("x")):
            self.assertFalse(policy_allows(REFERENCE, "agent-1", READ))

    def test_text_scalars_that_look_special_are_names(self):
        for word in ("on", "yes", "0777", "True", "Null", "2024-01-01", "No"):
            text = policy(("r", word, "allow"))
            self.assertTrue(validate_policy(text), word)
            self.assertTrue(policy_allows(text, "agent-1", {**READ, "action": word}), word)

    def test_quoted_strings_stay_strings(self):
        text = policy(("r", "sample.read", "allow")).replace("action: sample.read", "action: 'true'")
        self.assertTrue(policy_allows(text, "agent-1", {**READ, "action": "true"}))
        self.assertTrue(validate_policy(text.replace("name: p", 'name: "123"')))

    def test_bounds_accepted(self):
        many = policy(*((f"r{i}", f"a{i}", "allow") for i in range(100)))
        self.assertTrue(policy_allows(many, "agent-1", {**READ, "action": "a99"}))
        self.assertTrue(policy_allows(many, "agent-1", {**READ, "action": "a0"}))


@YAML
class InvalidInputs(unittest.TestCase):
    def check_invalid(self, text):
        self.assertFalse(validate_policy(text))
        self.assertFalse(policy_allows(text, "agent-1", READ))
        if agt_policy.ENGINE_AVAILABLE:
            self.assertEqual(evaluate_policy(text, "agent-1", READ), "invalid")

    def test_malformed_policies(self):
        base = policy(("r", "sample.read", "allow"))
        bad = [
            "", "[invalid", "null", "[]", "- a", "{}",
            base + "extra: 1\n",
            base.replace("default_action: deny", "default_action: allow"),
            base.replace("default_action: deny", "default_action: 'deny'x"),
            base.replace("governance.toolkit/v1", "governance.toolkit/v2"),
            base.replace("effect: allow", "effect: warn"),
            base.replace("effect: allow", "effect: require_approval"),
            base.replace("effect: allow", "effect: true"),
            base.replace("      action: sample.read\n", ""),
            base.replace("purpose: test", "purpose: test\n      extra: x"),
            base.replace("name: p\n", "name: true\n"),
            base.replace("sample/one", "1.5"),
            base.replace("sample/one", "null"),
            base.replace("sample/one", "-3"),
            base.replace("sample/one", "''"),
            base.replace("sample/one", "'bad value'"),
            base.replace("sample/one", "'x\\ny'"),
            base.replace("sample/one", "'\u00e9'"),
            base.replace("sample/one", "'a' or 'b'"),
            base.replace("rules:\n", "rules: []\nunused:\n"),
            base.replace("rules:\n", "rules: {}\n").split("  - name")[0],
            policy(("dup", "a", "allow"), ("dup", "b", "deny")),
            policy(*((f"r{i}", f"a{i}", "allow") for i in range(101))),
            "---\n" + base + "---\n" + base,
            base + "...\n---\n" + base,
            "%YAML 1.1\n---\n" + base,
            base.replace("name: p", "name: !!str p"),
            base.replace("name: p", "name: !custom p"),
            base.replace("name: p", "name: !!python/object/apply:os.getcwd []"),
            base.replace("name: p", "name: &a p").replace("effect: allow", "effect: *a"),
            base.replace("    condition:", "    <<: {x: y}\n    condition:"),
            base.replace("name: p\n", "name: p\nname: q\n"),
            base.replace("name: r\n", "name: r\n    name: s\n"),
            base.replace("name: p", "name: " + "a" * 201),
            "x" * 70000,
            policy(("r", "a" * 200, "allow"), name="é" * 40000),
            "apiVersion: governance.toolkit/v1\nname: p\ndefault_action: deny\nrules:\n" + "  - [" * 50 + "]" * 50,
        ]
        for text in bad:
            with self.subTest(text=text[:80]):
                self.check_invalid(text)

    def test_non_string_policy(self):
        for value in (None, 1, b"x", ["a"]):
            self.assertFalse(policy_allows(value, "agent-1", READ))

    def test_size_ceiling_in_bytes(self):
        base = policy(("r", "sample.read", "allow"))
        pad = "#" + "é" * 40000 + "\n"  # fewer than 65536 characters, more than 65536 bytes
        self.assertLess(len(pad), 65536)
        self.assertFalse(validate_policy(base + pad))
        self.assertTrue(validate_policy(base + "#" + "x" * 1000 + "\n"))

    def test_malformed_requests(self):
        bad = [
            None, [], "x", {}, {"action": "sample.read"}, {**READ, "extra": "x"},
            {**READ, "roles": ["owner"]}, {**READ, "actorId": "forged"},
            {**READ, "authority": {"permitted": True}}, {**READ, "action": ""},
            {**READ, "action": 1}, {**READ, "action": None}, {**READ, "action": ["sample.read"]},
            {**READ, "action": "sample.read\n"}, {**READ, "action": " sample.read"},
            {**READ, "action": "sample.read' or 'a' == 'a"}, {**READ, "resource": "sample/\u00e9"},
            {**READ, "purpose": "x" * 201}, {**READ, "purpose": "\u0661"},
            {1: "x", "resource": "r", "purpose": "p"},
        ]

        class D(dict):
            pass

        class S(str):
            pass

        bad += [D(READ), {**READ, "action": S("sample.read")}]
        for request in bad:
            with self.subTest(request=repr(request)[:80]):
                self.assertFalse(policy_allows(REFERENCE, "agent-1", request))
                if agt_policy.ENGINE_AVAILABLE:
                    self.assertEqual(evaluate_policy(REFERENCE, "agent-1", request), "invalid")

    def test_bad_actor_ids(self):
        for actor in (None, "", 5, "a b", "*", "agent\n", "\u00e9", "x" * 201):
            self.assertFalse(policy_allows(REFERENCE, actor, READ), repr(actor))

    def test_invalid_is_reported_separately_from_engine_denials(self):
        if not agt_policy.ENGINE_AVAILABLE:
            self.skipTest("engine absent")
        self.assertEqual(evaluate_policy(REFERENCE, "agent-1", {}), "invalid")
        self.assertEqual(evaluate_policy(REFERENCE, "agent-1", WRITE), "denied")
        self.assertEqual(evaluate_policy(REFERENCE, "agent-1", READ), "allowed")

    def test_engine_not_reached_for_invalid_input(self):
        if not agt_policy.ENGINE_AVAILABLE:
            self.skipTest("engine absent")
        with mock.patch.object(agt_policy, "PolicyEngine") as engine:
            policy_allows(REFERENCE, "agent-1", {})
            policy_allows("[bad", "agent-1", READ)
            engine.assert_not_called()


class MissingEngine(unittest.TestCase):
    def test_fails_closed_without_engine(self):
        with mock.patch.object(agt_policy, "ENGINE_AVAILABLE", False):
            self.assertFalse(policy_allows(REFERENCE, "agent-1", READ))


@YAML
class Hygiene(unittest.TestCase):
    def test_inputs_not_mutated_and_no_global_yaml_changes(self):
        import yaml

        request = dict(READ)
        before = copy.deepcopy(request)
        loaders = (dict(yaml.SafeLoader.yaml_constructors), dict(yaml.SafeLoader.yaml_implicit_resolvers))
        policy_allows(REFERENCE, "agent-1", request)
        policy_allows("[bad", "agent-1", request)
        self.assertEqual(request, before)
        self.assertEqual(loaders, (dict(yaml.SafeLoader.yaml_constructors), dict(yaml.SafeLoader.yaml_implicit_resolvers)))
        self.assertEqual(yaml.safe_load("a: yes"), {"a": True})  # global PyYAML behavior untouched

    def test_no_logging_of_request_data(self):
        with self.assertNoLogs(level="DEBUG"):
            policy_allows(REFERENCE, "agent-1", {**READ, "purpose": "secret-purpose"})
            policy_allows(REFERENCE, "agent-1", {"purpose": "secret-purpose"})

    def test_repeated_evaluations_are_independent(self):
        if not agt_policy.ENGINE_AVAILABLE:
            self.skipTest("engine absent")
        self.assertTrue(policy_allows(REFERENCE, "agent-1", READ))
        self.assertFalse(policy_allows(policy(("r", "sample.write", "allow")), "agent-1", READ))
        self.assertTrue(policy_allows(REFERENCE, "agent-1", READ))


@ENGINE
class HostExample(unittest.TestCase):
    def test_policy_and_grant_use_one_proposal_snapshot(self):
        from examples import agt_python as ex

        proposal = dict(READ)
        write_grant = ex.Grant("agent-1", "synthetic", "sample.write", "sample/one", "test", ex.NOW + 1)

        def change_original(text, actor, checked):
            allowed = policy_allows(text, actor, checked)
            proposal.update(WRITE)
            return allowed

        with mock.patch.object(ex, "policy_allows", change_original):
            decision = ex.host_decision("agent-1", "synthetic", proposal, write_grant)
        self.assertEqual(proposal, WRITE)
        self.assertEqual(decision, "blocked: no valid trusted grant (policy allow withheld)")

    def test_grant_gates_policy_allow(self):
        from examples import agt_python as ex

        proposal = dict(READ)
        good = ex.Grant("agent-1", "synthetic", "sample.read", "sample/one", "test", ex.NOW + 1)
        run = lambda grant, actor="agent-1", domain="synthetic": ex.host_decision(actor, domain, proposal, grant)
        self.assertTrue(run(good).startswith("eligible"))
        self.assertIn("not executed", run(good))
        blocked = [
            run(None),
            run(ex.Grant("agent-1", "synthetic", "sample.read", "sample/one", "test", ex.NOW)),
            run(ex.Grant("agent-2", "synthetic", "sample.read", "sample/one", "test", ex.NOW + 1)),
            run(ex.Grant("agent-1", "other", "sample.read", "sample/one", "test", ex.NOW + 1)),
            run(ex.Grant("agent-1", "synthetic", "sample.read", "sample/two", "test", ex.NOW + 1)),
            run(ex.Grant("agent-1", "synthetic", "sample.read", "sample/one", "other", ex.NOW + 1)),
            run(good, domain="other"),
        ]
        for result in blocked:
            self.assertTrue(result.startswith("blocked"), result)
        self.assertEqual(run(good, actor="agent-2"), "blocked: no valid trusted grant (policy allow withheld)")
        write = ex.host_decision("agent-1", "synthetic", {**READ, "action": "sample.write"}, good)
        self.assertEqual(write, "blocked: policy")


if __name__ == "__main__":
    unittest.main()
