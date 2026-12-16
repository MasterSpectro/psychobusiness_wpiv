"""Schema and conservative design gate for Global Findex Togo 2024."""
from __future__ import annotations

from math import isfinite
from typing import Iterable, Mapping

CATEGORY_FIELDS = {
    "fin24a": {1, 2, 3, 4, 5},
    "fin24b": {1, 2, 3, 4, 5, 6},
    "fin45": {1, 2, 3, 4, 5, 6, 7, 8},
    "saved": {0, 1},
    "borrowed": {0, 1},
    "account": {0, 1},
    "dig_account": {0, 1},
    "female": {0, 1},
    "emp_in": {0, 1},
    "urbanicity": {0, 1},
    "inc_q": {1, 2, 3, 4, 5},
}
NONRESPONSE_CODES = {
    "fin24a": {4, 5},
    "fin24b": {5, 6},
    "fin45": {7, 8},
}
REQUIRED_FIELDS = {
    "wgt", "fin24a", "fin24b", "fin45", "saved", "borrowed",
    "account", "dig_account", "age", "female", "educ", "inc_q",
    "emp_in", "urbanicity",
}


def _missing(value):
    return value is None or (isinstance(value, str) and value.strip() in {"", ".", "NA", "NaN"})


def _number(value):
    if _missing(value):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if isfinite(result) else None


def validate_global_findex_togo_records(
    rows: Iterable[Mapping],
    *,
    design_based_requested: bool = False,
    psu_field: str | None = None,
    strata_field: str | None = None,
    design_source: str | None = None,
    variance_source: str | None = None,
) -> dict:
    """Validate public Global Findex fields; never invent PSU/strata.

    wpid_random is a respondent identifier and is never accepted as a PSU.
    """
    records = list(rows)
    columns = set().union(*(set(row.keys()) for row in records)) if records else set()
    missing_columns = sorted(REQUIRED_FIELDS - columns)
    invalid_values = {}
    missing_values = {}
    nonresponse_counts = {}

    for field, allowed in CATEGORY_FIELDS.items():
        invalid = missing = nonresponse = 0
        for row in records:
            value = row.get(field)
            if _missing(value):
                missing += 1
                continue
            number = _number(value)
            if number is None or not number.is_integer() or int(number) not in allowed:
                invalid += 1
            elif int(number) in NONRESPONSE_CODES.get(field, set()):
                nonresponse += 1
        invalid_values[field] = invalid
        missing_values[field] = missing
        nonresponse_counts[field] = nonresponse

    invalid_weight = missing_weight = 0
    for row in records:
        value = row.get("wgt")
        if _missing(value):
            missing_weight += 1
            continue
        number = _number(value)
        if number is None or number <= 0:
            invalid_weight += 1

    invalid_age = missing_age = 0
    for row in records:
        value = row.get("age")
        if _missing(value):
            missing_age += 1
            continue
        number = _number(value)
        if number is None or number < 15:
            invalid_age += 1

    structural_blockers = []
    if missing_columns:
        structural_blockers.append("missing_required_columns")
    if missing_weight:
        structural_blockers.append("missing_final_weight")
    if invalid_weight:
        structural_blockers.append("invalid_final_weight")
    if invalid_age:
        structural_blockers.append("invalid_age_below_target_population")
    if not records:
        structural_blockers.append("empty_dataset")

    quality_flags = [
        f"invalid_category_values:{field}:{count}"
        for field, count in invalid_values.items() if count
    ]
    if invalid_age or missing_age:
        quality_flags.append(f"age_quality:invalid={invalid_age}:missing={missing_age}")
    for field, count in missing_values.items():
        if count:
            quality_flags.append(f"missing_responses:{field}:{count}")

    design_fields_present = bool(
        psu_field
        and strata_field
        and design_source
        and variance_source
        and psu_field != "wpid_random"
        and all(
            psu_field in row and not _missing(row.get(psu_field))
            and strata_field in row and not _missing(row.get(strata_field))
            for row in records
        )
    )
    if design_based_requested and not design_fields_present:
        design_status = "blocked_missing_verified_psu_strata_or_variance_metadata"
    elif design_based_requested:
        design_status = "documentation_attested_design_fields_present_review_required"
    else:
        design_status = "not_requested"

    if structural_blockers:
        status = "blocked_schema_or_weight_failure"
    elif quality_flags:
        status = "data_quality_review_required"
    else:
        status = "exploratory_weighted_analysis_candidate"

    return {
        "dataset": "TGO_GLOBAL_FINDEX_2024",
        "status": status,
        "design_based_status": design_status,
        "row_count": len(records),
        "expected_catalogue_sample_size": 1000,
        "missing_required_columns": missing_columns,
        "invalid_category_counts": invalid_values,
        "missing_category_counts": missing_values,
        "nonresponse_category_counts": nonresponse_counts,
        "invalid_weight_count": invalid_weight,
        "missing_weight_count": missing_weight,
        "invalid_age_count": invalid_age,
        "missing_age_count": missing_age,
        "structural_blockers": structural_blockers,
        "data_quality_flags": quality_flags,
        "design_based_requirements": {
            "final_weight_field": "wgt",
            "psu_field_supplied": bool(psu_field),
            "strata_field_supplied": bool(strata_field),
            "design_source_supplied": bool(design_source),
            "variance_source_supplied": bool(variance_source),
            "wpid_random_is_psu": False,
        },
        "privacy": {
            "microdata_written": False,
            "respondent_identifiers_in_report": False,
        },
    }
