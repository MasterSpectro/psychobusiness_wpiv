"""Paired moving-block bootstrap evidence for forecast error gains.

Positive gain means the candidate has lower error than the baseline. The
bootstrap preserves local temporal dependence by resampling circular blocks.
Intervals are descriptive uncertainty summaries, not automatic proof of
superiority; block length and forecast design remain analyst responsibilities.
"""
from math import sqrt
import random

from research_architecture.predictive_mathematics.forecast_comparison import compare_forecasts


def _metric_gain(base_errors, candidate_errors):
    base_mae = sum(abs(x) for x in base_errors) / len(base_errors)
    cand_mae = sum(abs(x) for x in candidate_errors) / len(candidate_errors)
    base_rmse = sqrt(sum(x * x for x in base_errors) / len(base_errors))
    cand_rmse = sqrt(sum(x * x for x in candidate_errors) / len(candidate_errors))
    return base_mae - cand_mae, base_rmse - cand_rmse


def _quantile(values, probability):
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def _circular_block_sample_indices(n, block_length, rng):
    indices = []
    while len(indices) < n:
        start = rng.randrange(n)
        indices.extend((start + offset) % n for offset in range(block_length))
    return indices[:n]


def _interval(values, confidence_level):
    alpha = 1.0 - confidence_level
    return [_quantile(values, alpha / 2), _quantile(values, 1 - alpha / 2)]


def statistical_evidence(
    records,
    *,
    baseline_model,
    evidence_class,
    n_bootstrap=2000,
    block_length=3,
    confidence_level=0.95,
    random_seed=20270101,
):
    """Estimate paired gain intervals with a circular moving-block bootstrap.

    Returns separate results by target and horizon. The empirical label is a
    caller declaration only; data provenance and genuine out-of-sample status
    are not verified here.
    """
    if evidence_class not in ("synthetic", "empirical"):
        raise ValueError("evidence_class must be 'synthetic' or 'empirical'")
    if isinstance(n_bootstrap, bool) or not isinstance(n_bootstrap, int) or n_bootstrap < 200:
        raise ValueError("n_bootstrap must be an integer >= 200")
    if isinstance(block_length, bool) or not isinstance(block_length, int) or block_length < 1:
        raise ValueError("block_length must be a positive integer")
    if not isinstance(confidence_level, (int, float)) or not 0.5 < confidence_level < 1:
        raise ValueError("confidence_level must be between 0.5 and 1")
    if isinstance(random_seed, bool) or not isinstance(random_seed, int):
        raise ValueError("random_seed must be an integer")

    comparison = compare_forecasts(records, baseline_model=baseline_model)
    by_cell = {}
    valid_time_by_cell_origin = {}
    for row in records:
        key = (row["target_id"], row["horizon"])
        origin = row["origin"]
        valid_time = row["valid_time"]
        valid_time_by_cell_origin.setdefault(key, {})[origin] = valid_time
        by_cell.setdefault(key, {}).setdefault(row["model_id"], {})[origin] = (
            float(row["actual"]) - float(row["predicted"])
        )

    rng = random.Random(random_seed)
    cells = []
    for cell in comparison["cells"]:
        key = (cell["target_id"], cell["horizon"])
        model_errors = by_cell[key]
        # Preserve chronological dependence: origin labels are identifiers, not time.
        origins = sorted(
            cell["origins"],
            key=lambda origin: (valid_time_by_cell_origin[key][origin], origin),
        )
        if block_length > len(origins):
            raise ValueError("block_length cannot exceed the number of paired origins")
        base = [model_errors[baseline_model][origin] for origin in origins]
        model_results = []
        for model in sorted(model_errors):
            if model == baseline_model:
                continue
            candidate = [model_errors[model][origin] for origin in origins]
            observed_mae, observed_rmse = _metric_gain(base, candidate)
            boot_mae, boot_rmse = [], []
            for _ in range(n_bootstrap):
                indices = _circular_block_sample_indices(len(origins), block_length, rng)
                gain_mae, gain_rmse = _metric_gain(
                    [base[i] for i in indices], [candidate[i] for i in indices]
                )
                boot_mae.append(gain_mae)
                boot_rmse.append(gain_rmse)
            # Leave-one-origin-out influence is a sensitivity diagnostic, not inference.
            loo_mae = []
            if len(origins) > 1:
                for omitted in range(len(origins)):
                    keep = [i for i in range(len(origins)) if i != omitted]
                    loo_mae.append(_metric_gain(
                        [base[i] for i in keep], [candidate[i] for i in keep]
                    )[0])
            model_results.append({
                "model_id": model,
                "n_paired_origins": len(origins),
                "observed_mae_gain": observed_mae,
                "observed_rmse_gain": observed_rmse,
                "mae_gain_interval": _interval(boot_mae, confidence_level),
                "rmse_gain_interval": _interval(boot_rmse, confidence_level),
                "bootstrap_probability_mae_gain_positive": sum(x > 0 for x in boot_mae) / n_bootstrap,
                "bootstrap_probability_rmse_gain_positive": sum(x > 0 for x in boot_rmse) / n_bootstrap,
                "loo_mae_gain_min": min(loo_mae) if loo_mae else None,
                "loo_mae_gain_max": max(loo_mae) if loo_mae else None,
                "loo_mae_gain_sign_changes": (
                    sum((x > 0) != (observed_mae > 0) for x in loo_mae)
                    if loo_mae else None
                ),
                "interpretation": "uncertainty_and_sensitivity_diagnostics_not_a_significance_test",
            })
        cells.append({
            "target_id": cell["target_id"],
            "horizon": cell["horizon"],
            "n_paired_origins": len(origins),
            "baseline_model": baseline_model,
            "block_length": block_length,
            "models": model_results,
        })

    guard = (
        "synthetic_bootstrap_software_test_only_no_empirical_validity_claim"
        if evidence_class == "synthetic" else
        "empirical_label_declared_by_caller_provenance_and_out_of_sample_status_unverified"
    )
    return {
        "status": "paired_statistical_evidence",
        "evidence_class": evidence_class,
        "interpretation_guard": guard,
        "bootstrap": "circular_moving_block",
        "n_bootstrap": n_bootstrap,
        "block_length": block_length,
        "confidence_level": confidence_level,
        "random_seed": random_seed,
        "gain_convention": "positive_gain_means_candidate_error_is_lower_than_baseline",
        "cells": cells,
        "limitations": [
            "Intervals depend on the chosen block length and temporal ordering.",
            "Circular block resampling is a practical dependence-aware diagnostic, not universally optimal.",
            "Bootstrap probabilities are not p-values and do not establish model superiority.",
            "No multiple-comparison correction is applied across models, targets or horizons.",
            "Empirical provenance, predictor availability, survey design and out-of-sample status require upstream audit.",
            "Leave-one-origin-out ranges are sensitivity diagnostics, not confidence intervals.",
        ],
    }
