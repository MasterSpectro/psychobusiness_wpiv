"""Deterministic synthetic data and temporal split smoke tests.

This validates pipeline mechanics only; it is not empirical evidence.
"""
from dataclasses import dataclass
from random import Random

@dataclass(frozen=True)
class Observation:
    time: int
    x: float
    psi: float
    y: float

def generate_panel(n=240, seed=20261214, scenario="null"):
    rng = Random(seed)
    rows = []
    for t in range(n):
        x = 0.55 * (t / max(n - 1, 1)) + rng.gauss(0, 0.8)
        psi = 0.35 * x + rng.gauss(0, 1.0)
        if scenario == "null":
            effect = 0.0
        elif scenario == "weak":
            effect = 0.12 * psi
        elif scenario == "nonlinear":
            effect = 0.18 * (psi ** 2 - 1.0)
        elif scenario == "drift":
            effect = (0.0 if t < n // 2 else 0.35) * psi
        elif scenario == "noisy_measure":
            psi += rng.gauss(0, 1.5)
            effect = 0.20 * psi
        else:
            raise ValueError("Unknown scenario")
        rows.append(Observation(t, x, psi, 0.7 * x + effect + rng.gauss(0, 1.0)))
    return rows

def rolling_origin_splits(n, min_train=60, horizon=1, step=1):
    if min_train < 2 or horizon < 1 or step < 1:
        raise ValueError("Invalid split parameters")
    origin = min_train
    while origin + horizon <= n:
        yield range(0, origin), range(origin, origin + horizon)
        origin += step

def assert_no_future_features(train_indices, test_indices):
    if not train_indices or not test_indices:
        raise ValueError("Train and test indices must be non-empty")
    if max(train_indices) >= min(test_indices):
        raise ValueError("Training data reaches forecast origin or future")

def main():
    for scenario in ("null", "weak", "nonlinear", "drift", "noisy_measure"):
        rows = generate_panel(scenario=scenario)
        splits = list(rolling_origin_splits(len(rows), min_train=80, horizon=1, step=4))
        assert len(rows) == 240 and splits
        for train, test in splits:
            assert_no_future_features(list(train), list(test))
        print(f"{scenario}: n={len(rows)}, rolling_origins={len(splits)}")

if __name__ == "__main__":
    main()
