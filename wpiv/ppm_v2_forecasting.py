"""Research-only direct-horizon forecast runners for synthetic development.

This is a software prototype, not a locked PPM V2 estimator. It accepts an
already aligned training table whose rows represent forecast origins and whose
target is the future outcome at the declared horizon. No CES/HICP data loading,
vintage authentication, tuning, or empirical execution is performed here.
"""
from __future__ import annotations

import math
from typing import Mapping, Sequence


def _finite(value, name):
    try:
        x = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name}_must_be_numeric") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name}_must_be_finite")
    return x


def _validate_rows(rows, target_column, feature_columns):
    if not rows:
        raise ValueError("training_rows_required")
    out = []
    for idx, row in enumerate(rows):
        if target_column not in row:
            raise ValueError(f"missing_target_at_row_{idx}")
        y = _finite(row[target_column], f"target_row_{idx}")
        xs = [_finite(row[c], f"feature_{c}_row_{idx}") for c in feature_columns]
        out.append((y, xs))
    return out


def _solve_linear_system(a, b):
    """Gaussian elimination with partial pivoting; raises on singular systems."""
    n = len(b)
    m = [list(map(float, row)) + [float(rhs)] for row, rhs in zip(a, b)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ValueError("singular_ridge_system")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        for j in range(col, n + 1):
            m[col][j] /= scale
        for r in range(n):
            if r == col:
                continue
            factor = m[r][col]
            for j in range(col, n + 1):
                m[r][j] -= factor * m[col][j]
    return [m[i][n] for i in range(n)]


def forecast_naive_last(training_rows, target_column="target"):
    ys = [_finite(r[target_column], "target") for r in training_rows]
    if not ys:
        raise ValueError("training_rows_required")
    return ys[-1]


def forecast_expanding_mean(training_rows, target_column="target"):
    ys = [_finite(r[target_column], "target") for r in training_rows]
    if not ys:
        raise ValueError("training_rows_required")
    return sum(ys) / len(ys)


def forecast_drift(training_rows, target_column="target"):
    ys = [_finite(r[target_column], "target") for r in training_rows]
    if not ys:
        raise ValueError("training_rows_required")
    if len(ys) == 1:
        return ys[-1]
    return ys[-1] + (ys[-1] - ys[0]) / (len(ys) - 1)


def forecast_ridge_prototype(training_rows, origin_features: Mapping[str, object],
                             feature_columns: Sequence[str], target_column="target",
                             penalty=1.0):
    """Fit training-only standardized ridge with unpenalized intercept."""
    cols = list(feature_columns)
    if not cols or len(set(cols)) != len(cols):
        raise ValueError("unique_feature_columns_required")
    lam = _finite(penalty, "penalty")
    if lam <= 0:
        raise ValueError("penalty_must_be_positive")
    data = _validate_rows(training_rows, target_column, cols)
    if len(data) <= len(cols):
        raise ValueError("training_rows_must_exceed_feature_count")
    if any(c not in origin_features for c in cols):
        raise ValueError("origin_feature_missing")
    x_origin = [_finite(origin_features[c], f"origin_feature_{c}") for c in cols]
    p = len(cols)
    means = [sum(xs[j] for _, xs in data) / len(data) for j in range(p)]
    scales = []
    for j in range(p):
        var = sum((xs[j] - means[j]) ** 2 for _, xs in data) / len(data)
        sd = math.sqrt(var)
        scales.append(sd if sd > 1e-12 else 1.0)
    z = [[1.0] + [(xs[j] - means[j]) / scales[j] for j in range(p)] for _, xs in data]
    ys = [y for y, _ in data]
    d = p + 1
    xtx = [[sum(row[i] * row[j] for row in z) for j in range(d)] for i in range(d)]
    xty = [sum(z[k][i] * ys[k] for k in range(len(ys))) for i in range(d)]
    for j in range(1, d):
        xtx[j][j] += lam
    beta = _solve_linear_system(xtx, xty)
    zo = [1.0] + [(x_origin[j] - means[j]) / scales[j] for j in range(p)]
    pred = sum(a * b for a, b in zip(beta, zo))
    if not math.isfinite(pred):
        raise ArithmeticError("non_finite_forecast")
    return {"point": pred, "coefficients": beta, "training_feature_means": means,
            "training_feature_scales": scales, "penalty": lam,
            "status": "synthetic_prototype_not_locked"}


def score_common_forecasts(actual_by_origin: Mapping[str, object],
                           forecasts_by_model: Mapping[str, Mapping[str, object]]):
    """Score only exact common origins with finite actuals and forecasts."""
    if not forecasts_by_model:
        raise ValueError("at_least_one_model_required")
    origin_sets = [set(v) for v in forecasts_by_model.values()]
    common = set(actual_by_origin)
    for s in origin_sets:
        common &= s
    origins = sorted(common)
    if not origins:
        raise ValueError("no_common_forecast_origins")
    actual = {o: _finite(actual_by_origin[o], "actual") for o in origins}
    result = {"common_origin_count": len(origins), "origins": origins, "models": {}}
    for model, values in forecasts_by_model.items():
        errors = [_finite(values[o], f"forecast_{model}") - actual[o] for o in origins]
        mae = sum(abs(e) for e in errors) / len(errors)
        rmse = math.sqrt(sum(e * e for e in errors) / len(errors))
        result["models"][model] = {"mae": mae, "rmse": rmse,
                                   "mean_error_forecast_minus_actual": sum(errors) / len(errors)}
    return result
