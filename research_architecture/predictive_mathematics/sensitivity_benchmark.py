"""Effect/noise sensitivity grid and independent chronological holdout for PPM.

All data are synthetic. Frequencies and gains describe software behaviour under
the declared DGPs; they are not p-values, statistical power, or empirical evidence.
"""
import argparse
import json
import math
from pathlib import Path

from forecast_engine import generate_panel, compare_models, evaluate_final_holdout
from monte_carlo_benchmark import summarize

SCENARIOS = ("null", "weak_mean", "dispersion", "nonlinear", "drift", "noisy_measure")
SIGNAL_SCENARIOS = ("weak_mean", "dispersion", "nonlinear", "drift")
DEFAULT_EFFECT_LEVELS = (0.0, 0.5, 1.0, 1.5)
DEFAULT_NOISE_LEVELS = (0.0, 0.5, 1.0, 1.5)
COMPARISONS = (
    ("NAIVE_PERSISTENCE", "M0"),
    ("M0", "M1"),
    ("M1", "M2"),
    ("M2", "M3"),
    ("M0", "M3"),
)


def distribution_summary(values):
    xs = sorted(float(value) for value in values)
    if not xs:
        raise ValueError("Cannot summarize an empty sample")

    def q(p):
        position = (len(xs) - 1) * p
        low, high = math.floor(position), math.ceil(position)
        if low == high:
            return xs[low]
        return xs[low] * (high - position) + xs[high] * (position - low)

    mean = sum(xs) / len(xs)
    return {
        "mean": mean,
        "median": q(0.5),
        "q05": q(0.05),
        "q95": q(0.95),
        "sd": math.sqrt(sum((value - mean) ** 2 for value in xs) / len(xs)),
    }


def _cell_grid(scenarios, effect_levels, noise_levels):
    for scenario in scenarios:
        effects = (0.0,) if scenario in ("null", "noisy_measure") else effect_levels
        for effect_scale in effects:
            for noise_scale in noise_levels:
                yield scenario, effect_scale, noise_scale


def run_sensitivity(
    seeds=50,
    sizes=(200, 350),
    base_seed=20261216,
    step=10,
    min_train_fraction=0.32,
    effect_levels=DEFAULT_EFFECT_LEVELS,
    noise_levels=DEFAULT_NOISE_LEVELS,
):
    if seeds < 1:
        raise ValueError("seeds must be >= 1")
    if not sizes or any(int(size) < 30 for size in sizes):
        raise ValueError("sizes must be non-empty and every size must be >= 30")
    if step < 1:
        raise ValueError("step must be >= 1")
    if not 0 < min_train_fraction < 1:
        raise ValueError("min_train_fraction must be strictly between 0 and 1")
    if not effect_levels or any(float(x) < 0 for x in effect_levels):
        raise ValueError("effect_levels must be non-empty and non-negative")
    if not noise_levels or any(float(x) < 0 for x in noise_levels):
        raise ValueError("noise_levels must be non-empty and non-negative")

    output = {
        "design": {
            "seeds_per_cell": seeds,
            "sizes": list(sizes),
            "base_seed": base_seed,
            "step": step,
            "min_train_fraction": min_train_fraction,
            "horizon": 1,
            "scenarios": list(SCENARIOS),
            "effect_levels": list(effect_levels),
            "measurement_noise_levels": list(noise_levels),
            "comparisons": [
                {"baseline": baseline, "augmented": augmented}
                for baseline, augmented in COMPARISONS
            ],
        },
        "interpretation": (
            "Synthetic sensitivity analysis only. Gain frequencies are descriptive "
            "across generated panels; they are not p-values, rejection rates, power, "
            "or evidence about real populations. The rolling-origin step is denser "
            "than the earlier 40-observation pilot."
        ),
        "results": [],
    }

    for n in sizes:
        min_train = max(20, int(n * min_train_fraction))
        for scenario, effect_scale, noise_scale in _cell_grid(
            SCENARIOS, effect_levels, noise_levels
        ):
            mae_gains = {
                f"{augmented}_vs_{baseline}": []
                for baseline, augmented in COMPARISONS
            }
            rmse_gains = {
                f"{augmented}_vs_{baseline}": []
                for baseline, augmented in COMPARISONS
            }
            forecast_counts = set()
            for seed_offset in range(seeds):
                rows = generate_panel(
                    n=n,
                    seed=base_seed + seed_offset,
                    scenario=scenario,
                    effect_scale=effect_scale,
                    measurement_noise_scale=noise_scale,
                )
                fitted = {
                    row["model"]: row
                    for row in compare_models(rows, min_train=min_train, step=step)
                }
                forecast_counts.add(fitted["M0"]["n_forecasts"])
                for baseline, augmented in COMPARISONS:
                    key = f"{augmented}_vs_{baseline}"
                    mae_gains[key].append(
                        fitted[baseline]["mae"] - fitted[augmented]["mae"]
                    )
                    rmse_gains[key].append(
                        fitted[baseline]["rmse"] - fitted[augmented]["rmse"]
                    )
            if len(forecast_counts) != 1:
                raise RuntimeError("Models or seeds did not share a common forecast sample")
            output["results"].append({
                "n": int(n),
                "scenario": scenario,
                "effect_scale": float(effect_scale),
                "measurement_noise_scale": float(noise_scale),
                "seeds": seeds,
                "min_train": min_train,
                "rolling_origin_step": step,
                "forecasts_per_seed": forecast_counts.pop(),
                "mae_gain": {key: summarize(values) for key, values in mae_gains.items()},
                "rmse_gain": {key: summarize(values) for key, values in rmse_gains.items()},
            })
    return output


