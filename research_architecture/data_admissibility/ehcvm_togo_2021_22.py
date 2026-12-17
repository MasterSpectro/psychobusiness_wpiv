"""Schema and design-admissibility checks for household-level EHCVM Togo 2021-22.

This module validates caller-supplied in-memory records only. It never reads,
downloads, writes, or exports microdata. Reports contain aggregate diagnostics
and field names, never household or respondent identifiers.
"""
from __future__ import annotations

from math import isfinite
from typing import Iterable, Mapping

ID_FIELDS = ("grappe", "menage")
SUBJECTIVE_CODES = {
    "s20aq01": {1, 2, 3},
    "s20aq02": {1, 2, 3, 4, 5},
    "s20aq03": {1, 2, 3, 4, 5},
    "s20aq04": {1, 2, 3, 4, 5, 6},
    "s20aq05": {1, 2, 3, 4, 5},
}
NONNEGATIVE_WELFARE_FIELDS = ("pcexp", "dtot")
POSITIVE_WELFARE_FIELDS = ("zref",)
WEIGHT_FIELDS = ("poids",)


def _missing(value) -> bool:
    return value is None or (isinstance(value, str) and value.strip() in {"", ".", "NA", "NaN"})


def _finite_number(value):
    if _missing(value):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if isfinite(number) else None


def _row_key(row: Mapping):
    if any(_missing(row.get(field)) for field in ID_FIELDS):
        return None
    return tuple(str(row[field]).strip() for field in ID_FIELDS)


def _table_diagnostics(rows: Iterable[Mapping]):
    materialized = list(rows)
    keys = []
    missing_key_rows = 0
    for row in materialized:
        key = _row_key(row)
        if key is None:
            missing_key_rows += 1
        else:
            keys.append(key)
    unique = set(keys)
    return {
        "row_count": len(materialized),
        "unique_key_count": len(unique),
        "duplicate_key_rows": len(keys) - len(unique),
        "missing_key_rows": missing_key_rows,
        "keys": unique,
        "rows": materialized,
    }


