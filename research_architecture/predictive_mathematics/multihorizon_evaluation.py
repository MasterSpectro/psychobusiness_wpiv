"""Fail-closed audit for fair multi-horizon model comparisons.

This module audits declared forecast cases and model outputs. It does not fit
models, authenticate source vintages, compute confidence intervals, or prove
real-world predictive validity. All model comparisons must use the same
forecast cases within each horizon.
"""
from datetime import date
from math import isfinite

try:
    from .temporal_admissibility import audit_forecast_case
except ImportError:
    from temporal_admissibility import audit_forecast_case

SUPPORTED_HORIZONS = (12, 24, 36, 60)
DEFAULT_MODEL_ORDER = ("B0", "B1", "P1", "P2", "P3")
DEPENDENCE_METHODS = {"cluster_by_origin", "hac", "block_bootstrap"}


def _iso(value, name):
    if not isinstance(value, str):
        raise ValueError(f"{name} must be an ISO date")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{name} must be an ISO date") from exc
    if parsed.isoformat() != value:
        raise ValueError(f"{name} must use YYYY-MM-DD")
    return parsed


def _finite_number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} must be a finite number")


def _intervals_overlap(left, right):
    return max(left[0], right[0]) <= min(left[1], right[1])


def audit_multihorizon_comparison(
    *, cases, model_runs, horizons=SUPPORTED_HORIZONS,
    required_models=DEFAULT_MODEL_ORDER, dependence_method="none",
):
    """Audit common samples, temporal admissibility and dependence declarations.

    A case has case_id, origin_date, horizon_months, target_period_start,
    target_period_end, target_feature_id and feature_metadata. Each model run
    maps a model name to records with case_id, feature_ids, prediction, actual.

    The feature_metadata list must describe the union of features considered
    by the candidate models at that origin. A model's feature_ids must be a
    subset of those audited records. Actual target values must match exactly
    across all model runs for a case.
    """
    if not isinstance(cases, (list, tuple)) or not cases:
        raise ValueError("cases must be a non-empty list or tuple")
    if not isinstance(model_runs, dict) or not model_runs:
        raise ValueError("model_runs must be a non-empty mapping")
    if not isinstance(horizons, (list, tuple)) or not horizons:
        raise ValueError("horizons must be a non-empty sequence")
    if len(set(horizons)) != len(horizons) or any(
        isinstance(h, bool) or not isinstance(h, int) or h not in SUPPORTED_HORIZONS
        for h in horizons
    ):
        raise ValueError(f"horizons must be unique members of {SUPPORTED_HORIZONS}")
    required_models = tuple(required_models)
    if len(set(required_models)) != len(required_models) or set(model_runs) != set(required_models):
        raise ValueError("model_runs must contain exactly the declared required_models")
    if dependence_method not in {"none"} | DEPENDENCE_METHODS:
        raise ValueError("unsupported dependence_method")

    case_by_id = {}
    case_errors = []
    by_horizon = {h: [] for h in horizons}
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("each case must be an object")
        required = (
            "case_id", "origin_date", "horizon_months", "target_period_start",
            "target_period_end", "target_feature_id", "feature_metadata",
        )
        missing = [key for key in required if key not in case]
        if missing:
            raise ValueError(f"case missing fields: {','.join(missing)}")
        case_id = str(case["case_id"])
        if not case_id or case_id in case_by_id:
            raise ValueError("case_id values must be non-empty and unique")
        horizon = case["horizon_months"]
        if horizon not in by_horizon:
            raise ValueError(f"case {case_id} uses an undeclared horizon")
        origin = _iso(case["origin_date"], "origin_date")
        start = _iso(case["target_period_start"], "target_period_start")
        end = _iso(case["target_period_end"], "target_period_end")
        audit = audit_forecast_case(
            origin_date=case["origin_date"],
            horizon_months=horizon,
            features=case["feature_metadata"],
            target_period_start=case["target_period_start"],
            target_period_end=case["target_period_end"],
            target_feature_id=case["target_feature_id"],
        )
        if audit["status"] != "admissible":
            case_errors.append({"case_id": case_id, "errors": audit["errors"]})
        record = {
            "case_id": case_id, "origin_date": origin.isoformat(),
            "horizon_months": horizon, "target_start": start,
            "target_end": end, "audit": audit,
            "feature_ids": {str(f.get("feature_id")) for f in case["feature_metadata"]
                            if isinstance(f, dict) and f.get("feature_id")},
        }
        case_by_id[case_id] = record
        by_horizon[horizon].append(record)

    run_by_model = {}
    run_errors = []
    for model in required_models:
        records = model_runs[model]
        if not isinstance(records, (list, tuple)):
            raise ValueError(f"model run {model} must be a list")
        indexed = {}
        for item in records:
            if not isinstance(item, dict) or "case_id" not in item:
                run_errors.append(f"{model}:invalid_forecast_record")
                continue
            case_id = str(item["case_id"])
            if case_id in indexed:
                run_errors.append(f"{model}:{case_id}:duplicate_case")
                continue
            if case_id not in case_by_id:
                run_errors.append(f"{model}:{case_id}:unknown_case")
                continue
            if not isinstance(item.get("feature_ids"), (list, tuple)):
                run_errors.append(f"{model}:{case_id}:feature_ids_missing")
                continue
            selected = {str(x) for x in item["feature_ids"]}
            if not selected <= case_by_id[case_id]["feature_ids"]:
                run_errors.append(f"{model}:{case_id}:unaudited_feature_selected")
            try:
                _finite_number(item.get("prediction"), "prediction")
                _finite_number(item.get("actual"), "actual")
            except ValueError as exc:
                run_errors.append(f"{model}:{case_id}:{exc}")
                continue
            indexed[case_id] = {
                "prediction": float(item["prediction"]),
                "actual": float(item["actual"]),
                "feature_ids": selected,
            }
        run_by_model[model] = indexed

    common_sample_counts = {}
    sample_mismatches = []
    actual_mismatches = []
    for horizon, horizon_cases in by_horizon.items():
        ids = {item["case_id"] for item in horizon_cases}
        common_ids = set.intersection(
            *(set(run_by_model.get(model, {})) for model in required_models)
        ) if required_models else set()
        expected = {item["case_id"] for item in horizon_cases}
        # Model runs contain cases for every requested horizon. Compare each
        # horizon only with its own expected IDs; comparing the global ID set
        # to one horizon incorrectly rejects every genuinely multi-horizon run.
        common_horizon_ids = common_ids & expected
        common_sample_counts[str(horizon)] = len(common_horizon_ids)
        if common_horizon_ids != expected:
            sample_mismatches.append({
                "horizon_months": horizon,
                "missing_or_extra_by_model": {
                    model: sorted(
                        expected.symmetric_difference(
                            set(run_by_model[model]) & expected
                        )
                    )
                    for model in required_models
                },
            })
        for case_id in common_horizon_ids:
            actual_values = {run_by_model[model][case_id]["actual"] for model in required_models}
            if len(actual_values) != 1:
                actual_mismatches.append({"case_id": case_id, "models": sorted(required_models)})

    overlaps = []
    for horizon, items in by_horizon.items():
        ordered = sorted(items, key=lambda x: (x["target_start"], x["target_end"]))
        for i, left in enumerate(ordered):
            for right in ordered[i + 1:]:
                if right["target_start"] > left["target_end"]:
                    break
                if _intervals_overlap(
                    (left["target_start"], left["target_end"]),
                    (right["target_start"], right["target_end"]),
                ):
                    overlaps.append({
                        "horizon_months": horizon,
                        "case_a": left["case_id"], "case_b": right["case_id"],
                    })

    errors = []
    if case_errors:
        errors.append("one_or_more_cases_fail_temporal_admissibility")
    if run_errors:
        errors.append("one_or_more_model_runs_are_invalid")
    if sample_mismatches:
        errors.append("models_do_not_share_identical_cases_within_each_horizon")
    if actual_mismatches:
        errors.append("observed_targets_differ_across_models")
    if overlaps and dependence_method == "none":
        errors.append("overlapping_target_windows_require_dependence_aware_inference")

    return {
        "status": "admissible_for_descriptive_comparison" if not errors else "rejected",
        "horizons_months": list(horizons),
        "models": list(required_models),
        "case_count": len(case_by_id),
        "common_sample_counts_by_horizon": common_sample_counts,
        "temporal_case_errors": case_errors,
        "model_run_errors": run_errors,
        "sample_mismatches": sample_mismatches,
        "actual_target_mismatches": actual_mismatches,
        "overlapping_target_pairs": overlaps,
        "dependence_method": dependence_method,
        "inferential_scope": (
            "dependence_method_declared_but_not_computed"
            if overlaps and dependence_method in DEPENDENCE_METHODS
            else "descriptive_only_no_inferential_claim"
        ),
        "errors": errors,
        "scope": "comparison_contract_audit_only_not_model_fitting_or_predictive_validation",
    }
