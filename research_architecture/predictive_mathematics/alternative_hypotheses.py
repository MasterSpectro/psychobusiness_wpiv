"""Falsifiable alternative-hypothesis benchmark for Psychobusiness PPM.

Synthetic DGPs are deliberately separated from model specifications. The module
compares simple, predeclared candidate structures using common rolling origins.
It tests whether candidate signals can be recovered under known mechanisms and
whether richer candidates overfit a null. It is not empirical validation.
"""
import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from random import Random

from forecast_engine import fit_ols, predict, rolling_origin_splits

@dataclass(frozen=True)
class AlternativeRow:
    time: int
    x: float
    psych_mean: float
    psych_sd_centered: float
    psych_mean_lag: float
    psych_mean_positive: float
    psych_mean_negative: float
    x_psych_interaction: float
    post_break: float
    psych_sd_post_break: float
    target_current: float
    target_next: float

MODEL_FEATURES = {
    "NAIVE_PERSISTENCE": (),
    "M0_MACRO": ("x",),
    "H_MEAN": ("x", "psych_mean"),
    "H_DISPERSION": ("x", "psych_sd_centered"),
    "H_THRESHOLD": ("x", "psych_mean_positive", "psych_mean_negative"),
    "H_INTERACTION": ("x", "psych_mean", "x_psych_interaction"),
    "H_REGIME": ("x", "post_break", "psych_sd_post_break"),
    "H_LAGGED_STATE": ("x", "psych_mean_lag"),
    "H_COMBINED": (
        "x", "psych_mean", "psych_sd_centered", "psych_mean_positive",
        "psych_mean_negative", "x_psych_interaction", "post_break",
        "psych_sd_post_break", "psych_mean_lag",
    ),
}
SCENARIOS = ("null", "mean_linear", "threshold", "interaction", "regime_shift", "lagged_state")


def generate_alternative_panel(n=240, seed=20261217, scenario="null", effect_scale=1.0,
                               measurement_noise=0.0):
    if n < 50:
        raise ValueError("n must be at least 50")
    if scenario not in SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    if not math.isfinite(float(effect_scale)) or effect_scale < 0:
        raise ValueError("effect_scale must be finite and non-negative")
    if not math.isfinite(float(measurement_noise)) or measurement_noise < 0:
        raise ValueError("measurement_noise must be finite and non-negative")
    rng = Random(seed)
    raw = []
    previous_mean = 0.0
    y = 0.0
    for t in range(n + 1):
        x = 0.25 * (t / n) + rng.gauss(0, 0.8)
        mean = 0.35 * x + rng.gauss(0, 0.8)
        sd = max(0.1, 0.85 + 0.25 * abs(mean) + rng.gauss(0, 0.35))
        observed_mean = mean + rng.gauss(0, measurement_noise)
        observed_sd = max(0.05, sd + rng.gauss(0, measurement_noise * 0.5))
        raw.append((x, observed_mean, observed_sd, previous_mean))
        previous_mean = observed_mean
    rows = []
    for t in range(n):
        x, mean, sd, lag_mean = raw[t]
        centered_sd = sd - 0.9
        positive = max(0.0, mean - 0.5)
        negative = min(0.0, mean + 0.5)
        interaction = x * mean
        post_break = float(t >= int(0.55 * n))
        sd_post_break = centered_sd * post_break
        effect = 0.0
        if scenario == "mean_linear":
            effect = 0.32 * mean
        elif scenario == "threshold":
            effect = 0.58 * positive - 0.12 * negative
        elif scenario == "interaction":
            effect = 0.48 * interaction
        elif scenario == "regime_shift":
            effect = 0.62 * sd_post_break
        elif scenario == "lagged_state":
            effect = 0.38 * lag_mean
        effect *= effect_scale
        y_next = 0.35 * y + 0.65 * x + effect + rng.gauss(0, 0.5)
        rows.append(AlternativeRow(
            time=t, x=x, psych_mean=mean, psych_sd_centered=centered_sd,
            psych_mean_lag=lag_mean, psych_mean_positive=positive,
            psych_mean_negative=negative, x_psych_interaction=interaction,
            post_break=post_break, psych_sd_post_break=sd_post_break,
            target_current=y, target_next=y_next,
        ))
        y = y_next
    return rows


def evaluate_candidate(rows, model, min_train=80, step=5):
    features = MODEL_FEATURES[model]
    errors, predictions = [], []
    fallback_count = 0
    for train_idx, test_idx in rolling_origin_splits(
        len(rows), min_train=min_train, step=step
    ):
        train = [rows[i] for i in train_idx]
        coefficients = None
        fallback_coefficients = None
        if model not in ("NAIVE_PERSISTENCE", "M0_MACRO"):
            try:
                coefficients = fit_ols(train, features)
            except ValueError as exc:
                if str(exc) != "Singular design matrix":
                    raise
                # Predeclared fallback: when a candidate is not identifiable in
                # the current expanding window, issue the macro-only M0 forecast.
                fallback_coefficients = fit_ols(train, MODEL_FEATURES["M0_MACRO"])
                fallback_count += len(test_idx)
        elif model == "M0_MACRO":
            coefficients = fit_ols(train, features)
        for i in test_idx:
            row = rows[i]
            if model == "NAIVE_PERSISTENCE":
                forecast = row.target_current
            elif fallback_coefficients is not None:
                forecast = predict(row, MODEL_FEATURES["M0_MACRO"], fallback_coefficients)
            else:
                forecast = predict(row, features, coefficients)
            errors.append(row.target_next - forecast)
            predictions.append((row.time, row.target_next, forecast))
    if not errors:
        raise ValueError("no rolling-origin forecasts generated")
    return {
        "model": model,
        "n_forecasts": len(errors),
        "mae": sum(abs(e) for e in errors) / len(errors),
        "rmse": math.sqrt(sum(e * e for e in errors) / len(errors)),
        "fallback_forecasts_to_M0": fallback_count,
        "predictions": predictions,
    }


