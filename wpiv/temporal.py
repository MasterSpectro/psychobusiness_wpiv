"""Fail-closed temporal admissibility checks for forecasting features.

Standard-library only. This module checks metadata; it does not infer missing
dates, reconstruct historical vintages, or prove that a source was available.
"""
from datetime import date, datetime
from typing import Iterable, Mapping, Any


class TemporalLeakageError(ValueError):
    """Raised when a feature is not admissible at a forecast origin."""


def _as_date(value: Any, field: str) -> date:
    if value is None or value == "":
        raise TemporalLeakageError(f"missing required temporal field: {field}")
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    raw = str(value).strip()
    try:
        if len(raw) == 10:
            return date.fromisoformat(raw)
        # Accept full ISO-8601 datetimes, but never silently truncate arbitrary
        # suffixes after a valid date (which could conceal malformed metadata).
        return datetime.fromisoformat(raw.replace("Z", "+00:00")).date()
    except (TypeError, ValueError):
        raise TemporalLeakageError(f"invalid ISO date for {field}: {value!r}")


def validate_feature_as_of(
    row: Mapping[str, Any],
    forecast_origin: Any,
    *,
    availability_field: str = "availability_date",
    reference_end_field: str = "reference_period_end",
    require_reference_end: bool = True,
) -> None:
    """Raise TemporalLeakageError unless a feature was knowable at origin.

    availability_date is mandatory: a historical reference period alone does
    not establish that a value was publicly available at the forecast origin.
    """
    origin = _as_date(forecast_origin, "forecast_origin")
    available = _as_date(row.get(availability_field), availability_field)
    if available > origin:
        raise TemporalLeakageError(
            f"future information: {availability_field}={available} > origin={origin}"
        )
    reference_end = row.get(reference_end_field)
    if require_reference_end:
        reference_end = _as_date(reference_end, reference_end_field)
        if reference_end > origin:
            raise TemporalLeakageError(
                f"future reference period: {reference_end_field}={reference_end} > origin={origin}"
            )
    elif reference_end not in (None, ""):
        reference_end = _as_date(reference_end, reference_end_field)
        if reference_end > origin:
            raise TemporalLeakageError(
                f"future reference period: {reference_end_field}={reference_end} > origin={origin}"
            )


def audit_features_as_of(
    rows: Iterable[Mapping[str, Any]],
    forecast_origin: Any,
    *,
    id_field: str = "feature_id",
    availability_field: str = "availability_date",
    reference_end_field: str = "reference_period_end",
) -> dict:
    """Return a row-level admissibility report; invalid rows are never dropped silently."""
    valid, rejected = [], []
    for index, row in enumerate(rows):
        label = row.get(id_field, index)
        try:
            validate_feature_as_of(
                row,
                forecast_origin,
                availability_field=availability_field,
                reference_end_field=reference_end_field,
            )
            valid.append(label)
        except TemporalLeakageError as exc:
            rejected.append({"feature_id": label, "row_index": index, "reason": str(exc)})
    return {
        "forecast_origin": str(_as_date(forecast_origin, "forecast_origin")),
        "n_total": len(valid) + len(rejected),
        "n_admissible": len(valid),
        "n_rejected": len(rejected),
        "admissible_feature_ids": valid,
        "rejected": rejected,
        "passed": not rejected,
    }


def validate_chronological_split(train_end: Any, test_start: Any, *, embargo_days: int = 0) -> None:
    """Require a non-overlapping chronological split with an optional embargo."""
    if embargo_days < 0:
        raise ValueError("embargo_days must be non-negative")
    end = _as_date(train_end, "train_end")
    start = _as_date(test_start, "test_start")
    if (start - end).days <= embargo_days:
        raise TemporalLeakageError(
            f"temporal split violates ordering/embargo: train_end={end}, "
            f"test_start={start}, embargo_days={embargo_days}"
        )
