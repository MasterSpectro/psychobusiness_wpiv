"""Contract-schema regression tests; fixtures are metadata-only and synthetic."""
import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "psychobusiness-indicator-contract.schema.json"


def valid_synthetic_contract():
    return {
        "contract_version": "0.1.0",
        "indicator_id": "CES-01",
        "name": "Synthetic weighted mean",
        "construct": {
            "definition": "Synthetic example of a weighted expectation mean.",
            "interpretation": "Descriptive population-level expectation.",
            "not_interpretable_as": ["real household expenditure", "causal effect"],
        },
        "source": {
            "provider": "Synthetic test fixture",
            "dataset": "No dataset; metadata-only fixture",
            "release_or_version": "synthetic-1",
            "documentation_uri": "https://example.org/synthetic",
            "access_class": "synthetic",
            "rights_review": "not_reviewed",
            "citation_requirements": [],
        },
        "population": {
            "unit": "household",
            "target_population": "Synthetic households only",
            "geography": "Synthetic",
            "subgroup_definition": None,
        },
        "time": {
            "reference_period": "synthetic period",
            "frequency": "monthly",
            "fieldwork_date_field": "fieldwork_date",
            "release_date_field": "release_date",
        },
        "inputs": [{
            "variable": "synthetic_y",
            "role": "outcome",
            "unit": "percent",
            "valid_domain": "[-100, 100]",
            "missing_codes": [-999],
            "availability": "verified_for_release",
        }, {
            "variable": "synthetic_weight",
            "role": "weight",
            "unit": "positive relative weight",
            "valid_domain": "finite and strictly positive",
            "missing_codes": [],
            "availability": "verified_for_release",
        }],
        "estimator": {
            "formula": "sum(w*y)/sum(w)",
            "weight_variable": "synthetic_weight",
            "denominator": "sum of weights for valid synthetic_y",
            "quantile_method": None,
            "variance_method": "not_estimated",
            "implementation_reference": None,
        },
        "missing_data": {
            "policy": "exclude_with_report",
            "invalid_response_reporting": True,
            "imputation": "none",
        },
        "survey_design": {
            "weights": "verified",
            "strata": "unverified",
            "psu": "unverified",
            "replicate_weights": "unverified",
            "design_inference_status": "descriptive_only",
        },
        "outputs": ["weighted_mean"],
        "availability_at_forecast_origin": {
            "timestamp_field": "release_date",
            "release_lag_policy": "available no later than forecast origin",
            "leakage_test_required": True,
        },
        "governance": {
            "microdata_in_repository": False,
            "individual_identifiers_in_repository": False,
            "commercial_use_status": "not_assessed",
            "aggregate_disclosure_review": "pending",
        },
        "maturity": "M0",
        "evidence": {
            "status": "specification_only",
            "tests": ["schema-valid synthetic metadata fixture"],
            "empirical_validation": "none",
            "external_replication": "none",
            "limitations": ["synthetic metadata only; no empirical claim"],
        },
    }


class IndicatorContractSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema, format_checker=FormatChecker()
        )

    def test_synthetic_contract_is_valid(self):
        self.validator.validate(valid_synthetic_contract())

    def test_rejects_microdata_in_repository(self):
        contract = valid_synthetic_contract()
        contract["governance"]["microdata_in_repository"] = True
        self.assertTrue(list(self.validator.iter_errors(contract)))

    def test_rejects_individual_identifiers_in_repository(self):
        contract = valid_synthetic_contract()
        contract["governance"]["individual_identifiers_in_repository"] = True
        self.assertTrue(list(self.validator.iter_errors(contract)))

    def test_rejects_missing_temporal_leakage_gate(self):
        contract = valid_synthetic_contract()
        contract["availability_at_forecast_origin"]["leakage_test_required"] = False
        self.assertTrue(list(self.validator.iter_errors(contract)))

    def test_rejects_unknown_indicator_id(self):
        contract = valid_synthetic_contract()
        contract["indicator_id"] = "CES-99"
        self.assertTrue(list(self.validator.iter_errors(contract)))

    def test_rejects_unreviewed_unknown_properties(self):
        contract = valid_synthetic_contract()
        contract["unreviewed_field"] = "must not pass silently"
        self.assertTrue(list(self.validator.iter_errors(contract)))


if __name__ == "__main__":
    unittest.main()
