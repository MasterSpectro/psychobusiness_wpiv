#!/usr/bin/env python3
"""Psychometric diagnostics for CES objective financial-knowledge items."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
ITEMS = {"b5020": "1", "b5030": "3", "b5040": "2", "b5050": "2"}
DONT_KNOW = {"b5020": "4", "b5030": "4", "b5040": "3", "b5050": "5"}
VALID_CODES = {
    "b5020": {"1", "2", "3", "4"},
    "b5030": {"1", "2", "3", "4"},
    "b5040": {"1", "2", "3"},
    "b5050": {"1", "2", "3", "4", "5"},
}
SELF_LABELS = {
    "1": "Not knowledgeable",
    "2": "More or less knowledgeable",
    "3": "Knowledgeable",
    "4": "Very knowledgeable",
}
SKIP = "-888"


def correlation_summary(frame: pd.DataFrame, self_col: str = "b5010") -> dict:
    score = frame["correct_n"].astype(float)
    self_rating = pd.to_numeric(frame[self_col], errors="coerce")
    result = spearmanr(self_rating, score, nan_policy="omit")
    return {
        "n": int(self_rating.notna().sum()),
        "spearman_rho": float(result.statistic) if np.isfinite(result.statistic) else None,
        "spearman_p_value": float(result.pvalue) if np.isfinite(result.pvalue) else None,
    }


def main() -> None:
    usecols = ["a0020", "b5010"] + list(ITEMS)
    raw = pd.read_csv(RAW, usecols=usecols, dtype=str, low_memory=False)
    for col in usecols:
        raw[col] = raw[col].astype("string").str.strip()

    for variable, correct_code in ITEMS.items():
        raw[f"{variable}_correct"] = (raw[variable] == correct_code).astype("int8")
        raw[f"{variable}_dont_know"] = (raw[variable] == DONT_KNOW[variable]).astype("int8")
        raw[f"{variable}_skip"] = (raw[variable] == SKIP).astype("int8")
        valid_codes = VALID_CODES[variable]
        # Only documented substantive answer codes are classified as incorrect.
        raw[f"{variable}_incorrect"] = (
            raw[variable].isin(valid_codes)
            & (~raw[variable].isin({correct_code, DONT_KNOW[variable]}))
        ).astype("int8")
        raw[f"{variable}_valid"] = raw[variable].isin(valid_codes).astype("int8")

    correct_cols = [f"{v}_correct" for v in ITEMS]
    dk_cols = [f"{v}_dont_know" for v in ITEMS]
    skip_cols = [f"{v}_skip" for v in ITEMS]
    incorrect_cols = [f"{v}_incorrect" for v in ITEMS]
    raw["correct_n"] = raw[correct_cols].sum(axis=1)
    raw["dont_know_n"] = raw[dk_cols].sum(axis=1)
    raw["skip_n"] = raw[skip_cols].sum(axis=1)
    raw["incorrect_n"] = raw[incorrect_cols].sum(axis=1)
    raw["valid_item_n"] = raw[[f"{v}_valid" for v in ITEMS]].sum(axis=1)
    raw["attempted_n"] = raw["valid_item_n"] - raw["dont_know_n"]
    raw["accuracy_attempted"] = np.where(
        raw["attempted_n"] > 0,
        raw["correct_n"] / raw["attempted_n"],
        np.nan,
    )

    complete = raw["b5010"].isin(SELF_LABELS) & (raw["valid_item_n"] == 4) & (raw["skip_n"] == 0)
    analysis = raw.loc[complete].copy()
    if len(analysis) < 1000:
        raise ValueError(f"Too few complete knowledge cases: {len(analysis)}")

    item_p = analysis[correct_cols].mean().to_numpy(dtype=float)
    item_q = 1 - item_p
    total_score = analysis["correct_n"].astype(float)
    score_variance = float(total_score.var(ddof=1))
    kr20 = (
        (len(ITEMS) / (len(ITEMS) - 1))
        * (1 - float(np.sum(item_p * item_q)) / score_variance)
        if score_variance > 0 else None
    )

    item_total = {}
    for variable in ITEMS:
        col = f"{variable}_correct"
        rest = analysis["correct_n"] - analysis[col]
        item_total[variable] = float(analysis[col].corr(rest))

    phi = analysis[correct_cols].corr().to_dict()

    self_assessment = []
    for code, label in SELF_LABELS.items():
        group = analysis[analysis["b5010"] == code]
        self_assessment.append({
            "code": code,
            "label": label,
            "n": int(len(group)),
            "mean_correct_n_of_4": float(group["correct_n"].mean()),
            "mean_accuracy_among_attempted": float(group["accuracy_attempted"].mean()),
            "score_distribution": {
                str(score): int((group["correct_n"] == score).sum())
                for score in range(5)
            },
        })

    country_summary = []
    for country, group in analysis.groupby("a0020"):
        rho = spearmanr(pd.to_numeric(group["b5010"], errors="coerce"), group["correct_n"])
        country_summary.append({
            "country": str(country),
            "n": int(len(group)),
            "mean_correct_n_of_4": float(group["correct_n"].mean()),
            "spearman_self_assessment_vs_correct_n": float(rho.statistic) if np.isfinite(rho.statistic) else None,
        })

    pooled_counts = {
        "correct_n": int(analysis["correct_n"].sum()),
        "incorrect_n": int(analysis["incorrect_n"].sum()),
        "dont_know_n": int(analysis["dont_know_n"].sum()),
        "skip_n": int(analysis["skip_n"].sum()),
        "respondent_n": int(len(analysis)),
    }
    report = {
        "status": "exploratory_financial_knowledge_psychometric_diagnostics",
        "scope": "unweighted item-level diagnostics; no respondent-level records or scores exported",
        "answer_key": ITEMS,
        "dont_know_codes": DONT_KNOW,
        "input_rows": int(len(raw)),
        "analysis_rows": int(len(analysis)),
        "analysis_pct_of_input": round(100 * len(analysis) / len(raw), 4),
        "pooled_item_correct_rates": {
            variable: float(analysis[f"{variable}_correct"].mean())
            for variable in ITEMS
        },
        "kr20_binary_item_reliability": float(kr20) if kr20 is not None else None,
        "item_rest_correlations": item_total,
        "pairwise_phi_correlations": phi,
        "self_assessment_vs_objective_knowledge": correlation_summary(analysis),
        "self_assessment_groups": self_assessment,
        "country_summary": country_summary,
        "pooled_response_counts": pooled_counts,
        "methodological_limits": [
            "This is an unweighted Background analysis because the released Background file has no sampling weight.",
            "Don't-know responses score zero in the 0–4 correct-count, but are separately reported and excluded from attempted-answer accuracy.",
            "The 0–4 count and KR-20 are diagnostics only, not a validated financial-literacy scale.",
            "Cross-country differences and measurement invariance have not been resolved.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_financial_knowledge_diagnostics.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "input_rows": report["input_rows"],
        "analysis_rows": report["analysis_rows"],
        "kr20": report["kr20_binary_item_reliability"],
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: validate item-level scoring and KR-20 before proposing a financial-literacy scale.


# Reproducibility note: keep the five institutional trust items separate unless the ordinal measurement gate passes.
