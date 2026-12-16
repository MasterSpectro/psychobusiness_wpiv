import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from survey_weighted_ols import fit_weighted_ols


class SurveyWeightedOLSTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            SimpleNamespace(x=float(x), target_next=1.0 + 2.0 * x)
            for x in range(6)
        ]

    def test_equal_weights_recover_linear_relationship(self):
        result = fit_weighted_ols(self.rows, ("x",), [1] * len(self.rows))
        self.assertAlmostEqual(result["coefficients"][0], 1.0, places=5)
        self.assertAlmostEqual(result["coefficients"][1], 2.0, places=5)
        self.assertAlmostEqual(result["effective_sample_size"], 6.0)

    def test_weight_scale_does_not_change_coefficients(self):
        a = fit_weighted_ols(self.rows, ("x",), [1, 2, 1, 2, 1, 2])
        b = fit_weighted_ols(self.rows, ("x",), [10, 20, 10, 20, 10, 20])
        for left, right in zip(a["coefficients"], b["coefficients"]):
            self.assertAlmostEqual(left, right, places=8)

    def test_effective_sample_size_reflects_unequal_weights(self):
        result = fit_weighted_ols(self.rows, ("x",), [1, 1, 1, 1, 1, 10])
        self.assertLess(result["effective_sample_size"], 6.0)
        self.assertEqual(result["n_positive_weight"], 6)

    def test_rejects_invalid_weights(self):
        for weights in ([1, 1], [1, 1, 1, 1, 1, -1],
                        [1, 1, 1, 1, 1, float("nan")],
                        [0, 0, 0, 0, 0, 0]):
            with self.subTest(weights=weights):
                with self.assertRaises(ValueError):
                    fit_weighted_ols(self.rows, ("x",), weights)

    def test_rejects_insufficient_positive_weight_rows(self):
        with self.assertRaises(ValueError):
            fit_weighted_ols(self.rows, ("x",), [1, 1, 0, 0, 0, 0])

    def test_default_is_unregularized_weighted_least_squares(self):
        result = fit_weighted_ols(self.rows, ("x",), [1] * len(self.rows))
        self.assertAlmostEqual(result["coefficients"][0], 1.0, places=10)
        self.assertAlmostEqual(result["coefficients"][1], 2.0, places=10)
        self.assertEqual(result["ridge_penalty"], 0.0)

    def test_ridge_penalty_is_explicit_and_changes_slopes(self):
        plain = fit_weighted_ols(self.rows, ("x",), [1] * len(self.rows))
        regularized = fit_weighted_ols(
            self.rows, ("x",), [1] * len(self.rows), ridge_penalty=10.0
        )
        self.assertLess(regularized["coefficients"][1], plain["coefficients"][1])
        self.assertEqual(regularized["ridge_penalty"], 10.0)

    def test_rejects_invalid_ridge_penalty(self):
        for penalty in (-1.0, float("nan"), float("inf")):
            with self.subTest(penalty=penalty):
                with self.assertRaises(ValueError):
                    fit_weighted_ols(
                        self.rows, ("x",), [1] * len(self.rows),
                        ridge_penalty=penalty,
                    )



if __name__ == "__main__":
    unittest.main()
