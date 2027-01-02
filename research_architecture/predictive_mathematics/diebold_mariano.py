"""Diebold-Mariano comparison for paired, chronological forecast errors.

The loss differential is baseline loss minus candidate loss, so a positive
mean indicates lower candidate loss. Uses Bartlett Newey-West long-run
variance and optional Harvey-Leybourne-Newbold finite-sample scaling.
P-values use a Student-t reference after HLN correction, or an asymptotic normal reference otherwise.
"""
from math import erfc, exp, lgamma, log, log1p, sqrt
from statistics import NormalDist

from research_architecture.predictive_mathematics.forecast_comparison import compare_forecasts
from research_architecture.predictive_mathematics.multiple_testing import holm_adjust_p_values


def _loss(error, loss):
    if loss == "absolute":
        return abs(error)
    if loss == "squared":
        return error * error
    raise ValueError("loss must be 'absolute' or 'squared'")


def _hac_long_run_variance(values, max_lag):
    n = len(values)
    mean = sum(values) / n
    centered = [value - mean for value in values]
    long_run = sum(value * value for value in centered) / n
    for lag in range(1, max_lag + 1):
        covariance = sum(centered[t] * centered[t - lag] for t in range(lag, n)) / n
        weight = 1.0 - lag / (max_lag + 1.0)
        long_run += 2.0 * weight * covariance
    return max(0.0, long_run)


