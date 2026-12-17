import sys
import unittest
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multivariate_engine import BASE_FEATURES, generate_multivariate_panel
from nested_temporal_comparison import evaluate_nested_temporal_estimators


class NestedTemporalComparisonTests(unittest.TestCase):
    def test_group_ridge_and_null_share_identical_outer_observations(self):
        rows = generate_multivariate_panel(n=80, seed=1401, scenario="shared_signal")
        result = evaluate_nested_temporal_estimators(
            rows,
            features=BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"],
            targets=("outcome_economic", "outcome_financial"),
            outer_min_train=50,
            outer_validation_size=10,
            outer_step=10,
            inner_min_train=12,
            inner_validation_size=10,
            inner_step=10,
        )
        self.assertEqual(result["status"], "completed_nested_temporal_software_comparison")
        self.assertEqual(result["estimators"], [
            "G_GROUP_LASSO", "R_INDEPENDENT", "N_TRAIN_MEAN"
        ])
        self.assertEqual(result["independent_lasso"], "not_implemented_not_compared")
        self.assertEqual(result["outer_split_count"], 3)
        self.assertEqual(result["common_test_observation_count"], 30)
        self.assertEqual(
            {result["results"][name]["outcome_economic"]["n"]
             for name in result["estimators"]}, {30}
        )
        self.assertEqual(
            {result["results"][name]["outcome_financial"]["n"]
             for name in result["estimators"]}, {30}
        )
        self.assertEqual(
            {result["results"][name][target]["n"]
             for name in result["estimators"] for target in result["targets"]}, {30}
        )
        for fold in result["folds"]:
            self.assertLess(fold["train_end_time"], min(fold["test_times"]))
            self.assertTrue(fold["test_times"])
            self.assertGreaterEqual(fold["group_lasso_kkt_residual"], 0.0)

    def test_rejects_overlapping_outer_and_inner_validation_windows(self):
        rows = generate_multivariate_panel(n=90, seed=1403, scenario="null")
        kwargs = dict(
            features=BASE_FEATURES["M0_MACRO"],
            targets=("outcome_economic",),
            outer_min_train=50,
            inner_min_train=12,
        )
        with self.assertRaisesRegex(ValueError, "outer_step"):
            evaluate_nested_temporal_estimators(
                rows, outer_validation_size=5, outer_step=2, **kwargs
            )
        with self.assertRaisesRegex(ValueError, "inner_step"):
            evaluate_nested_temporal_estimators(
                rows, outer_validation_size=5, outer_step=5,
                inner_validation_size=4, inner_step=2, **kwargs
            )

    def test_candidate_search_budgets_are_equal(self):
        from nested_temporal_comparison import RIDGE_RATIO_GRID
        from multivariate_engine import MULTITASK_RATIO_GRID
        self.assertEqual(len(RIDGE_RATIO_GRID), len(MULTITASK_RATIO_GRID))
        self.assertEqual(len(RIDGE_RATIO_GRID), 5)

    def test_rejects_unsorted_or_nonfinite_data(self):
        rows = generate_multivariate_panel(n=90, seed=1402, scenario="null")
        kwargs = dict(
            features=BASE_FEATURES["M0_MACRO"],
            targets=("outcome_economic",),
            outer_min_train=50,
            inner_min_train=15,
        )
        with self.assertRaises(ValueError):
            evaluate_nested_temporal_estimators([rows[1], rows[0]] + rows[2:], **kwargs)
        invalid = [replace(rows[0], macro_growth=float("nan"))] + rows[1:]
        with self.assertRaises(ValueError):
            evaluate_nested_temporal_estimators(invalid, **kwargs)


if __name__ == "__main__":
    unittest.main()
