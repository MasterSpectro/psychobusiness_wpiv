#!/usr/bin/env python3
"""Align EU BCS consumer-response distributions with EU27 Eurostat monthly series.

This creates auditable analysis-ready data only. It does not apply forecast lags,
fit models, estimate causal effects, or make predictions.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

EUROSTAT_GEO = "EU27_2020"
MACRO_FILES = {
    "retail_volume_index": ("sts_trtu_m.csv", "retail_status"),
    "hicp_annual_rate": ("prc_hicp_minr.csv", "hicp_status"),
    "unemployment_rate": ("une_rt_m.csv", "unemployment_status"),
    "consumer_confidence": ("ei_bsco_m.csv", "cci_status"),
}
CORE_COLUMNS = [
    "retail_volume_index",
    "hicp_annual_rate",
    "unemployment_rate",
    "consumer_confidence",
    "q2_balance_pp",
    "q9_balance_pp",
    "q2_entropy_six_normalized",
    "q9_entropy_six_normalized",
]

# Event dates are taken from the official INFO sheets. They are warnings, not
# automatic corrections to the detailed response-share distributions.
BREAK_EVENTS = {
    "2018-01": ["POLAND_PROVIDER_CHANGE_POTENTIAL_DISTRIBUTION_BREAK"],
    "2019-01": ["CCI_COMPOSITION_REVISED"],
    "2019-05": ["GERMANY_FINLAND_SHARES_NOT_REVISED"],
    "2020-02": ["EU_AGGREGATE_REVISED_TO_EU27"],
    "2020-04": ["COVID_SURVEY_MODE_CHANGES"],
    "2020-11": ["SWEDEN_SHARES_NOT_REVISED"],
    "2021-01": ["ITALY_CONSUMER_WEIGHTING_REVISED"],
    "2024-04": ["ROMANIA_DISTRIBUTION_SHARES_NOT_RESTORED"],
    "2024-10": ["SPAIN_CONSUMER_SURVEY_SUSPENDED"],
    "2025-05": ["SPAIN_DISTRIBUTION_SHARES_NOT_RESTORED"],
    "2026-05": ["ESTONIA_DISTRIBUTION_DATA_NOT_RESTORED", "CROATIA_METHOD_CHANGE_CORRECTED_VERIFY"],
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def monthly_coverage(months: pd.Series) -> dict:
    periods = pd.PeriodIndex(months.astype(str), freq="M")
    if periods.duplicated().any():
        raise ValueError("Duplicate monthly observations detected.")
    if len(periods) == 0:
        raise ValueError("No monthly observations found.")
    expected = pd.period_range(periods.min(), periods.max(), freq="M")
    return {
        "n": int(len(periods)),
        "start": str(periods.min()),
        "end": str(periods.max()),
        "missing_months": [str(x) for x in expected.difference(periods)],
    }


def read_eurostat_series(macro_dir: Path, value_name: str, status_name: str) -> tuple[pd.DataFrame, dict]:
    filename, _ = MACRO_FILES[value_name]
    path = macro_dir / filename
    frame = pd.read_csv(path)
    required = {"geo_code", "time_code", "value", "status"}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"{filename}: missing columns {missing}")
    frame = frame.loc[frame["geo_code"] == EUROSTAT_GEO].copy()
    if frame.empty:
        raise ValueError(f"{filename}: no {EUROSTAT_GEO} observations.")
    frame["month"] = pd.PeriodIndex(frame["time_code"].astype(str), freq="M").astype(str)
    if frame["month"].duplicated().any():
        raise ValueError(f"{filename}: duplicate {EUROSTAT_GEO} monthly observations.")
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce")
    if frame["value"].isna().any():
        raise ValueError(f"{filename}: missing or non-numeric values for {EUROSTAT_GEO}.")
    coverage = monthly_coverage(frame["month"])
    flags = frame[status_name] if status_name in frame.columns else frame["status"]
    coverage["status_flag_counts"] = {
        str(k): int(v) for k, v in flags.fillna("").value_counts().items()
    }
    output = frame[["month", "value", "status"]].rename(
        columns={"value": value_name, "status": status_name}
    )
    return output, {
        "file": filename,
        "sha256": sha256_file(path),
        "coverage": coverage,
    }


def build_panel(features_path: Path, uncertainty_path: Path, macro_dir: Path, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    features = pd.read_csv(features_path)
    required_features = {
        "date", "geography", "question", "balance_pp",
        "entropy_six_normalized", "entropy_five_normalized",
        "ordinal_score_variance_equal_spacing", "dont_know_share",
        "extreme_response_share", "neutral_share",
    }
    missing = sorted(required_features.difference(features.columns))
    if missing:
        raise ValueError(f"Distributional feature file is missing columns: {missing}")
    features = features.loc[features["geography"] == "EU"].copy()
    if features.empty:
        raise ValueError("No EU aggregate response-distribution features found.")
    features["month"] = pd.to_datetime(features["date"]).dt.to_period("M").astype(str)
    if features.duplicated(["month", "question"]).any():
        raise ValueError("Duplicate EU question-month feature rows.")
    metric_columns = [
        "balance_pp", "entropy_six_normalized", "entropy_five_normalized",
        "ordinal_score_mean_equal_spacing", "ordinal_score_variance_equal_spacing",
        "dont_know_share", "extreme_response_share", "neutral_share",
    ]
    absent_metrics = sorted(set(metric_columns).difference(features.columns))
    if absent_metrics:
        raise ValueError(f"Distributional feature file is missing metrics: {absent_metrics}")
    wide_parts = []
    for metric in metric_columns:
        wide = features.pivot(index="month", columns="question", values=metric)
        if 2 not in wide.columns or 9 not in wide.columns:
            raise ValueError(f"Both Q2 and Q9 are required for metric {metric}.")
        wide = wide[[2, 9]].rename(columns={
            2: f"q2_{metric}",
            9: f"q9_{metric}",
        })
        wide_parts.append(wide)
    features_wide = pd.concat(wide_parts, axis=1).reset_index()
    features_coverage = monthly_coverage(features_wide["month"])

    uncertainty = pd.read_csv(uncertainty_path)
    required_uncertainty = {"date", "geography", "uncertainty_balance_raw"}
    missing = sorted(required_uncertainty.difference(uncertainty.columns))
    if missing:
        raise ValueError(f"Uncertainty file is missing columns: {missing}")
    uncertainty = uncertainty.loc[uncertainty["geography"] == "EU"].copy()
    if uncertainty.empty:
        raise ValueError("No EU official consumer uncertainty balance found.")
    uncertainty["month"] = pd.to_datetime(uncertainty["date"]).dt.to_period("M").astype(str)
    if uncertainty["month"].duplicated().any():
        raise ValueError("Duplicate EU uncertainty months.")
    uncertainty["uncertainty_balance_raw"] = pd.to_numeric(
        uncertainty["uncertainty_balance_raw"], errors="coerce"
    )
    if uncertainty["uncertainty_balance_raw"].isna().any():
        raise ValueError("EU uncertainty balance contains missing/non-numeric values.")
    uncertainty = uncertainty[["month", "uncertainty_balance_raw"]]
    uncertainty_coverage = monthly_coverage(uncertainty["month"])

    panel = features_wide.merge(uncertainty, on="month", how="left", validate="one_to_one")
    macro_audit = {}
    for value_name, (filename, status_name) in MACRO_FILES.items():
        series, audit = read_eurostat_series(macro_dir, value_name, status_name)
        panel = panel.merge(series, on="month", how="left", validate="one_to_one")
        macro_audit[value_name] = audit

    panel["month_of_year"] = pd.PeriodIndex(panel["month"], freq="M").month
    panel["bcs_break_event_flags"] = panel["month"].map(
        lambda month: ";".join(BREAK_EVENTS.get(month, []))
    )
    panel["annual_aggregate_weight_update"] = panel["month"].map(
        lambda month: str(month).endswith("-01") and int(str(month)[:4]) >= 2007
    )
    panel["bcs_distribution_admissibility"] = "exploratory_only_pending_break_resolution"
    panel = panel.sort_values("month").reset_index(drop=True)
    common = panel.dropna(subset=CORE_COLUMNS).copy()
    uncertainty_sample = common.dropna(subset=["uncertainty_balance_raw"]).copy()

    panel_path = output_dir / "bcs_eu27_monthly_panel.csv"
    common_path = output_dir / "bcs_eu27_monthly_common_sample.csv"
    uncertainty_sample_path = output_dir / "bcs_eu27_monthly_uncertainty_subsample.csv"
    panel.to_csv(panel_path, index=False)
    common.to_csv(common_path, index=False)
    uncertainty_sample.to_csv(uncertainty_sample_path, index=False)

    manifest = {
        "geography": EUROSTAT_GEO,
        "survey_aggregate": "EU",
        "created_at_utc": pd.Timestamp.now(tz="UTC").isoformat(),
        "input_sha256": {
            "distributional_features": sha256_file(features_path),
            "uncertainty_balance": sha256_file(uncertainty_path),
        },
        "macro_series": macro_audit,
        "distributional_features_coverage": features_coverage,
        "official_uncertainty_coverage": uncertainty_coverage,
        "panel_coverage": monthly_coverage(panel["month"]),
        "common_sample": {
            "n": int(len(common)),
            "start": str(common["month"].min()) if len(common) else None,
            "end": str(common["month"].max()) if len(common) else None,
            "required_columns": CORE_COLUMNS,
        },
        "uncertainty_subsample": {
            "n": int(len(uncertainty_sample)),
            "start": str(uncertainty_sample["month"].min()) if len(uncertainty_sample) else None,
            "end": str(uncertainty_sample["month"].max()) if len(uncertainty_sample) else None,
        },
        "outputs": [panel_path.name, common_path.name, uncertainty_sample_path.name],
        "availability_lags_months_provisional": {
            "bcs_q2_q9": 0,
            "consumer_confidence_secondary": 0,
            "hicp_eu": 1,
            "unemployment_eu": 2,
            "retail_volume_latest_available": 2,
        },
        "analysis_status": "data_alignment_only_no_forecast_lags_no_model_estimation",
        "confirmatory_distributional_model_admissible": False,
        "blocking_reason": "Official BCS INFO notes document unresolved or incompletely restored detailed response-share breaks; see docs/BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md.",
        "break_events": BREAK_EVENTS,
        "annual_weight_update_flag": "January observations from 2007 onward are flagged; official notes state aggregate weights are updated annually.",
        "limitations": [
            "This is an aggregate EU monthly series, not individual microdata or a country panel.",
            "The BCS response-share features are non-seasonally adjusted.",
            "EU/EA membership and weights changed historically; break analysis remains required.",
            "Eurostat inputs are latest revised values, not historical real-time vintages.",
            "The official CCI was redesigned in January 2019.",
            "The official uncertainty balance is a shorter secondary benchmark.",
            "No causal interpretation or predictive performance is computed by this script.",
        ],
    }
    manifest_path = output_dir / "bcs_eu27_monthly_panel_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "panel_rows": len(panel),
        "common_sample_rows": len(common),
        "common_sample_start": manifest["common_sample"]["start"],
        "common_sample_end": manifest["common_sample"]["end"],
        "uncertainty_rows": len(uncertainty_sample),
        "output_dir": str(output_dir),
    }))
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--features", type=Path, required=True)
    parser.add_argument("--uncertainty", type=Path, required=True)
    parser.add_argument("--macro-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    build_panel(args.features, args.uncertainty, args.macro_dir, args.output_dir)


if __name__ == "__main__":
    main()
