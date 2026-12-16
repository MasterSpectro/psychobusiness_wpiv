"""Leakage-aware expanding-window forecast comparison for synthetic PPM panels.

Standard-library only. Synthetic results test software mechanics, not theory.
"""
from dataclasses import dataclass
from math import sqrt, isfinite
from random import Random

MODEL_FEATURES = {
    "M0": ("x",),
    "M1": ("x", "psych_mean"),
    "M2": ("x", "psych_mean", "psych_sd", "psych_skew"),
    "M3": ("x", "psych_mean", "psych_sd", "psych_skew", "psych_mean_lag", "psych_sd_change", "psych_sd_sq"),
}

@dataclass(frozen=True)
class ForecastRow:
    time: int
    x: float
    psych_mean: float
    psych_sd: float
    psych_skew: float
    psych_mean_lag: float
    psych_sd_change: float
    psych_sd_sq: float
    target_current: float
    target_next: float


def generate_panel(n=500, seed=20261214, scenario="null", effect_scale=1.0,
                   measurement_noise_scale=None):
    if n < 4:
        raise ValueError("n must be at least 4")
    if scenario not in {"null", "weak_mean", "dispersion", "nonlinear", "drift", "noisy_measure"}:
        raise ValueError(f"Unknown scenario: {scenario}")
    effect_scale = float(effect_scale)
    if not isfinite(effect_scale) or effect_scale < 0:
        raise ValueError("effect_scale must be finite and non-negative")
    if measurement_noise_scale is None:
        noise_scale = 1.0 if scenario == "noisy_measure" else 0.0
    else:
        noise_scale = float(measurement_noise_scale)
    if not isfinite(noise_scale) or noise_scale < 0:
        raise ValueError("measurement_noise_scale must be finite and non-negative")
    rng = Random(seed)
    rows, y = [], 0.0
    previous_mean, previous_sd = 0.0, 1.0
    latent = []
    for t in range(n + 1):
        x = 0.35 * (t / n) + rng.gauss(0, 0.75)
        mean = 0.25 * x + rng.gauss(0, 0.65)
        sd = max(0.15, 0.9 + 0.48 * rng.gauss(0, 1) + 0.12 * abs(mean))
        skew = 0.35 * mean + rng.gauss(0, 0.45)
        latent.append((x, mean, sd, skew))
    for t in range(n):
        x, mean, sd, skew = latent[t]
        observed_mean, observed_sd, observed_skew = mean, sd, skew
        if noise_scale > 0:
            observed_mean += rng.gauss(0, 0.8 * noise_scale)
            observed_sd = max(0.05, observed_sd + rng.gauss(0, 0.65 * noise_scale))
            observed_skew += rng.gauss(0, 0.8 * noise_scale)
        effect = 0.0
        if scenario == "weak_mean":
            effect = effect_scale * 0.42 * mean
        elif scenario == "dispersion":
            effect = effect_scale * 0.95 * (sd - 0.9)
        elif scenario == "nonlinear":
            effect = effect_scale * 0.95 * ((sd - 0.9) ** 2 - 0.20)
        elif scenario == "drift" and t >= n // 2:
            effect = effect_scale * 0.95 * (sd - 0.9)
        y_next = 0.35 * y + 0.65 * x + effect + rng.gauss(0, 0.45)
        rows.append(ForecastRow(
            time=t, x=x, psych_mean=observed_mean, psych_sd=observed_sd,
            psych_skew=observed_skew, psych_mean_lag=previous_mean,
            psych_sd_change=observed_sd - previous_sd,
            psych_sd_sq=(observed_sd - 0.9) ** 2,
            target_current=y, target_next=y_next,
        ))
        previous_mean, previous_sd, y = observed_mean, observed_sd, y_next
    return rows


def rolling_origin_splits(n, min_train=80, horizon=1, step=1):
    if min_train < 10 or horizon != 1 or step < 1:
        raise ValueError("This engine currently supports one-step forecasts and min_train >= 10")
    origin = min_train
    while origin < n:
        yield tuple(range(origin)), (origin,)
        origin += step


def _solve(matrix, vector):
    """Solve a small linear system by pivoted Gauss-Jordan elimination."""
    a = [list(map(float, row)) + [float(vector[i])] for i, row in enumerate(matrix)]
    n = len(a)
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("Singular design matrix")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(n):
            if r == col:
                continue
            factor = a[r][col]
            a[r] = [a[r][c] - factor * a[col][c] for c in range(n + 1)]
    return [a[i][-1] for i in range(n)]


