#!/usr/bin/env python3
"""Exploratory MCA pilot on CES Background attitudes and financial knowledge."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import prince

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
ACTIVE = [
    "b4010", "b4020", "b4050", "b4100", "b4150",
    "b5010", "b5020", "b5030", "b5040", "b5050",
]
ANSWER_MAPS = {
    "b5020": {"1": "correct", "2": "incorrect", "3": "incorrect", "4": "dont_know"},
    "b5030": {"1": "incorrect", "2": "incorrect", "3": "correct", "4": "dont_know"},
    "b5040": {"1": "incorrect", "2": "correct", "3": "dont_know"},
    "b5050": {"1": "incorrect", "2": "correct", "3": "incorrect", "4": "incorrect", "5": "dont_know"},
}
SPECIAL_MAP = {
    "-888": pd.NA,
    "-999": "dont_know",
    "-666": "prefer_not_to_answer",
    "-777": "not_applicable_unresolved",
    "-555": "special_unresolved",
}


def safe_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def main() -> None:
    header = pd.read_csv(RAW, nrows=0).columns.str.lower().tolist()
    usecols = [c for c in ["a0020"] + ACTIVE if c in header]
    missing_columns = sorted(set(["a0020"] + ACTIVE) - set(usecols))
    if missing_columns:
        raise ValueError(f"Required Background columns missing: {missing_columns}")

    raw = pd.read_csv(RAW, usecols=usecols, dtype=str, low_memory=False)
    country = raw["a0020"].astype("string").str.strip()
    x = raw[ACTIVE].copy()
    for variable in ACTIVE:
        x[variable] = x[variable].astype("string").str.strip()
        x[variable] = x[variable].replace(SPECIAL_MAP)
        if variable in ANSWER_MAPS:
            x[variable] = x[variable].map(ANSWER_MAPS[variable]).astype("string")

    missing_by_variable = {
        variable: int(x[variable].isna().sum())
        for variable in ACTIVE
    }
    complete_mask = x.notna().all(axis=1) & country.notna()
    x_complete = x.loc[complete_mask].astype("category")
    country_complete = country.loc[complete_mask]
    if len(x_complete) < 1000:
        raise ValueError(f"Too few complete cases for MCA: {len(x_complete)}")

    model = prince.MCA(
        n_components=5,
        n_iter=10,
        copy=True,
        check_input=True,
        engine="sklearn",
        random_state=42,
    )
    model = model.fit(x_complete)

    eigenvalues = [safe_float(v) for v in model.eigenvalues_]
    explained = [safe_float(v) for v in model.percentage_of_variance_]
    cumulative = [safe_float(v) for v in model.cumulative_percentage_of_variance_]

    coords = model.column_coordinates(x_complete)
    category_coordinates = []
    for index, row in coords.iterrows():
        if isinstance(index, tuple):
            variable, category = str(index[0]), str(index[1])
        else:
            variable, category = str(index), ""
        category_coordinates.append({
            "variable": variable,
            "category": category,
            **{f"dim_{i+1}": safe_float(row.iloc[i]) for i in range(min(5, len(row)))},
        })

    contribution_rows = []
    contributions = getattr(model, "column_contributions_", None)
    if contributions is not None:
        for index, row in contributions.iterrows():
            if isinstance(index, tuple):
                variable, category = str(index[0]), str(index[1])
            else:
                variable, category = str(index), ""
            contribution_rows.append({
                "variable": variable,
                "category": category,
                **{f"dim_{i+1}": safe_float(row.iloc[i]) for i in range(min(5, len(row)))},
            })

    row_coords = model.row_coordinates(x_complete)
    country_centroids = []
    coord_frame = row_coords.copy()
    coord_frame["country"] = country_complete.to_numpy()
    for country_code, group in coord_frame.groupby("country"):
        country_centroids.append({
            "country": str(country_code),
            "n": int(len(group)),
            **{f"dim_{i+1}_mean": safe_float(group.iloc[:, i].mean()) for i in range(min(5, row_coords.shape[1]))},
        })

    report = {
        "status": "exploratory_background_mca_pilot",
        "scope": "unweighted MCA on Background attitude and financial-knowledge items; row coordinates are used in memory only and are not exported",
        "active_variables": ACTIVE,
        "knowledge_answer_key": ANSWER_MAPS,
        "input_rows": int(len(raw)),
        "complete_case_rows": int(len(x_complete)),
        "complete_case_pct": round(100 * len(x_complete) / len(raw), 4),
        "missing_by_variable_before_listwise_filter": missing_by_variable,
        "category_counts": {
            variable: {str(k): int(v) for k, v in x_complete[variable].value_counts().items()}
            for variable in ACTIVE
        },
        "eigenvalues": eigenvalues,
        "explained_inertia_pct": explained,
        "cumulative_inertia_pct": cumulative,
        "category_coordinates": category_coordinates,
        "category_contributions": contribution_rows,
        "country_centroids_supplementary": country_centroids,
        "methodological_limits": [
            "This is a nominal MCA baseline; ordered-scale and ordinal-factor sensitivities are still required.",
            "Background has no released sampling weight; this pilot is unweighted.",
            "Country is supplementary and is not used as an active dimension.",
            "No latent construct names, respondent score, composite index, cluster or causal claim is assigned.",
            "The MCA is exploratory and requires split-sample, country and robustness validation.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_background_mca_pilot.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "input_rows": report["input_rows"],
        "complete_case_rows": report["complete_case_rows"],
        "components": len(eigenvalues),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: baseline nominal MCA only; retain original categories for sensitivity analyses.
