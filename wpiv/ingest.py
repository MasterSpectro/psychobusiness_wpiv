"""Strict CSV ingestion for ECB CES microdata (no inferred column mapping).

The caller must supply an explicitly reviewed mapping from the ECB dictionary.
This module validates structure and row-level admissibility; it does not
establish questionnaire validity, historical publication dates, or causal
identification.
"""
import csv
import hashlib
import json
import math
from pathlib import Path


class IngestionError(ValueError):
    """Raised when a source file or its approved schema is not admissible."""


_REQUIRED_MAPPING_KEYS = {
    "respondent_id", "country", "wave", "weight", "probability_columns"
}


def _nonempty(value, label):
    if value is None or str(value).strip() == "":
        raise IngestionError(f"missing required mapping value: {label}")
    return str(value).strip()


def _finite_number(value, label):
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{label}:non_numeric")
    if not math.isfinite(number):
        raise ValueError(f"{label}:non_finite")
    return number


def load_ingestion_config(path):
    """Load the machine-readable JSON source mapping and study constraints."""
    config_path = Path(path)
    try:
        with config_path.open("r", encoding="utf-8") as stream:
            config = json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        raise IngestionError(f"cannot read ingestion config: {exc}")
    if not isinstance(config, dict) or not isinstance(config.get("mapping"), dict):
        raise IngestionError("configuration must contain a mapping object")
    if not isinstance(config.get("study"), dict):
        raise IngestionError("configuration must contain a study object")
    return config


def ingest_ces_csv(
    path,
    *,
    mapping,
    instrument_id,
    country_value,
    source_id,
    source_version,
    special_values=(),
    minimum_wave=None,
    expected_sha256=None,
    reject_duplicate_respondent_wave=True,
):
    """Read CES CSV using an explicitly approved, instrument-specific mapping.

    C1152 valid probability values are 0..100. No undocumented special-value
    codes are assumed: blanks/non-numeric values are missing; numeric values
    outside 0..100 are rejected as out of range.
    """
    if not isinstance(mapping, dict) or mapping.get("approved") is not True:
        raise IngestionError("an explicitly approved mapping is required")
    if str(mapping.get("instrument_id", "")).upper() != str(instrument_id).upper():
        raise IngestionError("mapping instrument_id does not match requested instrument")
    if str(instrument_id).upper() != "C1152":
        raise IngestionError("WP IV ingestion currently accepts C1152 only")
    missing_keys = _REQUIRED_MAPPING_KEYS.difference(mapping)
    if missing_keys:
        raise IngestionError("mapping missing keys: " + ", ".join(sorted(missing_keys)))

    columns = {
        key: _nonempty(mapping[key], key)
        for key in ("respondent_id", "country", "wave", "weight")
    }
    probability_columns = mapping["probability_columns"]
    if not isinstance(probability_columns, (list, tuple)) or len(probability_columns) != 10:
        raise IngestionError("C1152 mapping must declare exactly 10 ordered probability columns")
    probability_columns = [_nonempty(value, "probability_columns") for value in probability_columns]
    source_columns = list(columns.values()) + probability_columns
    if len(set(source_columns)) != len(source_columns):
        raise IngestionError("mapping contains duplicate source columns")
    special_value_set = {str(value).strip() for value in special_values if str(value).strip()}

    source_path = Path(path)
    if not source_path.is_file():
        raise IngestionError(f"source file not found: {source_path}")
    digest = hashlib.sha256()
    with source_path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    sha256 = digest.hexdigest()
    if expected_sha256 and sha256.lower() != str(expected_sha256).lower():
        raise IngestionError("source SHA-256 does not match expected checksum")

    valid_rows = []
    exclusions = {}
    seen = set()
    n_input = 0
    with source_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise IngestionError("CSV has no header")
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise IngestionError("CSV contains duplicate header names")
        absent = sorted(set(source_columns).difference(reader.fieldnames))
        if absent:
            raise IngestionError("mapped columns absent from CSV: " + ", ".join(absent))

        def reject(reason):
            exclusions[reason] = exclusions.get(reason, 0) + 1

        for line_number, raw in enumerate(reader, start=2):
            n_input += 1
            if None in raw:
                reject("extra_csv_fields")
                continue
            respondent = str(raw.get(columns["respondent_id"], "")).strip()
            country = str(raw.get(columns["country"], "")).strip()
            wave_raw = str(raw.get(columns["wave"], "")).strip()
            if not respondent:
                reject("missing_respondent_id")
                continue
            if country != str(country_value):
                reject("country_mismatch")
                continue
            if not wave_raw:
                reject("missing_wave")
                continue
            try:
                wave = int(wave_raw)
            except ValueError:
                reject("invalid_wave")
                continue
            if minimum_wave is not None and wave < int(minimum_wave):
                reject("wave_before_instrument_scope")
                continue
            key = (respondent, wave)

            raw_values = [str(raw.get(column, "")).strip() for column in probability_columns]
            weight_raw = str(raw.get(columns["weight"], "")).strip()
            if any(value in special_value_set for value in raw_values + [weight_raw]):
                reject("declared_special_value")
                continue
            try:
                probabilities = [_finite_number(value, "probability") for value in raw_values]
                weight = _finite_number(weight_raw, "weight")
            except ValueError as exc:
                reject(str(exc))
                continue
            if any(value < 0 or value > 100 for value in probabilities):
                reject("probability_outside_0_100")
                continue
            if abs(sum(probabilities) - 100.0) > 0.02:
                reject("probability_sum_not_100")
                continue
            if weight <= 0:
                reject("weight_not_positive")
                continue
            if reject_duplicate_respondent_wave and key in seen:
                reject("duplicate_respondent_wave")
                continue
            seen.add(key)

            normalized = {
                "respondent_id": respondent,
                "country": country,
                "wave": wave,
                "weight": weight,
                "source_line": line_number,
            }
            normalized.update({
                f"p{index}": value
                for index, value in enumerate(probabilities, start=1)
            })
            valid_rows.append(normalized)

    return {
        "rows": valid_rows,
        "audit": {
            "source_id": str(source_id),
            "source_version": str(source_version),
            "source_filename": source_path.name,
            "source_sha256": sha256,
            "instrument_id": "C1152",
            "country_value": str(country_value),
            "mapping_approved": True,
            "mapping": {**columns, "probability_columns": probability_columns},
            "n_input_rows": n_input,
            "n_valid_rows": len(valid_rows),
            "n_excluded_rows": n_input - len(valid_rows),
            "exclusions": dict(sorted(exclusions.items())),
            "minimum_wave": minimum_wave,
            "declared_special_values": sorted(special_value_set),
            "duplicate_policy": "reject_later_duplicate_respondent_wave"
                if reject_duplicate_respondent_wave else "allow",
            "empirical_estimation_performed": False,
        },
    }
