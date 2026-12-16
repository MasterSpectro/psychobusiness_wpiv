import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from forecast_engine import generate_panel, rolling_origin_splits, compare_models, evaluate_final_holdout, fit_ols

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

    def test_zero_effect_and_zero_measurement_noise_match_null_dgp(self):
        null = generate_panel(n=120, seed=19, scenario="null")
        no_effect = generate_panel(
            n=120, seed=19, scenario="weak_mean", effect_scale=0.0
        )
        no_noise = generate_panel(
            n=120, seed=19, scenario="noisy_measure",
            measurement_noise_scale=0.0,
        )
        self.assertEqual(null, no_effect)
        self.assertEqual(null, no_noise)

    def test_effect_and_noise_scales_must_be_non_negative_finite(self):
        for kwargs in (
            {"effect_scale": -0.1},
            {"effect_scale": float("nan")},
            {"measurement_noise_scale": -0.1},
            {"measurement_noise_scale": float("inf")},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    generate_panel(n=100, **kwargs)

    def test_final_holdout_is_strictly_chronological_and_common(self):
        rows = generate_panel(n=200, seed=31, scenario="dispersion")
        result = evaluate_final_holdout(rows, holdout_fraction=0.2)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["n_train"], 160)
        self.assertEqual(result["n_test"], 40)
        self.assertLess(result["train_last_time"], result["cutoff_time"])
        self.assertEqual(
            {v["n_forecasts"] for v in result["models"].values()}, {40}
        )
        self.assertEqual(
            set(result["models"]),
            {"NAIVE_PERSISTENCE", "M0", "M1", "M2", "M3"},
        )

    def test_final_holdout_rejects_invalid_fraction(self):
        rows = generate_panel(n=100, seed=31)
        for fraction in (0.0, 0.05, 0.6):
            with self.subTest(fraction=fraction):
                with self.assertRaises(ValueError):
                    evaluate_final_holdout(rows, holdout_fraction=fraction)

    def test_ols_is_unregularized_by_default(self):
        rows = [
            SimpleNamespace(x=float(x), target_next=1.0 + 2.0 * x)
            for x in range(8)
        ]
        coefficients = fit_ols(rows, ("x",))
        self.assertAlmostEqual(coefficients[0], 1.0, places=10)
        self.assertAlmostEqual(coefficients[1], 2.0, places=10)

    def test_ols_ridge_is_explicit_and_validated(self):
        rows = [
            SimpleNamespace(x=float(x), target_next=1.0 + 2.0 * x)
            for x in range(8)
        ]
        plain = fit_ols(rows, ("x",))
        regularized = fit_ols(rows, ("x",), ridge_penalty=10.0)
        self.assertLess(regularized[1], plain[1])
        for penalty in (-1.0, float("nan"), float("inf")):
            with self.subTest(penalty=penalty):
                with self.assertRaises(ValueError):
                    fit_ols(rows, ("x",), ridge_penalty=penalty)

if __name__ == "__main__":
    unittest.main()
