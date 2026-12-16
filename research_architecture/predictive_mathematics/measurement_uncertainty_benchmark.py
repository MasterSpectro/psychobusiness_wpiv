"""Deterministic synthetic benchmark for PPM psychometric uncertainty propagation."""
import argparse
import json
from pathlib import Path

from forecast_engine import generate_panel
from measurement_uncertainty import propagate_psychometric_uncertainty

SCENARIOS = ("null", "weak_mean", "dispersion", "nonlinear", "drift", "noisy_measure")
VARIANCE_LEVELS = (0.0, 0.25, 0.5, 1.0, 2.0)
BASE_VARIANCES = (0.04, 0.02, 0.04)


def run_benchmark(*, n=200, n_draws=30, seed=20261216):
    results = []
    for scenario_index, scenario in enumerate(SCENARIOS):
        rows = generate_panel(n=n, seed=seed + scenario_index, scenario=scenario)
        for level_index, level in enumerate(VARIANCE_LEVELS):
            diagonal = [level * value for value in BASE_VARIANCES]
            matrix = [
                [diagonal[0], 0.0, 0.0],
                [0.0, diagonal[1], 0.0],
                [0.0, 0.0, diagonal[2]],
            ]
            covariance_by_time = [matrix for _ in rows]
            result = propagate_psychometric_uncertainty(
                rows,
                covariance_by_time,
                n_draws=n_draws,
                seed=seed + 1000 * scenario_index + level_index,
                min_train=80,
                step=10,
                holdout_fraction=0.2,
            )
            results.append({
                "scenario": scenario,
                "measurement_variance_multiplier": level,
                "base_variances": list(BASE_VARIANCES),
                "result": result,
            })
    return {
        "title": "PPM V1.3 synthetic psychometric measurement-uncertainty benchmark",
        "status": "synthetic_software_stress_test",
        "seed": seed,
        "panel_size": n,
        "draws_per_cell": n_draws,
        "scenarios": list(SCENARIOS),
        "variance_multipliers": list(VARIANCE_LEVELS),
        "n_cells": len(results),
        "n_total_monte_carlo_draws": len(results) * n_draws,
        "results": results,
        "interpretation_limit": (
            "All results are conditional on developer-defined synthetic DGPs and "
            "assumed covariance matrices. They are not empirical validation, "
            "survey-design confidence intervals, or evidence of causal effects."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="ppm_measurement_uncertainty_benchmark.json")
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--draws", type=int, default=30)
    parser.add_argument("--seed", type=int, default=20261216)
    args = parser.parse_args()
    report = run_benchmark(n=args.n, n_draws=args.draws, seed=args.seed)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(output),
        "cells": report["n_cells"],
        "monte_carlo_draws": report["n_total_monte_carlo_draws"],
        "status": report["status"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
