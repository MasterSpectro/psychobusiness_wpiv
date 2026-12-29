"""Monte Carlo stress tests for cross-sectional collective aggregation.

This module simulates individuals observed repeatedly over independent periods.
It isolates idiosyncratic noise, population-wide shocks, clustered shocks,
heterogeneous common-factor loadings, and a break in common-shock variance.

It is a synthetic diagnostic only: it is not a survey variance estimator,
does not model a sampling design, and does not validate CES or Psychobusiness.
"""
from math import sqrt
from random import Random

SCENARIOS = (
    "idiosyncratic_only",
    "population_common_shock",
    "cluster_common_shocks",
    "heterogeneous_loadings",
    "common_shock_variance_break",
)


def _sample_variance(values):
    if len(values) < 2:
        raise ValueError("at least two observations are required")
    mean = sum(values) / len(values)
    return sum((value - mean) ** 2 for value in values) / (len(values) - 1)


def _validate(n_individuals, periods, seed, scenario, groups):
    if isinstance(n_individuals, bool) or not isinstance(n_individuals, int) or n_individuals < 2:
        raise ValueError("n_individuals must be an integer >= 2")
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 20:
        raise ValueError("periods must be an integer >= 20")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    if scenario not in SCENARIOS:
        raise ValueError("scenario must be one of the declared SCENARIOS")
    if isinstance(groups, bool) or not isinstance(groups, int) or groups < 1:
        raise ValueError("groups must be a positive integer")
    if scenario == "cluster_common_shocks" and (groups > n_individuals or n_individuals % groups):
        raise ValueError("cluster scenario requires groups <= n_individuals and equal group sizes")


