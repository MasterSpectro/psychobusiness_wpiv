"""Research-only uncertainty utilities for chronological forecast evaluation.

Residual quantiles are empirical calibration intervals. Their nominal
finite-sample conformal interpretation requires exchangeability; serial
dependence and drift can invalidate that guarantee. Moving-block bootstrap
summaries quantify paired loss-difference uncertainty, not causal effects.
"""
from __future__ import annotations

import math
import random
from typing import Sequence


def _finite(value, name):
    try:
        x = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name}_must_be_numeric") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name}_must_be_finite")
    return x


def empirical_absolute_residual_interval(point_forecast, calibration_actuals: Sequence,
                                         calibration_forecasts: Sequence,
                                         alpha=0.10) -> dict:
    """Return a symmetric interval using a finite-sample residual quantile.

    Calibration observations must be strictly prior to the forecast origin
    and must not overlap model fitting or tuning data. This function cannot
    verify those timestamps. Serial dependence means nominal coverage is not
    guaranteed by this empirical implementation.
    """
    point = _finite(point_forecast, "point_forecast")
    a = [_finite(x, "calibration_actual") for x in calibration_actuals]
    f = [_finite(x, "calibration_forecast") for x in calibration_forecasts]
    level = _finite(alpha, "alpha")
    if len(a) != len(f) or not a:
        raise ValueError("nonempty_equal_calibration_lengths_required")
    if not 0 < level < 1:
        raise ValueError("alpha_must_be_between_zero_and_one")
    residuals = sorted(abs(y - pred) for y, pred in zip(a, f))
    # Split-conformal finite-sample rank; cap at n when requested rank exceeds n.
    rank = min(len(residuals), math.ceil((len(residuals) + 1) * (1 - level)))
    radius = residuals[rank - 1]
    return {
        "point": point, "lower": point - radius, "upper": point + radius,
        "radius": radius, "alpha": level, "nominal_level": 1 - level,
        "calibration_n": len(residuals), "order_statistic_rank": rank,
        "method": "empirical_absolute_residual_quantile",
        "coverage_guarantee": "not_guaranteed_under_serial_dependence_or_drift",
    }


def moving_block_bootstrap_mean_ci(values: Sequence, block_length: int,
                                   n_bootstrap=2000, confidence=0.95,
                                   seed=20270102) -> dict:
    """Percentile CI for a mean using circular moving-block resampling."""
    xs = [_finite(x, "paired_loss_difference") for x in values]
    if not xs:
        raise ValueError("values_required")
    if isinstance(block_length, bool) or not isinstance(block_length, int) or not 1 <= block_length <= len(xs):
        raise ValueError("block_length_must_be_integer_between_one_and_n")
    if isinstance(n_bootstrap, bool) or not isinstance(n_bootstrap, int) or n_bootstrap < 100:
        raise ValueError("n_bootstrap_must_be_integer_at_least_100")
    conf = _finite(confidence, "confidence")
    if not 0 < conf < 1:
        raise ValueError("confidence_must_be_between_zero_and_one")
    n = len(xs)
    rng = random.Random(seed)
    means = []
    blocks_needed = math.ceil(n / block_length)
    for _ in range(n_bootstrap):
        sample = []
        for _ in range(blocks_needed):
            start = rng.randrange(n)
            sample.extend(xs[(start + offset) % n] for offset in range(block_length))
        sample = sample[:n]
        means.append(sum(sample) / n)
    means.sort()

    def quantile(sorted_values, probability):
        position = (len(sorted_values) - 1) * probability
        lo = math.floor(position)
        hi = math.ceil(position)
        if lo == hi:
            return sorted_values[lo]
        weight = position - lo
        return sorted_values[lo] * (1 - weight) + sorted_values[hi] * weight

    tail = (1 - conf) / 2
    return {
        "mean_difference": sum(xs) / n,
        "lower": quantile(means, tail), "upper": quantile(means, 1 - tail),
        "confidence": conf, "n_origins": n, "block_length": block_length,
        "n_bootstrap": n_bootstrap, "seed": seed,
        "interpretation": "paired_mean_loss_difference_bootstrap_interval",
        "causal_interpretation": False,
    }
