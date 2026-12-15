"""Multi-seed synthetic benchmark for PPM M0-M3.
Descriptive software stress test only; gain frequencies are not inferential power.
"""
import argparse
import json
import math
from pathlib import Path
from forecast_engine import generate_panel, compare_models

SCENARIOS = ("null", "weak_mean", "dispersion", "nonlinear", "drift", "noisy_measure")
# Each pair is (baseline, augmented). Gain = baseline error - augmented error.
COMPARISONS = (("M0", "M1"), ("M1", "M2"), ("M2", "M3"), ("M0", "M3"))


def quantile(values, p):
    xs = sorted(values)
    if not xs:
        return None
    pos = (len(xs) - 1) * p
    lo, hi = math.floor(pos), math.ceil(pos)
    return xs[lo] if lo == hi else xs[lo] * (hi - pos) + xs[hi] * (pos - lo)


def summarize(values):
    if not values:
        raise ValueError("Cannot summarize an empty Monte-Carlo sample")
    mean = sum(values) / len(values)
    return {
        "mean": mean,
        "median": quantile(values, .5),
        "q05": quantile(values, .05),
        "q95": quantile(values, .95),
        "sd": math.sqrt(sum((v - mean) ** 2 for v in values) / len(values)),
        "positive_gain_rate": sum(v > 0 for v in values) / len(values),
        "negative_gain_rate": sum(v < 0 for v in values) / len(values),
        "zero_gain_rate": sum(v == 0 for v in values) / len(values),
    }


def run(seeds=100, sizes=(250, 500), base_seed=20261214,
        min_train_fraction=.32, step=1):
    if seeds < 1:
        raise ValueError("seeds must be >= 1")
    if not sizes or any(n < 20 for n in sizes):
        raise ValueError("sizes must be non-empty and every panel size must be >= 20")
    if not 0 < min_train_fraction < 1:
        raise ValueError("min_train_fraction must be strictly between 0 and 1")
    if step < 1:
        raise ValueError("step must be >= 1")
    output = {
        "design": {
            "seeds": seeds, "sizes": list(sizes), "base_seed": base_seed,
            "step": step, "min_train_fraction": min_train_fraction,
            "horizon": 1, "scenarios": list(SCENARIOS),
        },
        "interpretation": (
            "Synthetic software stress test. Positive-gain frequencies are "
            "descriptive across generated panels, not p-values, rejection rates, "
            "statistical power, or evidence about real populations."
        ),
        "results": [],
    }
    for n in sizes:
        min_train = max(20, int(n * min_train_fraction))
        for scenario in SCENARIOS:
            mae_gains = {f"{augmented}_vs_{baseline}": []
                         for baseline, augmented in COMPARISONS}
            rmse_gains = {f"{augmented}_vs_{baseline}": []
                          for baseline, augmented in COMPARISONS}
            for seed_offset in range(seeds):
                fitted = {
                    row["model"]: row
                    for row in compare_models(
                        generate_panel(n=n, seed=base_seed + seed_offset, scenario=scenario),
                        min_train=min_train, step=step,
                    )
                }
                for baseline, augmented in COMPARISONS:
                    key = f"{augmented}_vs_{baseline}"
                    mae_gains[key].append(
                        fitted[baseline]["mae"] - fitted[augmented]["mae"]
                    )
                    rmse_gains[key].append(
                        fitted[baseline]["rmse"] - fitted[augmented]["rmse"]
                    )
            output["results"].append({
                "n": n, "scenario": scenario, "min_train": min_train,
                "seeds": seeds,
                "mae_gain": {k: summarize(v) for k, v in mae_gains.items()},
                "rmse_gain": {k: summarize(v) for k, v in rmse_gains.items()},
            })
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=100)
    parser.add_argument("--output", default="monte_carlo_results_v1.json")
    parser.add_argument("--sizes", default="250,500")
    parser.add_argument("--step", type=int, default=1)
    parser.add_argument("--base-seed", type=int, default=20261214)
    parser.add_argument("--min-train-fraction", type=float, default=0.32)
    args = parser.parse_args()
    result = run(
        seeds=args.seeds,
        sizes=tuple(int(x) for x in args.sizes.split(",")),
        base_seed=args.base_seed,
        min_train_fraction=args.min_train_fraction,
        step=args.step,
    )
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output} ({len(result['results'])} scenario-size cells)")
    for cell in result["results"]:
        gain = cell["mae_gain"]["M3_vs_M0"]
        print(
            f"n={cell['n']} scenario={cell['scenario']} "
            f"M3-vs-M0 MAE gain median={gain['median']:.4f} "
            f"q05={gain['q05']:.4f} q95={gain['q95']:.4f} "
            f"improvement={gain['positive_gain_rate']:.1%} "
            f"degradation={gain['negative_gain_rate']:.1%}"
        )
