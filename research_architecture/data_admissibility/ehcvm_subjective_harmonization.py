"""Harmonize the six subjective poverty questions across EHCVM Togo editions."""
from __future__ import annotations

from math import isfinite

EDITION_FIELDS = {
    "2018-2019": {
        "country_poverty": "s20q01",
        "income_living_standard": "s20q02",
        "relative_to_neighbors": "s20q03",
        "relative_to_capital": "s20q04",
        "self_rank": "s20q05",
        "minimum_decent_income": "s20q06",
    },
    "2021-2022": {
        "country_poverty": "s20aq01",
        "income_living_standard": "s20aq02",
        "relative_to_neighbors": "s20aq03",
        "relative_to_capital": "s20aq04",
        "self_rank": "s20aq05",
        "minimum_decent_income": "s20aq06",
    },
}

LABELS = {
    "country_poverty": {
        1: "yes",
        2: "no",
        3: "unknown",
    },
    "income_living_standard": {
        1: "well",
        2: "fairly_well",
        3: "moderately",
        4: "with_difficulty",
        5: "unknown",
    },
    "relative_to_neighbors": {
        1: "much_better",
        2: "somewhat_better",
        3: "same",
        4: "worse",
        5: "unknown",
    },
    "relative_to_capital": {
        1: "much_better",
        2: "somewhat_better",
        3: "same",
        4: "worse",
        5: "unknown",
        6: "not_applicable",
    },
    "self_rank": {
        1: "rich",
        2: "middle",
        3: "poor",
        4: "very_poor",
        5: "unknown",
    },
}


def _is_missing(value):
    return value is None or (isinstance(value, str) and value.strip() in {"", ".", "NA", "NaN"})


def _parse_code(value, field_name):
    if _is_missing(value):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be an integer category code") from exc
    if not isfinite(number) or not number.is_integer():
        raise ValueError(f"{field_name} must be an integer category code")
    return int(number)


def _parse_amount(value, field_name):
    if _is_missing(value):
        return None
    try:
        amount = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a finite positive amount") from exc
    if not isfinite(amount) or amount <= 0:
        raise ValueError(f"{field_name} must be a finite positive amount")
    return amount


def harmonize_subjective_poverty_record(record, edition):
    """Map one row to canonical labels without assuming amount comparability.

    Household identifiers are deliberately not copied to the output. The
    caller must retain/join them in a protected in-memory frame if required.
    """
    if edition not in EDITION_FIELDS:
        raise ValueError("edition must be '2018-2019' or '2021-2022'")
    fields = EDITION_FIELDS[edition]
    result = {"edition": edition, "source_fields": dict(fields)}
    for canonical, source in fields.items():
        value = record.get(source)
        if canonical == "minimum_decent_income":
            amount = _parse_amount(value, source)
            result[canonical] = {
                "raw_value": amount,
                "unit_status": "requires_source_verification",
                "crosswave_comparable": False,
            }
            continue
        code = _parse_code(value, source)
        if code is not None and code not in LABELS[canonical]:
            raise ValueError(f"{source} has an undocumented category code: {code}")
        result[canonical] = {
            "raw_code": code,
            "category": LABELS[canonical].get(code) if code is not None else None,
        }
    result["comparability"] = {
        "ordinal_core": "candidate_harmonization_after_questionnaire_review",
        "minimum_decent_income": "not_comparable_without_unit_price_and_outlier_audit",
        "non_core_section_items": "excluded_from_crosswave_core",
    }
    return result
