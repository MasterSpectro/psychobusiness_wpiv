import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from wpiv.features import build_wave_features


class WaveFeatureTests(unittest.TestCase):
    def test_builds_distributional_features_by_wave(self):
        rows = [
            {"wave": "1", "w": "1", "p1": "100", "p2": "0"},
            {"wave": "1", "w": "1", "p1": "0", "p2": "100"},
            {"wave": "2", "w": "2", "p1": "100", "p2": "0"},
        ]
        result = build_wave_features(
            rows, wave_column="wave", probability_columns=["p1", "p2"],
            weight_column="w", instrument_id="C1152", min_effective_n=1,
        )
        first, second = result["features"]
        self.assertEqual(result["n_waves"], 2)
        self.assertEqual(result["probability_instrument"], "C1152")
        self.assertAlmostEqual(first["aggregate_entropy"], 1.0)
        self.assertAlmostEqual(first["mean_individual_entropy"], 0.0)
        self.assertAlmostEqual(first["jensen_shannon_gap"], 1.0)
        self.assertTrue(first["admissible"])
        self.assertAlmostEqual(second["effective_n"], 1.0)

    def test_invalid_rows_are_counted_by_reason(self):
        rows = [
            {"wave": "1", "w": "1", "p1": "nan", "p2": "0"},
            {"wave": "1", "w": "1", "p1": "110", "p2": "0"},
            {"wave": "1", "w": "1", "p1": "50", "p2": "0"},
            {"wave": "1", "w": "-1", "p1": "100", "p2": "0"},
        ]
        result = build_wave_features(
            rows, wave_column="wave", probability_columns=["p1", "p2"],
            weight_column="w", instrument_id="C1152",
        )
        feature = result["features"][0]
        self.assertEqual(feature["n_valid"], 0)
        self.assertEqual(feature["exclusions"]["probability:non_finite"], 1)
        self.assertEqual(feature["exclusions"]["probability:outside_0_100"], 1)
        self.assertEqual(feature["exclusions"]["probability:sum_not_100"], 1)
        self.assertEqual(feature["exclusions"]["weight:negative"], 1)
        self.assertFalse(feature["admissible"])

    def test_missing_wave_is_not_silently_assigned(self):
        result = build_wave_features(
            [{"w": "1", "p1": "100"}], wave_column="wave",
            probability_columns=["p1"], weight_column="w", instrument_id="C1152",
        )
        self.assertEqual(result["n_missing_wave"], 1)
        self.assertEqual(result["features"], [])

    def test_numeric_wave_sorting_and_invalid_wave_audit(self):
        rows = [
            {"wave": "100", "w": "1", "p1": "100"},
            {"wave": "31", "w": "1", "p1": "100"},
            {"wave": "4", "w": "1", "p1": "100"},
            {"wave": "not-a-wave", "w": "1", "p1": "100"},
        ]
        result = build_wave_features(
            rows, wave_column="wave", probability_columns=["p1"],
            weight_column="w", instrument_id="C1152",
        )
        self.assertEqual([item["wave_id"] for item in result["features"]], [4, 31, 100])
        self.assertEqual(result["n_invalid_wave"], 1)
        self.assertEqual(result["n_missing_wave"], 0)

    def test_other_instruments_are_rejected_until_harmonisation_is_validated(self):
        with self.assertRaises(ValueError):
            build_wave_features(
                [{"wave": "1", "w": "1", "p1": "100"}], wave_column="wave",
                probability_columns=["p1"], weight_column="w", instrument_id="C1150",
            )

    def test_effective_sample_threshold_blocks_wave(self):
        result = build_wave_features(
            [{"wave": "1", "w": "1", "p1": "100"}], wave_column="wave",
            probability_columns=["p1"], weight_column="w", instrument_id="C1152", min_effective_n=100,
        )
        feature = result["features"][0]
        self.assertFalse(feature["admissible"])
        self.assertEqual(feature["admissibility_reason"], "below_min_effective_n")


if __name__ == "__main__":
    unittest.main()
