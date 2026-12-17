from __future__ import annotations

import json

import pandas as pd
import pytest

from research_architecture.european_bcs.build_eu27_monthly_panel import (
    CORE_COLUMNS,
    build_panel,
    monthly_coverage,
)


def _write_inputs(tmp_path):
    features_path = tmp_path / "features.csv"
    uncertainty_path = tmp_path / "uncertainty.csv"
    macro_dir = tmp_path / "macro"
    macro_dir.mkdir()

    rows = []
    for date in ["2020-01-31", "2020-02-29"]:
        for question in [2, 9]:
            rows.append({
                "date": date, "geography": "EU", "question": question,
                "balance_pp": -5.0 if question == 2 else -20.0,
                "entropy_six_normalized": 0.6 if question == 2 else 0.8,
                "entropy_five_normalized": 0.5 if question == 2 else 0.7,
                "ordinal_score_mean_equal_spacing": -0.1,
                "ordinal_score_variance_equal_spacing": 0.6,
                "dont_know_share": 0.05,
                "extreme_response_share": 0.1,
                "neutral_share": 0.4,
            })
    pd.DataFrame(rows).to_csv(features_path, index=False)

    pd.DataFrame({
        "date": ["2020-01-31", "2020-02-29"],
        "geography": ["EU", "EU"],
        "uncertainty_balance_raw": [-10.0, -11.0],
    }).to_csv(uncertainty_path, index=False)

    macro_names = [
        "sts_trtu_m.csv", "prc_hicp_minr.csv", "une_rt_m.csv", "ei_bsco_m.csv"
    ]
    for name in macro_names:
        pd.DataFrame({
            "geo_code": ["EU27_2020", "EU27_2020", "FR"],
            "time_code": ["2020-01", "2020-02", "2020-01"],
            "value": [100.0, 101.0, 99.0],
            "status": [None, None, None],
        }).to_csv(macro_dir / name, index=False)
    return features_path, uncertainty_path, macro_dir


def test_monthly_coverage_reports_gaps():
    result = monthly_coverage(pd.Series(["2020-01", "2020-03"]))
    assert result["n"] == 2
    assert result["missing_months"] == ["2020-02"]


def test_builds_eu27_common_and_uncertainty_samples(tmp_path):
    features, uncertainty, macro_dir = _write_inputs(tmp_path)
    output_dir = tmp_path / "output"
    manifest = build_panel(features, uncertainty, macro_dir, output_dir)

    panel = pd.read_csv(output_dir / "bcs_eu27_monthly_panel.csv")
    common = pd.read_csv(output_dir / "bcs_eu27_monthly_common_sample.csv")
    unc = pd.read_csv(output_dir / "bcs_eu27_monthly_uncertainty_subsample.csv")
    assert len(panel) == 2
    assert len(common) == 2
    assert len(unc) == 2
    assert set(CORE_COLUMNS).issubset(common.columns)
    assert common.loc[0, "q2_balance_pp"] == pytest.approx(-5.0)
    assert common.loc[0, "q9_entropy_six_normalized"] == pytest.approx(0.8)
    assert common.loc[0, "month_of_year"] == 1
    assert common.loc[0, "annual_aggregate_weight_update"]
    assert "EU_AGGREGATE_REVISED_TO_EU27" in common.loc[1, "bcs_break_event_flags"]
    assert set(common["bcs_distribution_admissibility"]) == {"exploratory_only_pending_break_resolution"}
    assert manifest["confirmatory_distributional_model_admissible"] is False
    assert manifest["common_sample"]["n"] == 2
    assert manifest["uncertainty_subsample"]["n"] == 2
    assert manifest["analysis_status"] == "data_alignment_only_no_forecast_lags_no_model_estimation"
    saved = json.loads((output_dir / "bcs_eu27_monthly_panel_manifest.json").read_text())
    assert saved["geography"] == "EU27_2020"


def test_missing_eu27_series_is_rejected(tmp_path):
    features, uncertainty, macro_dir = _write_inputs(tmp_path)
    data = pd.read_csv(macro_dir / "sts_trtu_m.csv")
    data.loc[data.geo_code == "EU27_2020", "geo_code"] = "EA20"
    data.to_csv(macro_dir / "sts_trtu_m.csv", index=False)
    with pytest.raises(ValueError, match="no EU27_2020 observations"):
        build_panel(features, uncertainty, macro_dir, tmp_path / "out")


def test_duplicate_macro_month_is_rejected(tmp_path):
    features, uncertainty, macro_dir = _write_inputs(tmp_path)
    data = pd.read_csv(macro_dir / "sts_trtu_m.csv")
    data = pd.concat([data, data.iloc[[0]]], ignore_index=True)
    data.to_csv(macro_dir / "sts_trtu_m.csv", index=False)
    with pytest.raises(ValueError, match="duplicate EU27_2020 monthly observations"):
        build_panel(features, uncertainty, macro_dir, tmp_path / "out")