def _quantile(values, p):
    xs = sorted(values)
    pos = (len(xs) - 1) * p
    lo, hi = math.floor(pos), math.ceil(pos)
    return xs[lo] * (hi - pos) + xs[hi] * (pos - lo)


def run_alternative_benchmark(seeds=30, sizes=(180, 260), base_seed=20261217,
                              step=5, effect_scale=1.0, measurement_noise=0.0):
    if seeds < 2:
        raise ValueError("seeds must be at least 2")
    if not sizes or any(size < 50 for size in sizes):
        raise ValueError("sizes must be non-empty and >= 50")
    if step < 1:
        raise ValueError("step must be >= 1")
    models = tuple(MODEL_FEATURES)
    results = []
    for n in sizes:
        min_train = max(30, int(n * 0.4))
        for scenario in SCENARIOS:
            scores = {m: {"mae": [], "rmse": [], "fallbacks": []} for m in models}
            counts = set()
            for offset in range(seeds):
                rows = generate_alternative_panel(
                    n=n, seed=base_seed + offset, scenario=scenario,
                    effect_scale=effect_scale, measurement_noise=measurement_noise,
                )
                fitted = {
                    m: evaluate_candidate(rows, m, min_train=min_train, step=step)
                    for m in models
                }
                counts.update(r["n_forecasts"] for r in fitted.values())
                for model, result in fitted.items():
                    scores[model]["mae"].append(result["mae"])
                    scores[model]["rmse"].append(result["rmse"])
                    scores[model]["fallbacks"].append(result["fallback_forecasts_to_M0"])
            if len(counts) != 1:
                raise RuntimeError("candidate models do not share a common forecast sample")
            baseline = scores["M0_MACRO"]["mae"]
            naive_baseline = scores["NAIVE_PERSISTENCE"]["mae"]
            model_summary = {}
            for model in models:
                gains = [b - m for b, m in zip(baseline, scores[model]["mae"])]
                naive_gains = [b - m for b, m in zip(naive_baseline, scores[model]["mae"])]
                model_summary[model] = {
                    "mean_mae": sum(scores[model]["mae"]) / seeds,
                    "mean_rmse": sum(scores[model]["rmse"]) / seeds,
                    "median_mae_gain_vs_M0": _quantile(gains, 0.5),
                    "q05_mae_gain_vs_M0": _quantile(gains, 0.05),
                    "q95_mae_gain_vs_M0": _quantile(gains, 0.95),
                    "frequency_mae_gain_positive_vs_M0": sum(g > 0 for g in gains) / seeds,
                    "median_mae_gain_vs_naive": _quantile(naive_gains, 0.5),
                    "q05_mae_gain_vs_naive": _quantile(naive_gains, 0.05),
                    "q95_mae_gain_vs_naive": _quantile(naive_gains, 0.95),
                    "frequency_mae_gain_positive_vs_naive": sum(g > 0 for g in naive_gains) / seeds,
                    "mean_fallback_forecasts_to_M0": sum(scores[model]["fallbacks"]) / seeds,
                }
            results.append({
                "n": n, "scenario": scenario, "seeds": seeds,
                "min_train": min_train, "step": step,
                "forecasts_per_seed": counts.pop(),
                "models": model_summary,
            })
    return {
        "status": "synthetic_falsification_benchmark",
        "design": {
            "seeds": seeds, "sizes": list(sizes), "base_seed": base_seed,
            "step": step, "effect_scale": effect_scale,
            "measurement_noise": measurement_noise,
            "scenarios": list(SCENARIOS), "models": list(models),
            "common_rolling_origin_sample": True,
        },
        "interpretation_limit": (
            "Synthetic software falsification only. Positive gains show recovery "
            "under developer-declared DGPs, not empirical truth or causal validity. "
            "Null results are essential: no candidate is presumed superior."
        ),
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=30)
    parser.add_argument("--sizes", default="180,260")
    parser.add_argument("--step", type=int, default=5)
    parser.add_argument("--effect-scale", type=float, default=1.0)
    parser.add_argument("--measurement-noise", type=float, default=0.0)
    parser.add_argument("--output", default="artifacts/ppm_alternative_hypotheses_v1.json")
    args = parser.parse_args()
    result = run_alternative_benchmark(
        seeds=args.seeds,
        sizes=tuple(int(v) for v in args.sizes.split(",")),
        step=args.step, effect_scale=args.effect_scale,
        measurement_noise=args.measurement_noise,
    )
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path} ({len(result['results'])} design cells)")


if __name__ == "__main__":
    main()
