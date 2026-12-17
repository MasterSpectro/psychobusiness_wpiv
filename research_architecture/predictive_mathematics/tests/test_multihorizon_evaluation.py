import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multihorizon_evaluation import audit_multihorizon_comparison


def feature(feature_id):
    return {
        "feature_id": feature_id, "source_id": "fixture",
        "source_version": "v1", "reference_period_end": "2024-01-31",
        "availability_date": "2024-02-15", "date_quality": "exact",
    }


def fixture():
    cases = []
    for horizon, end in ((12, "2025-01-31"), (24, "2026-01-31")):
        cases.append({
            "case_id": f"origin-{horizon}", "origin_date": "2024-02-29",
            "horizon_months": horizon, "target_period_start": "2024-03-01",
            "target_period_end": end, "target_feature_id": "y",
            "feature_metadata": [feature("macro"), feature("psych")],
        })
    runs = {}
    for model in ("B0", "B1", "P1", "P2", "P3"):
        ids = ["macro"] if model in ("B0", "B1") else ["macro", "psych"]
        runs[model] = [
            {"case_id": case["case_id"], "feature_ids": ids,
             "prediction": 1.0, "actual": 1.5}
            for case in cases
        ]
    return cases, runs


class MultiHorizonEvaluationTests(unittest.TestCase):
    def test_common_samples_and_actuals_are_required_and_pass(self):
        cases, runs = fixture()
        result = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertEqual(result["status"], "admissible_for_descriptive_comparison")
        self.assertEqual(result["common_sample_counts_by_horizon"], {"12": 1, "24": 1})
        self.assertEqual(result["inferential_scope"], "descriptive_only_no_inferential_claim")

    def test_missing_case_for_one_model_is_rejected(self):
        cases, runs = fixture()
        runs["P2"] = runs["P2"][:1]
        result = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertEqual(result["status"], "rejected")
        self.assertIn("models_do_not_share_identical_cases_within_each_horizon", result["errors"])

    def test_actual_target_must_be_identical_across_models(self):
        cases, runs = fixture()
        runs["P3"][0]["actual"] = 99.0
        result = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertIn("observed_targets_differ_across_models", result["errors"])

    def test_future_feature_availability_rejected(self):
        cases, runs = fixture()
        cases[0]["feature_metadata"][1]["availability_date"] = "2024-03-01"
        result = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertIn("one_or_more_cases_fail_temporal_admissibility", result["errors"])

    def test_unaudited_predictor_rejected(self):
        cases, runs = fixture()
        runs["P1"][0]["feature_ids"].append("not-audited")
        result = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertTrue(result["model_run_errors"])

    def test_overlapping_target_windows_need_dependence_method(self):
        cases, runs = fixture()
        cases.append({
            "case_id": "second-origin", "origin_date": "2024-03-01",
            "horizon_months": 12, "target_period_start": "2024-03-15",
            "target_period_end": "2025-02-28", "target_feature_id": "y",
            "feature_metadata": [feature("macro"), feature("psych")],
        })
        for model in runs:
            ids = ["macro"] if model in ("B0", "B1") else ["macro", "psych"]
            runs[model].append({
                "case_id": "second-origin", "feature_ids": ids,
                "prediction": 1.1, "actual": 1.5,
            })
        rejected = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24)
        )
        self.assertIn("overlapping_target_windows_require_dependence_aware_inference", rejected["errors"])
        accepted = audit_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24),
            dependence_method="block_bootstrap",
        )
        self.assertEqual(accepted["status"], "admissible_for_descriptive_comparison")
        self.assertEqual(accepted["inferential_scope"], "dependence_method_declared_but_not_computed")

    def test_only_declared_supported_horizons_are_allowed(self):
        cases, runs = fixture()
        with self.assertRaises(ValueError):
            audit_multihorizon_comparison(
                cases=cases, model_runs=runs, horizons=(6, 12)
            )


if __name__ == "__main__":
    unittest.main()
