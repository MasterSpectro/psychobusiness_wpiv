"""Conservative household-cohort linkage contract for Togo EHCVM 2018/19–2021/22.

Uses the official 2021/22 retrospective identifiers (s00q07f1/f2) to link
panel households to the 2018/19 baseline (grappe/menage). It validates only
caller-supplied in-memory records and never writes microdata or identifiers.
The yes/no codes for s00q07d must be supplied from the verified release
codebook; they are not inferred from the variable's numeric range.
"""
from __future__ import annotations

from math import isfinite
from typing import Iterable, Mapping


def _missing(value) -> bool:
    return value is None or (
        isinstance(value, str) and value.strip() in {"", ".", "NA", "NaN"}
    )


def _code(value):
    if _missing(value):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not isfinite(number) or not number.is_integer():
        return None
    return int(number)


def _identifier(value):
    if _missing(value):
        return None
    text = str(value).strip()
    try:
        number = float(text)
    except (TypeError, ValueError):
        return text
    if not isfinite(number):
        return None
    return str(int(number)) if number.is_integer() else text


def _key(row, first, second):
    a, b = _identifier(row.get(first)), _identifier(row.get(second))
    return None if a is None or b is None else (a, b)


def validate_ehcvm_cohort_linkage(
    *,
    baseline_households: Iterable[Mapping],
    followup_households: Iterable[Mapping],
    previously_interviewed_yes_code: int,
    previously_interviewed_no_code: int,
    panel_household_code: int,
    non_panel_household_code: int,
) -> dict:
    """Audit cross-edition panel links without exposing household identifiers.

    Baseline key: 2018/19 s00_me_tgo2018 (grappe, menage).
    Follow-up key: 2021/22 s00_me_tgo2021 (s00q07f1, s00q07f2).
    PanelHH and s00q07d code mappings are explicit caller inputs because the
    public DDI reviewed here does not expose their category labels.
    """
    if previously_interviewed_yes_code == previously_interviewed_no_code:
        raise ValueError("previous-interview yes/no codes must be distinct")
    if panel_household_code == non_panel_household_code:
        raise ValueError("PanelHH panel/non-panel codes must be distinct")

    baseline = list(baseline_households)
    followup = list(followup_households)
    required_baseline = {"grappe", "menage"}
    required_followup = {
        "PanelHH", "s00q07d", "s00q07f1", "s00q07f2"
    }
    baseline_columns = (
        set().union(*(set(row.keys()) for row in baseline)) if baseline else set()
    )
    followup_columns = (
        set().union(*(set(row.keys()) for row in followup)) if followup else set()
    )
    missing_columns = {
        "baseline": sorted(required_baseline - baseline_columns),
        "followup": sorted(required_followup - followup_columns),
    }

    baseline_keys = []
    baseline_missing_key_rows = 0
    for row in baseline:
        key = _key(row, "grappe", "menage")
        if key is None:
            baseline_missing_key_rows += 1
        else:
            baseline_keys.append(key)
    baseline_key_set = set(baseline_keys)
    baseline_duplicate_rows = len(baseline_keys) - len(baseline_key_set)

    panel_link_keys = []
    panel_missing_link_rows = 0
    panel_count = 0
    non_panel_count = 0
    invalid_panel_flag_rows = 0
    invalid_previous_interview_code_rows = 0
    panel_flag_answer_mismatch_rows = 0

    for row in followup:
        flag = _code(row.get("PanelHH"))
        previous = _code(row.get("s00q07d"))
        if flag not in {panel_household_code, non_panel_household_code}:
            invalid_panel_flag_rows += 1
            continue
        if previous not in {
            previously_interviewed_yes_code,
            previously_interviewed_no_code,
        }:
            invalid_previous_interview_code_rows += 1
        if flag == panel_household_code:
            panel_count += 1
            key = _key(row, "s00q07f1", "s00q07f2")
            if key is None:
                panel_missing_link_rows += 1
            else:
                panel_link_keys.append(key)
            if previous != previously_interviewed_yes_code:
                panel_flag_answer_mismatch_rows += 1
        elif flag == non_panel_household_code:
            non_panel_count += 1
            if previous == previously_interviewed_yes_code:
                panel_flag_answer_mismatch_rows += 1

    panel_key_set = set(panel_link_keys)
    duplicate_panel_link_rows = len(panel_link_keys) - len(panel_key_set)
    matched_panel_keys = panel_key_set & baseline_key_set
    unmatched_panel_keys = panel_key_set - baseline_key_set

    blockers = []
    for name, absent in missing_columns.items():
        if absent:
            blockers.append(f"missing_required_columns:{name}")
    if baseline_missing_key_rows:
        blockers.append("missing_baseline_household_keys")
    if baseline_duplicate_rows:
        blockers.append("duplicate_baseline_household_keys")
    if invalid_panel_flag_rows:
        blockers.append("invalid_panel_flag_values")
    if invalid_previous_interview_code_rows:
        blockers.append("invalid_or_missing_previous_interview_codes")
    if panel_missing_link_rows:
        blockers.append("missing_panel_link_identifiers")
    if duplicate_panel_link_rows:
        blockers.append("duplicate_panel_link_keys")
    if unmatched_panel_keys:
        blockers.append("unmatched_panel_links_to_baseline")
    if panel_flag_answer_mismatch_rows:
        blockers.append("panel_flag_previous_interview_mismatch")

    status = (
        "blocked_schema_or_linkage_failure"
        if blockers
        else "cohort_linkage_candidate_requires_microdata_and_design_review"
    )
    return {
        "dataset_pair": "TGO_EHCVM_2018_2019__2021_2022",
        "status": status,
        "baseline_household_rows": len(baseline),
        "baseline_unique_household_keys": len(baseline_key_set),
        "baseline_missing_key_rows": baseline_missing_key_rows,
        "baseline_duplicate_key_rows": baseline_duplicate_rows,
        "followup_household_rows": len(followup),
        "followup_panel_household_rows": panel_count,
        "followup_non_panel_household_rows": non_panel_count,
        "panel_rows_missing_link_ids": panel_missing_link_rows,
        "unique_panel_link_keys": len(panel_key_set),
        "duplicate_panel_link_rows": duplicate_panel_link_rows,
        "matched_panel_household_keys": len(matched_panel_keys),
        "unmatched_panel_household_keys": len(unmatched_panel_keys),
        "invalid_panel_flag_rows": invalid_panel_flag_rows,
        "invalid_previous_interview_code_rows": invalid_previous_interview_code_rows,
        "panel_flag_previous_interview_mismatch_rows": panel_flag_answer_mismatch_rows,
        "structural_blockers": blockers,
        "privacy": {
            "microdata_written": False,
            "household_identifiers_in_report": False,
        },
        "interpretation_guardrails": {
            "seasonal_waves_within_each_edition_are_not_panel_reinterviews": True,
            "cross_edition_panel_linkage_is_verified_from_records": False,
            "attrition_and_nonresponse_analysis_required": True,
            "harmonized_outcomes_and_weights_required": True,
            "causal_identification_established": False,
        },
    }