def simulate_aggregate(*, n_individuals=100, periods=500, seed=20261229,
                       scenario="idiosyncratic_only", groups=10):
    """Return empirical and theoretical aggregate variance for one seeded run.

    All shocks are zero-mean and independent across periods. In the clustered
    case, each group has an independent period shock shared by its members.
    Heterogeneous loadings are fixed across periods and drawn once per person.
    """
    _validate(n_individuals, periods, seed, scenario, groups)
    rng = Random(seed)
    idio_variance = 1.0
    idio_sd = sqrt(idio_variance)
    aggregates = []
    pre = []
    post = []
    loading_mean = None

    if scenario == "heterogeneous_loadings":
        loadings = [0.25 + 1.5 * rng.random() for _ in range(n_individuals)]
        loading_mean = sum(loadings) / n_individuals

    for t in range(periods):
        if scenario == "idiosyncratic_only":
            common_variance = 0.0
            aggregate = sum(rng.gauss(0.0, idio_sd) for _ in range(n_individuals)) / n_individuals
        elif scenario == "population_common_shock":
            common_variance = 0.6
            common = rng.gauss(0.0, sqrt(common_variance))
            aggregate = common + sum(rng.gauss(0.0, idio_sd) for _ in range(n_individuals)) / n_individuals
        elif scenario == "cluster_common_shocks":
            common_variance = 0.4
            group_size = n_individuals // groups
            group_shocks = [rng.gauss(0.0, sqrt(common_variance)) for _ in range(groups)]
            aggregate = sum(group_shocks) / groups
            aggregate += sum(rng.gauss(0.0, idio_sd) for _ in range(n_individuals)) / n_individuals
        elif scenario == "heterogeneous_loadings":
            common_variance = 0.5
            common = rng.gauss(0.0, sqrt(common_variance))
            aggregate = common * loading_mean
            aggregate += sum(rng.gauss(0.0, idio_sd) for _ in range(n_individuals)) / n_individuals
        else:
            common_variance = 0.05 if t < periods // 2 else 0.65
            common = rng.gauss(0.0, sqrt(common_variance))
            aggregate = common + sum(rng.gauss(0.0, idio_sd) for _ in range(n_individuals)) / n_individuals
            (pre if t < periods // 2 else post).append(aggregate)
        aggregates.append(aggregate)

    if scenario == "cluster_common_shocks":
        theoretical_variance = common_variance / groups + idio_variance / n_individuals
    elif scenario == "heterogeneous_loadings":
        theoretical_variance = common_variance * loading_mean ** 2 + idio_variance / n_individuals
    elif scenario == "common_shock_variance_break":
        theoretical_variance = None
    else:
        theoretical_variance = common_variance + idio_variance / n_individuals

    result = {
        "scenario": scenario,
        "n_individuals": n_individuals,
        "periods": periods,
        "seed": seed,
        "empirical_aggregate_variance": _sample_variance(aggregates),
        "theoretical_aggregate_variance": theoretical_variance,
        "status": "synthetic_diagnostic_only",
    }
    if scenario == "common_shock_variance_break":
        result["pre_break_variance"] = _sample_variance(pre)
        result["post_break_variance"] = _sample_variance(post)
        result["pre_break_theoretical_variance"] = 0.05 + idio_variance / n_individuals
        result["post_break_theoretical_variance"] = 0.65 + idio_variance / n_individuals
    if loading_mean is not None:
        result["mean_factor_loading"] = loading_mean
    return result


def run_monte_carlo(*, seeds=30, individuals=(20, 100, 500), periods=500,
                    scenarios=SCENARIOS, seed_start=20261229, groups=10):
    """Run a deterministic multi-seed grid and retain every cell-level result."""
    if isinstance(seeds, bool) or not isinstance(seeds, int) or seeds < 2:
        raise ValueError("seeds must be an integer >= 2")
    individuals = tuple(individuals)
    scenarios = tuple(scenarios)
    if not individuals or not scenarios:
        raise ValueError("individuals and scenarios must not be empty")
    if any(isinstance(n, bool) or not isinstance(n, int) or n < 2 for n in individuals):
        raise ValueError("all individual counts must be integers >= 2")
    if any(scenario not in SCENARIOS for scenario in scenarios):
        raise ValueError("all scenarios must be declared")
    if isinstance(groups, bool) or not isinstance(groups, int) or groups < 1:
        raise ValueError("groups must be a positive integer")
    cells = []
    for scenario_index, scenario in enumerate(scenarios):
        for n_index, n in enumerate(individuals):
            runs = []
            for seed_offset in range(seeds):
                seed = seed_start + scenario_index * 100000 + n_index * 1000 + seed_offset
                # Use the largest valid equal-sized partition not exceeding
                # the requested group count; never create an invalid partial group.
                effective_groups = max(
                    candidate for candidate in range(1, min(groups, n) + 1)
                    if n % candidate == 0
                )
                runs.append(simulate_aggregate(
                    n_individuals=n, periods=periods, seed=seed,
                    scenario=scenario, groups=effective_groups,
                ))
            empirical = [run["empirical_aggregate_variance"] for run in runs]
            cell = {
                "scenario": scenario,
                "n_individuals": n,
                "seeds": seeds,
                "mean_empirical_aggregate_variance": sum(empirical) / seeds,
                "seed_level_variances": empirical,
                "theoretical_aggregate_variance": runs[0]["theoretical_aggregate_variance"],
                "status": "synthetic_diagnostic_only",
            }
            if scenario == "common_shock_variance_break":
                cell["mean_pre_break_variance"] = sum(r["pre_break_variance"] for r in runs) / seeds
                cell["mean_post_break_variance"] = sum(r["post_break_variance"] for r in runs) / seeds
                cell["pre_break_theoretical_variance"] = runs[0]["pre_break_theoretical_variance"]
                cell["post_break_theoretical_variance"] = runs[0]["post_break_theoretical_variance"]
            cells.append(cell)
    return {
        "title": "Psychobusiness collective aggregation adversarial Monte Carlo",
        "status": "synthetic_diagnostic_only",
        "n_scenarios": len(scenarios),
        "n_population_sizes": len(individuals),
        "n_cells": len(cells),
        "seeds_per_cell": seeds,
        "periods_per_run": periods,
        "cells": cells,
        "limitations": [
            "simulated individuals are not survey respondents or CES microdata",
            "no survey weights, strata, PSUs, finite-population corrections or nonresponse are represented",
            "common shocks and loadings are developer-declared data-generating mechanisms",
            "the exercise tests aggregation identities and software reproducibility, not predictive validity",
            "no causal, empirical or confirmatory claim is supported",
        ],
    }

if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description="Run collective aggregation Monte Carlo stress tests")
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--periods", type=int, default=300)
    parser.add_argument("--individuals", default="20,100,500")
    parser.add_argument("--groups", type=int, default=10)
    parser.add_argument("--output", default="artifacts/collective_aggregation_monte_carlo.json")
    args = parser.parse_args()
    population_sizes = tuple(int(value) for value in args.individuals.split(","))
    report = run_monte_carlo(
        seeds=args.seeds,
        individuals=population_sizes,
        periods=args.periods,
        groups=args.groups,
    )
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "scenarios": report["n_scenarios"],
        "cells": report["n_cells"],
        "seeds_per_cell": report["seeds_per_cell"],
        "output": str(output_path),
    }))
