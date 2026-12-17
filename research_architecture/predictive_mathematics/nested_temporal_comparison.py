"""Fair nested temporal comparison of implemented PPM estimators.

Compares multi-task group lasso (G), independent ridge (R), and a training-
mean null (N) on identical outer origins. Hyperparameters are selected only
inside each outer training prefix using common inner temporal folds.

The independent lasso (L) is intentionally not included: no audited lasso
estimator exists in this module yet. This is a software prototype, not
empirical evidence for Psychobusiness.
"""
from math import isfinite, sqrt

RIDGE_RATIO_GRID = (1e-3, 1e-2, 1e-1, 1.0, 10.0)  # five candidates, matching the group-lasso search budget

try:
    from .multivariate_engine import (
        MULTITASK_RATIO_GRID, _fit_multitask_group_lasso,
        _predict_multitask, fit_independent_ridge, predict_independent_ridge,
    )
    from .temporal_nested_cv import make_nested_expanding_window_splits
except ImportError:  # direct script/module execution from this directory
    from multivariate_engine import (
        MULTITASK_RATIO_GRID, _fit_multitask_group_lasso,
        _predict_multitask, fit_independent_ridge, predict_independent_ridge,
    )
    from temporal_nested_cv import make_nested_expanding_window_splits


def _target_scale(rows, targets):
    scales = {}
    for target in targets:
        values = [float(getattr(row, target)) for row in rows]
        mean = sum(values) / len(values)
        variance = sum((value - mean) ** 2 for value in values) / len(values)
        scales[target] = sqrt(variance) or 1.0
    return scales


def _joint_loss(rows, predictions, targets, scales):
    if len(rows) != len(predictions) or not rows:
        raise ValueError("joint loss requires aligned non-empty rows and predictions")
    losses = []
    for target in targets:
        errors = [
            (float(getattr(row, target)) - prediction[target]) / scales[target]
            for row, prediction in zip(rows, predictions)
        ]
        losses.append(sum(error * error for error in errors) / len(errors))
    return sum(losses) / len(losses)


def _fit_predict_group(train, rows, features, targets, ratio):
    fitted = _fit_multitask_group_lasso(train, features, targets, ratio)
    if not fitted[-2]:
        raise RuntimeError("group lasso failed its convergence/KKT contract")
    predictions = []
    for row in rows:
        values = _predict_multitask(row, features, fitted)
        predictions.append({target: values[i] for i, target in enumerate(targets)})
    return predictions, fitted


def _fit_predict_ridge(train, rows, features, targets, penalty_ratio):
    # _fit_standardized minimizes SSE + alpha*||B||^2; alpha=n*lambda
    # makes lambda invariant to the size of each inner/outer training fold.
    fitted = fit_independent_ridge(train, features, targets, penalty_ratio * len(train))
    return [predict_independent_ridge(row, features, fitted) for row in rows], fitted


def _select_group_ratio(rows, inner_folds, features, targets):
    best = None
    for ratio in MULTITASK_RATIO_GRID:
        fold_losses = []
        for fold in inner_folds:
            train = [rows[i] for i in fold["train_indices"]]
            valid = [rows[i] for i in fold["validation_indices"]]
            try:
                predictions, _ = _fit_predict_group(train, valid, features, targets, ratio)
                fold_losses.append(_joint_loss(
                    valid, predictions, targets, _target_scale(train, targets)
                ))
            except (ValueError, ZeroDivisionError, RuntimeError):
                fold_losses = []
                break
        if fold_losses:
            candidate = (sum(fold_losses) / len(fold_losses), -ratio, ratio)
            if best is None or candidate[:2] < best[:2]:
                best = candidate
    if best is None:
        raise RuntimeError("no group-lasso penalty completed all common inner folds")
    return best[2]


def _select_ridge_penalty(rows, inner_folds, features, targets):
    best = None
    for penalty_ratio in RIDGE_RATIO_GRID:
        fold_losses = []
        for fold in inner_folds:
            train = [rows[i] for i in fold["train_indices"]]
            valid = [rows[i] for i in fold["validation_indices"]]
            try:
                predictions, _ = _fit_predict_ridge(train, valid, features, targets, penalty_ratio)
                fold_losses.append(_joint_loss(
                    valid, predictions, targets, _target_scale(train, targets)
                ))
            except (ValueError, ZeroDivisionError):
                fold_losses = []
                break
        if fold_losses:
            candidate = (sum(fold_losses) / len(fold_losses), -penalty_ratio, penalty_ratio)
            if best is None or candidate[:2] < best[:2]:
                best = candidate
    if best is None:
        raise RuntimeError("no ridge penalty completed all common inner folds")
    return best[2]


def _metric(actual, predicted):
    errors = [a - p for a, p in zip(actual, predicted)]
    return {
        "n": len(errors),
        "mae": sum(abs(error) for error in errors) / len(errors),
        "rmse": sqrt(sum(error * error for error in errors) / len(errors)),
    }


