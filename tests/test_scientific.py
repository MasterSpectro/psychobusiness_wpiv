import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.scientific import (
    effective_sample_size,
    filter_probability_rows,
    jensen_shannon_gap,
    normalized_entropy,
    safe_mae,
    safe_rmse,
    weighted_probability_distribution,
)


class ScientificTests(unittest.TestCase):
    def test_entropy_uniform_is_one(self):
        self.assertAlmostEqual(normalized_entropy([0.25, 0.25, 0.25, 0.25]), 1.0)

    def test_effective_sample_size(self):
        self.assertAlmostEqual(effective_sample_size([1, 1, 1, 1]), 4.0)

    def test_weighted_distribution_and_jsd(self):
        rows = [
            {"w": "1", "p1": "100", "p2": "0"},
            {"w": "1", "p1": "0", "p2": "100"},
        ]
        p = weighted_probability_distribution(rows, ["p1", "p2"], "w")
        self.assertAlmostEqual(p[0], 0.5)
        self.assertAlmostEqual(jensen_shannon_gap(rows, ["p1", "p2"], "w"), 1.0)

    def test_invalid_sum_is_journalled(self):
        rows = [{"p1": "50", "p2": "0"}, {"p1": "100", "p2": "0"}]
        valid, excluded = filter_probability_rows(rows, ["p1", "p2"])
        self.assertEqual(len(valid), 1)
        self.assertEqual(excluded["sum_not_100"], 1)

    def test_non_finite_probability_is_rejected(self):
        valid, excluded = filter_probability_rows(
            [{"p1": "NaN", "p2": "0"}, {"p1": "100", "p2": "0"}], ["p1", "p2"]
        )
        self.assertEqual(len(valid), 1)
        self.assertEqual(excluded["missing_non_numeric_or_non_finite"], 1)

    def test_negative_and_non_finite_weights_are_rejected(self):
        for weights in ([-1, 2], [float("nan"), 1], [float("inf"), 1], [0, 0]):
            with self.subTest(weights=weights):
                with self.assertRaises(ValueError):
                    effective_sample_size(weights)

    def test_weighted_distribution_rejects_invalid_weights(self):
        for weight in ("-1", "NaN", "inf"):
            with self.subTest(weight=weight):
                rows = [{"w": weight, "p1": "100", "p2": "0"}]
                with self.assertRaises(ValueError):
                    weighted_probability_distribution(rows, ["p1", "p2"], "w")

    def test_zero_weight_rows_do_not_change_distribution(self):
        rows = [
            {"w": "1", "p1": "100", "p2": "0"},
            {"w": "0", "p1": "0", "p2": "100"},
        ]
        self.assertEqual(weighted_probability_distribution(rows, ["p1", "p2"], "w"), [1.0, 0.0])

    def test_probability_filter_rejects_invalid_tolerance(self):
        with self.assertRaises(ValueError):
            filter_probability_rows([], ["p1", "p2"], tolerance=float("nan"))
        with self.assertRaises(ValueError):
            filter_probability_rows([], ["p1", "p2"], tolerance=-0.1)

    def test_metrics_reject_mismatched_and_non_finite_inputs(self):
        with self.assertRaises(ValueError):
            safe_mae([1, 2], [1])
        with self.assertRaises(ValueError):
            safe_rmse([1, float("nan")], [1, 2])


if __name__ == "__main__":
    unittest.main()
