"""Diagnostics for forecast-origin spacing and block-length sensitivity.

These utilities expose assumptions; they do not select a statistically valid
dependence model automatically or convert descriptive scores into causal evidence.
"""
from datetime import date
from math import sqrt
from random import Random


def diagnose_origin_spacing(origin_dates):
    """Describe elapsed-day gaps between unique ISO forecast-origin dates."""
    if not isinstance(origin_dates, (list, tuple)) or not origin_dates:
        raise ValueError("origin_dates must be a non-empty sequence")
    parsed = [date.fromisoformat(value) for value in origin_dates]
    if len(set(parsed)) != len(parsed):
        raise ValueError("origin_dates must be unique")
    ordered = sorted(parsed)
    gaps = [(right - left).days for left, right in zip(ordered, ordered[1:])]
    if not gaps:
        return {"n_unique_origins": 1, "status": "spacing_not_assessable_single_origin", "gaps_days": []}
    mean_gap = sum(gaps) / len(gaps)
    variance = sum((gap - mean_gap) ** 2 for gap in gaps) / len(gaps)
    sorted_gaps = sorted(gaps)
    median = sorted_gaps[len(gaps)//2] if len(gaps) % 2 else (sorted_gaps[len(gaps)//2-1] + sorted_gaps[len(gaps)//2]) / 2
    return {
        "n_unique_origins": len(ordered),
        "status": "spacing_described_no_automatic_classification",
        "gaps_days": gaps,
        "minimum_gap_days": min(gaps),
        "maximum_gap_days": max(gaps),
        "mean_gap_days": mean_gap,
        "median_gap_days": median,
        "gap_coefficient_of_variation": sqrt(variance) / mean_gap if mean_gap else None,
        "warning": "Block lengths count ordered origins, not elapsed time; irregular spacing changes their temporal meaning.",
    }


def _score(errors, metric):
    if metric == "mae":
        return sum(abs(value) for value in errors) / len(errors)
    if metric == "rmse":
        return sqrt(sum(value * value for value in errors) / len(errors))
    raise ValueError("metric must be 'mae' or 'rmse'")


def _percentile(values, probability):
    position = (len(values) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(values) - 1)
    weight = position - lower
    return values[lower] * (1 - weight) + values[upper] * weight


def block_length_sensitivity(paired_errors, *, metric="rmse", block_lengths=None, replicates=1000, seed=20261217):
    """Compute paired circular moving-block intervals for several block lengths.

    paired_errors maps each ordered origin to candidate_errors/reference_errors.
    Negative candidate-minus-reference differences favor the candidate.
    """
    if not isinstance(paired_errors, dict) or not paired_errors:
        raise ValueError("paired_errors must be a non-empty origin mapping")
    if metric not in {"mae", "rmse"}:
        raise ValueError("metric must be 'mae' or 'rmse'")
    origins = sorted(paired_errors)
    if len(origins) < 10:
        return {"status": "unavailable_insufficient_origins", "n_unique_origins": len(origins), "minimum_required_origins": 10, "results": []}
    if isinstance(replicates, bool) or not isinstance(replicates, int) or replicates < 200:
        raise ValueError("replicates must be an integer >= 200")
    if block_lengths is None:
        n = len(origins)
        block_lengths = sorted(set([2, max(2, int(sqrt(n))), max(2, n // 4), max(2, n // 2)]))
    if not isinstance(block_lengths, (list, tuple)) or not block_lengths:
        raise ValueError("block_lengths must be a non-empty sequence")
    if len(set(block_lengths)) != len(block_lengths):
        raise ValueError("block_lengths must be unique")
    for length in block_lengths:
        if isinstance(length, bool) or not isinstance(length, int) or not 2 <= length <= len(origins):
            raise ValueError("each block length must be an integer between 2 and number of origins")
    for origin in origins:
        pair = paired_errors[origin]
        if not isinstance(pair, dict) or not pair.get("candidate_errors") or not pair.get("reference_errors"):
            raise ValueError("each origin needs non-empty candidate_errors and reference_errors")
        if len(pair["candidate_errors"]) != len(pair["reference_errors"]):
            raise ValueError("candidate and reference errors must be paired within each origin")

    results = []
    for block_length in block_lengths:
        rng = Random(seed + block_length)
        differences = []
        for _ in range(replicates):
            selected = []
            while len(selected) < len(origins):
                start = rng.randrange(len(origins))
                selected.extend(origins[(start + offset) % len(origins)] for offset in range(block_length))
            selected = selected[:len(origins)]
            candidate, reference = [], []
            for origin in selected:
                candidate.extend(paired_errors[origin]["candidate_errors"])
                reference.extend(paired_errors[origin]["reference_errors"])
            differences.append(_score(candidate, metric) - _score(reference, metric))
        differences.sort()
        results.append({
            "block_length_origins": block_length,
            "replicates": replicates,
            "ci_lower_95": _percentile(differences, 0.025),
            "ci_upper_95": _percentile(differences, 0.975),
            "bootstrap_median_difference": _percentile(differences, 0.5),
        })
    return {
        "status": "sensitivity_computed",
        "n_unique_origins": len(origins),
        "metric": metric,
        "confidence_level": 0.95,
        "method": "paired circular moving-block percentile bootstrap",
        "results": results,
        "interpretation": "Compare interval location and width across declared block lengths. Sensitivity is a diagnostic, not a rule for choosing the most favorable interval.",
        "caveat": "Irregular elapsed-time gaps, structural breaks and long-range dependence may invalidate this approximation.",
    }
