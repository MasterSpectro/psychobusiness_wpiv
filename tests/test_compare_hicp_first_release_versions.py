import unittest

from scripts.compare_hicp_first_release_versions import compare


class HicpFirstReleaseBridgeTests(unittest.TestCase):
    def test_overlap_metrics_are_calculated_without_claiming_equivalence(self):
        result = compare(
            {"2024-01": 3.4, "2024-02": 3.2, "2023-12": 3.7},
            {"2024-01": 3.4, "2024-02": 3.1, "2024-03": 2.4},
        )
        self.assertEqual(result["overlap_count"], 2)
        self.assertEqual(result["exact_matches"], 1)
        self.assertAlmostEqual(result["mean_absolute_difference_pp"], 0.05)
        self.assertAlmostEqual(result["maximum_absolute_difference_pp"], 0.1)
        self.assertEqual(result["overlap_start"], "2024-01")
        self.assertEqual(result["overlap_end"], "2024-02")
        self.assertIn("not proof", result["interpretation"])

    def test_empty_overlap_is_reported_as_empty(self):
        result = compare({"2023-08": 4.8}, {"2024-01": 3.4})
        self.assertEqual(result["overlap_count"], 0)
        self.assertIsNone(result["mean_absolute_difference_pp"])
        self.assertIsNone(result["maximum_absolute_difference_pp"])


if __name__ == "__main__":
    unittest.main()
