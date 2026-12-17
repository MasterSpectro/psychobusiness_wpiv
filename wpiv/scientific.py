"""Core WP IV calculations using only the Python standard library.

Inputs must already be harmonized and audited. These functions validate
numeric domains; they do not infer survey coding or survey-design variance.
"""
import math


def _finite_float(value, label):
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be numeric") from exc
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite")
    return number


def _probability_values(row, columns):
    if not columns:
        raise ValueError("at least one probability column is required")
    values = [_finite_float(row[column], f"probability {column}") / 100.0 for column in columns]
    if any(value < 0 or value > 1 for value in values):
        raise ValueError("probability values must be in [0, 100] before scaling")
    if abs(sum(values) - 1.0) > 0.0002:
        raise ValueError("probability bins do not sum to 100 points")
    return values


def effective_sample_size(weights):
    values = [_finite_float(weight, "weight") for weight in weights]
    if any(weight < 0 for weight in values):
        raise ValueError("weights must be non-negative")
    if not values:
        return 0.0
    total = sum(values)
    squares = sum(weight * weight for weight in values)
    if total <= 0 or squares <= 0:
        raise ValueError("weights must have positive total mass")
    return total * total / squares


def valid_probability_row(row, probability_columns, tolerance=0.0002):
    try:
        tolerance = _finite_float(tolerance, "tolerance")
        if tolerance < 0:
            return False
        values = [_finite_float(row[column], f"probability {column}") / 100.0 for column in probability_columns]
    except (KeyError, TypeError, ValueError):
        return False
    return bool(values) and all(0 <= value <= 1 for value in values) and abs(sum(values) - 1.0) <= tolerance


def filter_probability_rows(rows, probability_columns, tolerance=0.0002):
    """Return valid rows and a reason-count journal for excluded rows."""
    tolerance = _finite_float(tolerance, "tolerance")
    if tolerance < 0:
        raise ValueError("tolerance must be non-negative")
    valid, excluded = [], {}
    for row in rows:
        try:
            values = [_finite_float(row[column], f"probability {column}") / 100.0 for column in probability_columns]
        except (KeyError, TypeError, ValueError):
            excluded["missing_non_numeric_or_non_finite"] = excluded.get("missing_non_numeric_or_non_finite", 0) + 1
            continue
        if any(value < 0 or value > 1 for value in values):
            reason = "outside_0_100"
        elif abs(sum(values) - 1.0) > tolerance:
            reason = "sum_not_100"
        else:
            valid.append(row)
            continue
        excluded[reason] = excluded.get(reason, 0) + 1
    return valid, excluded


def normalized_entropy(probabilities):
    """Entropy of a finite non-negative vector, normalized to [0, 1]."""
    values = [_finite_float(value, "probability") for value in probabilities]
    if not values or any(value < 0 for value in values):
        raise ValueError("probabilities must be a non-empty non-negative vector")
    total = sum(values)
    if not math.isfinite(total) or total <= 0:
        raise ValueError("probabilities must have finite positive mass")
    probabilities = [value / total for value in values]
    entropy = -sum(value * math.log(value) for value in probabilities if value > 0)
    return entropy / math.log(len(probabilities)) if len(probabilities) > 1 else 0.0


def _validated_weight(row, column):
    weight = _finite_float(row[column], f"weight {column}")
    if weight < 0:
        raise ValueError("weights must be non-negative")
    return weight


def weighted_probability_distribution(rows, probability_columns, weight_column):
    """Return the weighted population probability vector for one wave."""
    if not probability_columns:
        raise ValueError("at least one probability column is required")
    totals = [0.0] * len(probability_columns)
    weight_total = 0.0
    for row in rows:
        weight = _validated_weight(row, weight_column)
        values = _probability_values(row, probability_columns)
        for index, value in enumerate(values):
            totals[index] += weight * value
        weight_total += weight
    if not math.isfinite(weight_total) or weight_total <= 0:
        raise ValueError("weights must have finite positive mass")
    return [value / weight_total for value in totals]


def weighted_mean_individual_entropy(rows, probability_columns, weight_column):
    total_weight = 0.0
    total_entropy = 0.0
    for row in rows:
        weight = _validated_weight(row, weight_column)
        values = _probability_values(row, probability_columns)
        if weight == 0:
            continue
        total_entropy += weight * normalized_entropy(values)
        total_weight += weight
    if not math.isfinite(total_weight) or total_weight <= 0:
        raise ValueError("weights must have finite positive mass")
    return total_entropy / total_weight


def jensen_shannon_gap(rows, probability_columns, weight_column):
    """H(mean distribution) - mean H(individual), a disagreement measure."""
    population = weighted_probability_distribution(rows, probability_columns, weight_column)
    return normalized_entropy(population) - weighted_mean_individual_entropy(rows, probability_columns, weight_column)


def _paired_finite(actual, predicted):
    actual_values = [_finite_float(value, "actual value") for value in actual]
    predicted_values = [_finite_float(value, "predicted value") for value in predicted]
    if not actual_values or len(actual_values) != len(predicted_values):
        raise ValueError("actual and predicted must have the same non-zero length")
    return actual_values, predicted_values


def safe_mae(actual, predicted):
    actual_values, predicted_values = _paired_finite(actual, predicted)
    return sum(abs(a - p) for a, p in zip(actual_values, predicted_values)) / len(actual_values)


def safe_rmse(actual, predicted):
    actual_values, predicted_values = _paired_finite(actual, predicted)
    return math.sqrt(sum((a - p) ** 2 for a, p in zip(actual_values, predicted_values)) / len(actual_values))


def fit_ols(rows, predictors, outcome):
    """Small normal-equation OLS fit for audited, low-dimensional panels."""
    if not rows:
        raise ValueError("cannot fit an empty panel")
    columns = ["__intercept__"] + list(predictors)
    x = [[1.0 if column == "__intercept__" else _finite_float(row[column], column) for column in columns] for row in rows]
    y = [_finite_float(row[outcome], outcome) for row in rows]
    k = len(columns)
    a = [[sum(x[r][i] * x[r][j] for r in range(len(rows))) for j in range(k)] for i in range(k)]
    b = [sum(x[r][i] * y[r] for r in range(len(rows))) for i in range(k)]
    for i in range(k):
        pivot = max(range(i, k), key=lambda row: abs(a[row][i]))
        if abs(a[pivot][i]) < 1e-12:
            raise ValueError("singular design matrix")
        a[i], a[pivot] = a[pivot], a[i]
        b[i], b[pivot] = b[pivot], b[i]
        divisor = a[i][i]
        a[i] = [value / divisor for value in a[i]]
        b[i] /= divisor
        for row in range(k):
            if row == i:
                continue
            factor = a[row][i]
            a[row] = [u - factor * v for u, v in zip(a[row], a[i])]
            b[row] -= factor * b[i]
    return {column: coefficient for column, coefficient in zip(columns, b)}


def predict(rows, coefficients, predictors):
    intercept = _finite_float(coefficients["__intercept__"], "intercept")
    return [
        intercept + sum(_finite_float(coefficients[column], f"coefficient {column}") * _finite_float(row[column], column) for column in predictors)
        for row in rows
    ]
