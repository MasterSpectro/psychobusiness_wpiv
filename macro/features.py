"""Privacy-preserving country-wave Psychobusiness aggregates from ECB CES microdata.

U_ct is the survey-weighted mean of respondent-level six-bin Shannon entropy.
D_ct is the survey-weighted population standard deviation of C1120.
No respondent identifiers or row-level records are written to output.
"""
from __future__ import annotations
import math
import numpy as np

OLD = [f"c1150_{i}" for i in range(1, 9)]
NEW = [f"c1152_{i}" for i in range(1, 11)]

def harmonize_probabilities(row, wave: int, tolerance_points: float = 1.0):
    """Return six common probability bins as proportions, or None if invalid."""
    wave = int(wave)
    if wave < 4:
        return None
    cols = OLD if wave <= 30 else NEW
    try:
        x = np.asarray([float(row[c]) for c in cols], dtype=float)
    except (KeyError, TypeError, ValueError):
        return None
    if not np.isfinite(x).all() or (x < 0).any() or (x > 100).any():
        return None
    if abs(float(x.sum()) - 100.0) > tolerance_points:
        return None
    if wave <= 30:
        bins = np.array([x[6] + x[7], x[5], x[4], x[3], x[2], x[0] + x[1]])
    else:
        bins = np.array([x[7] + x[8] + x[9], x[6], x[5], x[4], x[3],
                         x[0] + x[1] + x[2]])
    total = float(bins.sum())
    if not np.isfinite(total) or total <= 0:
        return None
    return bins / total

def normalized_entropy(probabilities):
    """Six-category Shannon entropy normalized to [0, 1]."""
    p = np.asarray(probabilities, dtype=float)
    if p.ndim != 1 or p.size != 6 or not np.isfinite(p).all():
        raise ValueError("Expected six finite probabilities.")
    if (p < 0).any() or not np.isclose(p.sum(), 1.0, atol=1e-10):
        raise ValueError("Probabilities must be nonnegative and sum to one.")
    nz = p > 0
    return float(-np.sum(p[nz] * np.log(p[nz])) / math.log(6))

def weighted_mean(values, weights):
    x, w = np.asarray(values, float), np.asarray(weights, float)
    if x.ndim != 1 or w.ndim != 1 or x.size != w.size or x.size == 0:
        raise ValueError("Values and weights must be nonempty equal-length vectors.")
    if not np.isfinite(x).all() or not np.isfinite(w).all() or (w <= 0).any():
        raise ValueError("Values must be finite and weights strictly positive.")
    return float(np.average(x, weights=w))

def weighted_population_sd(values, weights):
    x, w = np.asarray(values, float), np.asarray(weights, float)
    mu = weighted_mean(x, w)
    return float(np.sqrt(np.average((x - mu) ** 2, weights=w)))

def effective_sample_size(weights):
    w = np.asarray(weights, float)
    if w.ndim != 1 or w.size == 0 or not np.isfinite(w).all() or (w <= 0).any():
        raise ValueError("Weights must be a nonempty finite positive vector.")
    return float(w.sum() ** 2 / np.square(w).sum())
