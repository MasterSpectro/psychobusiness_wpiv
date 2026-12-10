#!/usr/bin/env python3
"""Validate CES subjective probability vectors using aggregate-only diagnostics."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FILES = [
    "ecb.CES_data_2022_monthly.en.csv",
    "ecb.CES_data_2023_monthly.en.csv",
    "ecb.CES_data_2024_monthly.en.csv",
    "ecb.CES_data_2025_monthly.en.csv",
    "ecb.CES_data_2026_monthly.en.csv",
]
FAMILIES = {
    "price_expectation_old_8_bins": ("c1150", 8),
    "price_expectation_new_10_bins": ("c1152", 10),
    "income_expectation_old_8_bins": ("c3250", 8),
    "income_expectation_new_10_bins": ("c3251", 10),
}
CHUNK = 50000


def main() -> None:
    grouped_results = []
    file_results = []
    group_acc = {}
    for filename in FILES:
        path = RAW / filename
        if not path.exists():
            file_results.append({"file": filename, "status": "missing"})
            continue
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        family_columns = {
            family: [f"{prefix}_{i}" for i in range(1, n + 1)]
            for family, (prefix, n) in FAMILIES.items()
        }
        available = {
            family: cols for family, cols in family_columns.items()
            if all(col in header for col in cols)
        }
        usecols = [c for c in ["a0020", "a0030"] if c in header]
        for cols in available.values():
            usecols.extend(cols)
        usecols = list(dict.fromkeys(usecols))
        totals = {
            family: {
                "rows": 0, "complete_vector_n": 0, "non_numeric_rows": 0,
                "range_violation_rows": 0, "sum_within_0_5pp_n": 0,
                "sum_within_1pp_n": 0, "sum_within_2pp_n": 0,
                "sum_values": [],
            }
            for family in available
        }
        for chunk in pd.read_csv(path, usecols=usecols, dtype=str, chunksize=CHUNK, low_memory=False):
            country = chunk["a0020"].astype("string").str.strip().fillna("MISSING_COUNTRY")
            wave = chunk["a0030"].astype("string").str.strip().fillna("MISSING_WAVE")
            for family, cols in available.items():
                raw = chunk[cols].astype("string").apply(lambda col: col.str.strip())
                present = raw.notna() & raw.ne("")
                numeric = raw.apply(pd.to_numeric, errors="coerce")
                complete = numeric.notna().all(axis=1)
                nonnumeric = (present & numeric.isna()).any(axis=1)
                range_bad = ((numeric < 0) | (numeric > 100)).any(axis=1)
                row_sum = numeric.sum(axis=1, min_count=len(cols))
                base = pd.DataFrame({
                    "country": country,
                    "wave": wave,
                    "complete": complete.astype("int64"),
                    "non_numeric": nonnumeric.astype("int64"),
                    "range_violation": range_bad.astype("int64"),
                    "sum": row_sum,
                    "sum_zero": (row_sum == 0).fillna(False).astype("int64"),
                    "sum_below_99": (row_sum < 99).fillna(False).astype("int64"),
                    "sum_99_to_101": ((row_sum >= 99) & (row_sum <= 101)).fillna(False).astype("int64"),
                    "sum_above_101": (row_sum > 101).fillna(False).astype("int64"),
                    "sum_exact_100": (row_sum == 100).fillna(False).astype("int64"),
                })
                agg = base.groupby(["country", "wave"], dropna=False).agg(
                    rows=("complete", "size"),
                    complete_vector_n=("complete", "sum"),
                    non_numeric_rows=("non_numeric", "sum"),
                    range_violation_rows=("range_violation", "sum"),
                    sum_within_0_5pp_n=("sum", lambda x: int(((x - 100).abs() <= 0.5).sum())),
                    sum_within_1pp_n=("sum", lambda x: int(((x - 100).abs() <= 1.0).sum())),
                    sum_within_2pp_n=("sum", lambda x: int(((x - 100).abs() <= 2.0).sum())),
                    sum_zero_n=("sum_zero", "sum"),
                    sum_below_99_n=("sum_below_99", "sum"),
                    sum_99_to_101_n=("sum_99_to_101", "sum"),
                    sum_above_101_n=("sum_above_101", "sum"),
                    sum_exact_100_n=("sum_exact_100", "sum"),
                    sum_min=("sum", "min"),
                    sum_mean=("sum", "mean"),
                    sum_median=("sum", "median"),
                    sum_max=("sum", "max"),
                ).reset_index()
                for _, row in agg.iterrows():
                    key = (family, str(row["country"]), str(row["wave"]))
                    target = group_acc.setdefault(key, {
                        "rows": 0, "complete_vector_n": 0, "non_numeric_rows": 0,
                        "range_violation_rows": 0, "sum_within_0_5pp_n": 0,
                        "sum_within_1pp_n": 0, "sum_within_2pp_n": 0,
                        "sum_zero_n": 0, "sum_below_99_n": 0,
                        "sum_99_to_101_n": 0, "sum_above_101_n": 0,
                        "sum_exact_100_n": 0,
                        "valid_probability_vector_n": 0,
                        "sum_values": [],
                    })
                    for field in ("rows", "complete_vector_n", "non_numeric_rows", "range_violation_rows",
                                  "sum_within_0_5pp_n", "sum_within_1pp_n", "sum_within_2pp_n",
                                  "sum_zero_n", "sum_below_99_n", "sum_99_to_101_n",
                                  "sum_above_101_n", "sum_exact_100_n"):
                        target[field] += int(row[field])
                    # Group statistics are recomputed from complete vector sums.
                    sums = base.loc[
                        (base["country"] == row["country"]) &
                        (base["wave"] == row["wave"]), "sum"
                    ].dropna()
                    target["sum_values"].extend(sums.astype(float).tolist())
                    valid_mask = complete & (~range_bad) & ((row_sum - 100).abs() <= 1.0)
                    target["valid_probability_vector_n"] += int((valid_mask & (country == row["country"]) & (wave == row["wave"])).sum())

                t = totals[family]
                t["rows"] += len(chunk)
                t["complete_vector_n"] += int(complete.sum())
                t["non_numeric_rows"] += int(nonnumeric.sum())
                t["range_violation_rows"] += int(range_bad.sum())
                t["sum_within_0_5pp_n"] += int(((row_sum - 100).abs() <= 0.5).sum())
                t["sum_within_1pp_n"] += int(((row_sum - 100).abs() <= 1.0).sum())
                t["sum_within_2pp_n"] += int(((row_sum - 100).abs() <= 2.0).sum())
                t["sum_zero_n"] = t.get("sum_zero_n", 0) + int((row_sum == 0).sum())
                t["sum_below_99_n"] = t.get("sum_below_99_n", 0) + int((row_sum < 99).sum())
                t["sum_99_to_101_n"] = t.get("sum_99_to_101_n", 0) + int(((row_sum >= 99) & (row_sum <= 101)).sum())
                t["sum_above_101_n"] = t.get("sum_above_101_n", 0) + int((row_sum > 101).sum())
                t["sum_exact_100_n"] = t.get("sum_exact_100_n", 0) + int((row_sum == 100).sum())
                t["valid_probability_vector_n"] = t.get("valid_probability_vector_n", 0) + int((complete & (~range_bad) & ((row_sum - 100).abs() <= 1.0)).sum())
                t["sum_values"].extend(row_sum.dropna().astype(float).tolist())

        for family, t in totals.items():
            vals = pd.Series(t.pop("sum_values"), dtype="float64")
            complete_n = t["complete_vector_n"]
            file_results.append({
                "file": filename,
                "family": family,
                **t,
                "incomplete_vector_n": max(0, t["rows"] - complete_n),
                "sum_min": float(vals.min()) if len(vals) else None,
                "sum_mean": round(float(vals.mean()), 6) if len(vals) else None,
                "sum_median": round(float(vals.median()), 6) if len(vals) else None,
                "sum_max": float(vals.max()) if len(vals) else None,
                "sum_within_1pp_pct_of_complete": round(100 * t["sum_within_1pp_n"] / complete_n, 4) if complete_n else None,
                "valid_probability_vector_pct_of_complete": round(100 * t["valid_probability_vector_n"] / complete_n, 4) if complete_n else None,
            })

    for (family, country, wave), item in sorted(group_acc.items()):
        vals = pd.Series(item.pop("sum_values"), dtype="float64")
        complete_n = item["complete_vector_n"]
        grouped_results.append({
            "family": family,
            "country": country,
            "wave": wave,
            **item,
            "incomplete_vector_n": max(0, item["rows"] - complete_n),
            "sum_min": float(vals.min()) if len(vals) else None,
            "sum_mean": round(float(vals.mean()), 6) if len(vals) else None,
            "sum_median": round(float(vals.median()), 6) if len(vals) else None,
            "sum_max": float(vals.max()) if len(vals) else None,
            "sum_within_1pp_pct_of_complete": round(100 * item["sum_within_1pp_n"] / complete_n, 4) if complete_n else None,
            "valid_probability_vector_pct_of_complete": round(100 * item["valid_probability_vector_n"] / complete_n, 4) if complete_n else None,
        })

    report = {
        "status": "aggregate_probability_vector_validation",
        "scope": "row-level probability vectors are inspected in memory; only aggregate diagnostics are exported",
        "assumption_under_test": "Each component is a probability percentage in [0,100] and each complete vector should sum to 100; this is validated, not presumed.",
        "families": {k: {"prefix": v[0], "bins": v[1]} for k, v in FAMILIES.items()},
        "file_summaries": file_results,
        "country_wave_summaries": grouped_results,
        "critical_limits": [
            "A sum-to-100 check does not establish that bins or question wording are comparable across questionnaire versions.",
            "Open-ended tail bins require explicit assumptions before expected-value or variance features are constructed.",
            "No derived expectation score, index, factor or respondent-level output is produced.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_ces_probability_vector_audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "files": len(FILES),
        "family_file_summaries": len(file_results),
        "country_wave_groups": len(grouped_results),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: validate all probability-bin vectors before deriving expectation moments.

# 2026-12-10: summarize zero, sub-100 and over-100 probability-vector totals.
