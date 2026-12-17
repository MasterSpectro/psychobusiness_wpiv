"""Audited, standard-library calculations for WP IV.

These routines do not infer survey coding, weights, missing-value rules, or
cross-instrument mappings. Inputs must already have passed source-specific
audits. Invalid numeric inputs fail explicitly rather than propagating NaNs.
"""
import math


def _finite_float(value, label):
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{label} must be numeric")
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite")
    return number


def _probability_values(row, probability_columns, *, points_scale=False):
    if not probability_columns:
        raise ValueError("at least one probability column is required")
    values = [_finite_float(row[c], f"probability {c}") for c in probability_columns]
    if points_scale:
        values = [value / 100.0 for value in values]
    if any(value < 0 or value > 1 for value in values):
        raise ValueError("probability values must be in [0, 1]")
    if abs(sum(values) - 1.0) > 0.0002:
        raise ValueError("probability bins do not sum to one (100 points)")
    return values


def effective_sample_size(weights):
    """Kish effective sample size; zero weights are allowed, negative are not."""
    values = [_finite_float(w, "weight") for w in weights]
    if any(w < 0 for w in values):
        raise ValueError("weights must be non-negative")
    scale = max(values, default=0.0)
    if scale == 0:
        return 0.0
    scaled = [w / scale for w in values]
    total = sum(scaled)
    squared = sum(w * w for w in scaled)
    return total * total / squared if squared > 0 else 0.0


def _validated_tolerance(tolerance):
    value = _finite_float(tolerance, "tolerance")
    if value < 0:
        raise ValueError("tolerance must be finite and non-negative")
    return value


def valid_probability_row(row, probability_columns, tolerance=0.0002):
    """Validate one CES points vector on its native 0-100 scale."""
    tolerance = _validated_tolerance(tolerance)
    if not probability_columns:
        return False
    try:
        values = [_finite_float(row[c], f"probability {c}") / 100.0
                  for c in probability_columns]
    except (KeyError, TypeError, ValueError, OverflowError):
        return False
    return all(0 <= v <= 1 for v in values) and abs(sum(values) - 1.0) <= tolerance


def filter_probability_rows(rows, probability_columns, tolerance=0.0002):
    """Return valid rows and a reason-count journal; never silently repair rows."""
    tolerance = _validated_tolerance(tolerance)
    if not probability_columns:
        raise ValueError("at least one probability column is required")
    valid, excluded = [], {}

    def reject(reason):
        excluded[reason] = excluded.get(reason, 0) + 1

    for row in rows:
        try:
            raw_values = [row[c] for c in probability_columns]
        except (KeyError, TypeError):
            reject("missing_or_non_numeric")
            continue
        try:
            numeric = [float(value) for value in raw_values]
        except (TypeError, ValueError, OverflowError):
            reject("missing_or_non_numeric")
            continue
        if any(not math.isfinite(value) for value in numeric):
            reject("non_finite")
            continue
        values = [value / 100.0 for value in numeric]
        if any(value < 0 or value > 1 for value in values):
            reject("outside_0_100")
        elif abs(sum(values) - 1.0) > tolerance:
            reject("sum_not_100")
        else:
            valid.append(row)
    return valid, excluded

def normalized_entropy(probabilities):
    """Shannon entropy normalized to [0, 1] for a finite nonnegative vector."""
    p = [_finite_float(x, "probability") for x in probabilities]
    if not p or any(x < 0 for x in p):
        raise ValueError("probabilities must be a non-empty non-negative vector")
    total = sum(p)
    if not math.isfinite(total) or total <= 0:
        raise ValueError("probabilities must have finite positive mass")
    p = [x / total for x in p]
    h = -sum(x * math.log(x) for x in p if x > 0)
    return h / math.log(len(p)) if len(p) > 1 else 0.0


def weighted_probability_distribution(rows, probability_columns, weight_column):
    """Return a weighted population probability vector for one wave."""
    if not rows:
        raise ValueError("cannot aggregate an empty set of rows")
    if not probability_columns:
        raise ValueError("at least one probability column is required")
    parsed = []
    for row in rows:
        weight = _finite_float(row[weight_column], "weight")
        if weight < 0:
            raise ValueError("weights must be non-negative")
        values = _probability_values(row, probability_columns, points_scale=True)
        parsed.append((weight, values))
    scale = max((weight for weight, _ in parsed), default=0.0)
    if scale <= 0:
        raise ValueError("weights must have finite positive mass")
    scaled = [(weight / scale, values) for weight, values in parsed]
    weight_total = sum(weight for weight, _ in scaled)
    return [
        sum(weight * values[i] for weight, values in scaled) / weight_total
        for i in range(len(probability_columns))
    ]


