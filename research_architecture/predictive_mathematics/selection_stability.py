"""Synthetic selection-stability audit for the PPM V2 multi-task group lasso.

This is a coefficient-selection stress test, not a predictive or causal validation.
It uses only declared synthetic DGPs and reports aggregate selection frequencies.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
from itertools import combinations
from math import isfinite, sqrt
import json
from pathlib import Path
from statistics import mean

from multivariate_engine import (
    BASE_FEATURES,
    TARGETS,
    _fit_multitask_group_lasso,
    generate_multivariate_panel,
)

SCENARIOS = ("null", "shared_signal", "independent_dimensions", "suppressor")
DEFAULT_PENALTY_RATIOS = (0.03, 0.1, 0.3)
PSYCH_FEATURES = (
    "belief_confidence",
    "belief_uncertainty",
    "belief_expectation",
)
SCENARIO_SUPPORT = {
    "null": {
        "psychological_support": [],
        "support_type": "null",
        "interpretation": "no psychological outcome effect; psychological features are null predictors",
    },
    "shared_signal": {
        "psychological_support": None,
        "support_type": "latent_proxy_set_not_direct_support",
        "interpretation": "three noisy psychological proxies share an unobserved latent signal",
    },
    "independent_dimensions": {
        "psychological_support": list(PSYCH_FEATURES),
        "support_type": "direct_observed_support",
        "interpretation": "all three psychological dimensions enter at least one outcome equation",
    },
    "suppressor": {
        "psychological_support": list(PSYCH_FEATURES),
        "support_type": "direct_observed_support",
        "interpretation": "all three psychological dimensions enter outcome equations with mixed signs",
    },
}


def _jaccard(left: set[str], right: set[str]) -> float:
    union = left | right
    return len(left & right) / len(union) if union else 1.0



def _soft_threshold(value: float, threshold: float) -> float:
    if value > threshold:
        return value - threshold
    if value < -threshold:
        return value + threshold
    return 0.0


def _fit_single_task_lasso(rows, features, target, penalty_ratio, max_iter=3000):
    """Independent coordinate-descent lasso using a Gram-matrix update.

    Objective: (1/(2n))*||y-Xb||^2 + lambda*||b||_1.
    Each outcome gets its own lambda_max and coefficient vector. This is an
    algorithmically separate comparator, not a causal or inferential model.
    """
    n, p = len(rows), len(features)
    if n < 12 or p == 0:
        raise ValueError("insufficient rows/features for single-task lasso")
    xraw = [[float(getattr(row, name)) for name in features] for row in rows]
    yraw = [float(getattr(row, target)) for row in rows]
    means = [sum(row[j] for row in xraw) / n for j in range(p)]
    scales = []
    for j in range(p):
        variance = sum((row[j] - means[j]) ** 2 for row in xraw) / n
        scales.append(sqrt(variance) if variance > 1e-16 else 1.0)
    x = [[(row[j] - means[j]) / scales[j] for j in range(p)] for row in xraw]
    ymean = sum(yraw) / n
    y = [value - ymean for value in yraw]
    gram = [
        [sum(row[j] * row[k] for row in x) / n for k in range(p)]
        for j in range(p)
    ]
    xy = [sum(x[i][j] * y[i] for i in range(n)) / n for j in range(p)]
    lambda_max = max((abs(value) for value in xy), default=0.0)
    lam = penalty_ratio * lambda_max
    beta = [0.0] * p
    if lambda_max < 1e-12:
        return beta, lam, 0, True, 0.0

    converged = False
    kkt_residual = float("inf")
    iterations = 0
    for iteration in range(1, max_iter + 1):
        max_delta = 0.0
        for j in range(p):
            diagonal = gram[j][j]
            if diagonal <= 1e-16:
                continue
            partial = xy[j] - sum(
                gram[j][k] * beta[k] for k in range(p) if k != j
            )
            new = _soft_threshold(partial, lam) / diagonal
            delta = new - beta[j]
            beta[j] = new
            max_delta = max(max_delta, abs(delta))
        gradient = [
            sum(gram[j][k] * beta[k] for k in range(p)) - xy[j]
            for j in range(p)
        ]
        violations = []
        for j in range(p):
            if abs(beta[j]) > 1e-10:
                violations.append(abs(gradient[j] + lam * (1 if beta[j] > 0 else -1)))
            else:
                violations.append(max(0.0, abs(gradient[j]) - lam))
        scale = max([1.0, abs(lam)] + [abs(value) for value in gradient])
        kkt_residual = max(violations, default=0.0) / scale
        iterations = iteration
        if max_delta < 1e-9 and kkt_residual <= 1e-7:
            converged = True
            break
    return beta, lam, iterations, converged, kkt_residual

def _selection_summary(records, psych_features, support_type, psych_support):
    selected_sets = [set(record["selected_groups"]) for record in records]
    jaccards = [
        _jaccard(left, right)
        for left, right in combinations(selected_sets, 2)
    ]
    selected_psych = [
        set(record["selected_psychological_groups"]) for record in records
    ]
    frequency = {
        feature: mean(feature in selected for selected in selected_psych)
        for feature in psych_features
    }
    if support_type == "direct_observed_support":
        recall = mean(
            len(selected.intersection(psych_support)) / len(psych_support)
            for selected in selected_psych
        )
        false_positive_rate = None
    elif support_type == "null":
        recall = None
        false_positive_rate = mean(
            len(selected) / len(psych_features) for selected in selected_psych
        )
    else:
        recall = None
        false_positive_rate = None
    return {
        "convergence_rate": mean(float(record["converged"]) for record in records),
        "mean_iterations": mean(record["iterations"] for record in records),
        "mean_kkt_residual": mean(record["kkt_residual"] for record in records),
        "mean_selected_group_count": mean(record["selected_group_count"] for record in records),
        "mean_pairwise_jaccard": mean(jaccards) if jaccards else None,
        "psychological_selection_frequency": frequency,
        "psychological_support_recall": recall,
        "psychological_false_positive_rate": false_positive_rate,
        "seed_records": records,
    }


def run_selection_stability(
    *,
    n: int = 120,
    seeds: int = 12,
    base_seed: int = 20261216,
    scenarios: tuple[str, ...] = SCENARIOS,
    penalty_ratios: tuple[float, ...] = DEFAULT_PENALTY_RATIOS,
    selection_threshold: float = 1e-8,
    latent_loading_scale: float = 1.0,
    psych_noise_scale: float = 1.0,
    outcome_noise_scale: float = 1.0,
) -> dict:
    """Run a fixed-grid, repeated-seed feature-selection stability audit."""
    if n < 80 or seeds < 2:
        raise ValueError("n must be >= 80 and at least two seeds are required")
    if not scenarios or any(s not in SCENARIOS for s in scenarios):
        raise ValueError("scenarios must be selected from the declared stability suite")
    if not penalty_ratios or any(
        not 0 < ratio <= 1 for ratio in penalty_ratios
    ):
        raise ValueError("penalty ratios must lie in (0, 1]")
    if not isfinite(selection_threshold) or selection_threshold <= 0:
        raise ValueError("selection threshold must be finite and positive")
    dgp_scales = (latent_loading_scale, psych_noise_scale, outcome_noise_scale)
    if any(not isfinite(float(value)) or float(value) < 0 for value in dgp_scales):
        raise ValueError("DGP sensitivity scales must be finite and non-negative")
    if psych_noise_scale == 0 or outcome_noise_scale == 0:
        raise ValueError("psychological and outcome noise scales must be positive")

    features = tuple(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"])
    targets = tuple(TARGETS)
    config = {
        "n": n,
        "seeds": seeds,
        "base_seed": base_seed,
        "scenarios": list(scenarios),
        "penalty_ratios": list(penalty_ratios),
        "selection_threshold": selection_threshold,
        "latent_loading_scale": latent_loading_scale,
        "psych_noise_scale": psych_noise_scale,
        "outcome_noise_scale": outcome_noise_scale,
        "features": list(features),
        "targets": list(targets),
        "estimators": [
            "multi_task_group_lasso_row_l2",
            "independent_single_task_lasso_coordinate_descent",
        ],
        "group_lasso_penalty_rule": "ratio_times_joint_row_l2_lambda_max",
        "independent_lasso_penalty_rule": "ratio_times_target_specific_l1_lambda_max",
        "selection_rule": "coefficient_magnitude_above_selection_threshold",
        "group_lasso_kkt_tolerance": 1e-6,
        "independent_lasso_kkt_tolerance": 1e-7,
    }
    config_hash = sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    cells = []
    for scenario_index, scenario in enumerate(scenarios):
        for ratio in penalty_ratios:
            records = []
            lasso_records = []
            for seed_index in range(seeds):
                seed = base_seed + scenario_index * 100000 + seed_index
                rows = generate_multivariate_panel(
                    n=n, seed=seed, scenario=scenario,
                    latent_loading_scale=latent_loading_scale,
                    psych_noise_scale=psych_noise_scale,
                    outcome_noise_scale=outcome_noise_scale,
                )
                fitted = _fit_multitask_group_lasso(
                    rows, features, targets, ratio
                )
                if not fitted[-2]:
                    raise RuntimeError(
                        f"group lasso did not converge: scenario={scenario}, "
                        f"ratio={ratio}, seed={seed}, kkt={fitted[-1]}"
                    )
                beta = fitted[4]
                norms = {
                    feature: sum(value * value for value in beta[j]) ** 0.5
                    for j, feature in enumerate(features)
                }
                selected = {
                    feature for feature, norm in norms.items()
                    if norm > selection_threshold
                }
                records.append({
                    "seed": seed,
                    "selected_groups": sorted(selected),
                    "selected_psychological_groups": sorted(
                        selected.intersection(PSYCH_FEATURES)
                    ),
                    "iterations": fitted[-3],
                    "kkt_residual": fitted[-1],
                    "converged": fitted[-2],
                    "selected_group_count": len(selected),
                })

                lasso_target_fits = [
                    _fit_single_task_lasso(rows, features, target, ratio)
                    for target in targets
                ]
                lasso_selected = {
                    features[j]
                    for j in range(len(features))
                    if any(abs(target_fit[0][j]) > selection_threshold
                           for target_fit in lasso_target_fits)
                }
                lasso_records.append({
                    "seed": seed,
                    "selected_groups": sorted(lasso_selected),
                    "selected_psychological_groups": sorted(
                        lasso_selected.intersection(PSYCH_FEATURES)
                    ),
                    "iterations": max(fit[2] for fit in lasso_target_fits),
                    "kkt_residual": max(fit[4] for fit in lasso_target_fits),
                    "converged": all(fit[3] for fit in lasso_target_fits),
                    "selected_group_count": len(lasso_selected),
                })

            support = SCENARIO_SUPPORT[scenario]
            psych_support = set(support["psychological_support"] or [])
            group_summary = _selection_summary(
                records, PSYCH_FEATURES, support["support_type"], psych_support
            )
            lasso_summary = _selection_summary(
                lasso_records, PSYCH_FEATURES, support["support_type"], psych_support
            )
            cells.append({
                "scenario": scenario,
                "scenario_interpretation": SCENARIO_SUPPORT[scenario]["interpretation"],
                "support_type": SCENARIO_SUPPORT[scenario]["support_type"],
                "penalty_ratio": ratio,
                "n": n,
                "seeds": seeds,
                "latent_loading_scale": latent_loading_scale,
                "psych_noise_scale": psych_noise_scale,
                "outcome_noise_scale": outcome_noise_scale,
                "convergence_rate": 1.0,
                "group_lasso": group_summary,
                "independent_lasso": lasso_summary,
                "mean_iterations": group_summary["mean_iterations"],
                "mean_kkt_residual": group_summary["mean_kkt_residual"],
                "mean_selected_group_count": group_summary["mean_selected_group_count"],
                "mean_pairwise_jaccard": group_summary["mean_pairwise_jaccard"],
                "psychological_selection_frequency": group_summary["psychological_selection_frequency"],
                "psychological_support_recall": group_summary["psychological_support_recall"],
                "psychological_false_positive_rate": group_summary["psychological_false_positive_rate"],
                "seed_records": records,
            })

    return {
        "title": "PPM V2 multi-task group-lasso selection-stability audit",
        "status": "synthetic_selection_stability_stress_test",
        "interpretation_limit": (
            "Selection frequencies and Jaccard similarities are descriptive "
            "properties of these declared synthetic DGPs. They are not confidence "
            "intervals, empirical feature importance, causal effects, or evidence "
            "of population-level stability."
        ),
        "configuration": config,
        "configuration_sha256": config_hash,
        "n_cells": len(cells),
        "cells": cells,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=120)
    parser.add_argument("--seeds", type=int, default=12)
    parser.add_argument("--base-seed", type=int, default=20261216)
    parser.add_argument("--latent-loading-scale", type=float, default=1.0)
    parser.add_argument("--psych-noise-scale", type=float, default=1.0)
    parser.add_argument("--outcome-noise-scale", type=float, default=1.0)
    parser.add_argument("--output", default="artifacts/ppm_v2_selection_stability.json")
    args = parser.parse_args()
    report = run_selection_stability(
        n=args.n, seeds=args.seeds, base_seed=args.base_seed,
        latent_loading_scale=args.latent_loading_scale,
        psych_noise_scale=args.psych_noise_scale,
        outcome_noise_scale=args.outcome_noise_scale,
    )
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "status": report["status"],
        "cells": report["n_cells"],
        "configuration_sha256": report["configuration_sha256"],
        "output": str(output),
    }))
