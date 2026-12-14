"""Deterministic contract and workflow-gate tests for Psychobusiness V1."""
import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
FIXTURES = Path(__file__).parent / "fixtures"
TRANSITIONS = {
    "proposed": {"in_progress", "needs_source", "rejected"},
    "in_progress": {"needs_source", "under_critique", "under_audit", "rejected"},
    "needs_source": {"in_progress", "rejected"},
    "under_critique": {"in_progress", "under_audit", "rejected"},
    "under_audit": {"in_progress", "accepted_provisional", "rejected"},
    "accepted_provisional": {"accepted", "rejected", "superseded"},
    "accepted": {"superseded"}, "rejected": {"superseded"}, "superseded": set(),
}
def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))
def validator(name):
    schema = load_json(CONTRACTS / name)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())
def transition_allowed(current, target):
    return target in TRANSITIONS.get(current, set())
class ContractValidationTests(unittest.TestCase):
    def test_task_valid_fixture_passes(self):
        self.assertEqual(list(validator("task.schema.json").iter_errors(load_json(FIXTURES / "task.valid.json"))), [])
    def test_task_missing_sha256_is_rejected(self):
        self.assertTrue(list(validator("task.schema.json").iter_errors(load_json(FIXTURES / "task.invalid_missing_sha256.json"))))
    def test_agent_output_valid_fixture_passes(self):
        self.assertEqual(list(validator("agent-output.schema.json").iter_errors(load_json(FIXTURES / "agent_output.valid.json"))), [])
    def test_causal_claim_without_identification_record_is_rejected(self):
        errors = list(validator("agent-output.schema.json").iter_errors(load_json(FIXTURES / "agent_output.invalid_causal_without_identification.json")))
        self.assertTrue(errors)
        self.assertTrue(any("identification_record" in str(error) for error in errors))
    def test_predictive_mathematics_agent_is_in_contract(self):
        task = load_json(FIXTURES / "task.valid.json")
        task["lead_agent"] = "predictive_mathematics"
        self.assertEqual(list(validator("task.schema.json").iter_errors(task)), [])
    def test_under_audit_cannot_jump_to_accepted(self):
        self.assertFalse(transition_allowed("under_audit", "accepted"))
        self.assertTrue(transition_allowed("under_audit", "accepted_provisional"))
    def test_accepted_state_only_allows_supersession(self):
        self.assertFalse(transition_allowed("accepted", "in_progress"))
        self.assertTrue(transition_allowed("accepted", "superseded"))
    def test_superseded_is_terminal(self):
        self.assertFalse(transition_allowed("superseded", "in_progress"))
        self.assertFalse(transition_allowed("superseded", "accepted"))
if __name__ == "__main__":
    unittest.main()
