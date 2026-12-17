"""Executable safeguards for fair Psychobusiness model comparisons.

This module validates comparison metadata only. It does not fit models, establish
causality, or certify measurement validity.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


_REQUIRED_SHARED = ("outcome", "population", "unit", "time_window")


def validate_comparison(
    baseline: Mapping[str, Any],
    augmented: Mapping[str, Any],
    *,
    design: str,
    purpose: str,
) -> list[str]:
    """Return blocking errors for an invalid model comparison contract.

    design: "cross_sectional" or "prospective"
    purpose: "association", "incremental_explanation", or "prediction"
    """
    errors: list[str] = []
    if design not in {"cross_sectional", "prospective"}:
        errors.append("design must be cross_sectional or prospective")
    if purpose not in {"association", "incremental_explanation", "prediction"}:
        errors.append("unsupported comparison purpose")

    for key in _REQUIRED_SHARED:
        left, right = baseline.get(key), augmented.get(key)
        if left is None or right is None:
            errors.append(f"{key} must be declared in both models")
        elif left != right:
            errors.append(f"{key} differs between baseline and augmented models")

    base_predictors = _as_names(baseline.get("predictors"), "baseline.predictors", errors)
    aug_predictors = _as_names(augmented.get("predictors"), "augmented.predictors", errors)
    if base_predictors is not None and aug_predictors is not None:
        if not set(base_predictors).issubset(set(aug_predictors)):
            errors.append("augmented model must retain all baseline predictors")
        outcome = baseline.get("outcome")
        if outcome in set(base_predictors) | set(aug_predictors):
            errors.append("outcome leakage: outcome cannot be a predictor")

    if purpose == "prediction" and design != "prospective":
        errors.append("prediction requires a prospective design declaration")
    if purpose == "incremental_explanation" and design != "cross_sectional":
        # Prospective explanatory designs are possible, but need a separate estimand
        # and protocol; this first contract intentionally does not silently accept them.
        errors.append("incremental_explanation currently requires cross_sectional design")

    if design == "cross_sectional":
        if baseline.get("causal_claim") or augmented.get("causal_claim"):
            errors.append("cross-sectional comparison cannot assert causal identification")
        if purpose == "prediction":
            errors.append("cross-sectional data cannot establish prospective prediction")

    if design == "prospective":
        for model_name, model in (("baseline", baseline), ("augmented", augmented)):
            origin = model.get("prediction_origin")
            outcome_start = model.get("outcome_window_start")
            availability = model.get("predictor_available_at")
            if origin is None or outcome_start is None:
                errors.append(f"{model_name}: prediction_origin and outcome_window_start are required")
            elif outcome_start <= origin:
                errors.append(f"{model_name}: outcome window must start after prediction origin")
            if not isinstance(availability, Mapping):
                errors.append(f"{model_name}: predictor_available_at mapping is required")
            else:
                for predictor in model.get("predictors", []):
                    available_at = availability.get(predictor)
                    if available_at is None:
                        errors.append(f"{model_name}: availability time missing for predictor {predictor}")
                    elif origin is not None and available_at > origin:
                        errors.append(f"{model_name}: temporal leakage from predictor {predictor}")

    if purpose in {"incremental_explanation", "prediction"}:
        for model_name, model in (("baseline", baseline), ("augmented", augmented)):
            if not model.get("sample_definition"):
                errors.append(f"{model_name}: sample_definition must be declared")
    if purpose == "incremental_explanation":
        if baseline.get("sample_ids") is not None or augmented.get("sample_ids") is not None:
            if baseline.get("sample_ids") != augmented.get("sample_ids"):
                errors.append("models must use identical analysis units for fit comparison")
        elif baseline.get("sample_definition") != augmented.get("sample_definition"):
            errors.append("models must declare identical sample definitions")

    if purpose == "prediction":
        for model_name, model in (("baseline", baseline), ("augmented", augmented)):
            if not model.get("evaluation_split_id"):
                errors.append(f"{model_name}: evaluation_split_id must be declared")
        if baseline.get("evaluation_split_id") != augmented.get("evaluation_split_id"):
            errors.append("models must use the same prospective evaluation split")

    return errors


def _as_names(value: Any, field: str, errors: list[str]) -> list[str] | None:
    if isinstance(value, (str, bytes)) or not isinstance(value, Sequence):
        errors.append(f"{field} must be a sequence of predictor names")
        return None
    names = list(value)
    if any(not isinstance(item, str) or not item.strip() for item in names):
        errors.append(f"{field} must contain non-empty strings only")
        return None
    if len(names) != len(set(names)):
        errors.append(f"{field} contains duplicate predictor names")
    return names
