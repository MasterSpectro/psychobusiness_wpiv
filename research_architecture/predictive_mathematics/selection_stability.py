"""Synthetic selection-stability audit for the PPM V2 multi-task group lasso.

This is a coefficient-selection stress test, not a predictive or causal validation.
It uses only declared synthetic DGPs and reports aggregate selection frequencies.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
from itertools import combinations
from math import isfinite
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


def run_selection_stability(
    *,
    n: int = 120,
    seeds: int = 12,
    base_seed: int = 20261216,
    scenarios: tuple[str, ...] = SCENARIOS,
    penalty_ratios: tuple[float, ...] = DEFAULT_PENALTY_RATIOS,
    selection_threshold: float = 1e-8,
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

    features = tuple(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"])
    targets = tuple(TARGETS)
    config = {
        "n": n,
        "seeds": seeds,
        "base_seed": base_seed,
        "scenarios": list(scenarios),
        "penalty_ratios": list(penalty_ratios),
        "selection_threshold": selection_threshold,
        "features": list(features),
        "targets": list(targets),
    }
    config_hash = sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    cells = []
    for scenario_index, scenario in enumerate(scenarios):
        for ratio in penalty_ratios:
            records = []
            for seed_index in range(seeds):
                seed = base_seed + scenario_index * 100000 + seed_index
                rows = generate_multivariate_panel(
                    n=n, seed=seed, scenario=scenario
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
                    "selected_group_count": len(selected),
                })

            all_selected = [
                set(record["selected_groups"]) for record in records
            ]
            jaccards = [
                _jaccard(left, right)
                for left, right in combinations(all_selected, 2)
            ]
            psych_support = set(
                (SCENARIO_SUPPORT[scenario]["psychological_support"] or [])
            )
            selected_psych = [
                set(record["selected_psychological_groups"])
                for record in records
            ]
            psych_frequency = {
                feature: mean(feature in selected for selected in selected_psych)
                for feature in PSYCH_FEATURES
            }
            if SCENARIO_SUPPORT[scenario]["support_type"] == "direct_observed_support":
                support_recall = mean(
                    len(selected.intersection(psych_support)) / len(psych_support)
                    for selected in selected_psych
                )
                false_positive_rate = None
            elif SCENARIO_SUPPORT[scenario]["support_type"] == "null":
                support_recall = None
                false_positive_rate = mean(
                    len(selected) / len(PSYCH_FEATURES)
                    for selected in selected_psych
                )
            else:
                # Latent proxies are not direct causal/structural support;
                # report their selection frequencies, but no recall score.
                support_recall = None
                false_positive_rate = None
            cells.append({
                "scenario": scenario,
                "scenario_interpretation": SCENARIO_SUPPORT[scenario]["interpretation"],
                "support_type": SCENARIO_SUPPORT[scenario]["support_type"],
                "penalty_ratio": ratio,
                "n": n,
                "seeds": seeds,
                "convergence_rate": 1.0,
                "mean_iterations": mean(r["iterations"] for r in records),
                "mean_kkt_residual": mean(r["kkt_residual"] for r in records),
                "mean_selected_group_count": mean(
                    r["selected_group_count"] for r in records
                ),
                "mean_pairwise_jaccard": mean(jaccards) if jaccards else None,
                "psychological_selection_frequency": psych_frequency,
                "psychological_support_recall": support_recall,
                "psychological_false_positive_rate": false_positive_rate,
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
    parser.add_argument("--output", default="artifacts/ppm_v2_selection_stability.json")
    args = parser.parse_args()
    report = run_selection_stability(
        n=args.n, seeds=args.seeds, base_seed=args.base_seed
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
