"""Generic replicate-weight variance interface for survey-weighted OLS.

The caller must supply the replicate scheme's documented scale, replicate
scales, and centering convention. This module deliberately does not infer BRR,
Fay, jackknife, or bootstrap factors from the replicate matrix.
"""
import math
from pathlib import Path
import sys

_PREDICTIVE_MATH = Path(__file__).resolve().parents[1] / "predictive_mathematics"
if str(_PREDICTIVE_MATH) not in sys.path:
    sys.path.insert(0, str(_PREDICTIVE_MATH))

from survey_weighted_ols import fit_weighted_ols


def replicate_covariance(
    full_estimate,
    replicate_estimates,
    *,
    scale,
    rscales,
    center,
):
    """Calculate a replicate covariance matrix with explicit design factors.

    Parameters
    ----------
    full_estimate:
        Full-sample coefficient vector.
    replicate_estimates:
        One coefficient vector per replicate weight set.
    scale:
        Overall variance scale supplied by the survey design documentation.
    rscales:
        One replicate-specific factor per replicate.
    center:
        Either "full_estimate" or "replicate_mean". The choice must follow
        the documented replicate scheme.
    """
    full = tuple(float(value) for value in full_estimate)
    reps = [tuple(float(value) for value in row) for row in replicate_estimates]
    factors = tuple(float(value) for value in rscales)
    scale = float(scale)

    if not full or any(not math.isfinite(value) for value in full):
        raise ValueError("full_estimate must be a non-empty finite vector")
    if len(reps) < 2:
        raise ValueError("at least two replicate estimates are required")
    if any(len(row) != len(full) for row in reps):
        raise ValueError("all replicate estimates must match full_estimate length")
    if any(not math.isfinite(value) for row in reps for value in row):
        raise ValueError("replicate estimates must be finite")
    if len(factors) != len(reps):
        raise ValueError("rscales length must equal the number of replicates")
    if any(not math.isfinite(value) or value < 0 for value in factors):
        raise ValueError("rscales must be finite and non-negative")
    if not math.isfinite(scale) or scale < 0:
        raise ValueError("scale must be finite and non-negative")
    if center not in {"full_estimate", "replicate_mean"}:
        raise ValueError("center must be full_estimate or replicate_mean")

    p = len(full)
    if center == "full_estimate":
        reference = full
    else:
        reference = tuple(
            sum(row[j] for row in reps) / len(reps)
            for j in range(p)
        )

    covariance = [[0.0] * p for _ in range(p)]
    for row, factor in zip(reps, factors):
        delta = [row[j] - reference[j] for j in range(p)]
        for i in range(p):
            for j in range(p):
                covariance[i][j] += scale * factor * delta[i] * delta[j]

    standard_errors = [
        math.sqrt(max(0.0, covariance[i][i]))
        for i in range(p)
    ]
    return {
        "variance_covariance": covariance,
        "standard_errors": standard_errors,
        "scale": scale,
        "rscales": list(factors),
        "center": center,
        "n_replicates": len(reps),
    }


def fit_weighted_ols_with_replicates(
    rows,
    feature_names,
    full_weights,
    replicate_weights,
    *,
    scale,
    rscales,
    center,
    replicate_method,
    ridge_penalty=0.0,
):
    """Fit full and replicate WLS estimates, then apply supplied design factors."""
    if not isinstance(replicate_method, str) or not replicate_method.strip():
        raise ValueError("replicate_method must identify the documented scheme")
    if not replicate_weights or len(replicate_weights) < 2:
        raise ValueError("at least two replicate weight vectors are required")
    if len(rscales) != len(replicate_weights):
        raise ValueError("rscales length must equal the number of replicate vectors")

    full = fit_weighted_ols(
        rows, feature_names, full_weights, ridge_penalty=ridge_penalty
    )
    replicate_results = []
    for index, weights in enumerate(replicate_weights):
        try:
            result = fit_weighted_ols(
                rows, feature_names, weights, ridge_penalty=ridge_penalty
            )
        except (TypeError, ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"replicate {index} could not be estimated: {exc}") from exc
        replicate_results.append(result)

    variance = replicate_covariance(
        full["coefficients"],
        [result["coefficients"] for result in replicate_results],
        scale=scale,
        rscales=rscales,
        center=center,
    )
    return {
        "point_estimate": full,
        "replicate_method": replicate_method.strip(),
        "replicate_estimates": [result["coefficients"] for result in replicate_results],
        **variance,
    }