def _beta_continued_fraction(a, b, x):
    """Continued fraction for the regularized incomplete beta function."""
    max_iterations, epsilon, tiny = 200, 3.0e-14, 1.0e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    result = d
    for m in range(1, max_iterations + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        result *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        result *= delta
        if abs(delta - 1.0) < epsilon:
            return result
    raise ArithmeticError("incomplete beta continued fraction did not converge")


def _regularized_incomplete_beta(x, a, b):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    front = exp(lgamma(a + b) - lgamma(a) - lgamma(b)
                + a * log(x) + b * log1p(-x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _beta_continued_fraction(a, b, x) / a
    return 1.0 - front * _beta_continued_fraction(b, a, 1.0 - x) / b


def _student_t_two_sided_p_value(statistic, degrees_of_freedom):
    x = degrees_of_freedom / (degrees_of_freedom + statistic * statistic)
    return _regularized_incomplete_beta(
        x, degrees_of_freedom / 2.0, 0.5
    )


def diebold_mariano(
    records, *, baseline_model, loss="squared", hac_lags=None,
    confidence_level=0.95, significance_level=0.05, small_sample_correction=True,
    multiplicity_correction=None,
):
    """Compare predictive accuracy using paired loss differentials.

    The differential is baseline loss minus candidate loss; positive favours
    the candidate. valid_time must be chronologically sortable (prefer ISO-8601).
    For overlapping h-step forecasts, HAC lags must be at least h-1.
    After HLN correction, the two-sided p-value uses a Student-t reference
    with n-1 degrees of freedom; otherwise it uses the asymptotic normal.
    """
    if loss not in ("absolute", "squared"):
        raise ValueError("loss must be 'absolute' or 'squared'")
    if hac_lags is not None and (
        isinstance(hac_lags, bool) or not isinstance(hac_lags, int) or hac_lags < 0
    ):
        raise ValueError("hac_lags must be a non-negative integer or None")
    if (
        isinstance(confidence_level, bool)
        or not isinstance(confidence_level, (int, float))
        or not 0.5 < confidence_level < 1
    ):
        raise ValueError("confidence_level must be between 0.5 and 1")
    if (
        isinstance(significance_level, bool)
        or not isinstance(significance_level, (int, float))
        or not 0.0 < significance_level < 1.0
    ):
        raise ValueError("significance_level must be between 0 and 1")
    if multiplicity_correction not in (None, "holm"):
        raise ValueError("multiplicity_correction must be None or 'holm'")
    if not isinstance(small_sample_correction, bool):
        raise ValueError("small_sample_correction must be a boolean")

    comparison = compare_forecasts(records, baseline_model=baseline_model)
    by_cell, valid_times = {}, {}
    for row in records:
        key, origin = (row["target_id"], row["horizon"]), row["origin"]
        valid_times.setdefault(key, {})[origin] = row["valid_time"]
        by_cell.setdefault(key, {}).setdefault(row["model_id"], {})[origin] = (
            float(row["actual"]) - float(row["predicted"])
        )

    z_critical = NormalDist().inv_cdf(0.5 + confidence_level / 2.0)
    cells = []
    for cell in comparison["cells"]:
        key = (cell["target_id"], cell["horizon"])
        n, horizon = len(cell["origins"]), cell["horizon"]
        lag_count = max(0, horizon - 1) if hac_lags is None else hac_lags
        if lag_count < horizon - 1:
            raise ValueError(
                f"hac_lags must be at least horizon - 1 ({horizon - 1}) for horizon={horizon}"
            )
        if lag_count >= n:
            raise ValueError("hac_lags must be smaller than the paired sample size")
        origins = sorted(cell["origins"], key=lambda o: (valid_times[key][o], o))
        errors = by_cell[key]
        baseline_errors = errors[baseline_model]
        candidates = []
        for model in sorted(errors):
            if model == baseline_model:
                continue
            differential = [
                _loss(baseline_errors[o], loss) - _loss(errors[model][o], loss)
                for o in origins
            ]
            mean_diff = sum(differential) / n
            lrv = _hac_long_run_variance(differential, lag_count)
            se = sqrt(lrv / n)
            if se > 0:
                raw_stat = mean_diff / se
                correction = 1.0
                if small_sample_correction:
                    term = (n + 1.0 - 2.0 * horizon + horizon * (horizon - 1.0) / n) / n
                    if term <= 0:
                        raise ValueError("small-sample correction is undefined for this sample size and forecast horizon")
                    correction = sqrt(term)
                statistic = raw_stat * correction
                p_value = (
                    _student_t_two_sided_p_value(statistic, n - 1)
                    if small_sample_correction
                    else erfc(abs(statistic) / sqrt(2.0))
                )
                interval = [mean_diff - z_critical * se, mean_diff + z_critical * se]
                variance_status = "positive_hac_variance"
            else:
                raw_stat, statistic = None, None
                correction = 1.0
                p_value = None
                interval = [mean_diff, mean_diff]
                variance_status = "degenerate_zero_hac_variance"
            candidates.append({
                "model_id": model,
                "n_paired_origins": n,
                "loss": loss,
                "mean_loss_differential_baseline_minus_candidate": mean_diff,
                "candidate_improves_mean_loss": mean_diff > 0,
                "hac_lags": lag_count,
                "hac_long_run_variance": lrv,
                "standard_error": se,
                "confidence_level": confidence_level,
                "significance_level": significance_level,
                "mean_loss_differential_interval": interval,
                "dm_statistic_raw": raw_stat,
                "small_sample_correction_factor": correction,
                "dm_statistic": statistic,
                "p_value_two_sided": p_value,
                "p_value_holm_adjusted": None,
                "reject_equal_predictive_accuracy_after_holm": None,
                "variance_status": variance_status,
                "reject_equal_predictive_accuracy_at_nominal_level": (
                    p_value < significance_level if p_value is not None else None
                ),
            })
        cells.append({
            "target_id": cell["target_id"], "horizon": horizon,
            "n_paired_origins": n, "baseline_model": baseline_model,
            "candidates": candidates,
        })

    if multiplicity_correction == "holm":
        candidate_refs = [
            candidate
            for cell in cells
            for candidate in cell["candidates"]
        ]
        adjusted = holm_adjust_p_values(
            [candidate["p_value_two_sided"] for candidate in candidate_refs]
        )
        for candidate, adjusted_p in zip(candidate_refs, adjusted):
            candidate["p_value_holm_adjusted"] = adjusted_p
            candidate["reject_equal_predictive_accuracy_after_holm"] = (
                adjusted_p < significance_level if adjusted_p is not None else None
            )

    return {
        "status": "diebold_mariano_paired_forecast_comparison",
        "test": "Diebold-Mariano with Bartlett Newey-West long-run variance",
        "loss_differential": "baseline_loss_minus_candidate_loss",
        "positive_mean_differential": "candidate_has_lower_mean_loss",
        "p_value_method": (
            "two_sided_student_t_df_n_minus_1_after_HLN_correction"
            if small_sample_correction else "two_sided_asymptotic_standard_normal"
        ),
        "small_sample_correction": small_sample_correction,
        "confidence_level": confidence_level,
        "significance_level": significance_level,
        "multiplicity_correction": multiplicity_correction,
        "multiplicity_family": (
            "all defined candidate comparisons across all returned targets and horizons"
            if multiplicity_correction == "holm" else None
        ),
        "cells": cells,
        "limitations": [
            "The test assumes correctly paired forecasts and meaningful chronological ordering.",
            "HAC lag choice affects inference; overlapping h-step forecasts require at least h-1 lags.",
            "The Student-t reference after HLN correction remains an approximation, not an exact finite-sample guarantee.",
            "The confidence interval uses the HAC standard error for the mean loss differential.",
            "Holm correction, when requested, covers all defined candidate comparisons in this call; callers must pre-specify a coherent family and should not mix unrelated loss functions or exploratory analyses.",
            "Forecast design, predictor availability, data revisions and out-of-sample provenance require upstream audit.",
            "A statistically detectable difference does not by itself establish practical or scientific importance.",
        ],
    }
