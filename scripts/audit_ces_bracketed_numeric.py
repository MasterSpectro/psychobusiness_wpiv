#!/usr/bin/env python3
"""Audit ECB open-ended/bracketed household-spending response routing."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
LABELS = ROOT / "data" / "metadata" / "CES_microdata_categories_labels.xlsx"
FILES = [
    "ecb.CES_data_2022_monthly.en.csv",
    "ecb.CES_data_2023_monthly.en.csv",
    "ecb.CES_data_2024_monthly.en.csv",
    "ecb.CES_data_2025_monthly.en.csv",
    "ecb.CES_data_2026_monthly.en.csv",
]
PAIRS = [("c6020", "c6030", "c6010"), ("c6120", "c6130", "c6110")]
SENTINELS = {"-999", "-888", "-777", "-666", "-555"}
CHUNK = 50000


def load_labels() -> dict[str, dict[str, str]]:
    xls = pd.ExcelFile(LABELS, engine="openpyxl")
    raw = pd.read_excel(xls, sheet_name="Monthly", dtype=str, header=None).fillna("")
    header_idx = None
    for idx, row in raw.iterrows():
        if {"module", "variable", "code", "value label"}.issubset(
            {str(v).strip().lower() for v in row.tolist()}
        ):
            header_idx = idx
            break
    if header_idx is None:
        raise ValueError("Monthly category-label header not found")
    header = [str(v).strip() or f"unnamed_{i}" for i, v in enumerate(raw.iloc[header_idx].tolist())]
    frame = raw.iloc[header_idx + 1:].copy()
    frame.columns = header
    labels: dict[str, dict[str, str]] = {}
    for _, row in frame.iterrows():
        variable = str(row.get("Variable", "")).strip().lower()
        code = str(row.get("Code", "")).strip()
        label = str(row.get("Value label", "")).strip()
        if variable and code and label:
            labels.setdefault(variable, {})[code] = label
    return labels


def main() -> None:
    labels = load_labels()
    results = []
    codebook = {}
    for numeric_var, bracket_var, qualitative_var in PAIRS:
        dk_codes = [
            code for code, label in labels.get(numeric_var, {}).items()
            if "don't know" in label.lower() or "don’t know" in label.lower() or "do not know" in label.lower()
        ]
        if "-999" not in dk_codes:
            dk_codes.append("-999")  # Explicitly documented in ECB Microdata Guide v10
        codebook[numeric_var] = {
            "numeric_label": "Open-ended percentage; official valid range -100 to 100; -999 = Don't know",
            "explicit_unknown_codes": dk_codes,
            "bracket_variable": bracket_var,
            "qualitative_variable": qualitative_var,
            "bracket_categories": labels.get(bracket_var, {}),
        }

    for filename in FILES:
        path = RAW / filename
        if not path.exists():
            continue
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        usecols = [c for c in ["a0020", "a0030"] + [v for pair in PAIRS for v in pair] if c in header]
        for chunk in pd.read_csv(path, usecols=usecols, dtype=str, chunksize=CHUNK, low_memory=False):
            country = chunk["a0020"].astype("string").str.strip().fillna("MISSING_COUNTRY")
            wave = chunk["a0030"].astype("string").str.strip().fillna("MISSING_WAVE")
            for numeric_var, bracket_var, qualitative_var in PAIRS:
                raw_num = chunk[numeric_var].astype("string").str.strip()
                raw_bracket = chunk[bracket_var].astype("string").str.strip()
                raw_qualitative = chunk[qualitative_var].astype("string").str.strip()
                num = pd.to_numeric(raw_num, errors="coerce")
                dk_codes = set(codebook[numeric_var]["explicit_unknown_codes"])
                numeric_dk = num.eq(-999)
                numeric_valid = num.notna() & (~num.isin([-999, -888, -777, -666, -555])) & (~numeric_dk)
                bracket_valid = raw_bracket.notna() & (~raw_bracket.isin(["", "nan", "NaN", "None"])) & (~raw_bracket.isin(SENTINELS))
                group = pd.DataFrame({
                    "country": country,
                    "wave": wave,
                    "rows": 1,
                    "numeric_valid": numeric_valid.astype("int64"),
                    "numeric_unknown": numeric_dk.astype("int64"),
                    "bracket_valid": bracket_valid.astype("int64"),
                    "both_valid": (numeric_valid & bracket_valid).astype("int64"),
                    "bracket_with_unknown": (bracket_valid & numeric_dk).astype("int64"),
                    "bracket_without_numeric_or_unknown": (bracket_valid & ~numeric_valid & ~numeric_dk).astype("int64"),
                    "numeric_without_bracket": (numeric_valid & ~bracket_valid).astype("int64"),
                    "numeric_zero_with_bracket": ((num == 0) & bracket_valid).astype("int64"),
                    "numeric_nonzero_with_bracket": ((num != 0) & numeric_valid & bracket_valid).astype("int64"),
                    "numeric_negative_with_bracket": ((num < 0) & numeric_valid & bracket_valid).astype("int64"),
                    "qualitative_unchanged_with_bracket": ((raw_qualitative == "5") & bracket_valid).astype("int64"),
                    "qualitative_other_with_bracket": ((raw_qualitative.notna()) & (raw_qualitative != "5") & bracket_valid).astype("int64"),
                    "neither": (~numeric_valid & ~bracket_valid & ~numeric_dk).astype("int64"),
                })
                agg = group.groupby(["country", "wave"]).sum(numeric_only=True).reset_index()
                for _, row in agg.iterrows():
                    results.append({
                        "file": filename,
                        "numeric_variable": numeric_var,
                        "bracket_variable": bracket_var,
                        "country": str(row["country"]),
                        "wave": str(row["wave"]),
                        **{k: int(row[k]) for k in [
                            "rows", "numeric_valid", "numeric_unknown", "bracket_valid",
                            "both_valid", "bracket_with_unknown",
                            "bracket_without_numeric_or_unknown", "numeric_without_bracket",
                            "numeric_zero_with_bracket", "numeric_nonzero_with_bracket",
                            "numeric_negative_with_bracket", "qualitative_unchanged_with_bracket",
                            "qualitative_other_with_bracket", "neither",
                        ]},
                    })

    # Collapse repeated chunk aggregates to one country-wave-variable record.
    combined = {}
    for row in results:
        key = (row["file"], row["numeric_variable"], row["bracket_variable"], row["country"], row["wave"])
        target = combined.setdefault(key, {k: row[k] for k in ["file", "numeric_variable", "bracket_variable", "country", "wave"]})
        for k in ["rows", "numeric_valid", "numeric_unknown", "bracket_valid", "both_valid", "bracket_with_unknown",
                  "bracket_without_numeric_or_unknown", "numeric_without_bracket",
                  "numeric_zero_with_bracket", "numeric_nonzero_with_bracket",
                  "numeric_negative_with_bracket", "qualitative_unchanged_with_bracket",
                  "qualitative_other_with_bracket", "neither"]:
            target[k] = target.get(k, 0) + row[k]

    report = {
        "status": "aggregate_bracketed_numeric_routing_audit",
        "scope": "country-wave response-pattern counts only; no respondent IDs or row-level values exported",
        "official_labels": codebook,
        "groups": list(combined.values()),
        "critical_limits": [
            "This audit checks whether bracketed responses align with explicit unknown responses; it does not calculate imputed numeric values.",
            "Follow the ECB conditional-median procedure only after confirming the exact questionnaire routing and bracket definitions.",
            "Numeric outliers and weighted winsorisation are not handled in this routing audit.",
        ],
    }
    output = ROOT / "outputs" / "psychobusiness_ces_bracketed_numeric_audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "country_wave_groups": len(report["groups"]),
        "output": str(output.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: verify official ECB routing for numeric and bracketed spending questions.

# 2026-12-10: test whether zero is the numeric sentinel for bracket-routed Don’t know responses.

# 2026-12-10: export zero/nonzero values for bracketed spending cases.

# 2026-12-10: compare numeric -999 sentinel as a number, including decimal-formatted cells.
