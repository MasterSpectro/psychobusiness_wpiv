#!/usr/bin/env python3
"""Aggregate descriptive audit for the linked Background–Monthly CCA sample."""
from __future__ import annotations
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.run_psychobusiness_regularized_cca import (
    BG_ITEMS, FAMILIES, ID, COUNTRY, WAVE, WEIGHT, KEYS, SPECIAL,
    clean_id, make_prob,
)

BG = ROOT / "data/raw/ecb.CES_data_background.en.csv"
MO = ROOT / "data/raw/ecb.CES_data_2026_monthly.en.csv"
WAVE_ID = 81

LABELS = {
    "b4010": "Financial decisions",
    "b4020": "Household financial planning horizon",
    "b4050": "Risk attitude lottery choice",
    "b4100": "Generalised interpersonal trust (0–10)",
    "b4150": "Perceived income inequality (agreement 1–7)",
    "b5010": "Self-assessed financial knowledge",
    "b5020": "Objective financial-knowledge item",
    "b5030": "Objective real-rate knowledge item",
    "b5040": "Objective diversification knowledge item",
    "b5050": "Objective financial-knowledge item",
}
MONTHLY_LABELS = {
    "price_mam": "General price expectation (MAM midpoint approximation)",
    "price_erps": "General price distribution uncertainty (ERPS)",
    "home_price_mam": "Home-price expectation (MAM midpoint approximation)",
    "home_price_erps": "Home-price distribution uncertainty (ERPS)",
    "income_mam": "Household income expectation (MAM midpoint approximation)",
    "income_erps": "Household income distribution uncertainty (ERPS)",
}

def weighted_quantile(values, weights, quantiles):
    values = np.asarray(values, dtype=float)
    weights = np.asarray(weights, dtype=float)
    ok = np.isfinite(values) & np.isfinite(weights) & (weights > 0)
    values, weights = values[ok], weights[ok]
    if len(values) == 0:
        return [None for _ in quantiles]
    order = np.argsort(values)
    values, weights = values[order], weights[order]
    centers = np.cumsum(weights) - 0.5 * weights
    targets = np.asarray(quantiles, dtype=float) * weights.sum()
    return [float(x) for x in np.interp(targets, centers, values,
                                        left=values[0], right=values[-1])]

