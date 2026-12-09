import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.scientific import (
    effective_sample_size,
    filter_probability_rows,
    jensen_shannon_gap,
    normalized_entropy,
    weighted_probability_distribution,
)


class ScientificTests(unittest.TestCase):
    def test_entropy_uniform_is_one(self):
        self.assertAlmostEqual(normalized_entropy([0.25, 0.25, 0.25, 0.25]), 1.0)

    def test_effective_sample_size(self):
        self.assertAlmostEqual(effective_sample_size([1, 1, 1, 1]), 4.0)

    def test_weighted_distribution_and_jsd(self):
        rows = [
            {"w": "1", "p1": "100", "p2": "0"},
            {"w": "1", "p1": "0", "p2": "100"},
        ]
        p = weighted_probability_distribution(rows, ["p1", "p2"], "w")
        self.assertAlmostEqual(p[0], 0.5)
        self.assertAlmostEqual(jensen_shannon_gap(rows, ["p1", "p2"], "w"), 1.0)

    def test_invalid_sum_is_journalled(self):
        rows = [{"p1": "50", "p2": "0"}, {"p1": "100", "p2": "0"}]
        valid, excluded = filter_probability_rows(rows, ["p1", "p2"])
        self.assertEqual(len(valid), 1)
        self.assertEqual(excluded["sum_not_100"], 1)


if __name__ == "__main__":
    unittest.main()
