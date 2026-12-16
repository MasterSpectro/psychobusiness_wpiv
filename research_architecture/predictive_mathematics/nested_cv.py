"""Deterministic shared nested-CV partitions for estimator comparisons.

Indices refer to the original row order. All estimators must consume the
same returned partitions. This module does not fit models or tune parameters.
The random repeated K-fold design is intended for exchangeable/i.i.d. rows;
dependent or temporal data require a separately predeclared split design.
"""
from random import Random


def _validate_counts(n, n_splits, repeats):
    if not isinstance(n, int) or n < 4:
        raise ValueError("n must be an integer of at least four")
    if not isinstance(n_splits, int) or n_splits < 2 or n_splits > n:
        raise ValueError("n_splits must be between two and n")
    if not isinstance(repeats, int) or repeats < 1:
        raise ValueError("repeats must be a positive integer")


def _partition(indices, n_splits, rng):
    shuffled = list(indices)
    rng.shuffle(shuffled)
    folds = [shuffled[i::n_splits] for i in range(n_splits)]
    result = []
    for fold_id, validation in enumerate(folds):
        validation_set = set(validation)
        training = [index for index in indices if index not in validation_set]
        if not training or not validation:
            raise ValueError("fold construction produced an empty partition")
        result.append({
            "fold": fold_id,
            "train_indices": sorted(training),
            "validation_indices": sorted(validation),
        })
    return result


def make_repeated_kfold_splits(n, n_splits=5, n_repeats=3, seed=20261216):
    """Return deterministic repeated K-fold partitions over row indices."""
    _validate_counts(n, n_splits, n_repeats)
    if not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    rng = Random(seed)
    output = []
    indices = list(range(n))
    for repeat in range(n_repeats):
        for fold in _partition(indices, n_splits, rng):
            output.append({
                "repeat": repeat,
                "fold": fold["fold"],
                "train_indices": fold["train_indices"],
                "test_indices": fold["validation_indices"],
            })
    return output


def make_nested_cv_splits(
    n, outer_splits=5, outer_repeats=3, inner_splits=4, seed=20261216
):
    """Create common outer and inner folds, with all indices in original space.

    Inner partitions are generated only from each outer-training set. The
    returned object is immutable by convention and contains no fitted state.
    """
    _validate_counts(n, outer_splits, outer_repeats)
    if not isinstance(inner_splits, int) or inner_splits < 2:
        raise ValueError("inner_splits must be an integer of at least two")
    if not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    rng = Random(seed)
    all_indices = list(range(n))
    nested = []
    for outer in make_repeated_kfold_splits(
        n, outer_splits, outer_repeats, seed
    ):
        outer_train = outer["train_indices"]
        if len(outer_train) < inner_splits:
            raise ValueError("outer training partition is too small for inner folds")
        inner = _partition(outer_train, inner_splits, rng)
        nested.append({
            "repeat": outer["repeat"],
            "fold": outer["fold"],
            "train_indices": outer_train,
            "test_indices": outer["test_indices"],
            "inner_folds": [
                {
                    "fold": item["fold"],
                    "train_indices": item["train_indices"],
                    "validation_indices": item["validation_indices"],
                }
                for item in inner
            ],
        })
    return nested
