#!/usr/bin/env python3
"""Leave-one-country-out transport test of Background predictors of Monthly expectations."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
MO = ROOT / "data" / "raw" / "ecb.CES_data_2026_monthly.en.csv"
ID, COUNTRY, ROUND, WEIGHT, WAVE = "a0010", "a0020", "a0030", "wgt", "81"

# Candidate Psychobusiness features: perceptions, trust, risk, planning and knowledge.
BG_ITEMS = ["b4010", "b4020", "b4050", "b4100", "b4150", "b5010",
            "b5020", "b5030", "b5040", "b5050"]
# Demographic/economic benchmark, kept separate from the candidate subjective features.
BG_DEMOGRAPHICS = ["a1020_prec", "b1000_prec", "b2100_prec"]
MONTHLY_DEMOGRAPHICS = ["a1010_age_prec", "b7040_quintile"]
FAMS = {
    "price": [f"c1152_{i}" for i in range(1, 11)],
    "home_price": [f"c2151_{i}" for i in range(1, 11)],
    "income": [f"c3251_{i}" for i in range(1, 11)],
}
ASC = list(range(10, 0, -1))
MID = np.array([-14., -10., -6., -3., -1., 1., 3., 6., 10., 14.])
ERPS_MAX = 2.25
CORRECT = {"b5020": "1", "b5030": "3", "b5040": "2", "b5050": "2"}
DK = {"b5020": "4", "b5030": "4", "b5040": "3", "b5050": "5"}
SKIP = {"-888", "-999", "-777", "-666", "-555"}
PSYCH_CATS = ["b4010", "b4020", "b4050", "b4100", "b4150", "b5010",
              "knowledge_correct", "knowledge_dk"]
DEMOG_CATS = BG_DEMOGRAPHICS + MONTHLY_DEMOGRAPHICS
OUTCOMES = [f"{family}_{metric}" for family in FAMS for metric in ("mam", "erps")]


def clean_id(value):
    if pd.isna(value):
        return pd.NA
    value = str(value).strip()
    try:
        numeric = float(value)
        if np.isfinite(numeric) and numeric.is_integer():
            return str(int(numeric))
    except (ValueError, TypeError):
        pass
    return value


def derive_distribution(row):
    probabilities = np.asarray(row, dtype=float)
    if (not np.all(np.isfinite(probabilities)) or np.any(probabilities < 0)
            or np.any(probabilities > 100)
            or not np.isclose(probabilities.sum(), 100, atol=1e-8, rtol=0)):
        return np.nan, np.nan
    q = probabilities / 100.0
    mam = float(q @ MID)
    cdf = np.cumsum(q)[:-1]
    erps = float(np.sum(cdf * (1 - cdf)) / ERPS_MAX)
    return mam, erps


def weighted_metrics(actual, prediction, weights):
    y = np.asarray(actual, dtype=float)
    pred = np.asarray(prediction, dtype=float)
    w = np.asarray(weights, dtype=float)
    mean = float(np.average(y, weights=w))
    sse = float(np.sum(w * (y - pred) ** 2))
    sst = float(np.sum(w * (y - mean) ** 2))
    return {
        "weighted_r2": float(1 - sse / sst) if sst > 0 else None,
        "weighted_mae": float(np.average(np.abs(y - pred), weights=w)),
        "weighted_rmse": float(np.sqrt(np.average((y - pred) ** 2, weights=w))),
    }


def fit_predict(train, test, outcome, categorical_predictors):
    combined = pd.concat(
        [train[categorical_predictors], test[categorical_predictors]],
        ignore_index=True,
    )
    design = pd.get_dummies(
        combined, columns=categorical_predictors, dtype=float, drop_first=True
    )
    x_train = design.iloc[:len(train)].copy()
    x_test = design.iloc[len(train):].copy()
    # Categories absent from training cannot be estimated and are excluded.
    usable = [column for column in x_train.columns if float(x_train[column].sum()) > 0]
    x_train = sm.add_constant(x_train[usable], has_constant="add")
    x_test = sm.add_constant(x_test[usable], has_constant="add")
    weights = train[WEIGHT].astype(float).to_numpy()
    fit = sm.WLS(
        train[outcome].astype(float).to_numpy(),
        x_train.to_numpy(),
        weights=weights,
    ).fit()
    return np.asarray(fit.predict(x_test.to_numpy()), dtype=float)


def main():
    bg = pd.read_csv(
        BG, usecols=[ID] + BG_ITEMS + BG_DEMOGRAPHICS,
        dtype=str, low_memory=False,
    )
    bg[ID] = bg[ID].map(clean_id)
    bg = bg.drop_duplicates(ID, keep="first")
    for variable in BG_ITEMS + BG_DEMOGRAPHICS:
        bg[variable] = bg[variable].astype("string").str.strip()

    monthly_columns = (
        [ID, COUNTRY, ROUND, WEIGHT] + MONTHLY_DEMOGRAPHICS
        + [column for columns in FAMS.values() for column in columns]
    )
    monthly = pd.read_csv(MO, usecols=monthly_columns, dtype=str, low_memory=False)
    monthly[ID] = monthly[ID].map(clean_id)
    monthly[ROUND] = monthly[ROUND].astype(str).str.strip()
    monthly = monthly.loc[monthly[ROUND].eq(WAVE)].copy().reset_index(drop=True)
    monthly[COUNTRY] = monthly[COUNTRY].astype("string").str.strip()
    monthly[WEIGHT] = pd.to_numeric(monthly[WEIGHT], errors="coerce")

    for family, items in FAMS.items():
        matrix = monthly[[items[index - 1] for index in ASC]].apply(
            pd.to_numeric, errors="coerce"
        ).to_numpy(float)
        derived = [derive_distribution(row) for row in matrix]
        monthly[f"{family}_mam"] = [value[0] for value in derived]
        monthly[f"{family}_erps"] = [value[1] for value in derived]

    data = monthly.merge(bg, on=ID, how="inner", validate="one_to_one")

    for variable in ["b5020", "b5030", "b5040", "b5050"]:
        data[variable] = (
            data[variable].astype("string").str.strip().replace(list(SKIP), pd.NA)
        )
        data[f"{variable}_correct"] = data[variable].eq(CORRECT[variable]).astype(float)
        data.loc[data[variable].isna(), f"{variable}_correct"] = np.nan
        data[f"{variable}_dk"] = data[variable].eq(DK[variable]).astype(float)
        data.loc[data[variable].isna(), f"{variable}_dk"] = np.nan

    data["knowledge_correct"] = (
        data[[f"{variable}_correct" for variable in CORRECT]]
        .sum(axis=1, min_count=4).astype("Int64").astype("string")
    )
    data["knowledge_dk"] = (
        data[[f"{variable}_dk" for variable in DK]]
        .sum(axis=1, min_count=4).astype("Int64").astype("string")
    )

    for variable in ["b4010", "b4020", "b4050", "b4100", "b4150", "b5010"]:
        data[variable] = (
            data[variable].astype("string").str.strip().replace(list(SKIP), pd.NA)
        )

    valid_ranges = {
        "a1020_prec": (1, 2),
        "b1000_prec": (1, 5),
        "b2100_prec": (1, 3),
        "a1010_age_prec": (1, 4),
        "b7040_quintile": (1, 5),
    }
    for variable, (lower, upper) in valid_ranges.items():
        numeric = pd.to_numeric(data[variable], errors="coerce")
        data[variable] = numeric.where(numeric.between(lower, upper)).astype("Int64").astype("string")

    required = OUTCOMES + PSYCH_CATS + DEMOG_CATS + [COUNTRY, WEIGHT]
    eligible = data[required].notna().all(axis=1) & data[WEIGHT].gt(0)
    data = data.loc[eligible].copy().reset_index(drop=True)
    countries = sorted(data[COUNTRY].astype(str).unique())
    if len(countries) != 11:
        raise ValueError(f"Expected 11 countries, found {len(countries)}")

    collected = {
        outcome: {"actual": [], "mean": [], "demographics": [], "full": [], "weights": []}
        for outcome in OUTCOMES
    }
    country_results = {}

    for held_out in countries:
        train = data.loc[data[COUNTRY].astype(str).ne(held_out)].copy()
        test = data.loc[data[COUNTRY].astype(str).eq(held_out)].copy()
        train_weights = train[WEIGHT].astype(float).to_numpy()
        test_weights = test[WEIGHT].astype(float).to_numpy()
        country_results[held_out] = {
            "train_n": int(len(train)),
            "test_n": int(len(test)),
            "outcomes": {},
        }

        for outcome in OUTCOMES:
            training_mean = float(np.average(train[outcome].astype(float), weights=train_weights))
            demographics_prediction = fit_predict(train, test, outcome, DEMOG_CATS)
            full_predictors = DEMOG_CATS + PSYCH_CATS
            full_prediction = fit_predict(train, test, outcome, full_predictors)

            mean_metrics = weighted_metrics(
                test[outcome], np.repeat(training_mean, len(test)), test_weights
            )
            demographics_metrics = weighted_metrics(
                test[outcome], demographics_prediction, test_weights
            )
            full_metrics = weighted_metrics(test[outcome], full_prediction, test_weights)

            country_results[held_out]["outcomes"][outcome] = {
                "training_weighted_mean_baseline": mean_metrics,
                "demographics_only_model": demographics_metrics,
                "demographics_plus_psychobusiness_model": full_metrics,
                "test_weighted_r2_gain_vs_training_mean": (
                    full_metrics["weighted_r2"] - mean_metrics["weighted_r2"]
                ),
                "test_weighted_r2_gain_vs_demographics": (
                    full_metrics["weighted_r2"] - demographics_metrics["weighted_r2"]
                ),
            }

            collected[outcome]["actual"].extend(test[outcome].astype(float).tolist())
            collected[outcome]["mean"].extend(np.repeat(training_mean, len(test)).tolist())
            collected[outcome]["demographics"].extend(demographics_prediction.tolist())
            collected[outcome]["full"].extend(full_prediction.tolist())
            collected[outcome]["weights"].extend(test_weights.tolist())

    pooled = {}
    for outcome, values in collected.items():
        pooled[outcome] = {
            "training_weighted_mean_baseline": weighted_metrics(
                values["actual"], values["mean"], values["weights"]
            ),
            "demographics_only_model": weighted_metrics(
                values["actual"], values["demographics"], values["weights"]
            ),
            "demographics_plus_psychobusiness_model": weighted_metrics(
                values["actual"], values["full"], values["weights"]
            ),
        }
        pooled[outcome]["pooled_weighted_r2_gain_vs_training_mean"] = (
            pooled[outcome]["demographics_plus_psychobusiness_model"]["weighted_r2"]
            - pooled[outcome]["training_weighted_mean_baseline"]["weighted_r2"]
        )
        pooled[outcome]["pooled_weighted_r2_gain_vs_demographics"] = (
            pooled[outcome]["demographics_plus_psychobusiness_model"]["weighted_r2"]
            - pooled[outcome]["demographics_only_model"]["weighted_r2"]
        )

    report = {
        "status": "leave_one_country_out_wave81",
        "wave": 81,
        "n_complete": int(len(data)),
        "baseline_definition": "Weighted mean outcome in the ten-country training sample.",
        "demographic_predictors": DEMOG_CATS,
        "psychobusiness_predictors": PSYCH_CATS,
        "model_comparison": (
            "Training weighted mean vs demographics-only model vs demographics "
            "plus subjective perceptions, trust, risk, planning and knowledge."
        ),
        "countries": countries,
        "country_results": country_results,
        "pooled_out_of_country_results": pooled,
        "guardrails": [
            "Each country is entirely excluded from model training and predicted from the other ten countries.",
            "No country indicator is used as a predictor; held-out country identity is not supplied to the model.",
            "The primary incremental comparison is demographics plus Psychobusiness predictors versus demographics only.",
            "The training weighted mean is a naive reference, not a competitive forecasting benchmark.",
            "This tests transport across countries within the same CES wave, not temporal or independent external validation.",
            "No respondent-level predictions or records are exported.",
            "MAM uses fixed bin midpoints; ERPS is an ordinal distributional uncertainty feature.",
            "WLS uses Monthly blended weights; this is not a full design-based survey variance estimator.",
            "Results are predictive associations, not causal effects; country-specific estimates can be noisy.",
        ],
    }

    output = ROOT / "outputs" / "psychobusiness_leave_one_country_out_wave81.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "n": len(data),
        "countries": len(countries),
        "outcomes": len(OUTCOMES),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()


# Reproducibility note: this analysis is exploratory unless its protocol and
# external validation criteria have been independently registered and reviewed.
