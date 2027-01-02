import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.ppm_v2_temporal_validation import nested_rolling_origin_splits, rolling_origin_splits


class RollingOriginSplitTests(unittest.TestCase):
    def test_expanding_training_prefix_and_gap(self):
        folds = rolling_origin_splits(12, min_train_size=5, test_size=2, step=2, gap=2)
        self.assertEqual(folds[0]["train_indices"], [0, 1, 2, 3, 4])
        self.assertEqual(folds[0]["gap_indices"], [5, 6])
        self.assertEqual(folds[0]["validation_indices"], [7, 8])
        self.assertEqual(folds[1]["train_indices"], list(range(7)))
        self.assertEqual(folds[1]["validation_indices"], [9, 10])

    def test_no_random_or_reordered_indices(self):
        for fold in rolling_origin_splits(20, 6, test_size=1, step=1, gap=3):
            self.assertEqual(fold["train_indices"], list(range(len(fold["train_indices"]))))
            self.assertLess(max(fold["train_indices"]), min(fold["validation_indices"]))
            self.assertEqual(len(fold["gap_indices"]), 3)

    def test_gap_zero(self):
        fold = rolling_origin_splits(8, 5, gap=0)[0]
        self.assertEqual(fold["train_indices"], [0, 1, 2, 3, 4])
        self.assertEqual(fold["validation_indices"], [5])

    def test_rejects_invalid_parameters(self):
        for args in [(0, 1), (5, 0), (5, 2, 0), (5, 2, 1, 0), (5, 2, 1, 1, -1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                rolling_origin_splits(*args)

    def test_rejects_boolean_integer_parameter(self):
        with self.assertRaisesRegex(ValueError, "n_rows_must_be_integer"):
            rolling_origin_splits(True, 1)

    def test_insufficient_rows(self):
        with self.assertRaisesRegex(ValueError, "insufficient_rows"):
            rolling_origin_splits(5, 4, gap=2)

    def test_nested_folds_remain_inside_outer_training_prefix(self):
        folds = nested_rolling_origin_splits(
            30, outer_min_train_size=12, outer_test_size=2, outer_step=2,
            outer_gap=2, inner_min_train_size=5, inner_test_size=1,
            inner_step=2, inner_gap=1,
        )
        self.assertTrue(folds)
        for outer in folds:
            prefix_size = len(outer["outer_train_indices"])
            self.assertLess(max(outer["outer_train_indices"]), min(outer["outer_validation_indices"]))
            for inner in outer["inner_folds"]:
                self.assertLess(max(inner["train_indices"]), min(inner["validation_indices"]))
                self.assertLess(max(inner["validation_indices"]), prefix_size)

    def test_nested_validation_never_touches_outer_validation(self):
        folds = nested_rolling_origin_splits(
            24, 10, outer_test_size=1, outer_gap=1,
            inner_min_train_size=4, inner_gap=1,
        )
        for outer in folds:
            outer_validation = set(outer["outer_validation_indices"])
            for inner in outer["inner_folds"]:
                self.assertFalse(outer_validation.intersection(inner["train_indices"]))
                self.assertFalse(outer_validation.intersection(inner["validation_indices"]))

    def test_inner_split_failure_is_explicit(self):
        with self.assertRaisesRegex(ValueError, "insufficient_rows"):
            nested_rolling_origin_splits(12, 10, outer_gap=1, inner_min_train_size=10, inner_gap=1)


if __name__ == "__main__":
    unittest.main()
