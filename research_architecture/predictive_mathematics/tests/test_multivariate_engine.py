import sys
import unittest
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multivariate_engine import (
    BASE_FEATURES, evaluate_multivariate, generate_multivariate_panel,
    run_dgp_suite, _linear_drift_forecast,
)


class MultivariateEngineTests(unittest.TestCase):
    def test_declared_dgp_suite_and_reproducibility(self):
        a = generate_multivariate_panel(n=90, seed=77, scenario="shared_signal")
        b = generate_multivariate_panel(n=90, seed=77, scenario="shared_signal")
        self.assertEqual(a, b)
        self.assertEqual(len(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]), 10)
        self.assertIn("institutional_trust", BASE_FEATURES["M0_MACRO"])
        self.assertIn("belief_polarization", BASE_FEATURES["M2_JOINT_DISTRIBUTION"])

    def test_separates_predictor_and_outcome_dimensions(self):
        rows = generate_multivariate_panel(n=100, seed=4, scenario="independent_dimensions")
        one = evaluate_multivariate(rows, min_train=30, step=5, targets=("outcome_economic",))
        both = evaluate_multivariate(rows, min_train=30, step=5)
        self.assertEqual(one["outcome_dimension"], "one_or_multiple_outcomes_scored_separately")
        self.assertIn("outcome_economic", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertNotIn("outcome_financial", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertNotIn("normalized_joint_rmse", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertIn("outcome_financial", both["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertEqual(both["predictor_dimension"], "multivariate_vector_and_single_feature_ablations")

    def test_linear_drift_uses_training_only_linear_trend(self):
        rows = generate_multivariate_panel(n=90, seed=32, scenario="null")
        linear_rows = [replace(row, outcome_economic=2.0 * row.time + 3.0) for row in rows[:40]]
        self.assertAlmostEqual(_linear_drift_forecast(linear_rows, "outcome_economic", 40), 83.0)

    def test_naive_baselines_share_all_forecast_origins(self):
        rows = generate_multivariate_panel(n=100, seed=31, scenario="shared_signal")
        result = evaluate_multivariate(rows, min_train=30, step=5)
        expected_n = len(result["origins"])
        for name in ("NAIVE_PERSISTENCE", "NAIVE_EXPANDING_MEAN", "NAIVE_DRIFT_LINEAR_TREND"):
            self.assertIn(name, result["models"])
            for target in ("outcome_economic", "outcome_financial"):
                self.assertEqual(result["models"][name][target]["n"], expected_n)
                self.assertGreaterEqual(result["models"][name][target]["mae"], 0.0)
                self.assertGreaterEqual(result["models"][name][target]["rmse"], 0.0)
        self.assertIn("NAIVE_EXPANDING_MEAN", result["naive_baselines"][1])
        self.assertIn("NAIVE_DRIFT_LINEAR_TREND", result["naive_baselines"][2])

    def test_results_are_marked_unverified_without_availability_timestamps(self):
        rows = generate_multivariate_panel(n=90, seed=41, scenario="shared_signal")
        result = evaluate_multivariate(rows, min_train=30, step=10)
        self.assertEqual(result["forecast_readiness"], "unverified")
        self.assertEqual(result["prediction_interpretation"],
                         "contemporaneous_conditional_estimation_not_an_operational_forecast")

    def test_availability_gate_accepts_predictors_known_at_origin(self):
        rows = generate_multivariate_panel(n=90, seed=42, scenario="shared_signal")
        features = set(name for block in BASE_FEATURES.values() for name in block)
        availability = {name: [row.time - 1 for row in rows] for name in features}
        result = evaluate_multivariate(rows, min_train=30, step=10,
                                       availability_by_feature=availability)
        self.assertEqual(result["forecast_readiness"], "passed")
        self.assertEqual(result["availability_audit"]["n_violations"], 0)
        self.assertEqual(result["prediction_interpretation"],
                         "forecast_eligible_on_temporally_audited_inputs")

    def test_availability_gate_rejects_late_and_missing_predictor_dates(self):
        rows = generate_multivariate_panel(n=90, seed=43, scenario="shared_signal")
        features = set(name for block in BASE_FEATURES.values() for name in block)
        availability = {name: [row.time - 1 for row in rows] for name in features}
        availability["belief_confidence"][30] = rows[30].time
        with self.assertRaisesRegex(ValueError, "temporal availability audit failed"):
            evaluate_multivariate(rows, min_train=30, step=10,
                                  availability_by_feature=availability)
        del availability["belief_uncertainty"]
        with self.assertRaisesRegex(ValueError, "availability timestamps missing"):
            evaluate_multivariate(rows, min_train=30, step=10,
                                  availability_by_feature=availability)

    def test_single_feature_ablation_and_macro_baseline_are_present(self):
        rows = generate_multivariate_panel(n=100, seed=5, scenario="suppressor")
        result = evaluate_multivariate(rows, min_train=30, step=5)
        self.assertIn("M0_MACRO", result["models"])
        self.assertIn("SINGLE_BELIEF_CONFIDENCE", result["models"])
        self.assertIn("M1_MACRO_PLUS_PSYCH_VECTOR", result["models"])
        self.assertIn("normalized_joint_rmse", result["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])

    def test_shared_selection_multitask_group_lasso_is_scored(self):
        rows = generate_multivariate_panel(n=100, seed=19, scenario="independent_dimensions")
        result = evaluate_multivariate(rows, min_train=30, step=10)
        model = result["models"]["M1_MULTI_TASK_GROUP_LASSO"]
        self.assertIn("outcome_economic", model)
        self.assertIn("outcome_financial", model)
        self.assertIn("normalized_joint_rmse", model)
        self.assertEqual(result["multi_task_model"],
                         "row_group_lasso_shared_feature_selection_across_outcomes")

    def test_deterministic_suite_contract(self):
        result = run_dgp_suite(n=90, seeds=1, min_train=30, step=10)
        self.assertEqual(result["n_scenarios"], 10)
        self.assertEqual(result["n_cells"], 10)
        self.assertEqual(result["status"], "synthetic_software_stress_test")

    def test_rejects_unsorted_duplicate_and_nonfinite_panel_values(self):
        rows = generate_multivariate_panel(n=90, scenario="null")
        with self.assertRaises(ValueError):
            evaluate_multivariate([rows[1], rows[0]] + rows[2:], min_train=30)
        duplicated = [rows[0], replace(rows[1], time=rows[0].time)] + rows[2:]
        with self.assertRaises(ValueError):
            evaluate_multivariate(duplicated, min_train=30)
        invalid = [replace(rows[0], belief_uncertainty=float("nan"))] + rows[1:]
        with self.assertRaises(ValueError):
            evaluate_multivariate(invalid, min_train=30)

    def test_rejects_invalid_panel_and_target(self):
        with self.assertRaises(ValueError):
            generate_multivariate_panel(n=20, scenario="null")
        rows = generate_multivariate_panel(n=90, scenario="null")
        with self.assertRaises(ValueError):
            evaluate_multivariate(rows, min_train=30, targets=("invented_target",))


if __name__ == "__main__":
    unittest.main()
