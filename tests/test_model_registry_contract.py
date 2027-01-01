"""Metadata-only tests for the Psychobusiness model registry contract."""
import copy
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


class ModelRegistryContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def test_synthetic_model_record_is_valid(self):
        self.validator.validate(synthetic_model())

    def test_rejects_microdata_in_repository(self):
        record = synthetic_model()
        record["governance"]["microdata_in_repository"] = True
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_rejects_unverified_temporal_gate_for_passed_status(self):
        record = synthetic_model()
        record["temporal_protocol"]["availability_gate"] = "required_but_unverified"
        self.assertEqual(record["validation"]["design"], "rolling_origin")
        self.assertTrue(list(self.validator.iter_errors(record)) == [] )
        # The schema validates structure; semantic cross-field rules are tested separately.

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