def main():
    bg = pd.read_csv(BG, usecols=[ID, COUNTRY] + BG_ITEMS, dtype=str, low_memory=False)
    bg[ID] = bg[ID].map(clean_id)
    if bg[ID].duplicated().any():
        raise ValueError("Duplicate Background respondent IDs")
    bg_country_raw = bg[COUNTRY].copy()
    bg_country_codes = bg_country_raw.astype("string").str.strip().replace({"GR":"EL"})
    bg_country_counts = {str(k):int(v) for k,v in bg.assign(_country_metadata_code=bg_country_codes).groupby("_country_metadata_code")[ID].nunique().sort_index().items()}
    bg_country_counts["All countries"] = int(bg[ID].nunique())
    bg.drop(columns=[COUNTRY], inplace=True)
    for v in BG_ITEMS:
        s = bg[v].astype("string").str.strip()
        if v in KEYS:
            mapped = s.map(KEYS[v])
            mapped = mapped.mask(s.eq("-999"), "dont_know")
            bg[v] = mapped
        else:
            bg[v] = s.replace(SPECIAL)

    mo_cols = [ID, COUNTRY, WAVE, WEIGHT] + [c for z in FAMILIES.values() for c in z]
    mo = pd.read_csv(MO, usecols=mo_cols, dtype=str, low_memory=False)
    mo[ID] = mo[ID].map(clean_id)
    mo[WAVE] = mo[WAVE].astype(str).str.strip()
    mo = mo.loc[mo[WAVE].eq(str(WAVE_ID))].copy()
    if mo[ID].duplicated().any():
        raise ValueError("Duplicate Monthly wave-81 respondent IDs")
    mo[WEIGHT] = pd.to_numeric(mo[WEIGHT], errors="coerce")
    prob = make_prob(mo)
    mo = pd.concat([mo.reset_index(drop=True), prob], axis=1)
    linked = mo.merge(bg, on=ID, how="inner", validate="one_to_one")
    ycols = list(prob.columns)
    complete = linked[BG_ITEMS + ycols + [COUNTRY, WEIGHT]].notna().all(axis=1) & linked[WEIGHT].gt(0)
    x = linked.loc[complete].copy().reset_index(drop=True)
    if len(x) < 2000:
        raise ValueError(f"Too few complete linked cases: {len(x)}")

    background = {}
    for v in BG_ITEMS:
        counts = x[v].astype(str).value_counts(dropna=False)
        rows = []
        for category, n in counts.items():
            mask = x[v].astype(str).eq(str(category))
            rows.append({
                "category": str(category),
                "n": int(n),
                "share_pct_unweighted": float(100 * n / len(x)),
                "sum_WGT": float(x.loc[mask, WEIGHT].sum()),
                "share_pct_WGT": float(100 * x.loc[mask, WEIGHT].sum() / x[WEIGHT].sum()),
            })
        background[v] = {"label": LABELS[v], "categories": rows}

    monthly = {}
    for v in ycols:
        values = x[v].astype(float).to_numpy()
        weights = x[WEIGHT].astype(float).to_numpy()
        wmean = float(np.average(values, weights=weights))
        wsd = float(np.sqrt(np.average((values - wmean) ** 2, weights=weights)))
        q25, q50, q75 = weighted_quantile(values, weights, [0.25, 0.5, 0.75])
        monthly[v] = {
            "label": MONTHLY_LABELS[v],
            "n": int(np.isfinite(values).sum()),
            "mean_unweighted": float(np.mean(values)),
            "sd_unweighted": float(np.std(values, ddof=1)),
            "median_unweighted": float(np.median(values)),
            "p25_unweighted": float(np.quantile(values, 0.25)),
            "p75_unweighted": float(np.quantile(values, 0.75)),
            "min": float(np.min(values)),
            "max": float(np.max(values)),
            "mean_WGT": wmean,
            "sd_WGT": wsd,
            "p25_WGT": q25,
            "median_WGT": q50,
            "p75_WGT": q75,
        }

    missing = {
        v: int(linked[v].isna().sum())
        for v in BG_ITEMS + ycols + [COUNTRY, WEIGHT]
    }
    country_counts = {
        str(k): int(v) for k, v in x[COUNTRY].value_counts().sort_index().items()
    }

    # Reconcile the current respondent-level Background CSV to the published
    # official numobs workbook snapshot; retain country-level differences.
    metadata_path = ROOT / "data/metadata/CES_microdata_numobs.xlsx"
    metadata_table = pd.read_excel(metadata_path, sheet_name="Background file",
                                   header=None, dtype=str, engine="openpyxl")
    published_counts = {}
    for _, row in metadata_table.iterrows():
        if len(row) < 2:
            continue
        country = str(row.iloc[0]).strip()
        count = str(row.iloc[1]).strip()
        if country in {"All countries","AT","BE","DE","EL","ES","FI","FR","IE","IT","NL","PT"} and count.isdigit():
            published_counts[country] = int(count)
    bg["_country_metadata_code"] = bg[COUNTRY].astype(str).str.strip().replace({"GR":"EL"})
    current_by_country = bg_country_counts
    count_reconciliation = {
        "current_background_file": BG.name,
        "current_background_sha256": hashlib.sha256(BG.read_bytes()).hexdigest(),
        "published_metadata_file": str(metadata_path.relative_to(ROOT)),
        "published_metadata_sha256": hashlib.sha256(metadata_path.read_bytes()).hexdigest(),
        "current_unique_ids": int(bg[ID].nunique()),
        "published_unique_ids": published_counts.get("All countries"),
        "difference_current_minus_published": (
            int(bg[ID].nunique()) - published_counts["All countries"]
            if "All countries" in published_counts else None
        ),
        "current_by_country": current_by_country,
        "published_by_country": {k:v for k,v in published_counts.items() if k!="All countries"},
        "difference_by_country": {
            k: current_by_country.get(k,0)-v
            for k,v in published_counts.items() if k!="All countries"
        },
        "duplicate_a0010_ids": int(bg[ID].duplicated().sum()),
        "missing_country_rows": int(bg_country_raw.isna().sum()),
        "interpretation": "Counts refer to two separately hashed source files. A difference is established, but its cause is not assigned without release-date and universe documentation."
    }
    report = {
        "status": "psychobusiness_cca_wave81_descriptive_audit",
        "wave": WAVE_ID,
        "source_files": {
            "background": BG.name,
            "monthly": MO.name,
        },
        "background_count_reconciliation": count_reconciliation,
        "sample": {
            "background_unique_ids": int(bg[ID].nunique()),
            "monthly_wave_records": int(len(mo)),
            "linked_records": int(len(linked)),
            "complete_linked_records": int(len(x)),
            "complete_pct_of_monthly": float(100 * len(x) / len(mo)),
            "countries": country_counts,
            "total_WGT": float(x[WEIGHT].sum()),
        },
        "missing_by_variable_in_linked_sample": missing,
        "background_category_distributions": background,
        "monthly_feature_descriptives": monthly,
        "coding": {
            "background_active_variables": BG_ITEMS,
            "objective_knowledge_answer_keys": KEYS,
            "special_codes": {
                "non_knowledge_background_items": {
                    "-888": "missing/skip",
                    "-999": "Don't know",
                    "-666": "prefer not to answer",
                    "-777": "not applicable / unresolved",
                    "-555": "special unresolved",
                },
                "objective_knowledge_items": {
                    "-999": "Don't know, retained as its own response category",
                    "other unrecognised/special values": "mapped to missing by the item-specific official answer-key recode",
                },
            },
            "monthly_probability_features": MONTHLY_LABELS,
            "MAM_midpoints": [-14, -10, -6, -3, -1, 1, 3, 6, 10, 14],
            "ERPS": "sum of cumulative p_j*(1-p_j), j=1..9, divided by 2.25",
            "weights": "WGT for weighted summaries; Background raw category counts also shown unweighted",
        },
        "privacy": "Aggregate counts and descriptive statistics only; no respondent IDs, coordinates or row-level records exported.",
        "limitations": [
            "Descriptive distributions are conditional on the linked complete-case CCA sample.",
            "WGT-weighted summaries use the Monthly respondent weight and are not full design-based standard errors.",
            "MAM is a bin-midpoint approximation; ERPS is an ordinal distributional uncertainty statistic.",
            "The descriptive audit does not validate a reflective psychological scale.",
        ],
    }
    out = ROOT / "outputs/psychobusiness_cca_descriptives_wave81.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": report["status"], "n": len(x), "countries": len(country_counts),
                      "output": str(out.relative_to(ROOT))}))

if __name__ == "__main__":
    main()
