"""Survey-weighted least-squares point-estimation prototype for PPM.

The default is unregularized weighted least squares. A ridge penalty is available
only when explicitly requested. This module does not estimate design-based
standard errors or account for strata, clusters, replicate weights,
finite-population corrections, or nonresponse adjustments.
"""
from math import isfinite


def fit_weighted_ols(rows, feature_names, weights, ridge_penalty=0.0):
    """Fit an intercept model by weighted least squares.

    Rows expose feature attributes and target_next. Weights are non-negative
    finite case weights. Zero-weight rows are allowed but excluded from fitting.
    """
    rows = list(rows)
    weights = list(weights)
    if len(rows) != len(weights):
        raise ValueError("weights length must equal rows length")
    if not rows:
        raise ValueError("at least one observation is required")
    if len(rows) <= len(feature_names) + 2:
        raise ValueError("insufficient observations for requested model")

    checked = []
    for weight in weights:
        value = float(weight)
        if not isfinite(value) or value < 0:
            raise ValueError("weights must be finite and non-negative")
        checked.append(value)
    ridge_penalty = float(ridge_penalty)
    if not isfinite(ridge_penalty) or ridge_penalty < 0:
        raise ValueError("ridge_penalty must be finite and non-negative")
    total_weight = sum(checked)
    if not isfinite(total_weight) or total_weight <= 0:
        raise ValueError("sum of weights must be positive")

    positive = [(row, weight) for row, weight in zip(rows, checked) if weight > 0]
    if len(positive) <= len(feature_names) + 1:
        raise ValueError("insufficient positive-weight observations")

    mean_weight = total_weight / len(rows)
    scaled = [weight / mean_weight for weight in checked]
    p = len(feature_names) + 1
    xtwx = [[0.0] * p for _ in range(p)]
    xtwy = [0.0] * p
    for row, weight in zip(rows, scaled):
        if weight == 0:
            continue
        values = [1.0] + [float(getattr(row, name)) for name in feature_names]
        target = float(row.target_next)
        if not all(isfinite(value) for value in values + [target]):
            raise ValueError("features and target must be finite")
        for i in range(p):
            xtwy[i] += weight * values[i] * target
            for j in range(p):
                xtwx[i][j] += weight * values[i] * values[j]

    if ridge_penalty > 0:
        for i in range(1, p):
            xtwx[i][i] += ridge_penalty
    coefficients = _solve(xtwx, xtwy)
    sum_squares = sum(weight * weight for weight in checked)
    effective_n = total_weight * total_weight / sum_squares
    return {
        "coefficients": coefficients,
        "n_observations": len(rows),
        "n_positive_weight": len(positive),
        "sum_weights": total_weight,
        "effective_sample_size": effective_n,
        "ridge_penalty": ridge_penalty,
    }


def _solve(matrix, vector):
    """Solve a small linear system by pivoted Gauss-Jordan elimination."""
    augmented = [
        list(map(float, row)) + [float(vector[i])]
        for i, row in enumerate(matrix)
    ]
    size = len(augmented)
    for column in range(size):
        pivot = max(range(column, size),
                    key=lambda row_index: abs(augmented[row_index][column]))
        if abs(augmented[pivot][column]) < 1e-12:
            raise ValueError("singular weighted design matrix")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row_index in range(size):
            if row_index == column:
                continue
            factor = augmented[row_index][column]
            augmented[row_index] = [
                augmented[row_index][j] - factor * augmented[column][j]
                for j in range(size + 1)
            ]
    return [augmented[i][-1] for i in range(size)]