def weighted_mean_individual_entropy(rows, probability_columns, weight_column):
    if not rows:
        raise ValueError("cannot aggregate an empty set of rows")
    parsed = []
    for row in rows:
        weight = _finite_float(row[weight_column], "weight")
        if weight < 0:
            raise ValueError("weights must be non-negative")
        values = _probability_values(row, probability_columns, points_scale=True)
        parsed.append((weight, normalized_entropy(values)))
    scale = max((weight for weight, _ in parsed), default=0.0)
    if scale <= 0:
        raise ValueError("weights must have finite positive mass")
    scaled = [(weight / scale, entropy) for weight, entropy in parsed]
    total_weight = sum(weight for weight, _ in scaled)
    return sum(weight * entropy for weight, entropy in scaled) / total_weight


def jensen_shannon_gap(rows, probability_columns, weight_column):
    """H(weighted mean distribution) - weighted mean H(individual).

    This is a distributional disagreement measure, not by itself a measure of
    polarization or social influence.
    """
    population = weighted_probability_distribution(rows, probability_columns, weight_column)
    gap = normalized_entropy(population) - weighted_mean_individual_entropy(
        rows, probability_columns, weight_column
    )
    # The Jensen gap is nonnegative in theory; clamp only floating-point noise.
    if gap < -1e-10:
        raise ArithmeticError("negative Jensen-Shannon entropy gap beyond numerical tolerance")
    return max(0.0, gap)


def _paired_finite_values(actual, predicted):
    a = [_finite_float(x, "actual value") for x in actual]
    p = [_finite_float(x, "predicted value") for x in predicted]
    if not a or len(a) != len(p):
        raise ValueError("actual and predicted must have the same non-zero length")
    return a, p


def safe_mae(actual, predicted):
    a, p = _paired_finite_values(actual, predicted)
    return sum(abs(x - y) for x, y in zip(a, p)) / len(a)


def safe_rmse(actual, predicted):
    a, p = _paired_finite_values(actual, predicted)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, p)) / len(a))


def fit_ols(rows, predictors, outcome):
    """Small unweighted OLS fit for audited, low-dimensional panels.

    This is a transparent baseline implementation, not a replacement for
    survey-design inference, clustered covariance estimation, or robust
    production estimators.
    """
    if not rows:
        raise ValueError("cannot fit an empty panel")
    columns = ["__intercept__"] + list(predictors)
    x = []
    y = []
    for row in rows:
        x.append([1.0 if c == "__intercept__" else _finite_float(row[c], c)
                  for c in columns])
        y.append(_finite_float(row[outcome], outcome))
    k = len(columns)
    a = [[sum(x[r][i] * x[r][j] for r in range(len(rows))) for j in range(k)] for i in range(k)]
    b = [sum(x[r][i] * y[r] for r in range(len(rows))) for i in range(k)]
    for i in range(k):
        pivot = max(range(i, k), key=lambda r: abs(a[r][i]))
        if abs(a[pivot][i]) < 1e-12:
            raise ValueError("singular design matrix")
        a[i], a[pivot] = a[pivot], a[i]
        b[i], b[pivot] = b[pivot], b[i]
        divisor = a[i][i]
        a[i] = [v / divisor for v in a[i]]
        b[i] /= divisor
        for r in range(k):
            if r == i:
                continue
            factor = a[r][i]
            a[r] = [u - factor * v for u, v in zip(a[r], a[i])]
            b[r] -= factor * b[i]
    return {column: coefficient for column, coefficient in zip(columns, b)}


def predict(rows, coefficients, predictors):
    if "__intercept__" not in coefficients:
        raise ValueError("coefficients must contain __intercept__")
    intercept = _finite_float(coefficients["__intercept__"], "intercept")
    for column in predictors:
        if column not in coefficients:
            raise ValueError(f"missing coefficient: {column}")
    predictions = []
    for row in rows:
        value = intercept + sum(
            _finite_float(coefficients[c], f"coefficient {c}") *
            _finite_float(row[c], c) for c in predictors
        )
        if not math.isfinite(value):
            raise ValueError("prediction is not finite")
        predictions.append(value)
    return predictions
