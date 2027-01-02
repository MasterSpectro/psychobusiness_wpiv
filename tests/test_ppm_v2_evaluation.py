import unittest

from wpiv.ppm_v2_evaluation import evaluate_forecasts


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.actuals = {"o1": 10, "o2": 12, "o3": 14, "unused": 20}
        self.forecasts = {
            "A": {"o1": 9, "o2": 13, "o3": {"point": 15, "lower": 13, "upper": 17},
                  "extra": 1},
            "B": {"o1": 10, "o2": 10, "o3": {"point": 13, "lower": 11, "upper": 15}},
        }

    def test_common_origins_and_point_metrics(self):
        result = evaluate_forecasts(self.actuals, self.forecasts)
        self.assertEqual(result["common_origin_count"], 3)
        self.assertEqual(result["common_origins"], ["o1", "o2", "o3"])
        self.assertEqual(result["excluded_actual_origins"], ["unused"])
        self.assertEqual(result["excluded_model_origins"]["A"], ["extra"])
        self.assertAlmostEqual(result["models"]["A"]["mae"], 1.0)
        self.assertAlmostEqual(result["models"]["A"]["rmse"], 1.0)
        self.assertAlmostEqual(result["models"]["A"]["mean_error_forecast_minus_actual"], 0.0)

    def test_pairwise_direction_and_bootstrap(self):
        result = evaluate_forecasts(self.actuals, self.forecasts, block_length=2,
                                    n_bootstrap=200, seed=7)
        pair = result["pairwise_mae_differences"]["A__vs__B"]
        self.assertAlmostEqual(pair["mean_absolute_error_difference"], -1 / 3)
        self.assertLessEqual(pair["bootstrap_ci"]["lower"],
                             pair["bootstrap_ci"]["upper"])
        self.assertFalse(pair["bootstrap_ci"]["causal_interpretation"])

    def test_interval_coverage_and_width_reported_separately(self):
        result = evaluate_forecasts(self.actuals, self.forecasts)
        interval = result["models"]["A"]["interval"]
        self.assertEqual(interval["n_intervals"], 1)
        self.assertEqual(interval["n_common_origins_without_interval"], 2)
        self.assertEqual(interval["empirical_coverage"], 0.0)
        self.assertEqual(interval["mean_interval_width"], 4.0)
        self.assertIsNone(interval["nominal_level"])

    def test_scalar_forecasts_have_no_interval_metrics(self):
        scalar = {m: {o: v["point"] if isinstance(v, dict) else v
                      for o, v in rows.items() if o != "extra"}
                  for m, rows in self.forecasts.items()}
        result = evaluate_forecasts(self.actuals, scalar)
        self.assertIsNone(result["models"]["A"]["interval"])

    def test_no_common_origins_rejected(self):
        with self.assertRaisesRegex(ValueError, "no_common_forecast_origins"):
            evaluate_forecasts({"a": 1}, {"A": {"b": 1}, "B": {"c": 2}})

    def test_missing_point_rejected(self):
        with self.assertRaisesRegex(ValueError, "forecast_point_missing"):
            evaluate_forecasts({"o": 1}, {"A": {"o": {}}, "B": {"o": 1}})

    def test_unpaired_or_reversed_bounds_rejected(self):
        with self.assertRaisesRegex(ValueError, "interval_bounds_must_be_paired"):
            evaluate_forecasts({"o": 1}, {"A": {"o": {"point": 1, "lower": 0}},
                                          "B": {"o": 1}})
        with self.assertRaisesRegex(ValueError, "interval_lower_exceeds_upper"):
            evaluate_forecasts({"o": 1}, {"A": {"o": {"point": 1, "lower": 2, "upper": 0}},
                                          "B": {"o": 1}})

    def test_nonfinite_forecast_rejected(self):
        with self.assertRaisesRegex(ValueError, "must_be_finite"):
            evaluate_forecasts({"o": 1}, {"A": {"o": float("nan")},
                                          "B": {"o": 1}})

    def test_provenance_is_not_claimed_verified(self):
        result = evaluate_forecasts({"o": 1}, {"A": {"o": 1}, "B": {"o": 2}},
                                    provenance={"target_id": "UNDECIDED"})
        self.assertEqual(result["provenance"]["target_id"], "UNDECIDED")
        self.assertIn("not_performed", result["provenance_verification"])

    def test_at_least_two_models_required(self):
        with self.assertRaisesRegex(ValueError, "at_least_two_models_required"):
            evaluate_forecasts({"o": 1}, {"A": {"o": 1}})


if __name__ == "__main__":
    unittest.main()
