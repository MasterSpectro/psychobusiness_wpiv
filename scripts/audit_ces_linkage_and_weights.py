#!/usr/bin/env python3
"""Audit CES respondent linkage, key uniqueness, country-wave coverage and weights.

Only aggregate diagnostics are exported. Respondent IDs are held transiently in
memory to calculate uniqueness/linkage and are never written to disk or output.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FILES = [
    ("Background", "ecb.CES_data_background.en.csv", None),
    ("Monthly", "ecb.CES_data_2022_monthly.en.csv", "wgt"),
    ("Monthly", "ecb.CES_data_2023_monthly.en.csv", "wgt"),
    ("Monthly", "ecb.CES_data_2024_monthly.en.csv", "wgt"),
    ("Monthly", "ecb.CES_data_2025_monthly.en.csv", "wgt"),
    ("Monthly", "ecb.CES_data_2026_monthly.en.csv", "wgt"),
    ("Quarterly", "ecb.CES_data_2026_quarterly.en.csv", "wgt_q"),
]
CHUNK = 50000


def clean(series: pd.Series) -> pd.Series:
    return series.astype("string").str.strip().replace(["", "nan", "NaN", "None"], pd.NA)


def main() -> None:
    module_ids = defaultdict(set)
    module_pairs = defaultdict(set)
    module_id_countries = defaultdict(lambda: defaultdict(set))
    module_id_waves = defaultdict(lambda: defaultdict(set))
    country_wave = defaultdict(lambda: {
        "rows": 0, "unique_respondents": 0, "weight_n": 0, "weight_positive_n": 0,
        "weight_missing_n": 0, "weight_nonpositive_n": 0,
        "sum_weight": 0.0, "sum_weight_sq": 0.0,
    })
    reports = []

    for module, filename, weight_col in FILES:
        path = RAW / filename
        if not path.exists():
            reports.append({"module": module, "file": filename, "status": "missing"})
            continue
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        required = ["a0010", "a0020"]
        if module != "Background":
            required.append("a0030")
        if weight_col:
            required.append(weight_col)
        missing_columns = [col for col in required if col not in header]
        if missing_columns:
            reports.append({"module": module, "file": filename, "status": "missing_required_columns", "missing_columns": missing_columns})
            continue

        local_ids = set()
        local_pairs = set()
        rows = missing_id = duplicate_pairs = 0
        country_values = set()
        wave_values = set()
        usecols = required
        for chunk in pd.read_csv(path, usecols=usecols, dtype=str, chunksize=CHUNK, low_memory=False):
            rows += len(chunk)
            ids = clean(chunk["a0010"])
            countries = clean(chunk["a0020"])
            waves = clean(chunk["a0030"]) if "a0030" in chunk.columns else pd.Series(["BACKGROUND"] * len(chunk), index=chunk.index, dtype="string")
            weights = pd.to_numeric(chunk[weight_col], errors="coerce") if weight_col else pd.Series([pd.NA] * len(chunk), index=chunk.index, dtype="Float64")
            country_values.update(countries.dropna().unique().tolist())
            wave_values.update(waves.dropna().unique().tolist())

            for rid, country, wave, weight in zip(ids.tolist(), countries.tolist(), waves.tolist(), weights.tolist()):
                if pd.isna(rid):
                    missing_id += 1
                    continue
                rid = str(rid)
                country = str(country) if not pd.isna(country) else "MISSING_COUNTRY"
                wave = str(wave) if not pd.isna(wave) else "MISSING_WAVE"
                local_ids.add(rid)
                module_ids[module].add(rid)
                module_id_countries[module][rid].add(country)
                if wave != "BACKGROUND":
                    module_id_waves[module][rid].add(wave)
                pair = (rid, wave)
                if pair in local_pairs:
                    duplicate_pairs += 1
                else:
                    local_pairs.add(pair)
                if pair not in module_pairs[module]:
                    module_pairs[module].add(pair)
                    group = country_wave[(module, wave, country)]
                    group["unique_respondents"] += 1

                group = country_wave[(module, wave, country)]
                group["rows"] += 1
                if weight_col:
                    if pd.isna(weight):
                        group["weight_missing_n"] += 1
                    else:
                        value = float(weight)
                        group["weight_n"] += 1
                        if value <= 0:
                            group["weight_nonpositive_n"] += 1
                        else:
                            group["weight_positive_n"] += 1
                            group["sum_weight"] += value
                            group["sum_weight_sq"] += value * value

        reports.append({
            "module": module,
            "file": filename,
            "status": "audited",
            "rows": rows,
            "unique_respondents_in_file": len(local_ids),
            "rows_missing_respondent_id": missing_id,
            "duplicate_id_wave_rows_within_file": duplicate_pairs,
            "countries": len(country_values),
            "waves": len(wave_values),
            "weight_column": weight_col,
        })

    linkage = {
        "background_unique_ids": len(module_ids["Background"]),
        "monthly_unique_ids_across_all_files": len(module_ids["Monthly"]),
        "quarterly_unique_ids": len(module_ids["Quarterly"]),
        "background_monthly_intersection": len(module_ids["Background"] & module_ids["Monthly"]),
        "background_quarterly_intersection": len(module_ids["Background"] & module_ids["Quarterly"]),
        "monthly_quarterly_intersection": len(module_ids["Monthly"] & module_ids["Quarterly"]),
        "monthly_quarterly_same_wave_id_pairs": len(module_pairs["Monthly"] & module_pairs["Quarterly"]),
        "monthly_respondent_wave_keys": len(module_pairs["Monthly"]),
        "quarterly_respondent_wave_keys": len(module_pairs["Quarterly"]),
        "background_monthly_country_mismatches": sum(
            module_id_countries["Background"][rid] != module_id_countries["Monthly"][rid]
            for rid in module_ids["Background"] & module_ids["Monthly"]
        ),
        "background_quarterly_country_mismatches": sum(
            module_id_countries["Background"][rid] != module_id_countries["Quarterly"][rid]
            for rid in module_ids["Background"] & module_ids["Quarterly"]
        ),
        "monthly_quarterly_country_mismatches": sum(
            module_id_countries["Monthly"][rid] != module_id_countries["Quarterly"][rid]
            for rid in module_ids["Monthly"] & module_ids["Quarterly"]
        ),
        "monthly_ids_in_multiple_waves": sum(len(v) > 1 for v in module_id_waves["Monthly"].values()),
        "quarterly_ids_in_multiple_waves": sum(len(v) > 1 for v in module_id_waves["Quarterly"].values()),
        "monthly_ids_in_multiple_countries": sum(len(v) > 1 for v in module_id_countries["Monthly"].values()),
        "quarterly_ids_in_multiple_countries": sum(len(v) > 1 for v in module_id_countries["Quarterly"].values()),
    }

    groups = []
    for (module, wave, country), item in sorted(country_wave.items()):
        sum_w = item["sum_weight"]
        sum_w2 = item["sum_weight_sq"]
        groups.append({
            "module": module,
            "wave": wave,
            "country": country,
            "rows": item["rows"],
            "unique_respondents": item["unique_respondents"],
            "weight_column": {"Monthly": "wgt", "Quarterly": "wgt_q"}.get(module),
            "weight_n": item["weight_n"],
            "weight_positive_n": item["weight_positive_n"],
            "weight_missing_n": item["weight_missing_n"],
            "weight_nonpositive_n": item["weight_nonpositive_n"],
            "weight_sum": round(sum_w, 6) if item["weight_n"] else None,
            "weight_effective_sample_size_kish": round((sum_w * sum_w / sum_w2), 2) if sum_w2 > 0 else None,
        })

    report = {
        "status": "aggregate_linkage_and_weight_audit",
        "scope": "aggregate diagnostics only; respondent identifiers are transient in-memory keys and are never exported",
        "files": reports,
        "respondent_linkage": linkage,
        "country_wave_weight_diagnostics": groups,
        "critical_limits": [
            "ID overlap indicates technical linkage only; it does not establish permission or conceptual validity for a merge.",
            "Duplicate ID-wave records require investigation before building a respondent-wave panel.",
            "Kish effective sample size is a descriptive weight diagnostic, not a replacement for the CES sampling design or replicate-weight variance estimation.",
            "Background has no weight column in the audited file; no weight is inferred or borrowed.",
            "Country and wave coverage do not establish measurement invariance or questionnaire-universe equivalence.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_ces_linkage_weight_audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "files_audited": sum(x["status"] == "audited" for x in reports),
        "linkage": linkage,
        "country_wave_groups": len(groups),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: audit respondent linkage, country-wave coverage and module weights.

# 2026-12-10: extend audit with cross-module same-wave and country consistency checks.
