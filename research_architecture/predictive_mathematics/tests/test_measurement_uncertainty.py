import sys
import unittest
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from forecast_engine import generate_panel
from measurement_uncertainty import (
    draw_psychometric_panel,
    propagate_psychometric_uncertainty,
)
from measurement_uncertainty_benchmark import run_benchmark


def covariance_panel(n, diagonal=(0.0, 0.0, 0.0)):
    matrix = [
        [diagonal[0], 0.0, 0.0],
        [0.0, diagonal[1], 0.0],
        [0.0, 0.0, diagonal[2]],
    ]
    return [matrix for _ in range(n)]


class MeasurementUncertaintyTests(unittest.TestCase):
    def setUp(self):
        self.rows = generate_panel(n=100, seed=20261216, scenario="weak_mean")
        self.zero_cov = covariance_panel(len(self.rows))

    def test_zero_covariance_preserves_indicators(self):
        sampled = draw_psychometric_panel(self.rows, self.zero_cov, rng=Random(7))
        for original, result in zip(self.rows, sampled):
            self.assertAlmostEqual(original.psych_mean, result.psych_mean)
            self.assertAlmostEqual(original.psych_sd, result.psych_sd)
            self.assertAlmostEqual(original.psych_skew, result.psych_skew)

    def test_derived_features_are_recomputed_from_draws(self):
        cov = covariance_panel(len(self.rows), (0.1, 0.1, 0.1))
        sampled = draw_psychometric_panel(self.rows, cov, rng=Random(9))
        previous_mean, previous_sd = 0.0, 1.0
        for row in sampled:
            self.assertAlmostEqual(row.psych_mean_lag, previous_mean)
            self.assertAlmostEqual(row.psych_sd_change, row.psych_sd - previous_sd)
            self.assertAlmostEqual(row.psych_sd_sq, (row.psych_sd - 0.9) ** 2)
            self.assertGreaterEqual(row.psych_sd, 0.05)
            previous_mean, previous_sd = row.psych_mean, row.psych_sd

    def test_rejects_bad_covariance_shapes_asymmetry_and_non_psd(self):
        bad_shapes = [[[1.0, 0.0], [0.0, 1.0]]] * len(self.rows)
        with self.assertRaises(ValueError):
            draw_psychometric_panel(self.rows, bad_shapes, rng=Random(1))
        asymmetric = [[1.0, 0.2, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
        with self.assertRaises(ValueError):
            draw_psychometric_panel(self.rows, [asymmetric] * len(self.rows), rng=Random(1))
        non_psd = [[1.0, 2.0, 0.0], [2.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
        with self.assertRaises(ValueError):
            draw_psychometric_panel(self.rows, [non_psd] * len(self.rows), rng=Random(1))

    def test_reproducible_uncertainty_propagation_and_output_contract(self):
        cov = covariance_panel(len(self.rows), (0.04, 0.02, 0.04))
        kwargs = dict(n_draws=5, seed=123, min_train=30, step=5)
        first = propagate_psychometric_uncertainty(self.rows, cov, **kwargs)
        second = propagate_psychometric_uncertainty(self.rows, cov, **kwargs)
        self.assertEqual(first, second)
        self.assertEqual(first["method"], "conditional_monte_carlo_measurement_error")
        self.assertEqual(first["n_draws"], 5)
        self.assertIn("M3", first["rolling_origin"]["models"])
        self.assertIn("M0", first["final_holdout"]["models"])
        self.assertGreaterEqual(first["rolling_origin"]["frequency_gain_positive"], 0.0)
        self.assertLessEqual(first["rolling_origin"]["frequency_gain_positive"], 1.0)
        self.assertIn("not design-based confidence intervals", first["interpretation_limit"])

    def test_synthetic_benchmark_grid_contract(self):
        result = run_benchmark(n=100, n_draws=2, seed=77)
        self.assertEqual(result["n_cells"], 30)
        self.assertEqual(result["n_total_monte_carlo_draws"], 60)
        self.assertEqual(result["status"], "synthetic_software_stress_test")
        zero_cells = [
            cell for cell in result["results"]
            if cell["measurement_variance_multiplier"] == 0.0
        ]
        self.assertEqual(len(zero_cells), 6)
        for cell in zero_cells:
            summary = cell["result"]["rolling_origin"]["gain_mae_M0_minus_M3"]
            self.assertAlmostEqual(summary["p05"], summary["p95"])

    def test_rejects_incomplete_covariance_panel_and_invalid_draw_count(self):
        with self.assertRaises(ValueError):
            propagate_psychometric_uncertainty(self.rows, self.zero_cov[:-1], n_draws=5)
        with self.assertRaises(ValueError):
            propagate_psychometric_uncertainty(self.rows, self.zero_cov, n_draws=1)


if __name__ == "__main__":
    unittest.main()
