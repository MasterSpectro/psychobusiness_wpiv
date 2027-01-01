"""Strict paired scoring of forecasts emitted by independent model runners.

This module compares already-generated forecast records. It does not fit models,
verify predictor availability, or certify that records are genuinely out of sample.
"""
from collections import defaultdict
from math import isfinite, sqrt


_REQUIRED = ("model_id", "target_id", "origin", "valid_time", "horizon", "actual", "predicted")


def _finite_number(value, field):
    if isinstance(value, bool):
        raise ValueError(f"{field} must be a finite number")
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field} must be a finite number") from None
    if not isfinite(number):
        raise ValueError(f"{field} must be a finite number")
    return number


def compare_forecasts(records, *, baseline_model):
    """Compare models only when target, horizon and forecast origins match exactly.

    Each record contains model_id, target_id, origin, valid_time, horizon,
    actual and predicted. All models within a target/horizon cell must forecast
    exactly the same origin set and agree on valid_time and observed actuals.
    Positive error gains mean the candidate reduces error versus the baseline.
    """
    if not isinstance(baseline_model, str) or not baseline_model.strip():
        raise ValueError("baseline_model must be a non-empty string")
    if not records:
        raise ValueError("at least one forecast record is required")

    cells = defaultdict(lambda: defaultdict(dict))
    actuals = {}
    valid_times = {}
    for index, raw in enumerate(records):
        if not isinstance(raw, dict):
            raise ValueError(f"record {index} must be a mapping")
        missing = [key for key in _REQUIRED if key not in raw]
        if missing:
            raise ValueError(f"record {index} is missing fields: {', '.join(missing)}")
        model = raw["model_id"]
        target = raw["target_id"]
        origin = raw["origin"]
        valid_time = raw["valid_time"]
        horizon = raw["horizon"]
        if not isinstance(model, str) or not model.strip():
            raise ValueError(f"record {index} model_id must be non-empty")
        if not isinstance(target, str) or not target.strip():
            raise ValueError(f"record {index} target_id must be non-empty")
        if not isinstance(origin, str) or not origin.strip():
            raise ValueError(f"record {index} origin must be non-empty")
        if not isinstance(valid_time, str) or not valid_time.strip():
            raise ValueError(f"record {index} valid_time must be non-empty")
        if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
            raise ValueError(f"record {index} horizon must be a positive integer")
        actual = _finite_number(raw["actual"], "actual")
        predicted = _finite_number(raw["predicted"], "predicted")
        cell_key = (target, horizon)
        forecast_key = origin
        if forecast_key in cells[cell_key][model]:
            raise ValueError(f"duplicate forecast for model={model}, target={target}, horizon={horizon}, origin={origin}")
        truth_key = (target, horizon, origin)
        if truth_key in actuals and actuals[truth_key] != actual:
            raise ValueError(f"actual value mismatch at target={target}, horizon={horizon}, origin={origin}")
        if truth_key in valid_times and valid_times[truth_key] != valid_time:
            raise ValueError(f"valid_time mismatch at target={target}, horizon={horizon}, origin={origin}")
        actuals[truth_key] = actual
        valid_times[truth_key] = valid_time
        cells[cell_key][model][forecast_key] = (actual, predicted)

    output_cells = []
    for (target, horizon), model_records in sorted(cells.items()):
        if baseline_model not in model_records:
            raise ValueError(f"baseline model {baseline_model!r} missing for target={target}, horizon={horizon}")
        model_ids = sorted(model_records)
        baseline_origins = set(model_records[baseline_model])
        if len(model_ids) < 2:
            raise ValueError(f"at least two models are required for target={target}, horizon={horizon}")
        for model in model_ids:
            origins = set(model_records[model])
            if origins != baseline_origins:
                missing = sorted(baseline_origins - origins)
                extra = sorted(origins - baseline_origins)
                raise ValueError(
                    f"forecast origins differ for model={model}, target={target}, horizon={horizon}; "
                    f"missing={missing}, extra={extra}"
                )

        baseline = model_records[baseline_model]
        model_scores = {}
        for model in model_ids:
            pairs = [model_records[model][origin] for origin in sorted(baseline_origins)]
            errors = [actual - predicted for actual, predicted in pairs]
            mae = sum(abs(error) for error in errors) / len(errors)
            rmse = sqrt(sum(error * error for error in errors) / len(errors))
            model_scores[model] = {
                "n_forecasts": len(errors),
                "mae": mae,
                "rmse": rmse,
                "mean_error": sum(errors) / len(errors),
            }

        paired = {}
        for model in model_ids:
            if model == baseline_model:
                continue
            origins = sorted(baseline_origins)
            base_errors = [baseline[o][0] - baseline[o][1] for o in origins]
            candidate_errors = [model_records[model][o][0] - model_records[model][o][1] for o in origins]
            base_mae = sum(abs(error) for error in base_errors) / len(base_errors)
            candidate_mae = sum(abs(error) for error in candidate_errors) / len(candidate_errors)
            base_rmse = sqrt(sum(error * error for error in base_errors) / len(base_errors))
            candidate_rmse = sqrt(sum(error * error for error in candidate_errors) / len(candidate_errors))
            paired[model] = {
                "mae_gain_vs_baseline": base_mae - candidate_mae,
                "rmse_gain_vs_baseline": base_rmse - candidate_rmse,
                "relative_mae_improvement": (
                    (base_mae - candidate_mae) / base_mae if base_mae > 0 else None
                ),
                "paired_origins": len(origins),
            }

        output_cells.append({
            "target_id": target,
            "horizon": horizon,
            "n_common_origins": len(baseline_origins),
            "origins": sorted(baseline_origins),
            "baseline_model": baseline_model,
            "scores": model_scores,
            "paired_gains": paired,
        })

    return {
        "status": "paired_forecast_comparison",
        "comparison_rule": "exact_common_origins_target_horizon_and_actual_values",
        "gain_convention": "positive_gain_means_candidate_error_is_lower_than_baseline",
        "cells": output_cells,
        "limitations": [
            "This utility scores supplied forecast records; it does not fit models.",
            "Temporal predictor availability and out-of-sample provenance must be audited upstream.",
            "MAE and RMSE summaries do not provide confidence intervals or significance tests.",
            "Comparisons across different targets or horizons are reported in separate cells.",
        ],
    }
