"""Weighted grouped holdout for cross-sectional complex-survey prediction.

This is deliberately separate from the chronological forecasting engine.
It evaluates transport to unseen sampling clusters, not prediction of future
time points. No survey variance estimator is implied by weighted point scores.
"""
from math import sqrt, isfinite
from random import Random

RIDGE_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)


def _validate(rows, feature_blocks, targets, group_field, stratum_field, weight_field):
    if len(rows) < 20:
        raise ValueError("at least 20 rows are required")
    all_features = sorted({f for block in feature_blocks.values() for f in block})
    if not all_features or not targets:
        raise ValueError("feature blocks and targets must be non-empty")
    seen = {}
    for i, row in enumerate(rows):
        group = row.get(group_field)
        stratum = row.get(stratum_field)
        if group in (None, "") or stratum in (None, ""):
            raise ValueError("group and stratum identifiers must be present")
        if group in seen and seen[group] != stratum:
            raise ValueError("a sampling group cannot belong to multiple strata")
        seen[group] = stratum
        weight = float(row.get(weight_field))
        if not isfinite(weight) or weight <= 0:
            raise ValueError("survey weights must be finite and strictly positive")
        for name in all_features + list(targets):
            value = float(row.get(name))
            if not isfinite(value):
                raise ValueError(f"missing or non-finite value in common sample: {name}")
    return all_features


def grouped_stratified_split(rows, *, group_field, stratum_field,
                             test_fraction=0.25, seed=20261216):
    """Split whole PSUs within strata; never split respondents from one PSU."""
    if not 0.1 <= test_fraction <= 0.5:
        raise ValueError("test_fraction must be between 0.1 and 0.5")
    by_stratum = {}
    group_stratum = {}
    for row in rows:
        group, stratum = row[group_field], row[stratum_field]
        if group in group_stratum and group_stratum[group] != stratum:
            raise ValueError("a group appears in more than one stratum")
        group_stratum[group] = stratum
        by_stratum.setdefault(stratum, set()).add(group)
    rng = Random(seed)
    test_groups = set()
    train_only_singleton_strata = []
    for stratum, group_set in sorted(by_stratum.items(), key=lambda x: str(x[0])):
        groups = sorted(group_set, key=str)
        if len(groups) < 2:
            train_only_singleton_strata.append(stratum)
            continue
        rng.shuffle(groups)
        n_test = max(1, min(len(groups)-1, round(len(groups)*test_fraction)))
        test_groups.update(groups[:n_test])
    train_groups = set(group_stratum) - test_groups
    if not test_groups or not train_groups:
        raise ValueError("grouped split requires at least one train and one test group")
    train = [r for r in rows if r[group_field] in train_groups]
    test = [r for r in rows if r[group_field] in test_groups]
    return {
        "train": train, "test": test,
        "train_groups": sorted(train_groups, key=str),
        "test_groups": sorted(test_groups, key=str),
        "singleton_strata_train_only": train_only_singleton_strata,
    }


def _weighted_mean(values, weights):
    total = sum(weights)
    return sum(v*w for v, w in zip(values, weights))/total


def _fit_ridge(rows, features, target, *, weight_field, penalty):
    weights = [float(r[weight_field]) for r in rows]
    # Scaling weights to mean one leaves the minimizer unchanged and improves
    # numerical stability across survey-weight conventions.
    mean_weight = sum(weights)/len(weights)
    weights = [w/mean_weight for w in weights]
    x = [[float(r[f]) for f in features] for r in rows]
    y = [float(r[target]) for r in rows]
    total = sum(weights)
    means = [_weighted_mean([row[j] for row in x], weights) for j in range(len(features))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum(w*(row[j]-mean)**2 for row, w in zip(x, weights))/total
        scales.append(sqrt(variance) if variance > 1e-16 else 1.0)
    y_mean = _weighted_mean(y, weights)
    y_variance = sum(w*(v-y_mean)**2 for v, w in zip(y, weights))/total
    y_scale = sqrt(y_variance) if y_variance > 1e-16 else 1.0
    z = [[(row[j]-means[j])/scales[j] for j in range(len(features))] for row in x]
    p = len(features)+1
    xtx = [[0.0]*p for _ in range(p)]
    xty = [0.0]*p
    for values, outcome, weight in zip(z, y, weights):
        vector = [1.0]+values
        ys = (outcome-y_mean)/y_scale
        for i in range(p):
            xty[i] += weight*vector[i]*ys
            for j in range(p):
                xtx[i][j] += weight*vector[i]*vector[j]
    for i in range(1, p):
        xtx[i][i] += penalty
    beta = _solve(xtx, xty)
    return means, scales, y_mean, y_scale, beta


def _solve(matrix, vector):
    a = [list(map(float, row))+[float(vector[i])] for i, row in enumerate(matrix)]
    n = len(a)
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("singular weighted ridge system")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v/scale for v in a[col]]
        for r in range(n):
            if r != col:
                factor = a[r][col]
                a[r] = [a[r][c]-factor*a[col][c] for c in range(n+1)]
    return [a[i][-1] for i in range(n)]


