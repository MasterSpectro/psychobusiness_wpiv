"""Diebold-Mariano comparison for paired, chronological forecast errors.

The loss differential is baseline loss minus candidate loss, so a positive
mean indicates lower candidate loss. Uses Bartlett Newey-West long-run
variance and optional Harvey-Leybourne-Newbold finite-sample scaling.
P-values are asymptotic normal approximations.
"""
from math import erfc, sqrt
from statistics import NormalDist

from research_architecture.predictive_mathematics.forecast_comparison import compare_forecasts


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


def diebold_mariano(
    records, *, baseline_model, loss="squared", hac_lags=None,
    confidence_level=0.95, small_sample_correction=True,
):
    """Compare predictive accuracy using paired loss differentials.

    The differential is baseline loss minus candidate loss; positive favours
    the candidate. valid_time must be chronologically sortable (prefer ISO-8601).
    For overlapping h-step forecasts, HAC lags must be at least h-1.
    The two-sided p-value uses the asymptotic standard normal distribution.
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
                p_value = erfc(abs(statistic) / sqrt(2.0))
                interval = [mean_diff - z_critical * se, mean_diff + z_critical * se]
                variance_status = "positive_hac_variance"
            else:
                raw_stat, statistic = None, None
                correction = 1.0
                p_value = 1.0 if mean_diff == 0 else 0.0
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
                "mean_loss_differential_interval": interval,
                "dm_statistic_raw": raw_stat,
                "small_sample_correction_factor": correction,
                "dm_statistic": statistic,
                "p_value_two_sided_asymptotic_normal": p_value,
                "variance_status": variance_status,
                "reject_equal_predictive_accuracy_at_nominal_level": p_value < 1.0 - confidence_level,
            })
        cells.append({
            "target_id": cell["target_id"], "horizon": horizon,
            "n_paired_origins": n, "baseline_model": baseline_model,
            "candidates": candidates,
        })

    return {
        "status": "diebold_mariano_paired_forecast_comparison",
        "test": "Diebold-Mariano with Bartlett Newey-West long-run variance",
        "loss_differential": "baseline_loss_minus_candidate_loss",
        "positive_mean_differential": "candidate_has_lower_mean_loss",
        "p_value_method": "two_sided_asymptotic_standard_normal",
        "small_sample_correction": small_sample_correction,
        "confidence_level": confidence_level,
        "cells": cells,
        "limitations": [
            "The test assumes correctly paired forecasts and meaningful chronological ordering.",
            "HAC lag choice affects inference; overlapping h-step forecasts require at least h-1 lags.",
            "The small-sample scaling correction does not make the asymptotic normal p-value exact.",
            "The confidence interval uses the HAC standard error for the mean loss differential.",
            "No correction is applied for multiple candidates, targets, horizons or loss functions.",
            "Forecast design, predictor availability, data revisions and out-of-sample provenance require upstream audit.",
            "A statistically detectable difference does not by itself establish practical or scientific importance.",
        ],
    }
