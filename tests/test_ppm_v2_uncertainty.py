import math
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.ppm_v2_uncertainty import (
    empirical_absolute_residual_interval, moving_block_bootstrap_mean_ci,
)


class PPMV2UncertaintyTests(unittest.TestCase):
    def test_residual_interval_uses_finite_sample_rank(self):
        result = empirical_absolute_residual_interval(
            10, [1, 2, 3, 4], [0, 0, 0, 0], alpha=0.25
        )
        self.assertEqual(result["order_statistic_rank"], 4)
        self.assertEqual(result["radius"], 4)
        self.assertEqual(result["lower"], 6)
        self.assertEqual(result["upper"], 14)
        self.assertIn("not_guaranteed", result["coverage_guarantee"])

    def test_residual_interval_validates_lengths_and_alpha(self):
        with self.assertRaisesRegex(ValueError, "equal_calibration_lengths"):
            empirical_absolute_residual_interval(1, [1], [])
        with self.assertRaisesRegex(ValueError, "alpha_must"):
            empirical_absolute_residual_interval(1, [1], [1], alpha=1)

    def test_residual_interval_rejects_nonfinite(self):
        with self.assertRaisesRegex(ValueError, "must_be_finite"):
            empirical_absolute_residual_interval(1, [float("nan")], [1])

    def test_block_bootstrap_is_reproducible(self):
        values = [1, 2, 1, 2, 1, 2, 1, 2]
        a = moving_block_bootstrap_mean_ci(values, 2, n_bootstrap=500, seed=42)
        b = moving_block_bootstrap_mean_ci(values, 2, n_bootstrap=500, seed=42)
        self.assertEqual(a, b)
        self.assertAlmostEqual(a["mean_difference"], 1.5)
        self.assertLessEqual(a["lower"], a["upper"])
        self.assertFalse(a["causal_interpretation"])

    def test_block_bootstrap_detects_constant_series(self):
        result = moving_block_bootstrap_mean_ci([3] * 10, 3, n_bootstrap=200)
        self.assertAlmostEqual(result["lower"], 3)
        self.assertAlmostEqual(result["upper"], 3)

    def test_block_bootstrap_rejects_bad_block_length(self):
        with self.assertRaisesRegex(ValueError, "block_length"):
            moving_block_bootstrap_mean_ci([1, 2], 3)

    def test_block_bootstrap_requires_minimum_replicates(self):
        with self.assertRaisesRegex(ValueError, "n_bootstrap"):
            moving_block_bootstrap_mean_ci([1, 2], 1, n_bootstrap=20)


if __name__ == "__main__":
    unittest.main()
