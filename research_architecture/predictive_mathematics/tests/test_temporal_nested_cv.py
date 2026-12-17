import unittest
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from temporal_nested_cv import (
    make_expanding_window_splits,
    make_nested_expanding_window_splits,
)


class TemporalNestedCVTests(unittest.TestCase):
    def test_expanding_splits_are_ordered_and_non_overlapping_by_default(self):
        splits = make_expanding_window_splits(
            31, min_train_size=12, validation_size=3
        )
        self.assertEqual(len(splits), 6)
        seen = []
        for split in splits:
            train = split["train_indices"]
            valid = split["validation_indices"]
            self.assertTrue(train)
            self.assertLess(max(train), min(valid))
            self.assertEqual(len(valid), 3)
            seen.extend(valid)
        self.assertEqual(seen, list(range(12, 30)))

    def test_nested_inner_folds_are_strictly_inside_outer_training_prefix(self):
        splits = make_nested_expanding_window_splits(
            40,
            outer_min_train_size=20,
            outer_validation_size=2,
            inner_min_train_size=8,
            inner_validation_size=2,
        )
        self.assertEqual(len(splits), 10)
        for outer in splits:
            outer_train = set(outer["train_indices"])
            outer_test = set(outer["test_indices"])
            self.assertLess(max(outer_train), min(outer_test))
            self.assertTrue(outer_train.isdisjoint(outer_test))
            self.assertGreaterEqual(len(outer["inner_folds"]), 1)
            for inner in outer["inner_folds"]:
                train = set(inner["train_indices"])
                valid = set(inner["validation_indices"])
                self.assertTrue(train <= outer_train)
                self.assertTrue(valid <= outer_train)
                self.assertTrue(train.isdisjoint(valid))
                self.assertLess(max(train), min(valid))
                self.assertTrue(valid.isdisjoint(outer_test))

    def test_rolling_window_respects_maximum_training_size(self):
        splits = make_expanding_window_splits(
            25, min_train_size=8, validation_size=2, max_train_size=10
        )
        self.assertTrue(all(len(item["train_indices"]) <= 10 for item in splits))
        self.assertEqual(splits[0]["train_indices"], list(range(8)))
        self.assertEqual(splits[-1]["train_indices"], list(range(12, 22)))

    def test_overlap_is_explicit_when_step_is_smaller_than_validation(self):
        splits = make_expanding_window_splits(
            20, min_train_size=10, validation_size=3, step=1
        )
        self.assertEqual(splits[0]["validation_indices"], [10, 11, 12])
        self.assertEqual(splits[1]["validation_indices"], [11, 12, 13])

    def test_invalid_configurations_fail_closed(self):
        for kwargs in (
            {"n": 20, "min_train_size": 1},
            {"n": 20, "min_train_size": 18, "validation_size": 3},
            {"n": 20, "min_train_size": 10, "validation_size": 2, "step": 0},
            {"n": 20, "min_train_size": 10, "max_train_size": 9},
            {"n": True, "min_train_size": 10},
        ):
            with self.assertRaises(ValueError):
                make_expanding_window_splits(**kwargs)

    def test_nested_configuration_requires_inner_validation_history(self):
        with self.assertRaises(ValueError):
            make_nested_expanding_window_splits(
                30,
                outer_min_train_size=12,
                inner_min_train_size=12,
                inner_validation_size=1,
            )


if __name__ == "__main__":
    unittest.main()