def evaluate_nested_temporal_estimators(
    rows, *, features, targets, outer_min_train, outer_validation_size=1,
    outer_step=None, inner_min_train=12, inner_validation_size=1,
    inner_step=None,
):
    """Compare G/R/N on common nested temporal folds; no independent Lasso."""
    rows, features, targets = list(rows), tuple(features), tuple(targets)
    if not rows or not features or not targets:
        raise ValueError("rows, features, and targets must be non-empty")
    if len(set(features)) != len(features) or len(set(targets)) != len(targets):
        raise ValueError("features and targets must be unique")
    for row in rows:
        for name in features + targets:
            value = float(getattr(row, name))
            if not isfinite(value):
                raise ValueError("all feature and target values must be finite")
    if any(float(rows[i].time) >= float(rows[i + 1].time) for i in range(len(rows) - 1)):
        raise ValueError("rows must be strictly ordered by unique increasing time")
    # Overlapping validation windows duplicate test observations and silently
    # change their effective weight in pooled metrics. This evaluator therefore
    # requires non-overlapping outer and inner validation blocks.
    effective_outer_step = outer_validation_size if outer_step is None else outer_step
    effective_inner_step = inner_validation_size if inner_step is None else inner_step
    if effective_outer_step < outer_validation_size:
        raise ValueError("outer_step must be >= outer_validation_size; overlapping test windows are not allowed")
    if effective_inner_step < inner_validation_size:
        raise ValueError("inner_step must be >= inner_validation_size; overlapping validation windows are not allowed")

    folds = make_nested_expanding_window_splits(
        len(rows),
        outer_min_train_size=outer_min_train,
        outer_validation_size=outer_validation_size,
        outer_step=outer_step,
        inner_min_train_size=inner_min_train,
        inner_validation_size=inner_validation_size,
        inner_step=inner_step,
    )
    predictions = {name: {target: [] for target in targets}
                   for name in ("G_GROUP_LASSO", "R_INDEPENDENT", "N_TRAIN_MEAN")}
    actuals = {target: [] for target in targets}
    origin_records = []

    for fold in folds:
        train = [rows[i] for i in fold["train_indices"]]
        test = [rows[i] for i in fold["test_indices"]]
        ratio = _select_group_ratio(rows, fold["inner_folds"], features, targets)
        ridge_ratio = _select_ridge_penalty(rows, fold["inner_folds"], features, targets)

        group_predictions, group_fit = _fit_predict_group(
            train, test, features, targets, ratio
        )
        ridge_predictions, _ = _fit_predict_ridge(
            train, test, features, targets, ridge_ratio
        )
        means = {target: sum(float(getattr(row, target)) for row in train) / len(train)
                 for target in targets}
        null_predictions = [dict(means) for _ in test]

        # All estimators are evaluated on exactly the same test rows.
        for row_index, row in enumerate(test):
            for target in targets:
                actuals[target].append(float(getattr(row, target)))
                predictions["G_GROUP_LASSO"][target].append(group_predictions[row_index][target])
                predictions["R_INDEPENDENT"][target].append(ridge_predictions[row_index][target])
                predictions["N_TRAIN_MEAN"][target].append(null_predictions[row_index][target])
        origin_records.append({
            "split": fold["split"],
            "train_start_time": train[0].time,
            "train_end_time": train[-1].time,
            "test_times": [row.time for row in test],
            "selected_group_ratio": ratio,
            "selected_ridge_penalty_ratio": ridge_ratio,
            "group_lasso_iterations": group_fit[-3],
            "group_lasso_kkt_residual": group_fit[-1],
        })

    results = {}
    for model in predictions:
        results[model] = {
            target: _metric(actuals[target], predictions[model][target])
            for target in targets
        }
        scales = _target_scale(rows[:outer_min_train], targets)
        normalized = []
        for target in targets:
            normalized.append(results[model][target]["rmse"] / scales[target])
        results[model]["normalized_joint_rmse"] = sum(normalized) / len(normalized)

    return {
        "status": "completed_nested_temporal_software_comparison",
        "estimators": ["G_GROUP_LASSO", "R_INDEPENDENT", "N_TRAIN_MEAN"],
        "independent_lasso": "not_implemented_not_compared",
        "outer_split_count": len(folds),
        "common_test_observation_count": sum(len(fold["test_indices"]) for fold in folds),
        "features": list(features),
        "targets": list(targets),
        "results": results,
        "folds": origin_records,
        "selection": {
            "group_lasso": "common inner temporal folds; minimum mean target-wise MSE normalized by each inner training target SD",
            "independent_ridge": "same inner folds and loss; normalized lambda grid; alpha = lambda * n_train because the ridge solver uses unnormalized SSE",
            "candidate_budget": {"group_lasso": len(MULTITASK_RATIO_GRID), "independent_ridge": len(RIDGE_RATIO_GRID)},
            "tie_break": "stronger penalty selected on exact loss ties",
        },
        "limitations": [
            "no independent lasso estimator is implemented or compared",
            "no historical feature-availability or data-vintage reconstruction",
            "no survey design, weights, strata, PSU or replicate-weight inference",
            "overlapping outer validation blocks can duplicate test observations when outer_step is smaller than outer_validation_size",
            "software and synthetic tests are not empirical validation or causal evidence",
        ],
    }
