#!/usr/bin/env python3
"""Exploratory Afrobarometer Togo R10 LPI region-held-out benchmark.

Reads an authorized local CSV and writes aggregate metrics only. Respondent-level
predictions and identifiers are never exported. This is not design-based inference.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

LPI_MAP = {
    "Jamais": 0,
    "Juste 1 ou 2 fois": 1,
    "Quelques fois": 2,
    "Plusieurs fois": 3,
    "Toujours": 4,
}
NONRESPONSE = {
    "Ne sait pas", "Refuse de répondre",
    "Ne sait pas/ N’en a jamais entendu parler",
    "Ne sait pas / N’en a jamais entendu parler",
    "Non demandé dans le pays", "Non applicable", "N’en a jamais entendu parler",
}
TRUST = [f"Q37{x}" for x in "ABCDEFGHIJKLM"]


def compute_lpi_row(row):
    """Official complete-case mean of Q7A–Q7E after the 0–4 codebook recode."""
    values = [LPI_MAP.get(str(row.get(f"Q7{x}", "")).strip()) for x in "ABCDE"]
    return None if any(value is None for value in values) else sum(values) / 5.0


def clean_category(value):
    """Retain response labels as categories; never impose numeric ordering."""
    text = "" if value is None else str(value).strip()
    return "Missing" if text.lower() in {"", "nan", "none", "<na>"} or text in NONRESPONSE else text


def model_feature_sets():
    """Nested pre-specified models; Q7 outcome items are never predictors."""
    m0 = ["Q1", "Q101", "Q96", "URBRUR"]
    m1 = m0 + ["Q3", "Q4A", "Q5A", "Q6"]
    m2 = m1 + TRUST
    m3 = m2 + ["INT_Q4A_Q6", "INT_Q5A_Q6", "INT_Q6_URBRUR"]
    m1p = m1 + ["Q4B", "Q5B"]
    return {
        "M0": m0, "M1": m1, "M2": m2, "M3": m3,
        "M1_personal_sensitivity": m1p,
        "M2_personal_sensitivity": m1p + TRUST,
    }


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _metric_values(y, pred, weights):
    import numpy as np
    error = np.asarray(y, dtype=float) - np.asarray(pred, dtype=float)
    weights = np.asarray(weights, dtype=float)
    return {
        "mae": float(np.mean(np.abs(error))),
        "rmse": float(np.sqrt(np.mean(error ** 2))),
        "weighted_mae": float(np.average(np.abs(error), weights=weights)),
        "weighted_rmse": float(np.sqrt(np.average(error ** 2, weights=weights))),
    }


def _fit_region_holdout(data, y, groups, features, weight_col, alpha):
    import numpy as np
    from sklearn.compose import ColumnTransformer
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import Ridge
    from sklearn.model_selection import LeaveOneGroupOut
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import OneHotEncoder, StandardScaler

    weights = data[weight_col].astype(float).to_numpy()
    numeric = [column for column in features if column == "Q1"]
    categorical = [column for column in features if column != "Q1"]
    transform = ColumnTransformer([
        ("numeric", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), numeric),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])
    model = Pipeline([("transform", transform), ("ridge", Ridge(alpha=float(alpha)))])
    predictions = np.full(len(data), np.nan)
    folds = []

    for train, test in LeaveOneGroupOut().split(data[features], y, groups):
        model.fit(data.iloc[train][features], y[train], ridge__sample_weight=weights[train])
        pred = model.predict(data.iloc[test][features])
        predictions[test] = pred
        folds.append({
            "held_out_region": str(groups[test][0]),
            "n_test": int(len(test)),
            **_metric_values(y[test], pred, weights[test]),
        })

    return {"metrics": _metric_values(y, predictions, weights), "folds": folds}


def run_analysis(input_csv, alphas=(0.1, 1.0, 10.0, 100.0)):
    import numpy as np
    import pandas as pd
    import sklearn

    path = Path(input_csv)
    raw = pd.read_csv(path, low_memory=False)
    required = (
        ["Q1", "Q3", "Q4A", "Q4B", "Q5A", "Q5B", "Q6", "Q96", "Q101",
         "Q7A", "Q7B", "Q7C", "Q7D", "Q7E", "REGION", "URBRUR",
         "withinwt_ea", "withinwt_hh"] + TRUST
    )
    missing = sorted(set(required) - set(raw.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    lpi = raw.apply(lambda row: compute_lpi_row(row.to_dict()), axis=1)
    keep = lpi.notna()
    data = raw.loc[keep].copy().reset_index(drop=True)
    y = lpi.loc[keep].astype(float).to_numpy()
    groups = data["REGION"].astype(str).to_numpy()

    categorical = ["Q101", "Q96", "URBRUR", "Q3", "Q4A", "Q4B", "Q5A", "Q5B", "Q6"] + TRUST
    for column in categorical:
        data[column] = data[column].map(clean_category)
    data["Q1"] = pd.to_numeric(data["Q1"], errors="coerce")
    data["INT_Q4A_Q6"] = data["Q4A"].astype(str) + " × " + data["Q6"].astype(str)
    data["INT_Q5A_Q6"] = data["Q5A"].astype(str) + " × " + data["Q6"].astype(str)
    data["INT_Q6_URBRUR"] = data["Q6"].astype(str) + " × " + data["URBRUR"].astype(str)

    specs = model_feature_sets()
    primary = {}
    for alpha in alphas:
        alpha_results = {}
        for weight_col in ("withinwt_ea", "withinwt_hh"):
            results = {
                name: _fit_region_holdout(data, y, groups, specs[name], weight_col, alpha)
                for name in ("M0", "M1", "M2", "M3")
            }
            baseline = results["M0"]["metrics"]
            for result in results.values():
                result["gain_vs_M0"] = {
                    metric: float(baseline[metric] - result["metrics"][metric])
                    for metric in ("mae", "rmse", "weighted_mae", "weighted_rmse")
                }
            alpha_results[weight_col] = results
        primary[str(alpha)] = alpha_results

    personal = {}
    for weight_col in ("withinwt_ea", "withinwt_hh"):
        results = {
            name: _fit_region_holdout(data, y, groups, specs[name], weight_col, 10.0)
            for name in ("M0", "M1", "M1_personal_sensitivity", "M2_personal_sensitivity")
        }
        baseline = results["M0"]["metrics"]
        for result in results.values():
            result["gain_vs_M0"] = {
                metric: float(baseline[metric] - result["metrics"][metric])
                for metric in ("mae", "rmse", "weighted_mae", "weighted_rmse")
            }
        personal[weight_col] = results

    return {
        "analysis_id": "AFROBAROMETER_TOGO_R10_LPI_REGION_HELDOUT_EXPLORATORY",
        "analysis_date": "2026-12-17",
        "input": {
            "filename": path.name, "size_bytes": int(path.stat().st_size),
            "sha256": sha256_file(path), "raw_microdata_committed": False,
        },
        "software": {
            "python": os.sys.version.split()[0],
            "pandas": pd.__version__, "scikit_learn": sklearn.__version__,
        },
        "target": {
            "name": "Afrobarometer official Lived Poverty Index",
            "formula": "mean(Q7A..Q7E), each recoded 0..4; complete five-item cases only",
            "n_total": int(len(raw)), "n_complete": int(len(data)),
            "n_excluded_incomplete": int(len(raw) - len(data)),
            "mean": float(np.mean(y)), "sd": float(np.std(y, ddof=1)),
        },
        "survey_design": {
            "fieldwork": "2024-11-14 to 2024-11-30",
            "design": "nationally representative, stratified, clustered, multistage area probability sample",
            "stratification": "region and urban/rural",
            "psu_selection": "probability proportional to population size",
            "cluster_size": 8,
            "psu_id_available_in_audited_csv": False,
            "stratum_id_available_in_audited_csv": False,
            "design_based_standard_errors_available": False,
        },
        "validation": {
            "method": "LeaveOneGroupOut", "group": "REGION",
            "n_regions": int(data["REGION"].nunique()),
            "region_counts_complete_lpi": {
                str(k): int(v) for k, v in data["REGION"].value_counts().sort_index().items()
            },
            "purpose": "coarse geographic transfer check; not PSU/cluster-level validation",
            "temporal_prediction_claimed": False,
        },
        "weights": {
            "withinwt_ea": "national weight accounting for enumeration-area population size",
            "withinwt_hh": "national weight accounting for enumeration-area population and household size",
            "both_reported_as_sensitivity": True,
        },
        "model_definitions": specs,
        "primary_results_by_alpha_and_weight": primary,
        "personal_perception_sensitivity_alpha_10": personal,
        "guardrails": [
            "Single cross-sectional survey; no future outcome or temporal forecast is validated.",
            "Region-held-out folds are coarse geographic validation, not PSU-held-out validation.",
            "PSU/cluster and explicit stratum identifiers are absent from the audited CSV; design-based variance and cluster-robust inference are unavailable.",
            "No p-values, confidence intervals, causal effects, or national design-based performance claims are produced.",
            "Q7A-Q7E construct the target only and never enter the predictors.",
            "Q4B/Q5B are excluded from primary models due conceptual overlap with the LPI outcome.",
            "Only aggregate metrics are written; respondent-level predictions and identifiers are not exported.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Authorized local Afrobarometer CSV")
    parser.add_argument("--output", required=True, help="Aggregate JSON output path")
    parser.add_argument("--alphas", default="0.1,1,10,100")
    args = parser.parse_args()
    alphas = tuple(float(value) for value in args.alphas.split(",") if value.strip())
    result = run_analysis(args.input, alphas=alphas)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "analysis_id": result["analysis_id"],
        "n_complete": result["target"]["n_complete"],
        "input_sha256": result["input"]["sha256"],
        "output": str(output),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
