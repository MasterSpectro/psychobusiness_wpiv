import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.ppm_v2_features import (
    assert_no_lookahead,
    build_wave_features,
    kish_effective_sample_size,
)


class PPMV2FeatureTests(unittest.TestCase):
    def rows(self):
        return [
            {"w": 1, "a": 100, "b": 0},
            {"w": 1, "a": 0, "b": 100},
        ]

    def test_opposed_vectors_have_maximal_disagreement(self):
        f = build_wave_features(self.rows(), ["a", "b"], "w")
        self.assertEqual(f["mean_probability_vector"], [0.5, 0.5])
        self.assertAlmostEqual(f["jensen_shannon_disagreement"], 1.0)

    def test_identical_diffuse_vectors_have_zero_disagreement(self):
        rows = [{"w": 1, "a": 50, "b": 50}, {"w": 2, "a": 50, "b": 50}]
        f = build_wave_features(rows, ["a", "b"], "w")
        self.assertAlmostEqual(f["jensen_shannon_disagreement"], 0.0)
        self.assertAlmostEqual(f["mean_within_entropy"], 1.0)
        self.assertAlmostEqual(f["aggregate_entropy"], 1.0)

    def test_invalid_rows_have_reason_codes_and_are_not_renormalized(self):
        rows = self.rows() + [
            {"w": 1, "a": 80, "b": 10},
            {"w": 1, "a": float("nan"), "b": 0},
            {"w": 0, "a": 100, "b": 0},
        ]
        f = build_wave_features(rows, ["a", "b"], "w")
        self.assertEqual(f["n_valid"], 2)
        self.assertEqual(f["n_excluded"], 3)
        self.assertEqual(f["exclusions"]["sum_not_100"], 1)
        self.assertEqual(f["exclusions"]["non_finite"], 1)
        self.assertEqual(f["exclusions"]["non_positive_weight"], 1)

    def test_tolerance_closes_only_small_rounding_residual(self):
        rows = [{"w": 1, "a": 50.005, "b": 49.995}]
        f = build_wave_features(rows, ["a", "b"], "w")
        self.assertAlmostEqual(sum(f["mean_probability_vector"]), 1.0)
        self.assertTrue(f["accepted_rows_closed_for_rounding"])

    def test_weight_scale_invariance(self):
        a = self.rows()
        b = [{"w": 17, "a": 100, "b": 0}, {"w": 17, "a": 0, "b": 100}]
        fa = build_wave_features(a, ["a", "b"], "w")
        fb = build_wave_features(b, ["a", "b"], "w")
        self.assertEqual(fa["mean_probability_vector"], fb["mean_probability_vector"])
        self.assertAlmostEqual(fa["effective_sample_size"], fb["effective_sample_size"])

    def test_reordering_invariance(self):
        rows = self.rows()
        a = build_wave_features(rows, ["a", "b"], "w")
        b = build_wave_features(list(reversed(rows)), ["a", "b"], "w")
        self.assertEqual(a["mean_probability_vector"], b["mean_probability_vector"])
        self.assertAlmostEqual(a["jensen_shannon_disagreement"], b["jensen_shannon_disagreement"])

    def test_scalar_expectation_requires_explicit_representatives(self):
        f = build_wave_features(self.rows(), ["a", "b"], "w")
        self.assertIsNone(f["mean_implied_expectation"])
        g = build_wave_features(self.rows(), ["a", "b"], "w", [0, 100])
        self.assertAlmostEqual(g["mean_implied_expectation"], 50)
        self.assertAlmostEqual(g["between_respondent_expectation_variance"], 2500)

    def test_tail_representatives_do_not_change_distributional_features(self):
        rows = [{"w": 1, "a": 100, "b": 0}, {"w": 1, "a": 0, "b": 100}]
        a = build_wave_features(rows, ["a", "b"], "w", [0, 100])
        b = build_wave_features(rows, ["a", "b"], "w", [-50, 200])
        self.assertEqual(a["mean_probability_vector"], b["mean_probability_vector"])
        self.assertAlmostEqual(a["jensen_shannon_disagreement"], b["jensen_shannon_disagreement"])
        self.assertNotEqual(a["mean_implied_expectation"], b["mean_implied_expectation"])

    def test_invalid_weights_rejected(self):
        for weights in ([], [0], [-1], [float("inf")], [float("nan")]):
            with self.subTest(weights=weights), self.assertRaises(ValueError):
                kish_effective_sample_size(weights)

    def test_empty_valid_sample_rejected(self):
        with self.assertRaisesRegex(ValueError, "no_valid_rows"):
            build_wave_features([{"w": 1, "a": 0, "b": 0}], ["a", "b"], "w")

    def test_rejects_missing_weight_and_missing_column(self):
        rows = [{"a": 100, "b": 0}, {"w": 1, "a": 100}]
        with self.assertRaisesRegex(ValueError, "no_valid_rows"):
            build_wave_features(rows, ["a", "b"], "w")

    def test_no_lookahead_allows_same_timestamp(self):
        assert_no_lookahead("2026-01-10T09:00:00+00:00", ["2026-01-10T09:00:00+00:00"])

    def test_no_lookahead_rejects_late_release(self):
        with self.assertRaisesRegex(ValueError, "unavailable"):
            assert_no_lookahead("2026-01-10T09:00:00+00:00", ["2026-01-10T10:00:00+00:00"])

    def test_no_lookahead_requires_timezone(self):
        with self.assertRaisesRegex(ValueError, "timezone"):
            assert_no_lookahead("2026-01-10T09:00:00", [])


if __name__ == "__main__":
    unittest.main()