def validate_ehcvm_tables(
    *,
    subjective_rows: Iterable[Mapping],
    welfare_rows: Iterable[Mapping],
    weight_rows: Iterable[Mapping],
    design_based_requested: bool = False,
    official_strata_field: str | None = None,
    official_strata_source: str | None = None,
    variance_metadata_source: str | None = None,
) -> dict:
    """Validate EHCVM table structure and conservatively gate survey inference.

    The caller must supply the exact field and documentary sources for any
    official stratum and variance metadata. Region x residence is never inferred
    or synthesized as a household stratum by this function.
    """
    tables = {
        "subjective": _table_diagnostics(subjective_rows),
        "welfare": _table_diagnostics(welfare_rows),
        "weights": _table_diagnostics(weight_rows),
    }
    required_fields = {
        "subjective": set(ID_FIELDS) | set(SUBJECTIVE_CODES) | {"s20aq06"},
        "welfare": set(ID_FIELDS) | set(NONNEGATIVE_WELFARE_FIELDS) | set(POSITIVE_WELFARE_FIELDS),
        "weights": set(ID_FIELDS),
    }
    missing_columns = {}
    for name, table in tables.items():
        columns = set().union(*(set(row.keys()) for row in table["rows"])) if table["rows"] else set()
        missing_columns[name] = sorted(required_fields[name] - columns)
        # The official household-weight field is `poids`. `hhweight` is
        # checked only as a consistency alias when both fields are supplied.
        if name == "weights" and "poids" not in columns:
            missing_columns[name].append("one_of:poids")

    duplicate_or_missing_keys = any(
        table["duplicate_key_rows"] or table["missing_key_rows"]
        for table in tables.values()
    )
    key_sets = [tables[name]["keys"] for name in ("subjective", "welfare", "weights")]
    matched = set.intersection(*key_sets) if key_sets else set()
    union = set.union(*key_sets) if key_sets else set()
    unmatched_by_table = {
        name: len(table["keys"] - matched) for name, table in tables.items()
    }

    invalid_values = {}
    missing_values = {}
    for name, table in tables.items():
        fields = {}
        missing = {}
        field_rules = {}
        if name == "subjective":
            field_rules.update({field: ("category", allowed) for field, allowed in SUBJECTIVE_CODES.items()})
            field_rules["s20aq06"] = ("positive", None)
        elif name == "welfare":
            field_rules.update({field: ("nonnegative", None) for field in NONNEGATIVE_WELFARE_FIELDS})
            field_rules.update({field: ("positive", None) for field in POSITIVE_WELFARE_FIELDS})
            if any("hhweight" in row for row in table["rows"]):
                field_rules["hhweight"] = ("positive", None)
        elif name == "weights":
            for weight_field in ("poids", "hhweight"):
                if any(weight_field in row for row in table["rows"]):
                    field_rules[weight_field] = ("positive", None)
        for field, (rule, allowed) in field_rules.items():
            invalid_count = missing_count = 0
            for row in table["rows"]:
                value = row.get(field)
                if _missing(value):
                    missing_count += 1
                    continue
                number = _finite_number(value)
                valid = number is not None
                if valid and rule == "category":
                    valid = number.is_integer() and int(number) in allowed
                elif valid and rule == "positive":
                    valid = number > 0
                elif valid and rule == "nonnegative":
                    valid = number >= 0
                if not valid:
                    invalid_count += 1
            fields[field] = invalid_count
            missing[field] = missing_count
        invalid_values[name] = fields
        missing_values[name] = missing

    # Detect disagreement between the official `poids` field and the
    # secondary `hhweight` alias without allowing the alias to replace it.
    weight_alias_conflict_count = 0
    for row in tables["weights"]["rows"]:
        if "poids" not in row or "hhweight" not in row:
            continue
        official = _finite_number(row.get("poids"))
        alias = _finite_number(row.get("hhweight"))
        if official is None or alias is None:
            continue
        if abs(official - alias) > 1e-12 * max(1.0, abs(official), abs(alias)):
            weight_alias_conflict_count += 1

    structural_blockers = []
    for name, missing in missing_columns.items():
        if missing:
            structural_blockers.append(f"missing_required_columns:{name}")
    if duplicate_or_missing_keys:
        structural_blockers.append("duplicate_or_missing_household_keys")
    if weight_alias_conflict_count:
        structural_blockers.append("conflicting_weight_alias_values")
    if not matched:
        structural_blockers.append("no_common_household_keys")
    if any(unmatched_by_table.values()):
        structural_blockers.append("unmatched_household_keys")
    if any(
        count
        for table in invalid_values.values()
        for field, count in table.items()
        if field in WEIGHT_FIELDS
    ):
        structural_blockers.append("invalid_weight_values")
    available_weight_fields = [
        field for field in WEIGHT_FIELDS
        if any(field in row for row in tables["weights"]["rows"])
    ]
    selected_weight_field = "poids" if "poids" in available_weight_fields else None
    if selected_weight_field and missing_values["weights"].get(selected_weight_field, 0):
        structural_blockers.append("missing_weight_values")
    data_quality_flags = [
        f"invalid_values:{table}:{field}:{count}"
        for table, fields in invalid_values.items()
        for field, count in fields.items()
        if count
    ]
    design_fields_present = bool(
        official_strata_field
        and official_strata_source
        and variance_metadata_source
        and all(
            official_strata_field in row
            and not _missing(row.get(official_strata_field))
            for row in tables["weights"]["rows"]
        )
    )
    if design_based_requested and not design_fields_present:
        design_status = "blocked_missing_verified_strata_or_variance_metadata"
    elif design_based_requested:
        design_status = "documentation_attested_design_fields_present_review_required"
    else:
        design_status = "not_requested"

    if structural_blockers:
        status = "blocked_schema_or_join_failure"
    elif data_quality_flags:
        status = "schema_present_data_quality_review_required"
    else:
        status = "exploratory_weighted_analysis_candidate"

    return {
        "dataset": "TGO_EHCVM_2021_2022",
        "status": status,
        "design_based_status": design_status,
        "tables": {
            name: {
                "row_count": table["row_count"],
                "unique_key_count": table["unique_key_count"],
                "duplicate_key_rows": table["duplicate_key_rows"],
                "missing_key_rows": table["missing_key_rows"],
            }
            for name, table in tables.items()
        },
        "missing_required_columns": missing_columns,
        "common_household_key_count": len(matched),
        "union_household_key_count": len(union),
        "unmatched_key_counts": unmatched_by_table,
        "invalid_value_counts": invalid_values,
        "missing_value_counts": missing_values,
        "weight_alias_conflict_count": weight_alias_conflict_count,
        "structural_blockers": structural_blockers,
        "data_quality_flags": data_quality_flags,
        "design_based_requirements": {
            "psu_field": "grappe",
            "weight_field": selected_weight_field,
            "official_strata_field_supplied": bool(official_strata_field),
            "official_strata_source_supplied": bool(official_strata_source),
            "variance_metadata_source_supplied": bool(variance_metadata_source),
            "region_by_residence_strata_inferred": False,
            "weight_fields_available": available_weight_fields,
            "weight_field_used_for_contract": selected_weight_field,
        },
        "privacy": {
            "microdata_written": False,
            "household_identifiers_in_report": False,
        },
    }
