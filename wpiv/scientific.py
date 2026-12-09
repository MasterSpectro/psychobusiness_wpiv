"""Core WP IV calculations using only the Python standard library.

The functions deliberately operate on already audited rows. They do not infer
survey coding, weights, or cross-instrument mappings.
"""
import math


def effective_sample_size(weights):
    total = sum(weights)
    return total * total / sum(w * w for w in weights) if weights and sum(w * w for w in weights) else 0.0


def valid_probability_row(row, probability_columns, tolerance=0.0002):
    """Validate one CES points vector after scaling from 0-100."""
    try:
        values = [float(row[c]) / 100.0 for c in probability_columns]
    except (KeyError, TypeError, ValueError):
        return False
    return bool(values) and all(0 <= v <= 1 for v in values) and abs(sum(values) - 1.0) <= tolerance


def filter_probability_rows(rows, probability_columns, tolerance=0.0002):
    """Return valid rows and a reason-count journal for excluded rows."""
    valid, excluded = [], {}
    for row in rows:
        try:
            values = [float(row[c]) / 100.0 for c in probability_columns]
        except (KeyError, TypeError, ValueError):
            excluded["missing_or_non_numeric"] = excluded.get("missing_or_non_numeric", 0) + 1
            continue
        if any(v < 0 or v > 1 for v in values):
            excluded["outside_0_100"] = excluded.get("outside_0_100", 0) + 1
        elif abs(sum(values) - 1.0) > tolerance:
            excluded["sum_not_100"] = excluded.get("sum_not_100", 0) + 1
        else:
            valid.append(row)
    return valid, excluded


def normalized_entropy(probabilities):
    """Entropy of a probability vector, normalized to [0, 1]."""
    p = [float(x) for x in probabilities]
    if not p or any(x < 0 for x in p):
        raise ValueError("probabilities must be non-negative")
    total = sum(p)
    if total <= 0:
        raise ValueError("probabilities must have positive mass")
    p = [x / total for x in p]
    h = -sum(x * math.log(x) for x in p if x > 0)
    return h / math.log(len(p)) if len(p) > 1 else 0.0


def weighted_probability_distribution(rows, probability_columns, weight_column):
    """Return the weighted population probability vector for one wave."""
    totals = [0.0] * len(probability_columns)
    weight_total = 0.0
    for row in rows:
        weight = float(row[weight_column])
        values = [float(row[c]) / 100.0 for c in probability_columns]
        if len(values) != len(probability_columns) or any(v < 0 or v > 1 for v in values):
            raise ValueError("probability values must be in [0, 100] before scaling")
        if abs(sum(values) - 1.0) > 0.0002:
            raise ValueError("probability bins do not sum to 100 points")
        for i, value in enumerate(values):
            totals[i] += weight * value
        weight_total += weight
    if weight_total <= 0:
        raise ValueError("weights must have positive mass")
    return [x / weight_total for x in totals]


def weighted_mean_individual_entropy(rows, probability_columns, weight_column):
    total_weight = 0.0
    total_entropy = 0.0
    for row in rows:
        weight = float(row[weight_column])
        values = [float(row[c]) / 100.0 for c in probability_columns]
        total_entropy += weight * normalized_entropy(values)
        total_weight += weight
    return total_entropy / total_weight if total_weight else 0.0


def jensen_shannon_gap(rows, probability_columns, weight_column):
    """H(mean distribution) - mean H(individual), a disagreement measure."""
    population = weighted_probability_distribution(rows, probability_columns, weight_column)
    return normalized_entropy(population) - weighted_mean_individual_entropy(
        rows, probability_columns, weight_column
    )


def safe_mae(actual, predicted):
    return sum(abs(a - p) for a, p in zip(actual, predicted)) / len(actual)


def safe_rmse(actual, predicted):
    return math.sqrt(sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual))


def fit_ols(rows, predictors, outcome):
    """Small normal-equation OLS fit for audited, low-dimensional panels."""
    if not rows:
        raise ValueError("cannot fit an empty panel")
    columns = ["__intercept__"] + list(predictors)
    x = [[1.0 if c == "__intercept__" else float(row[c]) for c in columns] for row in rows]
    y = [float(row[outcome]) for row in rows]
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
    return [coefficients["__intercept__"] + sum(coefficients[c] * float(row[c]) for c in predictors) for row in rows]
