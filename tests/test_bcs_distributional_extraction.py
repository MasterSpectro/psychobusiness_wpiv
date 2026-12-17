from __future__ import annotations

import io
import zipfile

import numpy as np
import pandas as pd
import pytest

from research_architecture.european_bcs.extract_consumer_distributions import (
    CATEGORIES,
    distributional_features,
    extract_archive,
    extract_uncertainty_archive,
)


def test_uniform_six_category_distribution():
    result = distributional_features(np.repeat(100.0 / 6.0, 6))
    assert result["entropy_six_normalized"] == pytest.approx(1.0)
    assert result["entropy_five_normalized"] == pytest.approx(1.0)
    assert result["balance_pp"] == pytest.approx(0.0)
    assert result["ordinal_score_mean_equal_spacing"] == pytest.approx(0.0)
    assert result["ordinal_score_variance_equal_spacing"] == pytest.approx(2.0)
    assert result["dont_know_share"] == pytest.approx(1.0 / 6.0)


@pytest.mark.parametrize(
    "shares",
    [
        [20, 20, 20, 20, 20, -1],
        [20, 20, 20, 20, 20, 20],
        [np.nan, 20, 20, 20, 10, 10],
        [0, 0, 0, 0, 0, 100],
    ],
)
def test_invalid_response_share_vectors_are_rejected(shares):
    with pytest.raises(ValueError):
        distributional_features(np.asarray(shares, dtype=float))


def _synthetic_workbook_bytes():
    dates = ["2000-01-31", "2000-02-29"]
    frames = {}
    for question, sheet in [(2, "CONSUMERS (1,2,3,4,5)"), (9, "CONSUMERS (6,7,9,12)")]:
        data = {"date": dates, "unused": [None, None]}
        for geography in ("EU", "EA"):
            for category, values in zip(CATEGORIES, ([10, 20], [20, 20], [30, 20], [20, 20], [10, 10], [10, 10])):
                data[f"CONS.{geography}.TOT.{question}.{category}.M"] = values
        frames[sheet] = pd.DataFrame(data)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        for sheet, frame in frames.items():
            frame.to_excel(writer, sheet_name=sheet, index=False)
    return buffer.getvalue()


def test_extracts_two_questions_for_eu_and_ea(tmp_path):
    archive_path = tmp_path / "synthetic_bcs.zip"
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "datashares_consumers_nsa_m_nace2.xlsx",
            _synthetic_workbook_bytes(),
        )

    uncertainty_path = tmp_path / "synthetic_uncertainty.zip"
    uncertainty_frame = pd.DataFrame({
        "date": ["2019-04-30", "2019-05-31"],
        "CONS.EU.TOT.UNC.B.M": [-19.7, -18.8],
        "CONS.EA.TOT.UNC.B.M": [-9.5, -8.2],
    })
    uncertainty_buffer = io.BytesIO()
    with pd.ExcelWriter(uncertainty_buffer, engine="openpyxl") as writer:
        uncertainty_frame.to_excel(writer, sheet_name="CONSUMER", index=False)
    with zipfile.ZipFile(uncertainty_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("surveys_uncertainty_nsa_nace2.xlsx", uncertainty_buffer.getvalue())

    output_dir = tmp_path / "derived"
    manifest = extract_archive(archive_path, output_dir, uncertainty_path)

    features = pd.read_csv(output_dir / "bcs_consumer_distributional_features.csv")
    shares = pd.read_csv(output_dir / "bcs_consumer_response_shares_long.csv")
    assert manifest["feature_rows"] == 8
    assert manifest["share_rows"] == 48
    assert set(features["geography"]) == {"EU", "EA"}
    assert set(features["question"]) == {2, 9}
    assert len(shares) == 48
    assert features["date"].min() == "2000-01-31"
    assert features["date"].max() == "2000-02-29"
    assert manifest["official_uncertainty_benchmark"]["rows"] == 4
    assert "bcs_consumer_uncertainty_balance.csv" in manifest["outputs"]
    assert (output_dir / "bcs_consumer_uncertainty_balance.csv").exists()

def test_rounding_tolerance_is_normalised_before_feature_calculation():
    result = distributional_features(np.array([10.0, 20.0, 30.0, 20.0, 10.0, 9.4]))
    assert result["share_sum_pct"] == pytest.approx(99.4)
    assert result["balance_pp"] == pytest.approx(0.0)
    assert 0.0 <= result["entropy_six_normalized"] <= 1.0

def test_extracts_official_uncertainty_balance_for_eu_and_ea(tmp_path):
    archive_path = tmp_path / "synthetic_uncertainty.zip"
    frame = pd.DataFrame({
        "date": ["2019-04-30", "2019-05-31"],
        "CONS.EU.TOT.UNC.B.M": [-19.7, -18.8],
        "CONS.EA.TOT.UNC.B.M": [-9.5, -8.2],
    })
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        frame.to_excel(writer, sheet_name="CONSUMER", index=False)
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("surveys_uncertainty_nsa_nace2.xlsx", buffer.getvalue())

    output_dir = tmp_path / "derived"
    output_dir.mkdir()
    manifest = extract_uncertainty_archive(archive_path, output_dir)
    result = pd.read_csv(output_dir / "bcs_consumer_uncertainty_balance.csv")
    assert manifest["rows"] == 4
    assert set(result["geography"]) == {"EU", "EA"}
    assert result["date"].min() == "2019-04-30"
    assert result["date"].max() == "2019-05-31"
