"""Chronological rolling-origin split contracts for direct-horizon research.

Rows must already be ordered by forecast origin. The gap is explicit and must
reflect the target horizon plus publication delay. This module does not
authenticate timestamps or decide the scientifically valid CES/HICP gap.
"""
from __future__ import annotations


def rolling_origin_splits(n_rows: int, min_train_size: int, test_size: int = 1,
                          step: int = 1, gap: int = 0) -> list[dict]:
    """Return expanding-window folds using integer row positions.

    The final training index is strictly before validation, separated by gap
    excluded rows.
    """
    values = {"n_rows": n_rows, "min_train_size": min_train_size,
              "test_size": test_size, "step": step, "gap": gap}
    for name, value in values.items():
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name}_must_be_integer")
    if n_rows < 1 or min_train_size < 1 or test_size < 1 or step < 1 or gap < 0:
        raise ValueError("invalid_split_parameters")
    first_test = min_train_size + gap
    folds = []
    start = first_test
    while start + test_size <= n_rows:
        train_end = start - gap
        folds.append({
            "train_indices": list(range(train_end)),
            "validation_indices": list(range(start, start + test_size)),
            "gap_indices": list(range(train_end, start)),
        })
        start += step
    if not folds:
        raise ValueError("insufficient_rows_for_one_fold")
    return folds


def nested_rolling_origin_splits(n_rows: int, outer_min_train_size: int,
                                 outer_test_size: int = 1, outer_step: int = 1,
                                 outer_gap: int = 0, inner_min_train_size: int = 3,
                                 inner_test_size: int = 1, inner_step: int = 1,
                                 inner_gap: int = 0) -> list[dict]:
    """Build inner folds strictly inside each outer training prefix."""
    outer = rolling_origin_splits(
        n_rows, outer_min_train_size, outer_test_size, outer_step, outer_gap
    )
    result = []
    for outer_number, fold in enumerate(outer):
        prefix_size = len(fold["train_indices"])
        inner_local = rolling_origin_splits(
            prefix_size, inner_min_train_size, inner_test_size, inner_step, inner_gap
        )
        inner = []
        for inner_number, inner_fold in enumerate(inner_local):
            inner.append({
                "fold": inner_number,
                "train_indices": inner_fold["train_indices"],
                "validation_indices": inner_fold["validation_indices"],
                "gap_indices": inner_fold["gap_indices"],
            })
            if max(inner_fold["validation_indices"]) >= prefix_size:
                raise AssertionError("inner_validation_outside_outer_training_prefix")
        result.append({
            "outer_fold": outer_number,
            "outer_train_indices": fold["train_indices"],
            "outer_validation_indices": fold["validation_indices"],
            "outer_gap_indices": fold["gap_indices"],
            "inner_folds": inner,
        })
    return result
