"""Minimal, provenance-aware CSV-to-forecast vertical slice.

This module orchestrates existing research methods; it does not reimplement them.
Only synthetic or explicitly authorized data should be used in the initial pilot.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any

ENGINE_VERSION = "0.1.0"
REQUIRED_COLUMNS = (
    "time", "x", "psych_mean", "psych_sd", "psych_skew",
    "target_current", "target_next",
)
INDICATOR_DEFINITIONS = {
    "psych_mean_lag": "psych_mean at the preceding observed row; first row initialized to 0.0",
    "psych_sd_change": "current psych_sd minus preceding observed psych_sd; first row initialized against 1.0",
    "psych_sd_sq": "(psych_sd - 0.9)^2; transparent nonlinear dispersion feature",
}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_panel(path: str | Path):
    """Load and validate a chronological panel; never impute or reorder it."""
    from research_architecture.predictive_mathematics.forecast_engine import ForecastRow

    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(source)
    with source.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError("CSV has no header")
        missing = [name for name in REQUIRED_COLUMNS if name not in reader.fieldnames]
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(missing))
        raw = list(reader)
    if len(raw) < 90:
        raise ValueError("At least 90 chronological rows are required for this one-step demonstration")

    rows = []
    previous_time = None
    previous_mean, previous_sd = 0.0, 1.0
    for index, record in enumerate(raw, start=2):
        try:
            time_value = int(record["time"])
            values = {name: float(record[name]) for name in REQUIRED_COLUMNS if name != "time"}
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value at CSV line {index}") from exc
        if any(not math.isfinite(value) for value in values.values()):
            raise ValueError(f"Non-finite numeric value at CSV line {index}")
        if previous_time is not None and time_value <= previous_time:
            raise ValueError("time must be strictly increasing and unique; source rows are not reordered")
        psych_sd = values["psych_sd"]
        if psych_sd < 0:
            raise ValueError(f"psych_sd must be non-negative at CSV line {index}")
        rows.append(ForecastRow(
            time=time_value,
            x=values["x"],
            psych_mean=values["psych_mean"],
            psych_sd=psych_sd,
            psych_skew=values["psych_skew"],
            psych_mean_lag=previous_mean,
            psych_sd_change=psych_sd - previous_sd,
            psych_sd_sq=(psych_sd - 0.9) ** 2,
            target_current=values["target_current"],
            target_next=values["target_next"],
        ))
        previous_time = time_value
        previous_mean, previous_sd = values["psych_mean"], psych_sd
    return source, rows


def run_forecast(path: str | Path, output_dir: str | Path, *, min_train: int = 80, step: int = 1,
                 evidence_status: str = "synthetic_software_test") -> dict[str, Any]:
    """Validate, derive declared features, compare common-sample models and report provenance."""
    if evidence_status not in {"synthetic_software_test", "exploratory", "empirical"}:
        raise ValueError("evidence_status must be synthetic_software_test, exploratory or empirical")
    source, rows = load_panel(path)
    if min_train < 10 or min_train >= len(rows):
        raise ValueError("min_train must be >= 10 and smaller than the panel length")
    if step < 1:
        raise ValueError("step must be >= 1")

    # Import the existing research engine; no forecasting equations are duplicated here.
    from research_architecture.predictive_mathematics.forecast_engine import compare_models
    results = compare_models(rows, min_train=min_train, step=step)
    forecast_counts = {result["n_forecasts"] for result in results}
    if len(forecast_counts) != 1:
        raise RuntimeError("Compared models do not share identical forecast samples")

    run = {
        "engine_version": ENGINE_VERSION,
        "evidence_status": evidence_status,
        "dataset": {
            "filename": source.name,
            "sha256": _sha256(source),
            "n_rows": len(rows),
            "required_columns": list(REQUIRED_COLUMNS),
            "time_start": rows[0].time,
            "time_end": rows[-1].time,
            "unit": "one row per ordered time point; confirm domain meaning in study metadata",
        },
        "indicators": INDICATOR_DEFINITIONS,
        "evaluation": {
            "method": "expanding_window_one_step_ahead",
            "min_train": min_train,
            "step": step,
            "n_forecasts_per_model": next(iter(forecast_counts)),
            "common_forecast_sample": True,
        },
        "models": [
            {key: value for key, value in result.items() if key != "predictions"}
            for result in results
        ],
        "limitations": [
            "This vertical slice is a software demonstration, not scientific validation.",
            "No survey weights, strata, PSUs, missing-data imputation or complex-survey variance are implemented.",
            "The supplied time order and variable meanings must be justified by study metadata.",
            "Metrics are conditional on this dataset and evaluation design; no model is presumed superior.",
        ],
    }
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "run_report.json").write_text(json.dumps(run, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    lines = [
        "# Psychobusiness Engine — run report", "",
        f"- Engine version: {ENGINE_VERSION}", f"- Evidence status: {evidence_status}",
        f"- Dataset: {source.name}", f"- SHA-256: {run['dataset']['sha256']}",
        f"- Rows: {len(rows)}", f"- Evaluation: expanding-window, one-step, {run['evaluation']['n_forecasts_per_model']} forecasts/model", "",
        "## Model comparison", "", "| Model | MAE | RMSE | Forecasts |", "|---|---:|---:|---:|",
    ]
    for model in results:
        lines.append(f"| {model['model']} | {model['mae']:.6f} | {model['rmse']:.6f} | {model['n_forecasts']} |")
    lines += ["", "## Limitations", ""] + [f"- {item}" for item in run["limitations"]]
    (destination / "run_report.md").write_text("\\n".join(lines) + "\\n", encoding="utf-8")
    return run
