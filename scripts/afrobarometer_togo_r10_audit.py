#!/usr/bin/env python3
"""Aggregate-only audit of the official Afrobarometer Togo R10 public file.

No respondent-level rows, identifiers, or microdata are written to outputs.
The script audits measurement domains and design fields; it does not estimate models.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

VARIABLE_SPECS: dict[str, dict[str, Any]] = {
    "Q1": {"label": "Respondent age", "valid_min": 18, "special": [-1, 998, 999]},
    "Q3": {"label": "Country direction", "valid": [1, 2]},
    "Q4A": {"label": "Current national economic assessment", "valid": [1, 2, 3, 4, 5]},
    "Q4B": {"label": "Current personal living conditions", "valid": [1, 2, 3, 4, 5]},
    "Q5A": {"label": "Retrospective national economic change", "valid": [1, 2, 3, 4, 5]},
    "Q5B": {"label": "Retrospective personal living-conditions change", "valid": [1, 2, 3, 4, 5]},
    "Q6": {"label": "Subjective national economic expectation at 12 months", "valid": [1, 2, 3, 4, 5]},
    "Q7A": {"label": "Food deprivation frequency", "valid": [0, 1, 2, 3, 4]},
    "Q7B": {"label": "Drinking-water deprivation frequency", "valid": [0, 1, 2, 3, 4]},
    "Q7C": {"label": "Medical-care deprivation frequency", "valid": [0, 1, 2, 3, 4]},
    "Q7D": {"label": "Cooking-fuel deprivation frequency", "valid": [0, 1, 2, 3, 4]},
    "Q7E": {"label": "Cash-income deprivation frequency", "valid": [0, 1, 2, 3, 4]},
    "Q91A": {"label": "Location of toilet or latrine", "valid": [0, 1, 2, 3], "special": [-1, 8, 9]},
    "Q91B": {"label": "Location of household water source", "valid": [1, 2, 3], "special": [-1, 8, 9]},
    "Q92": {"label": "Main household water source", "valid": [1, 4, 5, 6, 7, 8, 9, 10, 11, 13, 95], "special": [-1, 98, 99]},
    "Q93A": {"label": "House connected to CEET electricity network", "valid": [0, 1], "special": [-1, 8, 9]},
    "Q93B": {"label": "Frequency of electricity availability", "valid": [1, 2, 3, 4, 5], "special": [-1, 7, 8, 9]},
    "Q93C": {"label": "Alternative electricity source available", "valid": [0, 1], "special": [-1, 7, 8, 9]},
    "Q37A": {"label": "Trust in the president", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q37B": {"label": "Trust in the National Assembly", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q37C": {"label": "Trust in the national electoral commission", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q37D": {"label": "Trust in the communal council", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q37E": {"label": "Trust in the ruling party", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q37F": {"label": "Trust in opposition parties", "valid": [0, 1, 2, 3], "special": [-1, 8, 9, 9994]},
    "Q47A": {"label": "Perceived government performance in economic management", "valid": [1, 2, 3, 4], "special": [-1, 8, 9, 9994]},
    "Q47B": {"label": "Perceived government performance in improving poor people's living conditions", "valid": [1, 2, 3, 4], "special": [-1, 8, 9, 9994]},
    "Q47C": {"label": "Perceived government performance in job creation", "valid": [1, 2, 3, 4], "special": [-1, 8, 9, 9994]},
    "Q47D": {"label": "Perceived government performance in price stability", "valid": [1, 2, 3, 4], "special": [-1, 8, 9, 9994]},
    "Q47E": {"label": "Perceived government performance in reducing inequality", "valid": [1, 2, 3, 4], "special": [-1, 8, 9, 9994]},
    "LivedPoverty": {"label": "Official continuous Lived Poverty Index", "valid_min": 0, "valid_max": 4, "special": [-1]},
    "LivedPoverty_CAT": {"label": "Official categorical Lived Poverty Index", "valid": [0, 1, 2, 3], "special": [-1]},
    "Q94A": {"label": "Employment status and job-search status", "valid": [0, 1, 2, 3], "special": [-1, 8, 9]},
    "Q94B": {"label": "Main occupation", "valid": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 9995], "special": [-1, 9998, 9999]},
    "Q96": {"label": "Highest education level", "valid": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "special": [-1, 98, 99]},
    "Q101": {"label": "Respondent sex", "valid": [1, 2], "special": [-1]},
    "REGION": {"label": "Administrative region", "valid": [1140, 1141, 1142, 1143, 1144, 1145], "special": [-1]},
    "URBRUR": {"label": "Urban or rural residence", "valid": [1, 2], "special": [-1]},
}
SPECIAL_CODES = {-1, 7, 8, 9, 96, 97, 98, 99, 998, 999, 996, 997, 9994, 9996, 9997, 9998, 9999}
WEIGHT_NAMES = ("withinwt_ea", "withinwt_hh", "combinwt_ea", "combinwt_hh")
GEOGRAPHIC_NAMES = ("region", "urb rur", "urbrur", "location.level.1", "location.level.2")
PSU_EXACT_NAMES = {
    "psu", "psu_id", "psuid", "cluster_id", "clusterid",
    "ea_id", "eaid", "enumeration_area_id", "sample_point_id",
}


def normalize_name(value: Any) -> str:
    return re.sub(r"\s+", "", str(value)).strip().lower()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_dataset(path: Path) -> tuple[pd.DataFrame, dict[str, str]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path, low_memory=False), {}
    if suffix in {".sav", ".zsav"}:
        try:
            import pyreadstat
        except ImportError as exc:
            raise RuntimeError("SAV support requires pyreadstat; install it before using .sav files.") from exc
        frame, metadata = pyreadstat.read_sav(str(path), apply_value_formats=False)
        labels = getattr(metadata, "column_names_to_labels", {}) or {}
        return frame, {str(k): str(v) for k, v in labels.items()}
    if suffix == ".dta":
        frame = pd.read_stata(path, convert_categoricals=False)
        return frame, {}
    raise ValueError(f"Unsupported input format: {suffix}. Use CSV, SAV, or DTA.")


def resolve_columns(columns: list[Any]) -> dict[str, Any]:
    lookup = {normalize_name(column): column for column in columns}
    return {name: lookup.get(name.lower()) for name in VARIABLE_SPECS}


def summarize_item(
    series: pd.Series,
    valid_values: list[int] | None = None,
    valid_min: float | None = None,
    valid_max: float | None = None,
    special_codes: list[int] | None = None,
) -> dict[str, Any]:
    numeric = pd.to_numeric(series, errors="coerce")
    special = numeric.isin(SPECIAL_CODES if special_codes is None else special_codes)
    if valid_values is not None:
        valid = numeric.isin(valid_values)
    else:
        valid = pd.Series(True, index=series.index)
        if valid_min is not None:
            valid &= numeric >= valid_min
        if valid_max is not None:
            valid &= numeric <= valid_max
        valid &= numeric.notna()
    valid &= ~special
    unknown = numeric.notna() & ~valid & ~special
    counts = numeric.value_counts(dropna=False).sort_index()
    return {
        "n_total": int(len(series)),
        "n_substantive": int(valid.sum()),
        "n_special_nonresponse": int(special.sum()),
        "n_system_or_unparseable_missing": int(series.isna().sum() + (series.notna() & numeric.isna()).sum()),
        "n_unexpected_values": int(unknown.sum()),
        "observed_special_codes": sorted(int(v) for v in numeric[special].dropna().unique()),
        "observed_unexpected_values": sorted(float(v) for v in numeric[unknown].dropna().unique()),
        "frequencies": {str(k): int(v) for k, v in counts.items() if pd.notna(k)},
    }


def summarize_weight(series: pd.Series) -> dict[str, Any]:
    numeric = pd.to_numeric(series, errors="coerce")
    finite = numeric[np.isfinite(numeric)]
    positive = finite[finite > 0]
    return {
        "n_nonmissing": int(numeric.notna().sum()),
        "n_positive": int((numeric > 0).sum()),
        "n_zero": int((numeric == 0).sum()),
        "n_negative": int((numeric < 0).sum()),
        "n_nonfinite": int((numeric.notna() & ~np.isfinite(numeric)).sum()),
        "sum_positive": float(positive.sum()) if len(positive) else None,
        "min_positive": float(positive.min()) if len(positive) else None,
        "max_positive": float(positive.max()) if len(positive) else None,
        "mean_positive": float(positive.mean()) if len(positive) else None,
    }


def identify_design_candidates(columns: list[Any], labels: dict[str, str]) -> dict[str, list[str]]:
    psu = []
    geography = []
    weights = []
    for column in columns:
        raw = str(column)
        normalized = normalize_name(raw)
        label = labels.get(raw, "").lower()
        if normalized in PSU_EXACT_NAMES or re.search(r"\b(psu|primary sampling unit|cluster id|enumeration area id|sample point id)\b", label):
            psu.append(raw)
        if normalized in {normalize_name(x) for x in GEOGRAPHIC_NAMES}:
            geography.append(raw)
        if normalized in {x.lower() for x in WEIGHT_NAMES}:
            weights.append(raw)
    return {"possible_psu_fields_requiring_confirmation": sorted(set(psu)),
            "geographic_fields_not_equivalent_to_psu": sorted(set(geography)),
            "weight_fields_found": sorted(set(weights))}


def build_report(
    frame: pd.DataFrame,
    labels: dict[str, str],
    input_path: Path,
    psu_var: str | None = None,
    strata_vars: list[str] | None = None,
    weight_var: str | None = None,
) -> dict[str, Any]:
    columns = list(frame.columns)
    lookup = {normalize_name(column): column for column in columns}
    items: dict[str, Any] = {}
    for name, spec in VARIABLE_SPECS.items():
        actual = lookup.get(name.lower())
        if actual is None:
            items[name] = {"present": False, "label_expected": spec["label"]}
        else:
            items[name] = {
                "present": True,
                "source_column": str(actual),
                "label": labels.get(str(actual), spec["label"]),
                "valid_values": spec.get("valid"),
                "valid_min": spec.get("valid_min"),
                "valid_max": spec.get("valid_max"),
                **summarize_item(
                    frame[actual],
                    spec.get("valid"),
                    spec.get("valid_min"),
                    spec.get("valid_max"),
                    spec.get("special"),
                ),
            }

    design_candidates = identify_design_candidates(columns, labels)
    explicit_fields = [psu_var, *(strata_vars or []), weight_var]
    explicit_missing = [field for field in explicit_fields if field and normalize_name(field) not in lookup]
    field_names_present = bool(psu_var and strata_vars and weight_var and not explicit_missing)
    # Field presence alone never proves that the supplied IDs match the sample design.
    design_ready = False
    weights: dict[str, Any] = {}
    for name in WEIGHT_NAMES:
        actual = lookup.get(name.lower())
        if actual is not None:
            weights[name] = summarize_weight(frame[actual])

    return {
        "study_id": "PBM-TOGO-R10-2026",
        "input_file": input_path.name,
        "input_sha256": sha256_file(input_path),
        "n_rows": int(len(frame)),
        "n_columns": int(frame.shape[1]),
        "expected_n_from_country_codebook": 1200,
        "row_count_matches_codebook": bool(len(frame) == 1200),
        "measurement_items": items,
        "weights": weights,
        "design_candidates": design_candidates,
        "explicit_design_specification": {
            "psu_variable": psu_var,
            "strata_variables": strata_vars or [],
            "weight_variable": weight_var,
            "missing_explicit_fields": explicit_missing,
            "field_names_present": field_names_present,
            "identifiers_verified_from_producer_documentation": False,
            "design_based_ready": design_ready,
            "note": "This audit never certifies design readiness. Field names must be verified against the official metadata/manual and the design specification approved before any design-based inference.",
        },
        "privacy": {
            "respondent_level_rows_exported": False,
            "respondent_identifiers_exported": False,
            "microdata_in_report": False,
        },
        "limitations": [
            "This is a data and measurement audit, not an inferential analysis.",
            "The Togo R10 file is cross-sectional; Q6 is a subjective expectation, not realised future economic performance.",
            "Geographic fields must not be substituted for a PSU identifier.",
            "Weights are summarized but no weight is selected automatically.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path, help="Official Togo R10 CSV, SAV, or DTA file")
    parser.add_argument("--out", required=True, type=Path, help="Output directory for aggregate-only reports")
    parser.add_argument("--psu-var", default=None, help="PSU variable name, only after official confirmation")
    parser.add_argument("--strata-vars", nargs="+", default=None, help="Strata variables, only after official confirmation")
    parser.add_argument("--weight-var", default=None, help="Survey weight variable, only after estimand-specific decision")
    args = parser.parse_args()

    if not args.data.is_file():
        parser.error(f"Input file does not exist: {args.data}")
    args.out.mkdir(parents=True, exist_ok=True)
    frame, labels = load_dataset(args.data)
    report = build_report(frame, labels, args.data, args.psu_var, args.strata_vars, args.weight_var)
    report_path = args.out / "togo_r10_aggregate_audit.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    frequency_rows = []
    for variable, item in report["measurement_items"].items():
        if item.get("present"):
            for response, count in item["frequencies"].items():
                frequency_rows.append({"variable": variable, "response_code": response, "n": count})
    pd.DataFrame(frequency_rows, columns=["variable", "response_code", "n"]).to_csv(
        args.out / "togo_r10_item_frequencies_aggregate.csv", index=False
    )
    print(json.dumps({
        "audit_report": str(report_path),
        "n_rows": report["n_rows"],
        "n_columns": report["n_columns"],
        "items_present": [k for k, v in report["measurement_items"].items() if v.get("present")],
        "design_based_ready": report["explicit_design_specification"]["design_based_ready"],
        "microdata_exported": False,
    }, indent=2))


if __name__ == "__main__":
    main()
