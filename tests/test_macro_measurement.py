import math
import unittest

import numpy as np

from macro.features import (
    harmonize_probabilities,
    normalized_entropy,
    weighted_mean,
    weighted_population_sd,
    effective_sample_size,
)
from macro.audit_ces_inputs import wave_to_month


class MacroMeasurementTests(unittest.TestCase):
    def test_old_instrument_maps_to_six_common_bins(self):
        row = {f"c1150_{i}": value for i, value in enumerate(
            [10, 10, 10, 10, 10, 10, 20, 20], start=1
        )}
        result = harmonize_probabilities(row, 30)
        expected = np.array([40, 10, 10, 10, 10, 20], dtype=float) / 100
        np.testing.assert_allclose(result, expected)
        self.assertAlmostEqual(float(result.sum()), 1.0)

    def test_new_instrument_maps_to_same_six_bin_order(self):
        row = {f"c1152_{i}": value for i, value in enumerate(
            [10, 10, 10, 10, 10, 10, 10, 10, 10, 10], start=1
        )}
        result = harmonize_probabilities(row, 31)
        expected = np.array([30, 10, 10, 10, 10, 30], dtype=float) / 100
        np.testing.assert_allclose(result, expected)
        self.assertAlmostEqual(float(result.sum()), 1.0)

    def test_invalid_probability_allocations_are_rejected(self):
        row = {f"c1152_{i}": 9 for i in range(1, 11)}
        self.assertIsNone(harmonize_probabilities(row, 31))
        row = {f"c1152_{i}": 10 for i in range(1, 11)}
        row["c1152_1"] = -1
        self.assertIsNone(harmonize_probabilities(row, 31))
        self.assertIsNone(harmonize_probabilities({}, 31))
        self.assertIsNone(harmonize_probabilities({}, 3))

    def test_probability_sum_tolerance_boundary(self):
        within = {f"c1152_{i}": 10.05 for i in range(1, 11)}
        outside = {f"c1152_{i}": 10.11 for i in range(1, 11)}
        self.assertIsNotNone(harmonize_probabilities(within, 31))
        self.assertIsNone(harmonize_probabilities(outside, 31))

    def test_entropy_bounds(self):
        self.assertAlmostEqual(normalized_entropy([1/6] * 6), 1.0)
        self.assertAlmostEqual(normalized_entropy([0, 0, 0, 0, 0, 1]), 0.0)
        with self.assertRaises(ValueError):
            normalized_entropy([0.5, 0.5])

    def test_weighted_aggregates(self):
        self.assertAlmostEqual(weighted_mean([1, 3], [1, 1]), 2.0)
        self.assertAlmostEqual(weighted_population_sd([1, 3], [1, 1]), 1.0)
        self.assertAlmostEqual(effective_sample_size([1, 1, 1, 1]), 4.0)
        self.assertAlmostEqual(effective_sample_size([1, 1, 1, 10]), 13**2 / 103)

    def test_weighted_aggregates_reject_invalid_weights(self):
        for weights in ([], [1, 0], [1, -1], [1, math.nan]):
            with self.subTest(weights=weights):
                with self.assertRaises(ValueError):
                    effective_sample_size(weights)
        with self.assertRaises(ValueError):
            weighted_mean([1, 2], [1])
        with self.assertRaises(ValueError):
            weighted_population_sd([1, 2], [1, 0])

    def test_wave_calendar_mapping(self):
        self.assertEqual(wave_to_month(4), "2020-04")
        self.assertEqual(wave_to_month(31), "2022-07")
        with self.assertRaises(ValueError):
            wave_to_month(3)


if __name__ == "__main__":
    unittest.main()
