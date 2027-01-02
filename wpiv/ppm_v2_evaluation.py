"""Research-only integrated evaluation for aligned rolling-origin forecasts.

This module scores supplied forecast records; it does not fit models, authenticate
CES vintages, verify release timestamps, or authorize empirical execution.
Forecast records may be scalars or mappings with a required "point" and optional
"lower"/"upper" interval bounds. All model comparisons use common origins.
"""
from __future__ import annotations

import math
from itertools import combinations
from typing import Mapping

from wpiv.ppm_v2_uncertainty import moving_block_bootstrap_mean_ci
from wpiv.ppm_v2_metrics import score_mase, score_wis


def _finite(value, name):
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name}_must_be_numeric") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name}_must_be_finite")
    return number


def _forecast_record(value, model, origin):
    if isinstance(value, Mapping):
        if "point" not in value:
            raise ValueError(f"forecast_point_missing:{model}:{origin}")
        point = _finite(value["point"], f"forecast_{model}_{origin}")
        lower = value.get("lower")
        upper = value.get("upper")
        if (lower is None) != (upper is None):
            raise ValueError(f"interval_bounds_must_be_paired:{model}:{origin}")
        if lower is None:
            return {"point": point, "lower": None, "upper": None}
        lo = _finite(lower, f"lower_{model}_{origin}")
        hi = _finite(upper, f"upper_{model}_{origin}")
        if lo > hi:
            raise ValueError(f"interval_lower_exceeds_upper:{model}:{origin}")
        return {"point": point, "lower": lo, "upper": hi}
    return {"point": _finite(value, f"forecast_{model}_{origin}"),
            "lower": None, "upper": None}


def evaluate_forecasts(actual_by_origin: Mapping, forecasts_by_model: Mapping,
                       *, block_length: int | None = None, n_bootstrap: int = 2000,
                       confidence: float = 0.95, seed: int = 20270102,
                       provenance: Mapping | None = None,
                       training_history_by_origin: Mapping | None = None,
                       mase_seasonal_period: int = 1,
                       probabilistic_forecasts_by_model: Mapping | None = None,
                       wis_block_length: int | None = None) -> dict:
    """Score common-origin point forecasts and available prediction intervals.

    Pairwise loss difference is MAE(model A) - MAE(model B); negative values
    favor A. Bootstrap intervals describe paired loss differences, not causality.
    Provenance is returned as supplied and is not independently authenticated.
    """
    if not isinstance(actual_by_origin, Mapping) or not actual_by_origin:
        raise ValueError("actuals_mapping_required")
    if not isinstance(forecasts_by_model, Mapping) or len(forecasts_by_model) < 2:
        raise ValueError("at_least_two_models_required")
    if any(not isinstance(v, Mapping) or not v for v in forecasts_by_model.values()):
        raise ValueError("each_model_requires_forecast_mapping")

    common = set(actual_by_origin)
    for forecasts in forecasts_by_model.values():
        common.intersection_update(forecasts)
    origins = sorted(common)
    if not origins:
        raise ValueError("no_common_forecast_origins")
    actuals = {origin: _finite(actual_by_origin[origin], f"actual_{origin}")
               for origin in origins}
    records = {
        model: {origin: _forecast_record(values[origin], model, origin)
                for origin in origins}
        for model, values in forecasts_by_model.items()
    }

    scores = {}
    errors = {}
    for model, model_records in records.items():
        model_errors = {origin: model_records[origin]["point"] - actuals[origin]
                        for origin in origins}
        errors[model] = model_errors
        absolute = [abs(model_errors[o]) for o in origins]
        squared = [model_errors[o] ** 2 for o in origins]
        scores[model] = {
            "n_point_forecasts": len(origins),
            "mae": sum(absolute) / len(absolute),
            "rmse": math.sqrt(sum(squared) / len(squared)),
            "mean_error_forecast_minus_actual": sum(model_errors.values()) / len(origins),
            "mean_error_actual_minus_forecast": -sum(model_errors.values()) / len(origins),
            "interval": None,
        }
        interval_origins = [o for o in origins
                            if model_records[o]["lower"] is not None]
        if interval_origins:
            hits = [model_records[o]["lower"] <= actuals[o] <= model_records[o]["upper"]
                    for o in interval_origins]
            widths = [model_records[o]["upper"] - model_records[o]["lower"]
                      for o in interval_origins]
            scores[model]["interval"] = {
                "n_intervals": len(interval_origins),
                "n_common_origins_without_interval": len(origins) - len(interval_origins),
                "empirical_coverage": sum(hits) / len(hits),
                "mean_interval_width": sum(widths) / len(widths),
                "nominal_level": None,
                "calibration_status": "not_assessable_without_declared_nominal_level_and_chronological_calibration",
            }

    point_forecasts = {
        model: {origin: records[model][origin]["point"] for origin in origins}
        for model in forecasts_by_model
    }
    mase_result = None
    if training_history_by_origin is not None:
        mase_result = score_mase(
            actuals, point_forecasts, training_history_by_origin,
            seasonal_period=mase_seasonal_period,
        )
        if mase_result["common_origins"] != origins:
            raise ValueError("MASE_origins_must_match_point_forecast_origins")

    wis_result = None
    if probabilistic_forecasts_by_model is not None:
        wis_result = score_wis(
            actuals, probabilistic_forecasts_by_model,
            block_length=wis_block_length if wis_block_length is not None else block_length,
            n_bootstrap=n_bootstrap, confidence=confidence, seed=seed,
        )
        if wis_result["common_origins"] != origins:
            raise ValueError("WIS_origins_must_match_point_forecast_origins")

    pairwise = {}
    for model_a, model_b in combinations(forecasts_by_model.keys(), 2):
        # Paired loss: absolute error A minus absolute error B.
        differences = [abs(errors[model_a][o]) - abs(errors[model_b][o])
                       for o in origins]
        comparison = {
            "definition": f"MAE({model_a}) - MAE({model_b}); negative_favors_first_model",
            "mean_absolute_error_difference": sum(differences) / len(differences),
            "n_paired_origins": len(differences),
            "bootstrap_ci": None,
        }
        if block_length is not None:
            comparison["bootstrap_ci"] = moving_block_bootstrap_mean_ci(
                differences, block_length=block_length, n_bootstrap=n_bootstrap,
                confidence=confidence, seed=seed,
            )
        pairwise[f"{model_a}__vs__{model_b}"] = comparison

    return {
        "status": "research_prototype_scored_supplied_forecasts_only",
        "empirical_execution_authorized": False,
        "common_origin_count": len(origins),
        "common_origins": origins,
        "excluded_actual_origins": sorted(set(actual_by_origin) - set(origins)),
        "excluded_model_origins": {
            model: sorted(set(values) - set(origins))
            for model, values in forecasts_by_model.items()
        },
        "models": scores,
        "pairwise_mae_differences": pairwise,
        "mase": mase_result,
        "wis": wis_result,
        "provenance": dict(provenance or {}),
        "provenance_verification": "not_performed; supplied metadata is passed through only",
        "not_computed": [
            *([] if mase_result is not None else ["MASE_requires_training_only_naive_scale_per_origin"]),
            *([] if wis_result is not None else ["WIS_requires_declared_median_and_central_interval_levels"]),
            "nominal_interval_calibration_requires_independent_chronological_calibration",
            "causal_effects",
        ],
    }
