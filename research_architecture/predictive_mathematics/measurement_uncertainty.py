"""Monte Carlo propagation of uncertainty in observed psychometric indicators.

Two covariance contracts are supported:
1. one 3x3 covariance matrix per time point, assuming independent errors over time;
2. one joint (3T)x(3T) covariance matrix, preserving within-wave and cross-wave
   dependence, e.g. estimated from aligned survey replicate weights.

These are conditional uncertainty analyses, not substitutes for a validated
latent-variable model or documented complex-survey inference.
"""
from dataclasses import replace
from math import isfinite, sqrt
from random import Random

from forecast_engine import compare_models, evaluate_final_holdout

PSYCHOMETRIC_FIELDS = ("psych_mean", "psych_sd", "psych_skew")


def _cholesky_psd(matrix, *, tolerance=1e-10):
    size = len(matrix)
    if size < 1 or any(len(row) != size for row in matrix):
        raise ValueError("covariance matrix must be non-empty and square")
    values = [[float(value) for value in row] for row in matrix]
    for i in range(size):
        for j in range(size):
            if not isfinite(values[i][j]):
                raise ValueError("covariance entries must be finite")
            if abs(values[i][j] - values[j][i]) > tolerance:
                raise ValueError("covariance matrix must be symmetric")
    lower = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i + 1):
            residual = values[i][j] - sum(
                lower[i][k] * lower[j][k] for k in range(j)
            )
            if i == j:
                if residual < -tolerance:
                    raise ValueError("covariance matrix must be positive semidefinite")
                lower[i][j] = sqrt(max(0.0, residual))
            elif lower[j][j] > tolerance:
                lower[i][j] = residual / lower[j][j]
            elif abs(residual) > tolerance:
                raise ValueError("covariance matrix must be positive semidefinite")
    return lower


def _quantile(values, probability):
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize an empty distribution")
    position = (len(ordered) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] * (1.0 - fraction) + ordered[upper] * fraction


def _summary(values):
    return {
        "mean": sum(values) / len(values),
        "median": _quantile(values, 0.5),
        "p05": _quantile(values, 0.05),
        "p95": _quantile(values, 0.95),
        "n_draws": len(values),
    }


def _rebuild_rows(rows, sampled_vectors):
    drawn = []
    previous_mean, previous_sd = 0.0, 1.0
    for row, sampled in zip(rows, sampled_vectors):
        mean, sd, skew = sampled
        sd = max(0.05, sd)
        drawn.append(replace(
            row,
            psych_mean=mean,
            psych_sd=sd,
            psych_skew=skew,
            psych_mean_lag=previous_mean,
            psych_sd_change=sd - previous_sd,
            psych_sd_sq=(sd - 0.9) ** 2,
        ))
        previous_mean, previous_sd = mean, sd
    return drawn


def _draw_time_independent(rows, lower_matrices, rng):
    sampled_vectors = []
    for row, lower in zip(rows, lower_matrices):
        z = [rng.gauss(0.0, 1.0) for _ in range(3)]
        means = [float(getattr(row, field)) for field in PSYCHOMETRIC_FIELDS]
        sampled_vectors.append([
            means[i] + sum(lower[i][j] * z[j] for j in range(i + 1))
            for i in range(3)
        ])
    return _rebuild_rows(rows, sampled_vectors)


def draw_psychometric_panel(rows, covariance_by_time, *, rng):
    """Draw indicators with 3x3 within-time covariance and independent times."""
    if len(rows) != len(covariance_by_time):
        raise ValueError("one covariance matrix is required for each time row")
    lower_matrices = []
    for covariance in covariance_by_time:
        if len(covariance) != 3:
            raise ValueError("each time-specific covariance matrix must be 3x3")
        lower_matrices.append(_cholesky_psd(covariance))
    return _draw_time_independent(rows, lower_matrices, rng)


def _draw_joint_from_lower(rows, lower, rng):
    dimension = 3 * len(rows)
    means = [
        float(getattr(row, field))
        for row in rows
        for field in PSYCHOMETRIC_FIELDS
    ]
    z = [rng.gauss(0.0, 1.0) for _ in range(dimension)]
    sampled = [
        means[i] + sum(lower[i][j] * z[j] for j in range(i + 1))
        for i in range(dimension)
    ]
    sampled_vectors = [
        sampled[index:index + 3]
        for index in range(0, dimension, 3)
    ]
    return _rebuild_rows(rows, sampled_vectors)


def draw_psychometric_panel_joint(rows, joint_covariance, *, rng):
    """Draw indicators from a joint 3T covariance, preserving cross-time errors."""
    dimension = 3 * len(rows)
    if len(joint_covariance) != dimension:
        raise ValueError("joint covariance dimension must equal 3 times number of rows")
    lower = _cholesky_psd(joint_covariance)
    return _draw_joint_from_lower(rows, lower, rng)