def _predict(row, features, fitted):
    means, scales, y_mean, y_scale, beta = fitted
    z = [float(row[f]) for f in features]
    return y_mean+y_scale*(beta[0]+sum(
        beta[j+1]*(z[j]-means[j])/scales[j] for j in range(len(features))
    ))


def _weighted_rmse(actual, predicted, weights):
    return sqrt(sum(w*(a-p)**2 for a, p, w in zip(actual, predicted, weights))/sum(weights))


def _metrics(actual, predicted, weights):
    total = sum(weights)
    return {
        "n": len(actual),
        "weighted_mae": sum(w*abs(a-p) for a, p, w in zip(actual, predicted, weights))/total,
        "weighted_rmse": _weighted_rmse(actual, predicted, weights),
        "effective_n_weights": total*total/sum(w*w for w in weights),
    }


def _choose_penalty(train, features, target, *, group_field, stratum_field,
                    weight_field, seed):
    try:
        split = grouped_stratified_split(
            train, group_field=group_field, stratum_field=stratum_field,
            test_fraction=0.25, seed=seed,
        )
    except ValueError:
        return 1.0
    best = None
    for penalty in RIDGE_GRID:
        try:
            fitted = _fit_ridge(split["train"], features, target,
                                weight_field=weight_field, penalty=penalty)
            actual = [float(r[target]) for r in split["test"]]
            predicted = [_predict(r, features, fitted) for r in split["test"]]
            weights = [float(r[weight_field]) for r in split["test"]]
            loss = _weighted_rmse(actual, predicted, weights)
        except ValueError:
            continue
        if best is None or loss < best[0]:
            best = (loss, penalty)
    return best[1] if best else 1.0


def evaluate_grouped_holdout(rows, *, feature_blocks, targets,
                             group_field, stratum_field, weight_field,
                             test_fraction=0.25, seeds=(20261216, 20261217, 20261218),
                             single_feature_block=None):
    """Repeated stratified PSU holdout with weighted ridge and nested tuning.

    All models use the same complete-case sample and same outer group split.
    The function reports weighted point prediction metrics, not design-based
    standard errors. For that, replicate weights or a fully documented design
    variance procedure are still required.
    """
    all_features = _validate(rows, feature_blocks, targets, group_field, stratum_field, weight_field)
    blocks = dict(feature_blocks)
    if single_feature_block:
        for feature in single_feature_block:
            blocks["SINGLE_"+feature.upper()] = (feature,)
    runs = []
    for seed in seeds:
        split = grouped_stratified_split(
            rows, group_field=group_field, stratum_field=stratum_field,
            test_fraction=test_fraction, seed=seed,
        )
        train, test = split["train"], split["test"]
        by_model = {}
        for model, features in blocks.items():
            by_model[model] = {}
            for target in targets:
                penalty = _choose_penalty(
                    train, features, target, group_field=group_field,
                    stratum_field=stratum_field, weight_field=weight_field,
                    seed=seed+7919,
                )
                fitted = _fit_ridge(train, features, target,
                                    weight_field=weight_field, penalty=penalty)
                actual = [float(r[target]) for r in test]
                predicted = [_predict(r, features, fitted) for r in test]
                weights = [float(r[weight_field]) for r in test]
                by_model[model][target] = {
                    **_metrics(actual, predicted, weights),
                    "ridge_penalty": penalty,
                }
            if len(targets) > 1:
                normalized = []
                train_weights = [float(r[weight_field]) for r in train]
                for target in targets:
                    values = [float(r[target]) for r in train]
                    mean = _weighted_mean(values, train_weights)
                    sd = sqrt(sum(w*(v-mean)**2 for v, w in zip(values, train_weights))/sum(train_weights)) or 1.0
                    normalized.append(by_model[model][target]["weighted_rmse"]/sd)
                by_model[model]["normalized_joint_rmse"] = sum(normalized)/len(normalized)
        runs.append({
            "seed": seed,
            "n_train": len(train), "n_test": len(test),
            "train_groups": split["train_groups"],
            "test_groups": split["test_groups"],
            "singleton_strata_train_only": split["singleton_strata_train_only"],
            "models": by_model,
        })
    summary = {}
    for model in blocks:
        summary[model] = {}
        for target in targets:
            values = [run["models"][model][target]["weighted_rmse"] for run in runs]
            summary[model][target] = {
                "median_weighted_rmse": sorted(values)[len(values)//2],
                "min_weighted_rmse": min(values),
                "max_weighted_rmse": max(values),
                "n_repeats": len(values),
            }
    return {
        "status": "completed_grouped_cross_sectional_validation",
        "estimand": "prediction_generalization_to_unseen_sampling_groups",
        "split": "stratified_group_holdout_by_sampling_cluster",
        "weighting": weight_field,
        "n_rows": len(rows),
        "n_groups": len({r[group_field] for r in rows}),
        "n_strata": len({r[stratum_field] for r in rows}),
        "feature_blocks": {k: list(v) for k, v in blocks.items()},
        "targets": list(targets),
        "all_features_validated": all_features,
        "runs": runs,
        "summary": summary,
        "interpretation_limit": (
            "Weighted predictive point scores are not design-based uncertainty estimates; "
            "survey replicate weights or documented PSU/stratum variance methods are required. "
            "Grouped holdout tests cross-sectional transport, not future temporal forecasting."
        ),
    }
