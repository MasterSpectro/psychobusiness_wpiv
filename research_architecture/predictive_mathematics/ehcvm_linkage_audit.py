"""Aggregate-only EHCVM 2018/19–2021/22 household linkage audit.

Reads locally exported CSV files. Never writes or returns respondent-level rows,
household identifiers, coordinates, or raw values. This is a linkage diagnostic,
not a panel-weight estimator or a claim that household identity is validated.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


def _norm(value):
    value = (value or "").strip()
    if not value:
        return ""
    # CSV exports sometimes serialize numeric Stata identifiers as "12.0".
    try:
        number = float(value)
        if number.is_integer():
            return str(int(number))
    except ValueError:
        pass
    return value


def _read_csv(path):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(str(path))
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError(f"{path.name}: missing CSV header")
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"{path.name}: duplicate column names")
        rows = list(reader)
        fields = set(reader.fieldnames)
    return path, digest, fields, rows


def _required(fields, required, label):
    missing = set(required) - fields
    if missing:
        raise ValueError(f"{label}: missing columns: {', '.join(sorted(missing))}")


def _key(cluster, household):
    cluster, household = _norm(cluster), _norm(household)
    return (cluster, household) if cluster and household else None


def audit_ehcvm_linkage(
    wave_2018_csv,
    wave_2021_csv,
    *,
    old_cluster_field="grappe",
    old_household_field="menage",
    new_panel_field="PanelHH",
    interviewed_2018_field="s00q07d",
    same_dwelling_field="s00q07e",
    recalled_cluster_field="s00q07f1",
    recalled_household_field="s00q07f2",
):
    """Audit exact old-cluster/old-household key matching; aggregate output only."""
    old_path, old_hash, old_fields, old_rows = _read_csv(wave_2018_csv)
    new_path, new_hash, new_fields, new_rows = _read_csv(wave_2021_csv)
    _required(old_fields, [old_cluster_field, old_household_field], "2018/19")
    _required(new_fields, [
        new_panel_field, interviewed_2018_field, same_dwelling_field,
        recalled_cluster_field, recalled_household_field,
    ], "2021/22")

    old_counts = Counter()
    old_keys = {}
    for row in old_rows:
        key = _key(row.get(old_cluster_field), row.get(old_household_field))
        if key is None:
            continue
        old_counts[key] += 1
        old_keys.setdefault(key, 0)
        old_keys[key] += 1

    duplicate_old_keys = {key for key, count in old_counts.items() if count > 1}
    unique_old_keys = {key for key, count in old_counts.items() if count == 1}

    panel_counts = Counter()
    interviewed_counts = Counter()
    dwelling_counts = Counter()
    key_presence = Counter()
    match_status = Counter()
    panel_vs_interview = Counter()
    matched_old_keys = Counter()
    valid_recalled_rows = 0
    duplicate_new_recalled_keys = Counter()

    for row in new_rows:
        panel = _norm(row.get(new_panel_field))
        panel_counts[panel or "MISSING"] += 1
        interviewed = _norm(row.get(interviewed_2018_field))
        interviewed_counts[interviewed or "MISSING"] += 1
        dwelling = _norm(row.get(same_dwelling_field))
        dwelling_counts[dwelling or "MISSING"] += 1
        panel_vs_interview[(panel or "MISSING", interviewed or "MISSING")] += 1

        key = _key(row.get(recalled_cluster_field), row.get(recalled_household_field))
        if key is None:
            key_presence["missing_old_key"] += 1
            continue
        valid_recalled_rows += 1
        duplicate_new_recalled_keys[key] += 1
        if key in duplicate_old_keys:
            status = "ambiguous_old_key"
        elif key in unique_old_keys:
            status = "unique_exact_match"
            matched_old_keys[key] += 1
        else:
            status = "no_old_key_match"
        match_status[status] += 1
        key_presence["present_old_key"] += 1

    duplicate_new_keys = {key for key, count in duplicate_new_recalled_keys.items() if count > 1}
    new_key_collisions = sum(duplicate_new_recalled_keys[key] - 1 for key in duplicate_new_keys)
    one_to_many_old_key_claims = sum(
        count - 1 for count in matched_old_keys.values() if count > 1
    )

    same_dwelling_yes = dwelling_counts.get("1", 0)
    same_dwelling_no = dwelling_counts.get("2", 0)
    panel_flag_values = {key: value for key, value in panel_counts.items() if key != "MISSING"}

    return {
        "status": "aggregate_linkage_audit_only",
        "source_files": {
            "ehcvm_2018_19_cover": {
                "file_name": old_path.name, "sha256": old_hash, "rows": len(old_rows)
            },
            "ehcvm_2021_22_cover": {
                "file_name": new_path.name, "sha256": new_hash, "rows": len(new_rows)
            },
        },
        "field_mapping": {
            "old_key": [old_cluster_field, old_household_field],
            "panel_flag": new_panel_field,
            "interviewed_2018_19": interviewed_2018_field,
            "same_dwelling": same_dwelling_field,
            "recalled_old_key": [recalled_cluster_field, recalled_household_field],
        },
        "counts": {
            "old_rows": len(old_rows),
            "new_rows": len(new_rows),
            "old_unique_keys": len(unique_old_keys),
            "old_duplicate_keys": len(duplicate_old_keys),
            "panel_flag": dict(sorted(panel_counts.items())),
            "interviewed_2018_19_raw_codes": dict(sorted(interviewed_counts.items())),
            "same_dwelling_raw_codes": dict(sorted(dwelling_counts.items())),
            "same_dwelling_yes": same_dwelling_yes,
            "same_dwelling_no": same_dwelling_no,
            "recalled_old_key_present": valid_recalled_rows,
            "recalled_old_key_missing": len(new_rows) - valid_recalled_rows,
            "new_rows_with_unique_exact_old_key_match": match_status.get("unique_exact_match", 0),
            "new_rows_with_ambiguous_old_key_match": match_status.get("ambiguous_old_key", 0),
            "new_rows_without_old_key_match": match_status.get("no_old_key_match", 0),
            "repeated_recalled_old_keys_in_2021_22": len(duplicate_new_keys),
            "excess_repeated_recalled_key_claims": new_key_collisions,
            "old_keys_claimed_by_multiple_2021_22_rows": one_to_many_old_key_claims,
        },
        "cross_tab_panel_flag_vs_interview_raw": {
            f"panel={panel}|interview={interview}": count
            for (panel, interview), count in sorted(panel_vs_interview.items())
        },
        "interpretation_guardrails": [
            "PanelHH is reported as supplied; it is not treated as proof of a successful exact match.",
            "Raw response codes are counted but not recoded without a country-specific codebook.",
            "Same dwelling is not equivalent to same household or same respondent.",
            "A unique exact key match is necessary for this simple key strategy but does not prove longitudinal identity.",
            "Survey weights, strata, PSU variance, attrition adjustment and representativeness are not estimated here.",
            "No row-level identifiers, GPS coordinates or respondent values are emitted.",
        ],
        "privacy": "Aggregate diagnostics only; raw microdata remain local and must not be committed.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Aggregate-only EHCVM inter-edition linkage audit.")
    parser.add_argument("--wave-2018", required=True, help="Local CSV export of 2018/19 cover file.")
    parser.add_argument("--wave-2021", required=True, help="Local CSV export of 2021/22 cover file.")
    parser.add_argument("--output", required=True, help="Path for aggregate JSON report.")
    args = parser.parse_args()
    report = audit_ehcvm_linkage(args.wave_2018, args.wave_2021)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "old_rows": report["counts"]["old_rows"],
        "new_rows": report["counts"]["new_rows"],
        "unique_exact_matches": report["counts"]["new_rows_with_unique_exact_old_key_match"],
        "output": str(output),
    }))
