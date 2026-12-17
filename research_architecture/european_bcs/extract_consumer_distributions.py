#!/usr/bin/env python3
"""Extract aggregate EU/EA consumer response distributions from the official BCS workbook.

This is a measurement transformation only. It does not estimate models or infer
individual-level psychological states from aggregate time series.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

CATEGORIES = ("PP", "P", "E", "M", "MM", "N")
GEOGRAPHIES = ("EU", "EA")
QUESTIONS = {
    2: "CONSUMERS (1,2,3,4,5)",
    9: "CONSUMERS (6,7,9,12)",
}
SCORES = np.array([2.0, 1.0, 0.0, -1.0, -2.0])


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _monthly_coverage(dates: pd.Series) -> dict:
    periods = pd.PeriodIndex(pd.to_datetime(dates), freq="M")
    if periods.duplicated().any():
        raise ValueError("Duplicate monthly observations detected.")
    expected = pd.period_range(periods.min(), periods.max(), freq="M")
    missing = expected.difference(periods)
    return {
        "n": int(len(periods)),
        "date_min": str(periods.min()),
        "date_max": str(periods.max()),
        "missing_months": [str(period) for period in missing],
    }


def distributional_features(shares: np.ndarray) -> dict[str, float]:
    """Return descriptive features for six ordered response shares (percent)."""
    values = np.asarray(shares, dtype=float)
    if values.shape != (6,) or not np.isfinite(values).all():
        raise ValueError("Exactly six finite response shares are required.")
    if (values < 0).any() or (values > 100).any():
        raise ValueError("Response shares must lie between 0 and 100.")
    total = float(values.sum())
    if not 99.0 <= total <= 101.0:
        raise ValueError(f"Response shares must sum to 100 within rounding tolerance; got {total:.4f}.")
    p = values / total
    entropy6 = float(-np.sum(np.where(p > 0, p * np.log(np.where(p > 0, p, 1.0)), 0.0)))
    substantive_total = float(p[:5].sum())
    if substantive_total <= 0:
        raise ValueError("At least one substantive response category must have positive share.")
    p5 = p[:5] / substantive_total
    entropy5 = float(-np.sum(np.where(p5 > 0, p5 * np.log(np.where(p5 > 0, p5, 1.0)), 0.0)))
    ordinal_mean = float(np.dot(p5, SCORES))
    ordinal_variance = float(np.dot(p5, (SCORES - ordinal_mean) ** 2))
    return {
        "share_sum_pct": total,
        "balance_pp": float(100.0 * (p[0] + p[1] - p[3] - p[4])),
        "entropy_six_nats": entropy6,
        "entropy_six_normalized": entropy6 / float(np.log(6.0)),
        "entropy_five_normalized": entropy5 / float(np.log(5.0)),
        "ordinal_score_mean_equal_spacing": ordinal_mean,
        "ordinal_score_variance_equal_spacing": ordinal_variance,
        "dont_know_share": float(p[5]),
        "extreme_response_share": float(p[0] + p[4]),
        "neutral_share": float(p[2]),
    }


def _find_member(archive: zipfile.ZipFile) -> str:
    candidates = [
        name for name in archive.namelist()
        if Path(name).name == "datashares_consumers_nsa_m_nace2.xlsx"
    ]
    if len(candidates) != 1:
        raise ValueError(
            "Expected exactly one datashares_consumers_nsa_m_nace2.xlsx "
            f"member; found {len(candidates)}."
        )
    return candidates[0]


def extract_uncertainty_archive(archive_path: Path, output_dir: Path) -> dict:
    """Extract the official EU/EA consumer uncertainty balance (secondary benchmark)."""
    with zipfile.ZipFile(archive_path) as archive:
        candidates = [name for name in archive.namelist() if Path(name).name == "surveys_uncertainty_nsa_nace2.xlsx"]
        if len(candidates) != 1:
            raise ValueError(f"Expected one uncertainty workbook; found {len(candidates)}.")
        member = candidates[0]
        workbook_bytes = archive.read(member)
    workbook = pd.ExcelFile(io.BytesIO(workbook_bytes), engine="openpyxl")
    if "CONSUMER" not in workbook.sheet_names:
        raise ValueError("Uncertainty workbook is missing the CONSUMER worksheet.")
    frame = pd.read_excel(workbook, sheet_name="CONSUMER")
    date_col = frame.columns[0]
    dates = pd.to_datetime(frame[date_col], errors="coerce")
    if dates.isna().any():
        raise ValueError("Uncertainty workbook contains unparseable dates.")
    rows = []
    for geography in GEOGRAPHIES:
        column = f"CONS.{geography}.TOT.UNC.B.M"
        if column not in frame.columns:
            raise ValueError(f"Uncertainty workbook is missing {column}.")
        values = pd.to_numeric(frame[column], errors="coerce")
        for date, value in zip(dates, values):
            if pd.notna(value):
                if not -100 <= float(value) <= 100:
                    raise ValueError(f"Uncertainty balance outside [-100, 100]: {value}.")
                rows.append({"date": date.date().isoformat(), "geography": geography,
                             "uncertainty_balance_raw": float(value)})
    result = pd.DataFrame(rows).sort_values(["geography", "date"])
    if result.empty:
        raise ValueError("No EU/EA consumer uncertainty observations found.")
    coverage_by_geography = {
        geography: _monthly_coverage(pd.to_datetime(group["date"]))
        for geography, group in result.groupby("geography")
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "bcs_consumer_uncertainty_balance.csv"
    result.to_csv(output_path, index=False)
    return {
        "source_archive": archive_path.name,
        "source_archive_sha256": sha256_file(archive_path),
        "source_workbook_member": member,
        "source_workbook_sha256": hashlib.sha256(workbook_bytes).hexdigest(),
        "rows": int(len(result)),
        "date_min": str(result["date"].min()),
        "date_max": str(result["date"].max()),
        "coverage_by_geography": coverage_by_geography,
        "output": output_path.name,
        "notes": [
            "This is the official BCS Consumer Uncertainty Indicator balance, not the full response distribution.",
            "The EU uncertainty series is available from the April 2019 testing phase; the question became a mandatory programme component in May 2021.",
            "The balance is retained in its source sign convention; do not interpret a higher value as more uncertainty without confirming the official coding.",
            "Use as a secondary benchmark on its available subsample, not as a full-period primary predictor.",
        ],
    }


def extract_archive(archive_path: Path, output_dir: Path, uncertainty_archive: Path | None = None) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as archive:
        member = _find_member(archive)
        workbook_bytes = archive.read(member)

    workbook = pd.ExcelFile(io.BytesIO(workbook_bytes), engine="openpyxl")
    feature_rows: list[dict] = []
    share_rows: list[dict] = []
    max_abs_sum_deviation = 0.0
    coverage_by_question_geography = {}

    for question, sheet in QUESTIONS.items():
        if sheet not in workbook.sheet_names:
            raise ValueError(f"Required worksheet is missing: {sheet}")
        frame = pd.read_excel(workbook, sheet_name=sheet)
        date_col = frame.columns[0]
        dates = pd.to_datetime(frame[date_col], errors="coerce")
        if dates.isna().any():
            raise ValueError(f"{sheet}: unparseable dates in first column.")
        try:
            sheet_coverage = _monthly_coverage(dates)
        except ValueError as error:
            raise ValueError(f"{sheet}: {error}") from error

        for geography in GEOGRAPHIES:
            columns = [f"CONS.{geography}.TOT.{question}.{category}.M" for category in CATEGORIES]
            missing = [column for column in columns if column not in frame.columns]
            if missing:
                raise ValueError(f"{sheet}: missing required series columns: {missing}")
            matrix = frame[columns].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
            if not np.isfinite(matrix).all():
                raise ValueError(f"{sheet}/{geography}/Q{question}: missing or non-numeric shares.")
            if (matrix < 0).any() or (matrix > 100).any():
                raise ValueError(f"{sheet}/{geography}/Q{question}: shares outside [0, 100].")

            sums = matrix.sum(axis=1)
            deviations = np.abs(sums - 100.0)
            max_abs_sum_deviation = max(max_abs_sum_deviation, float(deviations.max()))
            if (deviations > 1.0).any():
                bad = np.flatnonzero(deviations > 1.0)[:5].tolist()
                raise ValueError(
                    f"{sheet}/{geography}/Q{question}: share totals exceed rounding tolerance "
                    f"at row indexes {bad}."
                )

            coverage_by_question_geography[f"{geography}_Q{question}"] = sheet_coverage
            for row_index, row in enumerate(matrix):
                features = distributional_features(row)
                date = dates.iloc[row_index].date().isoformat()
                feature_rows.append({
                    "date": date,
                    "geography": geography,
                    "question": question,
                    "question_label": (
                        "Expected household financial situation over next 12 months"
                        if question == 2 else
                        "Expected spending on major purchases over next 12 months"
                    ),
                    **features,
                })
                normalised = row / row.sum()
                for category, raw_share, share in zip(CATEGORIES, row, normalised):
                    share_rows.append({
                        "date": date,
                        "geography": geography,
                        "question": question,
                        "response_category": category,
                        "share_percent_raw": float(raw_share),
                        "share_proportion_normalized": float(share),
                    })
    features_frame = pd.DataFrame(feature_rows).sort_values(["geography", "question", "date"])
    shares_frame = pd.DataFrame(share_rows).sort_values(
        ["geography", "question", "date", "response_category"]
    )
    features_path = output_dir / "bcs_consumer_distributional_features.csv"
    shares_path = output_dir / "bcs_consumer_response_shares_long.csv"
    features_frame.to_csv(features_path, index=False)
    shares_frame.to_csv(shares_path, index=False)

    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_program": "European Commission Joint Harmonised EU Business and Consumer Surveys",
        "source_archive": archive_path.name,
        "source_archive_sha256": sha256_file(archive_path),
        "source_workbook_member": member,
        "source_workbook_sha256": hashlib.sha256(workbook_bytes).hexdigest(),
        "worksheets": QUESTIONS,
        "question_wording": {
            "2": "Expected change in the household's financial situation over the next 12 months.",
            "9": "Expected spending on major purchases over the next 12 months, relative to the previous 12 months.",
        },
        "geographies": list(GEOGRAPHIES),
        "response_categories": list(CATEGORIES),
        "response_category_labels": {
            "PP": "strong positive / much better or much more",
            "P": "moderate positive / somewhat better or somewhat more",
            "E": "about the same",
            "M": "moderate negative / somewhat worse or somewhat less",
            "MM": "strong negative / much worse or much less",
            "N": "do not know",
        },
        "official_methodology_url": "https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/methodology-business-and-consumer-surveys/methodological-concepts_en",
        "observations_per_question_geography": int(len(features_frame) // 4),
        "coverage_by_question_geography": coverage_by_question_geography,
        "feature_rows": int(len(features_frame)),
        "share_rows": int(len(shares_frame)),
        "date_min": str(features_frame["date"].min()),
        "date_max": str(features_frame["date"].max()),
        "max_absolute_share_sum_deviation_percentage_points": max_abs_sum_deviation,
        "outputs": [features_path.name, shares_path.name],
        "measurement_notes": [
            "The source response shares are non-seasonally adjusted.",
            "The workbook provides EU and euro-area aggregate response shares for these questions, not country-level series.",
            "EU/EA aggregate shares are population-level survey aggregates, not respondent microdata.",
            "Six-category entropy describes diversity of aggregate response shares; it is not individual subjective uncertainty.",
            "Ordinal score moments assume equal spacing between the five substantive response categories and are secondary descriptive summaries.",
            "Don't-know is retained as a separate sixth category for primary six-category entropy and reported separately.",
            "No polarization index, causal effect, or predictive performance is calculated by this extraction.",
            "Historical revisions, changing aggregate weights, and survey breaks must be audited before modeling.",
            "The official Consumer Confidence Indicator already includes balances from questions 2 and 9; any distributional test must compare against this strong benchmark.",
            "The EU and euro-area series overlap geographically and are sensitivity analyses, not independent replications.",
        ],
    }
    if uncertainty_archive is not None:
        manifest["official_uncertainty_benchmark"] = extract_uncertainty_archive(
            uncertainty_archive, output_dir
        )
        manifest["outputs"].append("bcs_consumer_uncertainty_balance.csv")
    manifest_path = output_dir / "bcs_consumer_distributional_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "feature_rows": manifest["feature_rows"],
        "share_rows": manifest["share_rows"],
        "date_min": manifest["date_min"],
        "date_max": manifest["date_max"],
        "output_dir": str(output_dir),
    }))
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--uncertainty-archive", type=Path, default=None)
    args = parser.parse_args()
    extract_archive(args.archive, args.output_dir, args.uncertainty_archive)


if __name__ == "__main__":
    main()