def _propagate(
    rows,
    draw_panel,
    *,
    n_draws,
    seed,
    min_train,
    step,
    holdout_fraction,
    method,
    temporal_assumption,
):
    if not isinstance(n_draws, int) or n_draws < 2:
        raise ValueError("n_draws must be an integer of at least 2")
    if not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    rng = Random(seed)
    model_names = ("NAIVE_PERSISTENCE", "M0", "M1", "M2", "M3")
    rolling = {name: {"mae": [], "rmse": []} for name in model_names}
    holdout = {name: {"mae": [], "rmse": []} for name in model_names}
    rolling_gain, holdout_gain = [], []

    for _ in range(n_draws):
        sampled_rows = draw_panel(rng)
        rolling_results = compare_models(sampled_rows, min_train=min_train, step=step)
        by_name = {result["model"]: result for result in rolling_results}
        for name in model_names:
            rolling[name]["mae"].append(by_name[name]["mae"])
            rolling[name]["rmse"].append(by_name[name]["rmse"])
        rolling_gain.append(by_name["M0"]["mae"] - by_name["M3"]["mae"])

        final = evaluate_final_holdout(sampled_rows, holdout_fraction=holdout_fraction)
        for name, result in final["models"].items():
            holdout[name]["mae"].append(result["mae"])
            holdout[name]["rmse"].append(result["rmse"])
        holdout_gain.append(final["models"]["M0"]["mae"] - final["models"]["M3"]["mae"])

    return {
        "status": "completed",
        "method": method,
        "n_draws": n_draws,
        "seed": seed,
        "uncertainty_scope": "psych_mean_psych_sd_psych_skew",
        "temporal_error_assumption": temporal_assumption,
        "psych_sd_boundary": "clamped_to_0.05",
        "rolling_origin": {
            "min_train": min_train,
            "step": step,
            "models": {
                name: {metric: _summary(values) for metric, values in metrics.items()}
                for name, metrics in rolling.items()
            },
            "gain_mae_M0_minus_M3": _summary(rolling_gain),
            "frequency_gain_positive": sum(value > 0 for value in rolling_gain) / n_draws,
        },
        "final_holdout": {
            "holdout_fraction": holdout_fraction,
            "models": {
                name: {metric: _summary(values) for metric, values in metrics.items()}
                for name, metrics in holdout.items()
            },
            "gain_mae_M0_minus_M3": _summary(holdout_gain),
            "frequency_gain_positive": sum(value > 0 for value in holdout_gain) / n_draws,
        },
        "interpretation_limit": (
            "Monte Carlo summaries are conditional on supplied covariance matrices; "
            "they are not design-based confidence intervals or empirical validation."
        ),
    }


def propagate_psychometric_uncertainty(
    rows,
    covariance_by_time=None,
    *,
    joint_covariance=None,
    n_draws=200,
    seed=20261216,
    min_train=80,
    step=1,
    holdout_fraction=0.2,
):
    """Propagate psychometric uncertainty through rolling and final-holdout scores.

    Supply exactly one covariance contract: covariance_by_time (one 3x3 matrix
    per time point, independent across time) or joint_covariance (one 3T x 3T
    matrix, preserving cross-time dependence).
    Positive gain M0_minus_M3 means M3 has lower MAE than M0.
    """
    if (covariance_by_time is None) == (joint_covariance is None):
        raise ValueError("supply exactly one of covariance_by_time or joint_covariance")
    if covariance_by_time is not None:
        if len(rows) != len(covariance_by_time):
            raise ValueError("one covariance matrix is required for each time row")
        lower_matrices = []
        for matrix in covariance_by_time:
            if len(matrix) != 3:
                raise ValueError("each time-specific covariance matrix must be 3x3")
            lower_matrices.append(_cholesky_psd(matrix))
        return _propagate(
            rows,
            lambda rng: _draw_time_independent(rows, lower_matrices, rng),
            n_draws=n_draws,
            seed=seed,
            min_train=min_train,
            step=step,
            holdout_fraction=holdout_fraction,
            method="conditional_monte_carlo_measurement_error",
            temporal_assumption="independent_across_time",
        )

    dimension = 3 * len(rows)
    if len(joint_covariance) != dimension:
        raise ValueError("joint covariance dimension must equal 3 times number of rows")
    lower = _cholesky_psd(joint_covariance)
    return _propagate(
        rows,
        lambda rng: _draw_joint_from_lower(rows, lower, rng),
        n_draws=n_draws,
        seed=seed,
        min_train=min_train,
        step=step,
        holdout_fraction=holdout_fraction,
        method="joint_covariance_monte_carlo_measurement_error",
        temporal_assumption="joint_covariance_preserves_cross_time_dependence",
    )
