import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.scientific import (
    effective_sample_size,
    filter_probability_rows,
    fit_ols,
    jensen_shannon_gap,
    normalized_entropy,
    predict,
    safe_mae,
    safe_rmse,
    valid_probability_row,
    weighted_mean_individual_entropy,
    weighted_probability_distribution,
)


class ScientificTests(unittest.TestCase):
    def test_entropy_uniform_is_one(self):
        self.assertAlmostEqual(normalized_entropy([0.25, 0.25, 0.25, 0.25]), 1.0)

    def test_entropy_degenerate_is_zero(self):
        self.assertEqual(normalized_entropy([1, 0, 0]), 0.0)

    def test_entropy_rejects_nan_and_negative(self):
        for values in ([float("nan"), 1], [-0.1, 1.1], [0, 0]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                normalized_entropy(values)

    def test_effective_sample_size(self):
        self.assertAlmostEqual(effective_sample_size([1, 1, 1, 1]), 4.0)
        self.assertAlmostEqual(effective_sample_size([1, 3]), 1.6)

    def test_effective_sample_size_rejects_negative_or_nonfinite(self):
        for weights in ([1, -1], [1, float("inf")]):
            with self.subTest(weights=weights), self.assertRaises(ValueError):
                effective_sample_size(weights)

    def test_weighted_distribution_and_jsd(self):
        rows = [
            {"w": "1", "p1": "100", "p2": "0"},
            {"w": "1", "p1": "0", "p2": "100"},
        ]
        p = weighted_probability_distribution(rows, ["p1", "p2"], "w")
        self.assertAlmostEqual(p[0], 0.5)
        self.assertAlmostEqual(jensen_shannon_gap(rows, ["p1", "p2"], "w"), 1.0)
        self.assertAlmostEqual(weighted_mean_individual_entropy(rows, ["p1", "p2"], "w"), 0.0)

    def test_zero_weight_rows_do_not_change_distribution(self):
        rows = [
            {"w": "1", "p1": "100", "p2": "0"},
            {"w": "0", "p1": "0", "p2": "100"},
        ]
        self.assertEqual(weighted_probability_distribution(rows, ["p1", "p2"], "w"), [1.0, 0.0])

    def test_weighted_calculations_are_stable_for_large_weights(self):
        rows = [
            {"w": "1e308", "p1": "100", "p2": "0"},
            {"w": "1e308", "p1": "0", "p2": "100"},
        ]
        distribution = weighted_probability_distribution(rows, ["p1", "p2"], "w")
        self.assertAlmostEqual(distribution[0], 0.5)
        self.assertAlmostEqual(weighted_mean_individual_entropy(rows, ["p1", "p2"], "w"), 0.0)
        self.assertAlmostEqual(effective_sample_size([1e308, 1e308]), 2.0)

    def test_weighted_functions_reject_negative_weights(self):
        rows = [{"w": "-1", "p1": "100", "p2": "0"}]
        with self.assertRaises(ValueError):
            weighted_probability_distribution(rows, ["p1", "p2"], "w")
        with self.assertRaises(ValueError):
            weighted_mean_individual_entropy(rows, ["p1", "p2"], "w")

    def test_invalid_sum_is_journalled(self):
        rows = [{"p1": "50", "p2": "0"}, {"p1": "100", "p2": "0"}]
        valid, excluded = filter_probability_rows(rows, ["p1", "p2"])
        self.assertEqual(len(valid), 1)
        self.assertEqual(excluded["sum_not_100"], 1)

    def test_nonfinite_probability_is_rejected_and_journalled(self):
        self.assertFalse(valid_probability_row({"p1": "nan", "p2": "0"}, ["p1", "p2"]))
        valid, excluded = filter_probability_rows(
            [{"p1": "inf", "p2": "0"}], ["p1", "p2"]
        )
        self.assertEqual(valid, [])
        self.assertEqual(excluded["non_finite"], 1)

    def test_probability_exclusion_reasons_are_distinct(self):
        rows = [
            {"p1": "", "p2": "100"},
            {"p1": "nan", "p2": "0"},
            {"p1": "120", "p2": "0"},
        ]
        _, excluded = filter_probability_rows(rows, ["p1", "p2"])
        self.assertEqual(excluded["missing_or_non_numeric"], 1)
        self.assertEqual(excluded["non_finite"], 1)
        self.assertEqual(excluded["outside_0_100"], 1)

    def test_metrics_require_equal_nonempty_finite_vectors(self):
        self.assertAlmostEqual(safe_mae([1, 3], [2, 1]), 1.5)
        self.assertAlmostEqual(safe_rmse([1, 3], [2, 1]), (5 / 2) ** 0.5)
        for actual, predicted in (([], []), ([1], []), ([1], [float("nan")])):
            with self.subTest(actual=actual, predicted=predicted):
                with self.assertRaises(ValueError):
                    safe_mae(actual, predicted)

    def test_ols_and_predict_recover_linear_relation(self):
        rows = [{"x": 0, "y": 1}, {"x": 1, "y": 3}, {"x": 2, "y": 5}]
        coefficients = fit_ols(rows, ["x"], "y")
        self.assertAlmostEqual(coefficients["__intercept__"], 1.0)
        self.assertAlmostEqual(coefficients["x"], 2.0)
        self.assertEqual(predict([{"x": 3}], coefficients, ["x"]), [7.0])

    def test_ols_rejects_singular_design(self):
        rows = [{"x": 1, "y": 1}, {"x": 1, "y": 2}]
        with self.assertRaises(ValueError):
            fit_ols(rows, ["x"], "y")


if __name__ == "__main__":
    unittest.main()
