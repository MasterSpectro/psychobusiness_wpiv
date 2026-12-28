"""Analytical diagnostics for the stability of collective averages.

These identities assume equal weights and an exchangeable covariance structure.
They are not survey-design variance estimators and do not validate any CES data.
"""
import math


def exchangeable_mean_variance(n, marginal_variance, rho):
    """Variance of an equally weighted mean under common pairwise correlation.

    Var(mean) = sigma^2 / n * (1 + (n - 1) * rho).

    The equicorrelation matrix must be positive semidefinite:
    rho >= -1/(n-1) for n > 1 and rho <= 1.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    variance = float(marginal_variance)
    correlation = float(rho)
    if not math.isfinite(variance) or variance < 0:
        raise ValueError("marginal_variance must be finite and non-negative")
    if not math.isfinite(correlation) or not -1 <= correlation <= 1:
        raise ValueError("rho must be finite and in [-1, 1]")
    if n > 1 and correlation < -1.0 / (n - 1) - 1e-12:
        raise ValueError("rho is outside the positive-semidefinite range")
    design_effect = 1.0 + (n - 1) * correlation
    # Tiny negative values can arise only from floating-point tolerance
    # at the singular PSD boundary.
    if design_effect < 0 and design_effect >= -1e-12:
        design_effect = 0.0
    return variance * design_effect / n


def exchangeable_effective_sample_size(n, rho):
    """Variance-equivalent sample size for the exchangeable equal-weight case."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    correlation = float(rho)
    if not math.isfinite(correlation) or not -1 <= correlation <= 1:
        raise ValueError("rho must be finite and in [-1, 1]")
    if n > 1 and correlation < -1.0 / (n - 1) - 1e-12:
        raise ValueError("rho is outside the positive-semidefinite range")
    design_effect = 1.0 + (n - 1) * correlation
    if design_effect <= 1e-12:
        return math.inf
    return n / design_effect


def common_factor_mean_variance(common_variance, idiosyncratic_variance, n):
    """Variance when everyone shares a common shock plus independent noise.

    For Y_i = mu + F + epsilon_i, this equals
    Var(F) + Var(epsilon_i)/n.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    common = float(common_variance)
    idiosyncratic = float(idiosyncratic_variance)
    if any(not math.isfinite(x) or x < 0 for x in (common, idiosyncratic)):
        raise ValueError("variance components must be finite and non-negative")
    return common + idiosyncratic / n
