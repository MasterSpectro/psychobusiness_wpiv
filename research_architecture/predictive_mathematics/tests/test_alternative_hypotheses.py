import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from alternative_hypotheses import (
    MODEL_FEATURES, SCENARIOS, evaluate_candidate,
    generate_alternative_panel, run_alternative_benchmark,
)


class AlternativeHypothesisTests(unittest.TestCase):
    def test_all_predeclared_dgps_generate_valid_rows(self):
        for scenario in SCENARIOS:
            rows = generate_alternative_panel(n=80, seed=11, scenario=scenario)
            self.assertEqual(len(rows), 80)
            self.assertEqual(rows[0].time, 0)
            self.assertTrue(all(row.target_next == rows[i + 1].target_current
                                for i, row in enumerate(rows[:-1])))

    def test_each_candidate_uses_same_forecast_origins(self):
        rows = generate_alternative_panel(n=100, seed=19, scenario="interaction")
        counts = {
            evaluate_candidate(rows, model, min_train=40, step=5)["n_forecasts"]
            for model in MODEL_FEATURES
        }
        self.assertEqual(len(counts), 1)

    def test_model_feature_contracts_are_distinct_and_explicit(self):
        self.assertIn("psych_mean_positive", MODEL_FEATURES["H_THRESHOLD"])
        self.assertIn("x_psych_interaction", MODEL_FEATURES["H_INTERACTION"])
        self.assertIn("psych_sd_post_break", MODEL_FEATURES["H_REGIME"])
        self.assertIn("psych_mean_lag", MODEL_FEATURES["H_LAGGED_STATE"])
        self.assertIn("NAIVE_PERSISTENCE", MODEL_FEATURES)
        self.assertEqual(MODEL_FEATURES["NAIVE_PERSISTENCE"], ())

    def test_benchmark_is_reproducible_and_reports_null(self):
        kwargs = dict(seeds=3, sizes=(80,), base_seed=123, step=5)
        first = run_alternative_benchmark(**kwargs)
        second = run_alternative_benchmark(**kwargs)
        self.assertEqual(first, second)
        self.assertEqual(first["status"], "synthetic_falsification_benchmark")
        self.assertEqual(len(first["results"]), len(SCENARIOS))
        null = [cell for cell in first["results"] if cell["scenario"] == "null"]
        self.assertEqual(len(null), 1)
        self.assertIn("frequency_mae_gain_positive_vs_M0",
                      null[0]["models"]["H_COMBINED"])
        self.assertIn("NAIVE_PERSISTENCE", null[0]["models"])
        self.assertIn("mean_fallback_forecasts_to_M0",
                      null[0]["models"]["H_REGIME"])
        self.assertIn("median_mae_gain_vs_naive",
                      null[0]["models"]["H_COMBINED"])
        self.assertIn("frequency_mae_gain_positive_vs_naive",
                      null[0]["models"]["H_MEAN"])

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            generate_alternative_panel(n=20)
        with self.assertRaises(ValueError):
            generate_alternative_panel(n=80, scenario="invented")
        with self.assertRaises(ValueError):
            run_alternative_benchmark(seeds=1, sizes=(80,))


if __name__ == "__main__":
    unittest.main()
