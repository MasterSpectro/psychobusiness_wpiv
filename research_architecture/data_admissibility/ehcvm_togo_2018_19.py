"""EHCVM Togo 2018-19 schema contract with separate household/cluster weights."""
from __future__ import annotations

from math import isfinite
from typing import Iterable, Mapping

HOUSEHOLD_KEY = ("grappe", "menage", "vague")
SUBJECTIVE_CODES = {
    "s20q01": {1, 2, 3},
    "s20q02": {1, 2, 3, 4, 5},
    "s20q03": {1, 2, 3, 4, 5},
    "s20q04": {1, 2, 3, 4, 5, 6},
    "s20q05": {1, 2, 3, 4, 5},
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


def _diagnostics(rows: Iterable[Mapping], key_fields):
    materialized = list(rows)
    keys = []
    missing = 0
    for row in materialized:
        if any(_missing(row.get(field)) for field in key_fields):
            missing += 1
        else:
            keys.append(tuple(str(row[field]).strip() for field in key_fields))
    unique = set(keys)
    return {
        "rows": materialized,
        "row_count": len(materialized),
        "unique_key_count": len(unique),
        "duplicate_key_rows": len(keys) - len(unique),
        "missing_key_rows": missing,
        "keys": unique,
    }


def _validate_values(rows, rules):
    invalid, missing = {}, {}
    for field, (kind, allowed) in rules.items():
        invalid_count = missing_count = 0
        for row in rows:
            value = row.get(field)
            if _missing(value):
                missing_count += 1
                continue
            number = _number(value)
            valid = number is not None
            if valid and kind == "category":
                valid = number.is_integer() and int(number) in allowed
            elif valid and kind == "positive":
                valid = number > 0
            elif valid and kind == "nonnegative":
                valid = number >= 0
            if not valid:
                invalid_count += 1
        invalid[field] = invalid_count
        missing[field] = missing_count
    return invalid, missing


def validate_ehcvm_2018_19_tables(
    *,
    subjective_rows: Iterable[Mapping],
    welfare_rows: Iterable[Mapping],
    cluster_weight_rows: Iterable[Mapping],
    design_based_requested: bool = False,
    official_strata_field: str | None = None,
    official_strata_source: str | None = None,
    variance_metadata_source: str | None = None,
) -> dict:
    """Validate household joins while keeping PSU weights separate.

    The 2018-19 weight file is documented at cluster level (grappe only).
    Household-level hhweight is in the welfare file. This function never
    broadcasts the cluster-level weight to household rows.
    """
    subjective = _diagnostics(subjective_rows, HOUSEHOLD_KEY)
    welfare = _diagnostics(welfare_rows, HOUSEHOLD_KEY)
    clusters = _diagnostics(cluster_weight_rows, ("grappe",))

    def columns(table):
        return set().union(*(set(row.keys()) for row in table["rows"])) if table["rows"] else set()

    required = {
        "subjective": set(HOUSEHOLD_KEY) | set(SUBJECTIVE_CODES) | {"s20q06"},
        "welfare": set(HOUSEHOLD_KEY) | {"hhweight", "pcexp", "dtot", "zref"},
        "cluster_weights": {"grappe", "hhweight"},
    }
    tables = {"subjective": subjective, "welfare": welfare, "cluster_weights": clusters}
    missing_columns = {
        name: sorted(required[name] - columns(table))
        for name, table in tables.items()
    }

    common = subjective["keys"] & welfare["keys"]
    unmatched = {
        "subjective_not_in_welfare": len(subjective["keys"] - welfare["keys"]),
        "welfare_not_in_subjective": len(welfare["keys"] - subjective["keys"]),
    }
    household_clusters = {
        str(row["grappe"]).strip()
        for row in welfare["rows"]
        if not _missing(row.get("grappe"))
    }
    cluster_weight_clusters = {
        str(row["grappe"]).strip()
        for row in clusters["rows"]
        if not _missing(row.get("grappe"))
    }
    missing_cluster_weights = len(household_clusters - cluster_weight_clusters)

    subject_rules = {field: ("category", codes) for field, codes in SUBJECTIVE_CODES.items()}
    subject_rules["s20q06"] = ("positive", None)
    welfare_rules = {
        "hhweight": ("positive", None),
        "pcexp": ("nonnegative", None),
        "dtot": ("nonnegative", None),
        "zref": ("positive", None),
    }
    cluster_rules = {"hhweight": ("positive", None)}
    invalid_subjective, missing_subjective = _validate_values(subjective["rows"], subject_rules)
    invalid_welfare, missing_welfare = _validate_values(welfare["rows"], welfare_rules)
    invalid_clusters, missing_clusters = _validate_values(clusters["rows"], cluster_rules)

    blockers = []
    for name, absent in missing_columns.items():
        if absent:
            blockers.append(f"missing_required_columns:{name}")
    if any(table["duplicate_key_rows"] or table["missing_key_rows"] for table in tables.values()):
        blockers.append("duplicate_or_missing_keys")
    if not common:
        blockers.append("no_common_household_keys")
    if missing_cluster_weights:
        blockers.append("household_cluster_missing_from_cluster_weight_file")
    if missing_welfare.get("hhweight", 0):
        blockers.append("missing_household_weights")
    if any(invalid_clusters.values()) or any(invalid_welfare.get(k, 0) for k in ("hhweight",)):
        blockers.append("invalid_weight_values")

    quality_flags = [
        f"unmatched_household_keys:{key}:{count}"
        for key, count in unmatched.items() if count
    ]
    for table_name, values in (
        ("subjective", invalid_subjective),
        ("welfare", invalid_welfare),
        ("cluster_weights", invalid_clusters),
    ):
        quality_flags.extend(
            f"invalid_values:{table_name}:{field}:{count}"
            for field, count in values.items() if count
        )

    design_fields_present = bool(
        official_strata_field
        and official_strata_source
        and variance_metadata_source
        and all(
            official_strata_field in row and not _missing(row.get(official_strata_field))
            for row in clusters["rows"]
        )
    )
    if design_based_requested and not design_fields_present:
        design_status = "blocked_missing_verified_strata_or_variance_metadata"
    elif design_based_requested:
        design_status = "documentation_attested_design_fields_present_review_required"
    else:
        design_status = "not_requested"

    if blockers:
        status = "blocked_schema_or_join_failure"
    elif quality_flags:
        status = "data_quality_review_required"
    else:
        status = "exploratory_weighted_analysis_candidate"

    return {
        "dataset": "TGO_EHCVM_2018_2019",
        "status": status,
        "design_based_status": design_status,
        "subjective_table": {
            "row_count": subjective["row_count"],
            "unique_household_wave_keys": subjective["unique_key_count"],
            "duplicate_key_rows": subjective["duplicate_key_rows"],
        },
        "welfare_table": {
            "row_count": welfare["row_count"],
            "unique_household_wave_keys": welfare["unique_key_count"],
            "duplicate_key_rows": welfare["duplicate_key_rows"],
        },
        "cluster_weight_table": {
            "row_count": clusters["row_count"],
            "unique_cluster_count": clusters["unique_key_count"],
            "duplicate_cluster_rows": clusters["duplicate_key_rows"],
        },
        "common_household_wave_key_count": len(common),
        "unmatched_household_key_counts": unmatched,
        "household_cluster_count": len(household_clusters),
        "cluster_weight_cluster_count": len(cluster_weight_clusters),
        "missing_cluster_weight_count": missing_cluster_weights,
        "missing_required_columns": missing_columns,
        "invalid_value_counts": {
            "subjective": invalid_subjective,
            "welfare": invalid_welfare,
            "cluster_weights": invalid_clusters,
        },
        "missing_value_counts": {
            "subjective": missing_subjective,
            "welfare": missing_welfare,
            "cluster_weights": missing_clusters,
        },
        "structural_blockers": blockers,
        "data_quality_flags": quality_flags,
        "weight_roles": {
            "household_weight_field": "welfare.hhweight",
            "cluster_weight_field": "ehcvm_ponderations.hhweight",
            "cluster_weight_broadcast_to_households": False,
        },
        "design_based_requirements": {
            "psu_field": "grappe",
            "official_strata_field_supplied": bool(official_strata_field),
            "official_strata_source_supplied": bool(official_strata_source),
            "variance_metadata_source_supplied": bool(variance_metadata_source),
            "region_by_residence_strata_inferred": False,
        },
        "privacy": {
            "microdata_written": False,
            "household_identifiers_in_report": False,
        },
    }