def run_final_holdout(
    seeds=50,
    sizes=(200, 350),
    base_seed=20271216,
    holdout_fraction=0.2,
):
    if seeds < 1:
        raise ValueError("seeds must be >= 1")
    if not sizes or any(int(size) < 30 for size in sizes):
        raise ValueError("sizes must be non-empty and every size must be >= 30")
    if not 0.1 <= holdout_fraction <= 0.5:
        raise ValueError("holdout_fraction must be between 0.1 and 0.5")

    output = {
        "design": {
            "seeds_per_cell": seeds,
            "sizes": list(sizes),
            "base_seed": base_seed,
            "holdout_fraction": holdout_fraction,
            "split": "strict_chronological_final_holdout",
            "model_refitting_during_test": False,
        },
        "interpretation": (
            "Independent final chronological holdout within each synthetic panel. "
            "The model is fitted once on the initial block and scored on the untouched "
            "tail. This is a software validation, not empirical validation."
        ),
        "results": [],
    }

    for n in sizes:
        for scenario in SCENARIOS:
            effect_scale = 0.0 if scenario in ("null", "noisy_measure") else 1.0
            noise_scale = 1.0 if scenario == "noisy_measure" else 0.0
            metric_values = {
                model: {"mae": [], "rmse": []}
                for model in ("NAIVE_PERSISTENCE", "M0", "M1", "M2", "M3")
            }
            gain_values = {
                f"{augmented}_vs_{baseline}": {"mae": [], "rmse": []}
                for baseline, augmented in COMPARISONS
            }
            n_train_values, n_test_values = set(), set()
            for seed_offset in range(seeds):
                rows = generate_panel(
                    n=n,
                    seed=base_seed + seed_offset,
                    scenario=scenario,
                    effect_scale=effect_scale,
                    measurement_noise_scale=noise_scale,
                )
                result = evaluate_final_holdout(rows, holdout_fraction=holdout_fraction)
                n_train_values.add(result["n_train"])
                n_test_values.add(result["n_test"])
                models = result["models"]
                for model, metrics in models.items():
                    metric_values[model]["mae"].append(metrics["mae"])
                    metric_values[model]["rmse"].append(metrics["rmse"])
                for baseline, augmented in COMPARISONS:
                    key = f"{augmented}_vs_{baseline}"
                    for metric in ("mae", "rmse"):
                        gain_values[key][metric].append(
                            models[baseline][metric] - models[augmented][metric]
                        )
            if len(n_train_values) != 1 or len(n_test_values) != 1:
                raise RuntimeError("Final holdout sample sizes varied unexpectedly")
            output["results"].append({
                "n": int(n),
                "scenario": scenario,
                "effect_scale": effect_scale,
                "measurement_noise_scale": noise_scale,
                "seeds": seeds,
                "n_train": n_train_values.pop(),
                "n_test": n_test_values.pop(),
                "model_metrics": {
                    model: {
                        metric: distribution_summary(values)
                        for metric, values in metrics.items()
                    }
                    for model, metrics in metric_values.items()
                },
                "gain_summaries": {
                    key: {
                        metric: summarize(values)
                        for metric, values in metrics.items()
                    }
                    for key, metrics in gain_values.items()
                },
            })
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=50)
    parser.add_argument("--sizes", default="200,350")
    parser.add_argument("--base-seed", type=int, default=20261216)
    parser.add_argument("--step", type=int, default=10)
    parser.add_argument("--min-train-fraction", type=float, default=0.32)
    parser.add_argument("--holdout-seeds", type=int, default=50)
    parser.add_argument("--holdout-base-seed", type=int, default=20271216)
    parser.add_argument("--holdout-fraction", type=float, default=0.2)
    parser.add_argument("--output", default="outputs/ppm_sensitivity_grid_v1.json")
    parser.add_argument("--final-holdout-output", default="outputs/ppm_final_holdout_v1.json")
    args = parser.parse_args()
    sizes = tuple(int(value) for value in args.sizes.split(","))
    sensitivity = run_sensitivity(
        seeds=args.seeds,
        sizes=sizes,
        base_seed=args.base_seed,
        step=args.step,
        min_train_fraction=args.min_train_fraction,
    )
    holdout = run_final_holdout(
        seeds=args.holdout_seeds,
        sizes=sizes,
        base_seed=args.holdout_base_seed,
        holdout_fraction=args.holdout_fraction,
    )
    for path, result in (
        (args.output, sensitivity),
        (args.final_holdout_output, holdout),
    ):
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {target} ({len(result['results'])} design cells)")


if __name__ == "__main__":
    main()
