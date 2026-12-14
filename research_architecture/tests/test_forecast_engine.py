import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from forecast_engine import generate_panel, rolling_origin_splits, compare_models

class ForecastEngineTests(unittest.TestCase):
    def test_rolling_origin_is_strictly_forward(self):
        for train, test in rolling_origin_splits(200, min_train=80, step=3):
            self.assertLess(max(train), min(test))
            self.assertEqual(len(test), 1)

    def test_invalid_splits_are_rejected(self):
        with self.assertRaises(ValueError):
            list(rolling_origin_splits(100, min_train=5))

    def test_all_models_return_same_number_of_forecasts(self):
        results = compare_models(generate_panel(n=220), min_train=100, step=5)
        self.assertEqual([r["model"] for r in results],
                         ["NAIVE_PERSISTENCE", "M0", "M1", "M2", "M3"])
        self.assertEqual(len({r["n_forecasts"] for r in results}), 1)
        self.assertTrue(all(r["n_forecasts"] > 0 for r in results))
        self.assertTrue(all(r["mae"] >= 0 and r["rmse"] >= 0 for r in results))

    def test_null_scenario_does_not_require_psychological_gain(self):
        results = {r["model"]: r for r in compare_models(
            generate_panel(scenario="null"), min_train=160, step=4)}
        self.assertLessEqual(results["M0"]["mae"], results["M2"]["mae"])

    def test_mean_signal_is_detectable_in_weak_mean_scenario(self):
        results = {r["model"]: r for r in compare_models(
            generate_panel(scenario="weak_mean"), min_train=160, step=4)}
        self.assertLess(results["M1"]["mae"], results["M0"]["mae"])

    def test_distribution_signal_is_detectable_in_dispersion_scenario(self):
        results = {r["model"]: r for r in compare_models(
            generate_panel(scenario="dispersion"), min_train=160, step=4)}
        self.assertLess(results["M2"]["mae"], results["M1"]["mae"])

    def test_nonlinear_signal_is_detectable_in_m3(self):
        results = {r["model"]: r for r in compare_models(
            generate_panel(scenario="nonlinear"), min_train=160, step=4)}
        self.assertLess(results["M3"]["mae"], results["M2"]["mae"])

    def test_invalid_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_panel(scenario="unknown")

if __name__ == "__main__":
    unittest.main()
