import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.ppm_v2_forecasting import (
    forecast_drift, forecast_expanding_mean, forecast_naive_last,
    forecast_ridge_prototype, score_common_forecasts,
)


class PPMV2ForecastingTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"target": 2.0, "x": 1.0, "d": 0.0},
            {"target": 4.0, "x": 2.0, "d": 1.0},
            {"target": 6.0, "x": 3.0, "d": 0.0},
            {"target": 8.0, "x": 4.0, "d": 1.0},
        ]

    def test_naive_last(self):
        self.assertEqual(forecast_naive_last(self.rows), 8.0)

    def test_expanding_mean(self):
        self.assertEqual(forecast_expanding_mean(self.rows), 5.0)

    def test_drift(self):
        self.assertAlmostEqual(forecast_drift(self.rows), 10.0)

    def test_ridge_is_finite_and_training_only_scaled(self):
        r = forecast_ridge_prototype(self.rows, {"x": 5.0, "d": 0.0}, ["x", "d"], penalty=1.0)
        self.assertTrue(math_is_finite(r["point"]))
        self.assertEqual(r["training_feature_means"], [2.5, 0.5])
        self.assertEqual(r["status"], "synthetic_prototype_not_locked")

    def test_ridge_rejects_small_training_set(self):
        with self.assertRaises(ValueError):
            forecast_ridge_prototype(self.rows[:2], {"x": 2, "d": 1}, ["x", "d"])

    def test_ridge_rejects_missing_origin_feature(self):
        with self.assertRaisesRegex(ValueError, "origin_feature_missing"):
            forecast_ridge_prototype(self.rows, {"x": 5}, ["x", "d"])

    def test_common_origin_scoring(self):
        actual = {"a": 1, "b": 2, "c": 3}
        forecasts = {"m1": {"a": 1, "b": 3, "c": 100},
                     "m2": {"a": 2, "b": 2}}
        r = score_common_forecasts(actual, forecasts)
        self.assertEqual(r["origins"], ["a", "b"])
        self.assertEqual(r["common_origin_count"], 2)
        self.assertAlmostEqual(r["models"]["m1"]["mae"], 0.5)
        self.assertAlmostEqual(r["models"]["m2"]["mae"], 0.5)

    def test_scoring_rejects_nonfinite_values(self):
        with self.assertRaises(ValueError):
            score_common_forecasts({"a": float("nan")}, {"m": {"a": 1}})


def math_is_finite(value):
    import math
    return math.isfinite(value)


if __name__ == "__main__":
    unittest.main()
