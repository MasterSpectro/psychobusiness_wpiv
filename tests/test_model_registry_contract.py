"""Metadata-only tests for the Psychobusiness model registry contract."""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "psychobusiness-model-contract.schema.json"


def synthetic_model():
    return {
        "contract_version": "0.1.0",
        "model_id": "SYNTHETIC.PERSISTENCE.001",
        "name": "Synthetic persistence baseline",
        "family": "persistence",
        "purpose": "predictive",
        "target": {
            "variable_id": "synthetic_target",
            "definition": "Synthetic target used only to test metadata validation.",
            "unit": "index points",
            "frequency": "monthly",
            "forecast_horizon": 1,
            "horizon_unit": "months",
        },
        "population": {
            "geography": "Synthetic",
            "population_definition": "Synthetic observations only",
            "analysis_unit": "country",
        },
        "inputs": [{
            "variable_id": "synthetic_lagged_target",
            "role": "lagged_target",
            "availability_status": "verified_at_origin",
            "availability_timestamp_field": "synthetic_release_date",
            "publication_lag_policy": "Available before the forecast origin",
        }],
        "temporal_protocol": {
            "origin_definition": "Synthetic monthly forecast origin",
            "availability_gate": "required_and_passed",
            "vintage_policy": "real_time_vintages",
            "leakage_tests": ["reject future-dated predictors"],
        },
        "validation": {
            "design": "rolling_origin",
            "train_validation_test_separation": True,
            "common_origins": True,
            "external_validation_status": "not_attempted",
        },
        "benchmarking": {
            "required_baselines": ["persistence"],
            "metrics": ["mae", "rmse"],
            "comparison_status": "not_run",
        },
        "uncertainty": {
            "prediction_interval_status": "not_available",
            "calibration_status": "not_evaluated",
            "parameter_uncertainty": False,
            "model_uncertainty": False,
            "scenario_uncertainty": False,
        },
        "ensemble_role": {
            "member_of_ensemble": False,
            "combination_method": "none",
            "dependence_assessment": "not_applicable",
        },
        "governance": {
            "data_rights_review": "not_reviewed",
            "microdata_in_repository": False,
            "individual_identifiers_in_repository": False,
            "reproducible_artifacts": "partial",
        },
        "maturity": "synthetic_tested",
        "evidence": {
            "status": "synthetic_tested",
            "dataset_vintage": None,
            "run_reference": None,
            "limitations": ["Synthetic metadata only; no empirical performance claim."],
        },
    }


def validate_predictive_semantics(record):
    """Cross-field rules not conveniently expressed by the JSON Schema."""
    if record["purpose"] != "predictive":
        return
    if record["temporal_protocol"]["availability_gate"] != "required_and_passed":
        raise ValueError("Predictive records require a passed temporal availability gate.")
    if record["validation"]["design"] in {"random_split_descriptive_only", "none"}:
        raise ValueError("Predictive records require a time/group-aware validation design.")
    if not record["validation"]["train_validation_test_separation"]:
        raise ValueError("Predictive records require separated train/validation/test data.")
    if not record["validation"]["common_origins"]:
        raise ValueError("Model comparisons require common forecast origins.")
    if any(item["availability_status"] != "verified_at_origin"
           for item in record["inputs"]
           if item["role"] != "identifier_for_grouping"):
        raise ValueError("Every predictive input must be verified at the forecast origin.")


class ModelRegistryContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def assert_record_valid(self, record):
        self.validator.validate(record)
        validate_predictive_semantics(record)

    def test_synthetic_model_record_is_valid(self):
        self.assert_record_valid(synthetic_model())

    def test_rejects_microdata_in_repository(self):
        record = synthetic_model()
        record["governance"]["microdata_in_repository"] = True
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_rejects_unverified_temporal_gate_for_predictive_model(self):
        record = synthetic_model()
        record["temporal_protocol"]["availability_gate"] = "required_but_unverified"
        with self.assertRaisesRegex(ValueError, "passed temporal availability gate"):
            self.assert_record_valid(record)

    def test_rejects_predictor_without_verified_release_time(self):
        record = synthetic_model()
        record["inputs"][0]["availability_status"] = "unverified"
        with self.assertRaisesRegex(ValueError, "verified at the forecast origin"):
            self.assert_record_valid(record)

    def test_rejects_random_split_for_predictive_model(self):
        record = synthetic_model()
        record["validation"]["design"] = "random_split_descriptive_only"
        with self.assertRaisesRegex(ValueError, "time/group-aware"):
            self.assert_record_valid(record)

    def test_rejects_non_common_forecast_origins(self):
        record = synthetic_model()
        record["validation"]["common_origins"] = False
        with self.assertRaisesRegex(ValueError, "common forecast origins"):
            self.assert_record_valid(record)

    def test_rejects_missing_baseline(self):
        record = synthetic_model()
        record["benchmarking"]["required_baselines"] = []
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_rejects_unknown_model_family(self):
        record = synthetic_model()
        record["family"] = "magic_forecaster"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_rejects_unknown_properties(self):
        record = synthetic_model()
        record["unreviewed_field"] = "not allowed"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_rejects_individual_identifiers(self):
        record = synthetic_model()
        record["governance"]["individual_identifiers_in_repository"] = True
        self.assertTrue(list(self.validator.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
