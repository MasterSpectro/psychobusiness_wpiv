"""Leakage-safe expanding-window splits for ordered temporal observations.

All indices refer to the original row order. Training observations always
precede validation/test observations. These partitions are intended for
ordered time series or repeated-wave panels after the caller has audited
timestamps, availability dates, groups, and target horizons.

This module does not fit estimators, tune hyperparameters, or establish
historical feature availability.
"""


def _positive_int(value, name, minimum=1):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")


def make_expanding_window_splits(
    n, *, min_train_size, validation_size=1, step=None, max_train_size=None
):
    """Create expanding/rolling-origin splits over n ordered rows.

    Each split has a contiguous validation block immediately following the
    training origin. By default step equals validation_size, avoiding overlap
    between validation blocks. Set a smaller step only when overlapping
    forecast windows are intentional and will be accounted for in inference.
    """
    _positive_int(n, "n", 2)
    _positive_int(min_train_size, "min_train_size", 2)
    _positive_int(validation_size, "validation_size")
    if step is None:
        step = validation_size
    _positive_int(step, "step")
    if max_train_size is not None:
        _positive_int(max_train_size, "max_train_size", 2)
        if max_train_size < min_train_size:
            raise ValueError("max_train_size cannot be smaller than min_train_size")
    if min_train_size + validation_size > n:
        raise ValueError("not enough rows for the first temporal split")

    splits = []
    origin = min_train_size
    split_id = 0
    while origin + validation_size <= n:
        train_start = 0 if max_train_size is None else max(0, origin - max_train_size)
        splits.append({
            "split": split_id,
            "train_indices": list(range(train_start, origin)),
            "validation_indices": list(range(origin, origin + validation_size)),
            "origin": origin,
        })
        split_id += 1
        origin += step
    return splits


def make_nested_expanding_window_splits(
    n, *, outer_min_train_size, outer_validation_size=1, outer_step=None,
    inner_min_train_size, inner_validation_size=1, inner_step=None,
    inner_max_train_size=None,
):
    """Create common outer and inner temporal folds without future leakage.

    Inner folds are generated only from each outer training prefix. The
    outer validation block is never available to inner model selection.
    """
    outer = make_expanding_window_splits(
        n,
        min_train_size=outer_min_train_size,
        validation_size=outer_validation_size,
        step=outer_step,
    )
    nested = []
    for item in outer:
        outer_train = item["train_indices"]
        inner = make_expanding_window_splits(
            len(outer_train),
            min_train_size=inner_min_train_size,
            validation_size=inner_validation_size,
            step=inner_step,
            max_train_size=inner_max_train_size,
        )
        nested.append({
            "split": item["split"],
            "train_indices": item["train_indices"],
            "test_indices": item["validation_indices"],
            "origin": item["origin"],
            "inner_folds": [
                {
                    "split": fold["split"],
                    "train_indices": [outer_train[i] for i in fold["train_indices"]],
                    "validation_indices": [outer_train[i] for i in fold["validation_indices"]],
                    "origin": outer_train[fold["origin"]],
                }
                for fold in inner
            ],
        })
    return nested
