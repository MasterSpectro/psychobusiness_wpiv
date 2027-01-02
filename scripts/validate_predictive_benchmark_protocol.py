#!/usr/bin/env python3
"""Validate the preregistered comparative predictive benchmark contract.

Specification validator only. It never loads data, fits models or authorizes
empirical execution from this metadata-only scaffold.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

REQUIRED_MODEL_IDS = {
    "PPM_V2", "NAIVE_LAST", "NAIVE_EXPANDING_MEAN", "DRIFT",
    "SEASONAL_NAIVE", "ARIMA", "ETS", "ECONOMETRIC_ARIMAX",
}
REQUIRED_METRICS = {
    "MAE", "RMSE", "MASE", "MEAN_ERROR", "WIS", "COVERAGE_80",
    "COVERAGE_95", "MEAN_INTERVAL_WIDTH_80", "MEAN_INTERVAL_WIDTH_95",
}
REQUIRED_GATES = {
    "historical_vintage_authenticated",
    "outcome_vintage_and_release_history_authenticated",
    "target_definition_and_alignment_verified",
    "predictor_availability_at_forecast_origin_verified",
    "construct_indicator_stability_approved",
    "temporal_comparability_approved",
    "analysis_freeze_and_preregistration_signed",
}
IMPLEMENTATION_STATES = {
    "prototype_exists_not_locked_for_target",
    "implemented_in_prior_branch_not_integrated",
    "planned_not_implemented",
    "locked_and_integrated",
}


def validate_benchmark(spec: dict) -> list[str]:
    errors: list[str] = []
    if spec.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    if spec.get("execution_status") != "blocked_pending_data_and_measurement_gates":
        errors.append("execution_status must remain blocked_pending_data_and_measurement_gates")
    if spec.get("empirical_execution_authorized") is not False:
        errors.append("empirical_execution_authorized must be false until every gate is independently approved")

    gates = spec.get("authorization_gates")
    if not isinstance(gates, dict):
        errors.append("authorization_gates must be an object")
        gates = {}
    missing_gates = REQUIRED_GATES - set(gates)
    if missing_gates:
        errors.append("missing authorization gates: " + ", ".join(sorted(missing_gates)))
    for key, value in gates.items():
        if value is not False:
            errors.append(f"authorization gate {key} must remain false in this preregistration scaffold")

    split = spec.get("validation_design", {})
    if split.get("ordering") != "strict_chronological":
        errors.append("validation ordering must be strict_chronological")
    if split.get("random_split_allowed") is not False:
        errors.append("random splits must be explicitly prohibited")
    if split.get("final_test_set_used_for_tuning") is not False:
        errors.append("final test set must be explicitly prohibited for tuning")
    if split.get("feature_cutoff") != "information_available_at_forecast_origin_only":
        errors.append("feature cutoff must enforce real-time information availability")
    if split.get("final_holdout_definition") != "last_contiguous_20_percent_of_eligible_forecast_origins":
        errors.append("final holdout must be a contiguous chronological tail")
    if split.get("minimum_training_window") != "pending_authenticated_inventory":
        errors.append("minimum training window must remain pending until authenticated coverage is inventoried")

    models = spec.get("models")
    if not isinstance(models, list):
        errors.append("models must be a list")
        models = []
    model_ids = [m.get("id") for m in models if isinstance(m, dict)]
    if len(model_ids) != len(set(model_ids)):
        errors.append("model ids must be unique")
    absent = REQUIRED_MODEL_IDS - set(model_ids)
    if absent:
        errors.append("missing comparator models: " + ", ".join(sorted(absent)))
    for m in models:
        if not isinstance(m, dict):
            errors.append("each model entry must be an object")
            continue
        mid = m.get("id")
        if m.get("tuning_data") != "training_window_only":
            errors.append(f"{mid}: tuning must use training window only")
        if m.get("forecast_origin_rule") != "no_information_after_origin":
            errors.append(f"{mid}: forecast origin rule must prohibit future information")
        if m.get("implementation_status") not in IMPLEMENTATION_STATES:
            errors.append(f"{mid}: implementation_status is invalid")
        ref = m.get("locked_specification_reference")
        if m.get("implementation_status") == "locked_and_integrated":
            if not isinstance(ref, str) or not ref.strip():
                errors.append(f"{mid}: locked implementation requires a concrete specification reference")
        elif ref not in (None, ""):
            errors.append(f"{mid}: unlocked implementation cannot claim a locked specification reference")

    ppm = next((m for m in models if isinstance(m, dict) and m.get("id") == "PPM_V2"), None)
    if ppm and ppm.get("implementation_status") != "locked_and_integrated":
        if spec.get("empirical_execution_authorized") is not False:
            errors.append("PPM V2 must be locked and integrated before empirical execution")

    metrics = spec.get("evaluation", {}).get("metrics", [])
    metric_ids = {m.get("id") for m in metrics if isinstance(m, dict)}
    if REQUIRED_METRICS - metric_ids:
        errors.append("missing metrics: " + ", ".join(sorted(REQUIRED_METRICS - metric_ids)))
    if spec.get("evaluation", {}).get("common_forecast_origins_required") is not True:
        errors.append("all models must be evaluated on common forecast origins")
    if spec.get("evaluation", {}).get("intervals_required") is not True:
        errors.append("prediction intervals and calibration must be required")
    infer = spec.get("evaluation", {}).get("inferential_feasibility", {})
    if infer.get("minimum_paired_origins_for_inference") != "pending_power_and_horizon_dependence_audit":
        errors.append("minimum paired origins must remain pending a horizon-dependence/power audit")
    if infer.get("diebold_mariano_hac_minimum_lags") != "horizon_minus_one":
        errors.append("overlapping h-step DM comparisons must require at least h-1 HAC lags")
    if infer.get("block_bootstrap_minimum_blocks") != "to_be_set_on_development_data_before_final_holdout":
        errors.append("bootstrap block count must be fixed on development data before final holdout")

    decision = spec.get("decision_rule", {})
    if decision.get("primary_comparison") != "PPM_V2_vs_best_baseline_selected_on_development_only":
        errors.append("primary comparison must be against strongest development-selected baseline")
    if decision.get("paired_loss_uncertainty") != "moving_block_bootstrap_on_forecast_origins":
        errors.append("paired forecast-loss uncertainty must use a block bootstrap")
    if decision.get("claim_requires_positive_lower_95pct_gain_bound") is not True:
        errors.append("incremental predictive claim requires positive lower 95% gain bound")
    if decision.get("practical_gain_threshold") != "to_be_preregistered_before_final_holdout":
        errors.append("practical gain threshold must be fixed before final holdout")
    if decision.get("causal_interpretation_allowed") is not False:
        errors.append("predictive comparison must not authorize causal interpretation")
    if spec.get("outcome_tracks_separate") is not True:
        errors.append("HICP and behavioral outcomes must remain separate tracks")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.file.read_text(encoding="utf-8"))
    errors = validate_benchmark(payload)
    if errors:
        print("\\n".join(f"ERROR: {e}" for e in errors))
        return 1
    print("Comparative predictive benchmark contract valid; empirical execution remains blocked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
