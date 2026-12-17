import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from origin_dependence import diagnose_origin_spacing, block_length_sensitivity


class OriginDependenceTests(unittest.TestCase):
    def test_spacing_reports_elapsed_day_gaps(self):
        result = diagnose_origin_spacing(["2020-01-01", "2020-01-31", "2020-03-01"])
        self.assertEqual(result["gaps_days"], [30, 30])

    def test_spacing_has_no_arbitrary_classification(self):
        result = diagnose_origin_spacing(["2020-01-01", "2020-02-01", "2020-05-01"])
        self.assertGreater(result["gap_coefficient_of_variation"], 0)
        self.assertNotIn("is_regular", result)

    def test_duplicate_dates_rejected(self):
        with self.assertRaises(ValueError):
            diagnose_origin_spacing(["2020-01-01", "2020-01-01"])

    def test_sensitivity_returns_each_block_length(self):
        groups = {f"{2020+i}-01-01": {"candidate_errors": [0.5+(i%3)*0.1], "reference_errors": [1.5+(i%2)*0.1]} for i in range(12)}
        result = block_length_sensitivity(groups, block_lengths=[2, 3, 6], replicates=200, seed=17)
        self.assertEqual(result["status"], "sensitivity_computed")
        self.assertEqual([row["block_length_origins"] for row in result["results"]], [2, 3, 6])
        self.assertTrue(all(row["ci_lower_95"] <= row["ci_upper_95"] for row in result["results"]))

    def test_too_few_origins_withholds_intervals(self):
        groups = {f"{2020+i}-01-01": {"candidate_errors": [0.5], "reference_errors": [1.0]} for i in range(9)}
        self.assertEqual(block_length_sensitivity(groups, replicates=200)["status"], "unavailable_insufficient_origins")

    def test_mismatched_pairs_rejected(self):
        groups = {f"{2020+i}-01-01": {"candidate_errors": [0.5, 0.6], "reference_errors": [1.0]} for i in range(10)}
        with self.assertRaises(ValueError):
            block_length_sensitivity(groups, replicates=200)


if __name__ == "__main__":
    unittest.main()
