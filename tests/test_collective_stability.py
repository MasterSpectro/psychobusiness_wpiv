import math
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.collective_stability import (
    common_factor_mean_variance,
    exchangeable_effective_sample_size,
    exchangeable_mean_variance,
)


class CollectiveStabilityTests(unittest.TestCase):
    def test_independence_recovers_sigma_squared_over_n(self):
        self.assertAlmostEqual(exchangeable_mean_variance(25, 4.0, 0.0), 4.0 / 25)
        self.assertAlmostEqual(exchangeable_effective_sample_size(25, 0.0), 25.0)

    def test_positive_dependence_limits_aggregation_gain(self):
        self.assertAlmostEqual(exchangeable_effective_sample_size(100, 0.01), 100 / 1.99)
        self.assertLess(exchangeable_effective_sample_size(100, 0.10), 10.0)

    def test_perfect_dependence_gives_no_variance_reduction(self):
        self.assertAlmostEqual(exchangeable_mean_variance(50, 9.0, 1.0), 9.0)
        self.assertAlmostEqual(exchangeable_effective_sample_size(50, 1.0), 1.0)

    def test_common_shock_survives_infinite_population_limit(self):
        self.assertAlmostEqual(common_factor_mean_variance(2.0, 8.0, 1000000), 2.000008)
        self.assertAlmostEqual(common_factor_mean_variance(2.0, 8.0, 1), 10.0)

    def test_singular_negative_equicorrelation_boundary(self):
        self.assertAlmostEqual(exchangeable_mean_variance(5, 3.0, -0.25), 0.0)
        self.assertTrue(math.isinf(exchangeable_effective_sample_size(5, -0.25)))

    def test_rejects_non_psd_correlation_and_invalid_inputs(self):
        with self.assertRaises(ValueError):
            exchangeable_mean_variance(5, 1.0, -0.30)
        with self.assertRaises(ValueError):
            exchangeable_effective_sample_size(0, 0.0)
        with self.assertRaises(ValueError):
            common_factor_mean_variance(-1.0, 1.0, 10)


if __name__ == "__main__":
    unittest.main()
