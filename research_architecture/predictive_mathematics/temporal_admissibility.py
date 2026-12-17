"""Fail-closed temporal admissibility checks for forecast experiments.

This module audits metadata only. It does not fit models, infer missing dates,
reconstruct historical data vintages, or establish predictive validity.
"""
from calendar import monthrange
from datetime import date


def _parse_iso_date(value, field_name):
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field_name} must be a non-empty ISO date string")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} must use YYYY-MM-DD") from exc
    if parsed.isoformat() != value:
        raise ValueError(f"{field_name} must use canonical YYYY-MM-DD")
    return parsed


def add_months(value, months):
    """Add calendar months, clipping the day to the destination month end."""
    value = _parse_iso_date(value, "date") if isinstance(value, str) else value
    if not isinstance(value, date):
        raise ValueError("date must be a date or ISO date string")
    if isinstance(months, bool) or not isinstance(months, int) or months < 1:
        raise ValueError("months must be a positive integer")
    month_index = value.month - 1 + months
    year = value.year + month_index // 12
    month = month_index % 12 + 1
    day = min(value.day, monthrange(year, month)[1])
    return date(year, month, day)


def audit_forecast_case(
    *,
    origin_date,
    horizon_months,
    features,
    target_period_start,
    target_period_end,
    target_feature_id=None,
):
    """Check whether declared feature records are admissible at a forecast origin.

    Each feature must provide: feature_id, source_id, source_version,
    reference_period_end, availability_date and date_quality. An optional
    vintage_date is checked when supplied. For interval-dated observations,
    reference_period_end must be the conservative upper bound.
    """
    origin = _parse_iso_date(origin_date, "origin_date")
    target_start = _parse_iso_date(target_period_start, "target_period_start")
    target_end = _parse_iso_date(target_period_end, "target_period_end")
    if isinstance(horizon_months, bool) or not isinstance(horizon_months, int) or horizon_months < 1:
        raise ValueError("horizon_months must be a positive integer")
    if target_end < target_start:
        raise ValueError("target_period_end cannot precede target_period_start")
    if not isinstance(features, (list, tuple)):
        raise ValueError("features must be a list or tuple")

    horizon_end = add_months(origin, horizon_months)
    errors = []
    if target_start <= origin:
        errors.append("target_period_must_start_strictly_after_origin")
    if target_end > horizon_end:
        errors.append("target_period_exceeds_declared_horizon")

    seen = set()
    feature_checks = []
    required = (
        "feature_id", "source_id", "source_version",
        "reference_period_end", "availability_date", "date_quality",
    )
    for index, feature in enumerate(features):
        if not isinstance(feature, dict):
            errors.append(f"feature_{index}:feature_metadata_must_be_an_object")
            continue
        missing = [name for name in required if not feature.get(name)]
        if missing:
            errors.append(f"feature_{index}:missing_required_metadata:{','.join(missing)}")
            continue

        feature_id = str(feature["feature_id"])
        local_errors = []
        if feature_id in seen:
            local_errors.append("duplicate_feature_id")
        seen.add(feature_id)
        if target_feature_id is not None and feature_id == target_feature_id:
            local_errors.append("target_feature_cannot_be_a_predictor")
        if feature["date_quality"] not in {"exact", "source_reported_interval"}:
            local_errors.append("date_quality_not_sufficient_for_real_time_admissibility")

        try:
            reference_end = _parse_iso_date(
                feature["reference_period_end"], f"{feature_id}.reference_period_end"
            )
            if reference_end > origin:
                local_errors.append("reference_period_ends_after_forecast_origin")
        except ValueError:
            local_errors.append("reference_period_end_invalid_or_unknown")

        try:
            available = _parse_iso_date(
                feature["availability_date"], f"{feature_id}.availability_date"
            )
            if available > origin:
                local_errors.append("feature_not_yet_available_at_forecast_origin")
        except ValueError:
            local_errors.append("availability_date_invalid_or_unknown")

        if feature.get("vintage_date") not in (None, ""):
            try:
                vintage = _parse_iso_date(
                    feature["vintage_date"], f"{feature_id}.vintage_date"
                )
                if vintage > origin:
                    local_errors.append("data_vintage_postdates_forecast_origin")
            except ValueError:
                local_errors.append("vintage_date_invalid")

        for error in local_errors:
            errors.append(f"{feature_id}:{error}")
        feature_checks.append({
            "feature_id": feature_id,
            "status": "admissible" if not local_errors else "rejected",
            "errors": local_errors,
        })

    return {
        "status": "admissible" if not errors else "rejected",
        "origin_date": origin.isoformat(),
        "horizon_months": horizon_months,
        "horizon_end_date": horizon_end.isoformat(),
        "target_period_start": target_start.isoformat(),
        "target_period_end": target_end.isoformat(),
        "feature_count": len(features),
        "feature_checks": feature_checks,
        "errors": errors,
        "scope": "metadata_admissibility_only_not_a_model_or_validation_result",
    }
