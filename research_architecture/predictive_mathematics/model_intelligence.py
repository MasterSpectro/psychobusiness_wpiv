"""Ranking and temporal diagnostics for strictly paired forecast records.

This layer consumes forecasts; it never fits or combines models. Scores and
rankings remain separate by target and horizon. Temporal windows are descriptive
and do not constitute statistical significance tests.
"""
from collections import defaultdict
from math import isfinite, sqrt

from research_architecture.predictive_mathematics.forecast_comparison import compare_forecasts


def _metric_summary(rows):
    errors = [float(row["actual"]) - float(row["predicted"]) for row in rows]
    n = len(errors)
    return {
        "n_forecasts": n,
        "mae": sum(abs(error) for error in errors) / n,
        "rmse": sqrt(sum(error * error for error in errors) / n),
        "mean_error": sum(errors) / n,
    }


def _gain(candidate, baseline):
    mae_gain = baseline["mae"] - candidate["mae"]
    rmse_gain = baseline["rmse"] - candidate["rmse"]
    if mae_gain > 0 and rmse_gain > 0:
        verdict = "improves_both"
    elif mae_gain < 0 and rmse_gain < 0:
        verdict = "worse_on_both"
    elif mae_gain == 0 and rmse_gain == 0:
        verdict = "tie"
    else:
        verdict = "metric_tradeoff"
    return {
        "mae_gain_vs_baseline": mae_gain,
        "rmse_gain_vs_baseline": rmse_gain,
        "relative_mae_improvement": (
            mae_gain / baseline["mae"] if baseline["mae"] > 0 else None
        ),
        "verdict": verdict,
    }


def _rank(scores):
    ordered = sorted(
        scores,
        key=lambda model: (
            scores[model]["mae"],
            scores[model]["rmse"],
            abs(scores[model]["mean_error"]),
            model,
        ),
    )
    return [
        {"rank": index + 1, "model_id": model, **scores[model]}
        for index, model in enumerate(ordered)
    ]


def _window_slices(rows, window_size, window_step, min_window_size):
    n = len(rows)
    if n < min_window_size:
        return []
    if n <= window_size:
        return [(0, n)]
    starts = list(range(0, n - window_size + 1, window_step))
    final_start = n - window_size
    if starts[-1] != final_start:
        starts.append(final_start)
    return [(start, start + window_size) for start in starts]


def diagnose_forecasts(
    records,
    *,
    baseline_model,
    evidence_class,
    window_size=12,
    window_step=6,
    min_window_size=5,
):
    """Return cell-specific rankings and rolling diagnostics.

    evidence_class is an explicit caller declaration: "synthetic" or
    "empirical". Empirical provenance is not independently verified here.
    """
    if evidence_class not in ("synthetic", "empirical"):
        raise ValueError("evidence_class must be 'synthetic' or 'empirical'")
    for name, value in (
        ("window_size", window_size),
        ("window_step", window_step),
        ("min_window_size", min_window_size),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < 2:
            raise ValueError(f"{name} must be an integer >= 2")
    if min_window_size > window_size:
        raise ValueError("min_window_size cannot exceed window_size")
    if window_step > window_size:
        raise ValueError("window_step cannot exceed window_size")

    comparison = compare_forecasts(records, baseline_model=baseline_model)
    grouped = defaultdict(lambda: defaultdict(list))
    for row in records:
        grouped[(row["target_id"], row["horizon"])][row["model_id"]].append(row)

    output_cells = []
    for comparison_cell in comparison["cells"]:
        target = comparison_cell["target_id"]
        horizon = comparison_cell["horizon"]
        model_rows = grouped[(target, horizon)]
        ordered_rows = {
            model: sorted(rows, key=lambda row: (row["valid_time"], row["origin"]))
            for model, rows in model_rows.items()
        }
        full_scores = {
            model: _metric_summary(rows) for model, rows in ordered_rows.items()
        }
        baseline_scores = full_scores[baseline_model]
        ranking = []
        for item in _rank(full_scores):
            model = item["model_id"]
            ranking.append({
                **item,
                "vs_baseline": (
                    {"verdict": "baseline"}
                    if model == baseline_model
                    else _gain(full_scores[model], baseline_scores)
                ),
            })

        windows = []
        for start, stop in _window_slices(
            ordered_rows[baseline_model], window_size, window_step, min_window_size
        ):
            window_scores = {
                model: _metric_summary(rows[start:stop])
                for model, rows in ordered_rows.items()
            }
            window_baseline = window_scores[baseline_model]
            window_ranking = []
            paired_gains = {}
            for item in _rank(window_scores):
                model = item["model_id"]
                gain = (
                    {"verdict": "baseline"}
                    if model == baseline_model
                    else _gain(window_scores[model], window_baseline)
                )
                window_ranking.append({**item, "vs_baseline": gain})
                if model != baseline_model:
                    paired_gains[model] = gain
            window_rows = ordered_rows[baseline_model][start:stop]
            windows.append({
                "start_valid_time": window_rows[0]["valid_time"],
                "end_valid_time": window_rows[-1]["valid_time"],
                "start_origin": window_rows[0]["origin"],
                "end_origin": window_rows[-1]["origin"],
                "n_common_origins": stop - start,
                "ranking": window_ranking,
                "paired_gains": paired_gains,
            })

        degradation = {}
        for model in ordered_rows:
            if model == baseline_model:
                continue
            model_windows = [window["paired_gains"][model] for window in windows]
            degradation[model] = {
                "n_windows": len(model_windows),
                "n_worse_on_mae": sum(
                    item["mae_gain_vs_baseline"] < 0 for item in model_windows
                ),
                "n_better_on_mae": sum(
                    item["mae_gain_vs_baseline"] > 0 for item in model_windows
                ),
                "n_tied_on_mae": sum(
                    item["mae_gain_vs_baseline"] == 0 for item in model_windows
                ),
                "interpretation": (
                    "insufficient_origins_for_temporal_windows"
                    if not model_windows else
                    "descriptive_window_counts_not_a_significance_test"
                ),
            }

        output_cells.append({
            "target_id": target,
            "horizon": horizon,
            "n_common_origins": comparison_cell["n_common_origins"],
            "baseline_model": baseline_model,
            "full_period_ranking": ranking,
            "temporal_windows": windows,
            "temporal_degradation_summary": degradation,
        })

    if evidence_class == "synthetic":
        interpretation = (
            "synthetic_software_stress_test_only_no_empirical_validity_claim"
        )
    else:
        interpretation = (
            "empirical_records_supplied_by_caller_provenance_and_out_of_sample_status_not_independently_verified"
        )

    return {
        "status": "model_intelligence_diagnostics",
        "evidence_class": evidence_class,
        "interpretation_guard": interpretation,
        "ranking_rule": "within_target_and_horizon_by_MAE_then_RMSE_then_absolute_mean_error",
        "temporal_rule": "chronological_sort_by_valid_time_then_origin; overlapping_rolling_windows",
        "baseline_model": baseline_model,
        "cells": output_cells,
        "limitations": [
            "No ranking or aggregate score is computed across different targets or horizons.",
            "Rankings are descriptive and do not establish statistically significant superiority.",
            "Temporal windows are overlapping diagnostics; their counts are not independent tests.",
            "Empirical provenance, predictor availability and genuine out-of-sample status must be audited upstream.",
            "No model combination or ensemble is fitted or endorsed by this module.",
        ],
    }