def fit_ols(rows, feature_names, ridge_penalty=0.0):
    if len(rows) <= len(feature_names) + 2:
        raise ValueError("Insufficient training observations for requested model")
    ridge_penalty = float(ridge_penalty)
    if not isfinite(ridge_penalty) or ridge_penalty < 0:
        raise ValueError("ridge_penalty must be finite and non-negative")
    p = len(feature_names) + 1
    xtx = [[0.0] * p for _ in range(p)]
    xty = [0.0] * p
    for row in rows:
        values = [1.0] + [float(getattr(row, name)) for name in feature_names]
        for i in range(p):
            xty[i] += values[i] * row.target_next
            for j in range(p):
                xtx[i][j] += values[i] * values[j]
    # Ordinary least squares is the default. Regularization is opt-in and explicit.
    if ridge_penalty > 0:
        for i in range(1, p):
            xtx[i][i] += ridge_penalty
    return _solve(xtx, xty)


def predict(row, feature_names, coefficients):
    values = [1.0] + [float(getattr(row, name)) for name in feature_names]
    return sum(a * b for a, b in zip(values, coefficients))


def evaluate_model(rows, model, min_train=80, step=1):
    features = MODEL_FEATURES[model]
    errors, predictions = [], []
    for train_indices, test_indices in rolling_origin_splits(len(rows), min_train=min_train, step=step):
        train = [rows[i] for i in train_indices]
        # At origin t, rows < t have targets through y[t], while row t targets y[t+1].
        test = [rows[i] for i in test_indices]
        coefficients = fit_ols(train, features)
        for row in test:
            forecast = predict(row, features, coefficients)
            errors.append(row.target_next - forecast)
            predictions.append((row.time, row.target_next, forecast))
    mae = sum(abs(e) for e in errors) / len(errors)
    rmse = sqrt(sum(e * e for e in errors) / len(errors))
    return {"model": model, "n_forecasts": len(errors), "mae": mae, "rmse": rmse, "predictions": predictions}


def evaluate_naive(rows, min_train=80, step=1):
    errors, predictions = [], []
    for _, test_indices in rolling_origin_splits(len(rows), min_train=min_train, step=step):
        for i in test_indices:
            row = rows[i]
            forecast = row.target_current
            errors.append(row.target_next - forecast)
            predictions.append((row.time, row.target_next, forecast))
    return {"model": "NAIVE_PERSISTENCE", "n_forecasts": len(errors),
            "mae": sum(abs(e) for e in errors) / len(errors),
            "rmse": sqrt(sum(e * e for e in errors) / len(errors)),
            "predictions": predictions}


def compare_models(rows, min_train=80, step=1):
    return [evaluate_naive(rows, min_train=min_train, step=step)] + [
        evaluate_model(rows, model, min_train=min_train, step=step) for model in ("M0", "M1", "M2", "M3")
    ]


def evaluate_final_holdout(rows, holdout_fraction=0.2):
    """Fit once on the initial chronological block and score the untouched tail.

    Each test row forecasts target_next from information available at that row's
    time. No random split, refitting, or test-driven model selection is performed.
    """
    if not 0.1 <= holdout_fraction <= 0.5:
        raise ValueError("holdout_fraction must be between 0.1 and 0.5")
    if len(rows) < 30:
        raise ValueError("at least 30 rows are required for a final holdout")
    cutoff = int(len(rows) * (1.0 - holdout_fraction))
    train, test = rows[:cutoff], rows[cutoff:]
    if not train or not test or train[-1].time >= test[0].time:
        raise ValueError("final holdout must be strictly chronological")
    models = {}
    naive_errors = [row.target_next - row.target_current for row in test]
    models["NAIVE_PERSISTENCE"] = {
        "n_forecasts": len(test),
        "mae": sum(abs(error) for error in naive_errors) / len(naive_errors),
        "rmse": sqrt(sum(error * error for error in naive_errors) / len(naive_errors)),
    }
    for model in ("M0", "M1", "M2", "M3"):
        features = MODEL_FEATURES[model]
        coefficients = fit_ols(train, features)
        errors = []
        for row in test:
            forecast = predict(row, features, coefficients)
            errors.append(row.target_next - forecast)
        models[model] = {
            "n_forecasts": len(errors),
            "mae": sum(abs(error) for error in errors) / len(errors),
            "rmse": sqrt(sum(error * error for error in errors) / len(errors)),
        }
    return {
        "status": "completed",
        "split": "strict_chronological_final_holdout",
        "holdout_fraction": holdout_fraction,
        "cutoff_time": test[0].time,
        "train_last_time": train[-1].time,
        "n_train": len(train),
        "n_test": len(test),
        "models": models,
    }


def main():
    for scenario in ("null", "weak_mean", "dispersion", "nonlinear", "drift", "noisy_measure"):
        rows = generate_panel(scenario=scenario)
        results = compare_models(rows, min_train=160, step=4)
        print(scenario + ": " + " | ".join(
            f"{r['model']} MAE={r['mae']:.3f} RMSE={r['rmse']:.3f}" for r in results
        ))

if __name__ == "__main__":
    main()
