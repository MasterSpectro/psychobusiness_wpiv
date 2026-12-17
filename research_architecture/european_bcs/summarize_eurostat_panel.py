#!/usr/bin/env python3
"""Create reproducible per-series and per-geography coverage audits for Eurostat BCS CSVs."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import pandas as pd

KEYS = ["freq_code", "indic_code", "s_adj_code", "unit_code", "geo_code"]


def build_coverage(frame: pd.DataFrame):
    required = set(KEYS + ["time_code", "value"])
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    duplicate_keys = int(frame.duplicated(KEYS + ["time_code"]).sum())
    records = []
    for key, group in frame.groupby(KEYS, dropna=False, sort=True):
        freq, indic, seasonal, unit, geo = key
        periods = pd.PeriodIndex(group["time_code"].astype(str), freq="Q" if freq == "Q" else "M")
        unique_periods = periods.unique().sort_values()
        first = unique_periods[0] if len(unique_periods) else None
        last = unique_periods[-1] if len(unique_periods) else None
        expected = int(last.ordinal - first.ordinal + 1) if first is not None else 0
        value_count = int(pd.to_numeric(group["value"], errors="coerce").notna().sum())
        records.append({
            "freq_code": freq,
            "indic_code": indic,
            "s_adj_code": seasonal,
            "unit_code": unit,
            "geo_code": geo,
            "indic_label": group["indic_label"].dropna().iloc[0] if "indic_label" in group and group["indic_label"].notna().any() else None,
            "geo_label": group["geo_label"].dropna().iloc[0] if "geo_label" in group and group["geo_label"].notna().any() else None,
            "s_adj_label": group["s_adj_label"].dropna().iloc[0] if "s_adj_label" in group and group["s_adj_label"].notna().any() else None,
            "first_observation": str(first) if first is not None else None,
            "last_observation": str(last) if last is not None else None,
            "n_observations": value_count,
            "n_distinct_periods": int(len(unique_periods)),
            "n_expected_periods_between_first_last": expected,
            "n_missing_periods_between_first_last": max(0, expected - len(unique_periods)),
        })
    coverage = pd.DataFrame(records)
    overlap = []
    for geo, group in coverage.groupby("geo_code", sort=True):
        firsts = pd.PeriodIndex(group["first_observation"].dropna(), freq="Q" if group["freq_code"].iloc[0] == "Q" else "M")
        lasts = pd.PeriodIndex(group["last_observation"].dropna(), freq="Q" if group["freq_code"].iloc[0] == "Q" else "M")
        expected_series = int(frame.loc[frame["geo_code"] == geo, "indic_code"].nunique() *
                              frame.loc[frame["geo_code"] == geo, "s_adj_code"].nunique())
        overlap.append({
            "geo_code": geo,
            "geo_label": group["geo_label"].dropna().iloc[0] if group["geo_label"].notna().any() else None,
            "n_series_observed": int(len(group)),
            "n_series_expected_from_dimensions": expected_series,
            "common_start_envelope": str(firsts.max()) if len(firsts) else None,
            "common_end_envelope": str(lasts.min()) if len(lasts) else None,
            "n_series_with_internal_gaps": int((group["n_missing_periods_between_first_last"] > 0).sum()),
            "max_internal_missing_periods": int(group["n_missing_periods_between_first_last"].max()) if len(group) else 0,
        })
    return coverage, pd.DataFrame(overlap), duplicate_keys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--coverage", type=Path, required=True)
    parser.add_argument("--geo-overlap", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    frame = pd.read_csv(args.input)
    coverage, overlap, duplicates = build_coverage(frame)
    args.coverage.parent.mkdir(parents=True, exist_ok=True)
    coverage.to_csv(args.coverage, index=False)
    overlap.to_csv(args.geo_overlap, index=False)
    summary = {
        "input_file": args.input.name,
        "n_observations": int(pd.to_numeric(frame["value"], errors="coerce").notna().sum()),
        "n_geographies": int(frame["geo_code"].nunique()),
        "n_indicators": int(frame["indic_code"].nunique()),
        "n_seasonal_adjustment_modes": int(frame["s_adj_code"].nunique()),
        "n_time_periods": int(frame["time_code"].nunique()),
        "first_time_period": str(frame["time_code"].min()),
        "last_time_period": str(frame["time_code"].max()),
        "n_series": int(len(coverage)),
        "n_duplicate_series_time_keys": duplicates,
        "n_series_with_internal_gaps": int((coverage["n_missing_periods_between_first_last"] > 0).sum()),
        "coverage_csv": args.coverage.name,
        "geography_overlap_csv": args.geo_overlap.name,
    }
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
