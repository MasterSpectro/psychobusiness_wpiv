import unittest

from research_architecture.predictive_mathematics.multiple_testing import holm_adjust_p_values


class HolmAdjustmentTests(unittest.TestCase):
    def test_adjusts_p_values_and_restores_original_order(self):
        self.assertEqual(
            holm_adjust_p_values([0.01, 0.04, 0.03, None]),
            [0.03, 0.06, 0.06, None],
        )

    def test_handles_ties_monotonically(self):
        self.assertEqual(holm_adjust_p_values([0.02, 0.02, 0.9]), [0.06, 0.06, 0.9])

    def test_single_test_is_unchanged(self):
        self.assertEqual(holm_adjust_p_values([0.037]), [0.037])

    def test_rejects_invalid_values(self):
        for values in ([True], [-0.1], [1.1], ["0.2"], "0.2"):
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    holm_adjust_p_values(values)


if __name__ == "__main__":
    unittest.main()
