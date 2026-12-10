#!/usr/bin/env python3
"""Exploratory MCA pilot on CES Background attitudes and financial knowledge."""
from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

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

    exclude_dk = os.getenv("CES_MCA_EXCLUDE_DK", "0") == "1"
    if exclude_dk:
        x = x.replace("dont_know", pd.NA)
    scenario = "exclude_dont_know" if exclude_dk else "retain_dont_know"
    missing_by_variable = {variable: int(x[variable].isna().sum()) for variable in ACTIVE}
    complete_mask = x.notna().all(axis=1) & country.notna()
    x_complete = x.loc[complete_mask].astype(str).reset_index(drop=True)
    country_complete = country.loc[complete_mask].reset_index(drop=True)
    if len(x_complete) < 1000:
        raise ValueError(f"Too few complete cases for MCA: {len(x_complete)}")

    # Standard MCA on the complete indicator matrix.
    # This explicit Burt-matrix implementation avoids exporting respondent coordinates.
    n = len(x_complete)
    j_variables = len(ACTIVE)
    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=True, dtype=np.float64)
    indicator = encoder.fit_transform(x_complete)
    k_categories = indicator.shape[1]
    column_masses = np.asarray(indicator.sum(axis=0)).ravel() / (n * j_variables)
    if np.any(column_masses <= 0):
        raise ValueError("Zero-mass MCA category encountered")

    burt = (indicator.T @ indicator).toarray()
    mass_outer = np.outer(column_masses, column_masses)
    standardized_burt = (
        burt / (n * j_variables**2) - mass_outer
    ) / np.sqrt(mass_outer)

    eigenvalues_all, eigenvectors_all = np.linalg.eigh(standardized_burt)
    order = np.argsort(eigenvalues_all)[::-1]
    eigenvalues_all = np.clip(eigenvalues_all[order], 0.0, None)
    eigenvectors_all = eigenvectors_all[:, order]
    total_inertia = float(eigenvalues_all.sum())
    theoretical_inertia = (k_categories - j_variables) / j_variables
    if abs(total_inertia - theoretical_inertia) > 1e-5:
        raise ValueError(
            f"MCA inertia check failed: observed={total_inertia}, expected={theoretical_inertia}"
        )

    n_components = min(5, int((eigenvalues_all > 1e-12).sum()))
    eigenvalues = eigenvalues_all[:n_components]
    vectors = eigenvectors_all[:, :n_components]
    explained = 100 * eigenvalues / total_inertia
    cumulative = np.cumsum(explained)

    # Principal coordinates for categories and their contributions.
    category_coordinates = []
    variable_contributions = {variable: np.zeros(n_components) for variable in ACTIVE}
    category_index = 0
    for variable, categories in zip(ACTIVE, encoder.categories_):
        for category in categories:
            mass = float(column_masses[category_index])
            coord = vectors[category_index, :] * np.sqrt(eigenvalues) / np.sqrt(mass)
            contribution = vectors[category_index, :] ** 2
            variable_contributions[variable] += contribution
            category_coordinates.append({
                "variable": variable,
                "category": str(category),
                "count": int(round(mass * n * j_variables)),
                "category_mass_pct": round(100 * mass, 5),
                "rare_category_lt_0_5pct": bool(mass < 0.005),
                **{f"dim_{i+1}_coordinate": float(coord[i]) for i in range(n_components)},
                **{f"dim_{i+1}_contribution_pct": float(100 * contribution[i]) for i in range(n_components)},
            })
            category_index += 1

    variable_contribution_rows = [
        {
            "variable": variable,
            **{f"dim_{i+1}_contribution_pct": float(100 * values[i]) for i in range(n_components)},
        }
        for variable, values in variable_contributions.items()
    ]

    # Country is supplementary: calculate only country centroids, never export row scores.
    row_factor_scores = (
        indicator @ (vectors / np.sqrt(column_masses)[:, None])
    ) / j_variables - (
        column_masses @ (vectors / np.sqrt(column_masses)[:, None])
    )[None, :]
    score_frame = pd.DataFrame(row_factor_scores, columns=[f"dim_{i+1}" for i in range(n_components)])
    score_frame["country"] = country_complete.to_numpy()
    country_centroids = []
    for country_code, group in score_frame.groupby("country"):
        country_centroids.append({
            "country": str(country_code),
            "n": int(len(group)),
            **{f"dim_{i+1}_mean": float(group[f"dim_{i+1}"].mean()) for i in range(n_components)},
        })

    category_counts = {
        variable: {str(k): int(v) for k, v in x_complete[variable].value_counts().items()}
        for variable in ACTIVE
    }
    report = {
        "status": "exploratory_background_mca_pilot",
        "scenario": scenario,
        "scope": "unweighted nominal MCA on Background attitude and financial-knowledge items; row coordinates are used in memory only and are not exported",
        "active_variables": ACTIVE,
        "knowledge_answer_key": ANSWER_MAPS,
        "input_rows": int(len(raw)),
        "complete_case_rows": int(n),
        "complete_case_pct": round(100 * n / len(raw), 4),
        "missing_by_variable_before_listwise_filter": missing_by_variable,
        "category_counts": category_counts,
        "category_count_total": int(k_categories),
        "eigenvalues": [float(v) for v in eigenvalues],
        "explained_inertia_pct": [float(v) for v in explained],
        "cumulative_inertia_pct": [float(v) for v in cumulative],
        "total_inertia": total_inertia,
        "theoretical_total_inertia": theoretical_inertia,
        "category_coordinates_and_contributions": category_coordinates,
        "variable_contributions": variable_contribution_rows,
        "country_centroids_supplementary": country_centroids,
        "methodological_limits": [
            "This is a nominal MCA baseline; ordered-scale and ordinal-factor sensitivities are still required.",
            "The exclude_dont_know scenario is a sensitivity check, not a replacement for the baseline that retains explicit unknown responses.",
            "Background has no released sampling weight; this pilot is unweighted.",
            "Country is supplementary and is not used as an active dimension.",
            "No latent construct names, respondent score, composite index, cluster or causal claim is assigned.",
            "The MCA is exploratory and requires split-sample, country and robustness validation.",
        ],
    }
    output_name = "psychobusiness_background_mca_no_dk_sensitivity.json" if exclude_dk else "psychobusiness_background_mca_pilot.json"
    output = ROOT / "outputs" / output_name
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "scenario": scenario,
        "input_rows": report["input_rows"],
        "complete_case_rows": report["complete_case_rows"],
        "categories": k_categories,
        "components": n_components,
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: compute MCA from the centered indicator matrix and verify total inertia.

# 2026-12-10: run both DK-retained baseline and DK-excluded sensitivity.
