#!/usr/bin/env python3
"""Aggregate Background response distributions by country using ECB labels."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
LABELS = ROOT / "data" / "metadata" / "CES_microdata_categories_labels.xlsx"
VARIABLES = [
    "b4010", "b4020", "b4050", "b4100", "b4150",
    "b5010", "b5020", "b5030", "b5040", "b5050",
    "b2031_prec", "b2032_prec", "emp_status_b",
]
ANSWER_KEYS = {"b5020": "1", "b5030": "3", "b5040": "2", "b5050": "2"}


def response_type(label: str | None, code: str) -> str:
    value = (label or "").lower()
    if any(x in value for x in ("skipped", "prefer not to answer")):
        return "nonresponse"
    if any(x in value for x in ("don't know", "don’t know", "do not know")):
        return "explicit_unknown"
    if any(x in value for x in ("never had a paid job", "not applicable")):
        return "structural_nonapplicability"
    if code.startswith("-"):
        return "unclassified_special_code"
    return "substantive_category"


def load_labels() -> dict[str, dict[str, str]]:
    xls = pd.ExcelFile(LABELS, engine="openpyxl")
    raw = pd.read_excel(xls, sheet_name="Background", dtype=str, header=None).fillna("")
    header_idx = None
    for idx, row in raw.iterrows():
        if {"module", "variable", "code", "value label"}.issubset(
            {str(v).strip().lower() for v in row.tolist()}
        ):
            header_idx = idx
            break
    if header_idx is None:
        raise ValueError("Background category-label header not found")
    header = [str(v).strip() or f"unnamed_{i}" for i, v in enumerate(raw.iloc[header_idx].tolist())]
    frame = raw.iloc[header_idx + 1:].copy()
    frame.columns = header
    labels: dict[str, dict[str, str]] = {}
    for _, row in frame.iterrows():
        variable = str(row.get("Variable", "")).strip().lower()
        code = str(row.get("Code", "")).strip()
        label = str(row.get("Value label", "")).strip()
        if variable in VARIABLES and code and label:
            labels.setdefault(variable, {})[code] = label
    # Correct the stale local category workbook using the ECB Microdata Guide v9/v10.
    labels["b5020"] = {
        "1": "More than €102",
        "2": "Exactly €102",
        "3": "Less than €102",
        "4": "Don't know",
        "-888": "Skipped",
    }
    for variable in VARIABLES:
        labels.setdefault(variable, {}).setdefault("-888", "Skipped (standard CES nonresponse sentinel)")
        labels.setdefault(variable, {}).setdefault("-999", "Do not know (standard CES unknown sentinel)")
        labels.setdefault(variable, {}).setdefault("-666", "Prefer not to answer (standard CES nonresponse sentinel)")
        labels.setdefault(variable, {}).setdefault("-777", "Unmapped structural/skip sentinel")
        labels.setdefault(variable, {}).setdefault("-555", "Unmapped negative special code")
    return labels


def main() -> None:
    labels = load_labels()
    usecols = ["a0020"] + VARIABLES
    header = pd.read_csv(RAW, nrows=0).columns.str.lower().tolist()
    usecols = [c for c in usecols if c in header]
    if "a0020" not in usecols:
        raise ValueError("Country field a0020 missing from Background file")
    df = pd.read_csv(RAW, usecols=usecols, dtype=str, low_memory=False)
    df["a0020"] = df["a0020"].astype("string").str.strip()
    countries = sorted(df["a0020"].dropna().unique().tolist())
    results = []
    for variable in VARIABLES:
        if variable not in df.columns:
            continue
        codes = df[["a0020", variable]].copy()
        codes[variable] = codes[variable].astype("string").str.strip().fillna("__BLANK__")
        grouped = codes.groupby(["a0020", variable], dropna=False).size().reset_index(name="n")
        totals = codes.groupby("a0020").size().to_dict()
        for _, row in grouped.iterrows():
            country = str(row["a0020"])
            code = str(row[variable])
            label = labels.get(variable, {}).get(code)
            if code == "__BLANK__":
                kind = "blank"
            else:
                kind = response_type(label, code)
            if variable in ANSWER_KEYS:
                if code == ANSWER_KEYS[variable]:
                    answer_status = "correct"
                elif kind == "substantive_category":
                    answer_status = "incorrect"
                else:
                    answer_status = kind
            else:
                answer_status = None
            results.append({
                "country": country,
                "variable": variable,
                "official_label": label,
                "code": code,
                "response_type": kind,
                "answer_status": answer_status,
                "n": int(row["n"]),
                "country_n": int(totals[country]),
                "pct_within_country": round(100 * int(row["n"]) / int(totals[country]), 4),
            })

    report = {
        "status": "aggregate_background_response_distribution",
        "scope": "Background response-code frequencies by country; no respondent identifiers or row-level data exported",
        "rows": int(len(df)),
        "countries": countries,
        "variables_audited": [v for v in VARIABLES if v in df.columns],
        "category_label_source": str(LABELS.relative_to(ROOT)),
        "official_guide_overrides": {
            "financial_knowledge_answer_key": {
                "b5020": {"correct_code": "1", "rationale": "EUR 100 at 2% compounded annually for 5 years exceeds EUR 102 (approximately EUR 110.41)."},
                "b5030": {"correct_code": "3", "rationale": "A 1% nominal rate with 2% inflation implies lower purchasing power."},
                "b5040": {"correct_code": "2", "rationale": "A single-company stock is not usually safer than a diversified mutual fund."},
                "b5050": {"correct_code": "2", "rationale": "At 20% annual compound interest, EUR 1,000 doubles in about 3.8 years."}
            },
            "b5020": {
                "source": "ECB Consumer Expectations Survey Microdata Guide v9/v10",
                "labels": {
                    "1": "More than €102",
                    "2": "Exactly €102",
                    "3": "Less than €102",
                    "4": "Don't know",
                    "-888": "Skipped",
                },
                "note": "Local category workbook incorrectly labels code 1 as Skipped; official guide identifies it as the correct answer and takes precedence."
            }
        },
        "financial_knowledge_answer_key": ANSWER_KEYS,
        "distributions": results,
        "critical_limits": [
            "Country-level category frequencies do not identify questionnaire universes or skip logic.",
            "Don't know, skipped, structural nonapplicability and blank responses remain distinct.",
            "No score, factor, index or imputation is performed.",
            "Background has no survey weight in the released file; frequencies are unweighted.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_ces_background_response_patterns.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "rows": report["rows"],
        "countries": len(countries),
        "variables": len(report["variables_audited"]),
        "distribution_rows": len(results),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: keep country-level response modalities separate for empirical screening.

# 2026-12-10: treat B5020 code 1 as the substantive correct answer, not a skip.

# 2026-12-10: map standard CES negative sentinels before country frequency summaries.

# 2026-12-10: report item-level correctness separately from explicit unknowns and skips.
