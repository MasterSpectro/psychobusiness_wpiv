"""Local, metadata-only CSV audit for survey microdata.

The input file is read locally and never copied into the repository. The
returned report contains aggregate diagnostics only; it never echoes rows,
identifiers, respondent values or direct identifiers.
"""
import csv
import hashlib
import json
import argparse
from datetime import datetime
from math import isfinite
from pathlib import Path


def _parse_date(value):
    value = (value or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            pass
    raise ValueError("unsupported or ambiguous date format; supply ISO or DD/MM/YYYY dates")


def audit_survey_csv(path, *, dataset_id, target_fields, predictor_fields,
                     group_field, stratum_field, weight_field, timestamp_field,
                     id_field=None, target_component_fields=(),
                     missing_codes_by_field=None):
    """Audit a local CSV without returning any respondent-level content."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(str(path))
    digest = hashlib.sha256()
    with path.open("rb") as binary:
        for chunk in iter(lambda: binary.read(1024*1024), b""):
            digest.update(chunk)
    targets = tuple(target_fields)
    predictors = tuple(predictor_fields)
    components = set(target_component_fields)
    leakage = components.intersection(predictors)
    if leakage:
        raise ValueError("target components cannot appear among predictors")
    if set(targets).intersection(predictors):
        raise ValueError("target fields cannot appear among predictors")
    required = set(targets + predictors + tuple(components) + (
        group_field, stratum_field, weight_field, timestamp_field
    ))
    if id_field:
        required.add(id_field)
    missing_codes_by_field = missing_codes_by_field or {}
    counts = {name: {"blank": 0, "special_missing": 0} for name in sorted(required)}
    group_strata = {}
    weights, dates = [], []
    seen_ids, duplicate_ids = set(), 0
    n_rows = complete_case = invalid_weights = invalid_timestamps = 0
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError("duplicate CSV column names")
        absent = required - set(headers)
        if absent:
            raise ValueError("required columns missing: "+", ".join(sorted(absent)))
        for row in reader:
            n_rows += 1
            complete = True
            for name in required:
                raw = (row.get(name) or "").strip()
                if raw == "":
                    counts[name]["blank"] += 1
                    complete = False
                elif raw in set(map(str, missing_codes_by_field.get(name, ()))):
                    counts[name]["special_missing"] += 1
                    complete = False
            group = (row.get(group_field) or "").strip()
            stratum = (row.get(stratum_field) or "").strip()
            if group and stratum:
                if group in group_strata and group_strata[group] != stratum:
                    raise ValueError("a sampling group is associated with multiple strata")
                group_strata[group] = stratum
            try:
                weight = float(row.get(weight_field, ""))
                if not isfinite(weight) or weight <= 0:
                    raise ValueError
                weights.append(weight)
            except (TypeError, ValueError):
                invalid_weights += 1
                complete = False
            try:
                dates.append(_parse_date(row.get(timestamp_field, "")))
            except ValueError:
                invalid_timestamps += 1
                complete = False
            if id_field:
                ident = (row.get(id_field) or "").strip()
                if ident:
                    if ident in seen_ids:
                        duplicate_ids += 1
                    seen_ids.add(ident)
            if complete:
                complete_case += 1
    if n_rows == 0:
        raise ValueError("CSV contains no data rows")
    sorted_weights = sorted(weights)
    median_weight = (sorted_weights[(len(sorted_weights)-1)//2] +
                     sorted_weights[len(sorted_weights)//2])/2 if sorted_weights else None
    return {
        "dataset_id": dataset_id,
        "status": "metadata_only_local_audit",
        "file_name": path.name,
        "file_sha256": digest.hexdigest(),
        "file_size_bytes": path.stat().st_size,
        "n_rows": n_rows,
        "n_groups": len(group_strata),
        "n_strata": len(set(group_strata.values())),
        "complete_case_rows_for_declared_model": complete_case,
        "duplicate_ids": duplicate_ids if id_field else None,
        "invalid_or_nonpositive_weights": invalid_weights,
        "invalid_timestamps": invalid_timestamps,
        "weight_min": min(weights) if weights else None,
        "weight_median": median_weight,
        "weight_max": max(weights) if weights else None,
        "timestamp_min": min(dates).isoformat() if dates else None,
        "timestamp_max": max(dates).isoformat() if dates else None,
        "field_diagnostics": counts,
        "target_fields": list(targets),
        "predictor_fields": list(predictors),
        "target_component_fields_excluded": sorted(components),
        "privacy": "No respondent-level values, rows or identifiers are returned or written.",
        "limitations": [
            "CSV only; convert SAV/Stata files locally using an approved tool before audit.",
            "Date parsing is deliberately strict; undocumented numeric date encodings must be resolved from the source documentation.",
            "This is a structural/data-quality audit, not a survey-weight variance estimator.",
            "Field names and missing codes must be supplied from the official codebook, never guessed.",
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audit local survey CSV without exporting respondent records.")
    parser.add_argument("--config", required=True, help="JSON configuration with local path and field names.")
    parser.add_argument("--output", required=True, help="Destination for aggregate-only JSON diagnostics.")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    source_path = config.pop("path")
    report = audit_survey_csv(source_path, **config)
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "n_rows": report["n_rows"],
        "complete_case_rows": report["complete_case_rows_for_declared_model"],
        "file_sha256": report["file_sha256"],
        "output": str(destination),
    }))
