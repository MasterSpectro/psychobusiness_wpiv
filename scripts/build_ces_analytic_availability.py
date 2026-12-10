#!/usr/bin/env python3
"""Build an aggregate-only CES analytic availability and weighting inventory.

Respondent identifiers and row-level records are never emitted. Questionnaire
universes are deliberately marked unverified unless documented separately.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
VARIABLES_BOOK = ROOT / "data" / "metadata" / "CES_microdata_variables.xlsx"
CATEGORIES_BOOK = ROOT / "data" / "metadata" / "CES_microdata_categories_labels.xlsx"
FILES = [
    "ecb.CES_data_background.en.csv",
    "ecb.CES_data_2022_monthly.en.csv",
    "ecb.CES_data_2023_monthly.en.csv",
    "ecb.CES_data_2024_monthly.en.csv",
    "ecb.CES_data_2025_monthly.en.csv",
    "ecb.CES_data_2026_monthly.en.csv",
    "ecb.CES_data_2026_quarterly.en.csv",
]
SEED = {
    "a0010", "a0020", "a0030", "a1020_prec", "a1010_age_prec",
    "a1010_age_prec_q", "emp_status", "emp_status_q", "emp_status_b",
    "b1000_prec", "b1010_nrchildren_prec", "b1040_partner", "b2031_prec",
    "b2032_prec", "b2050", "b2051", "b2052", "b2053_prec", "b2054_prec",
    "b2100_prec", "b3300_prec", "b4010", "b4020", "b4050", "b4100",
    "b4150", "b5010", "b5020", "b5030", "b5040", "b5050",
    "b7040_quintile", "b7040_quintile_q", "b7040_quintile_t",
    "c1120", "c1150", "c1152", "c3010", "c3110", "c3210", "c3220",
    "c3250", "c3251", "c4010", "c4031", "c6010", "c6020", "c6110",
    "c6120", "c7010", "c7111", "c7121", "c8010", "c8011",
    "wgt", "wgt_q", "wgt_t",
}
WEIGHTS = {"wgt": "Monthly", "wgt_q": "Quarterly", "wgt_t": "Topical"}
OFFICIAL_GUIDE_OVERRIDES = {
    "c5014": "Expectation for interest rate on savings accounts over the next 12 months - open-ended",
    "c5114": "Expectation for interest rate on mortgages next 12 months - open-ended",
}
CHUNK = 50000
NEGATIVE_SENTINELS = ("-888", "-999", "-777", "-666", "-555")


def family_match(name: str) -> bool:
    low = name.lower()
    return low in SEED or any(
        low.startswith(prefix) for prefix in (
            "c1150_", "c1152_", "c3250_", "c3251_", "c8010_", "c8011_",
            "q4010_", "q4011_", "q4201_", "q4251_",
        )
    )


def load_metadata() -> dict[str, dict]:
    if not VARIABLES_BOOK.exists():
        raise FileNotFoundError(VARIABLES_BOOK)
    xls = pd.ExcelFile(VARIABLES_BOOK, engine="openpyxl")
    result = {}
    required = {"module", "variable", "label"}
    for sheet in xls.sheet_names:
        if sheet not in {"Background", "Monthly", "Quarterly"}:
            continue
        # ECB workbooks contain a title/blank row before the actual header.
        # Locate the header explicitly rather than relying on a fixed row offset.
        raw = pd.read_excel(xls, sheet_name=sheet, dtype=str, header=None).fillna("")
        header_idx = None
        header_values = None
        for idx, row in raw.iterrows():
            values = [str(value).strip() for value in row.tolist()]
            normalized = {value.lower() for value in values}
            if required.issubset(normalized):
                header_idx = idx
                header_values = values
                break
        if header_idx is None:
            continue
        columns = []
        for idx, value in enumerate(header_values):
            name = str(value).strip()
            columns.append(name if name else f"unnamed_{idx}")
        frame = raw.iloc[header_idx + 1:].copy()
        frame.columns = columns
        for _, row in frame.iterrows():
            code = str(row.get("Variable", "")).strip().lower()
            if not code:
                continue
            result.setdefault(code, {
                "official_label": str(row.get("Label", "")).strip(),
                "metadata_module": str(row.get("Module", sheet)).strip(),
                "metadata_sheet": sheet,
            })
    # The current ECB Microdata Guide (2026, version 10) lists two Monthly
    # variables missing from the local variables workbook snapshot.
    for code, label in OFFICIAL_GUIDE_OVERRIDES.items():
        result[code] = {
            "official_label": label,
            "metadata_module": "Monthly",
            "metadata_sheet": "ECB Microdata Guide 2026 v10 (override)",
            "metadata_source_status": "official_guide_override_local_workbook_missing",
        }
    return result

def load_category_labels(variables: set[str]) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    """Read official category labels and identify non-substantive response labels."""
    if not CATEGORIES_BOOK.exists():
        raise FileNotFoundError(CATEGORIES_BOOK)
    xls = pd.ExcelFile(CATEGORIES_BOOK, engine="openpyxl")
    labels: dict[str, dict[str, str]] = {}
    special: dict[str, dict[str, str]] = {}
    special_terms = (
        "skipped", "don't know", "don’t know", "do not know",
        "prefer not to answer", "not applicable", "never had a paid job",
        "do not have such payment obligation", "have not submitted any applications",
    )
    required = {"module", "variable", "code", "value label"}
    for sheet in xls.sheet_names:
        if sheet not in {"Background", "Monthly", "Quarterly"}:
            continue
        raw = pd.read_excel(xls, sheet_name=sheet, dtype=str, header=None).fillna("")
        header_idx = None
        for idx, row in raw.iterrows():
            if required.issubset({str(value).strip().lower() for value in row.tolist()}):
                header_idx = idx
                break
        if header_idx is None:
            continue
        header = [str(value).strip() or f"unnamed_{i}" for i, value in enumerate(raw.iloc[header_idx].tolist())]
        frame = raw.iloc[header_idx + 1:].copy()
        frame.columns = header
        for _, row in frame.iterrows():
            variable = str(row.get("Variable", "")).strip().lower()
            code = str(row.get("Code", "")).strip()
            label = str(row.get("Value label", "")).strip()
            if variable not in variables or not code or not label:
                continue
            labels.setdefault(variable, {})[code] = label
            lower_label = label.lower()
            if code.startswith("-") or any(term in lower_label for term in special_terms):
                special.setdefault(variable, {})[code] = label
    # Negative sentinel codes may be present in the data even when omitted
    # from a category-label sheet. Retain them as unmapped special codes.
    # Current ECB Microdata Guide v9/v10 overrides a stale local label:
    # B5020 code 1 is "More than EUR 102" (substantive correct answer),
    # while -888 is the hidden "Skipped" nonresponse code.
    labels["b5020"] = {
        "1": "More than €102",
        "2": "Exactly €102",
        "3": "Less than €102",
        "4": "Don't know",
        "-888": "Skipped",
    }
    special["b5020"] = {"4": "Don't know", "-888": "Skipped"}

    default_sentinels = {
        "-888": "Skipped (standard CES sentinel; confirm variable-specific label)",
        "-999": "Do not know (standard CES sentinel; confirm variable-specific label)",
        "-666": "Prefer not to answer (standard CES sentinel; confirm variable-specific label)",
        "-777": "Unmapped structural/skip sentinel; variable-specific label required",
        "-555": "Unmapped negative special code",
    }
    for variable in variables:
        for code, label in default_sentinels.items():
            special.setdefault(variable, {}).setdefault(code, label)
    return labels, special


def classify_special_label(label: str) -> str:
    lower = label.lower()
    if any(term in lower for term in ("skipped", "prefer not to answer")):
        return "nonresponse"
    if any(term in lower for term in ("don't know", "don’t know", "do not know")):
        return "explicit_unknown"
    if any(term in lower for term in ("not applicable", "never had a paid job", "do not have such payment obligation", "have not submitted any applications")):
        return "structural_nonapplicability"
    return "unclassified_special_code"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/psychobusiness_ces_analytic_availability.json")
    args = parser.parse_args()

    metadata = load_metadata()
    variables = sorted(metadata)
    category_labels, special_labels = load_category_labels(set(variables))
    special_codes = {var: set(codes) for var, codes in special_labels.items()}
    special_types = {
        var: {code: classify_special_label(label) for code, label in labels.items()}
        for var, labels in special_labels.items()
    }
    availability = {v: {"files": []} for v in variables}
    file_reports = []
    wave_availability = {}
    for filename in FILES:
        path = RAW / filename
        if not path.exists():
            file_reports.append({"file": filename, "status": "missing"})
            continue
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        module = "Background" if "background" in filename else ("Monthly" if "monthly" in filename else "Quarterly")
        present = [v for v in variables if v in header]
        # All actual candidate columns plus the technical survey-round/country
        # fields are read in chunks; no respondent identifier is written.
        read_cols = list(dict.fromkeys(present + [c for c in ("a0020", "a0030") if c in header]))
        counts = {v: {"nonblank_n": 0, "blank_n": 0, "special_code_counts": {}} for v in present}
        rows = 0
        wave_counts: dict[str, dict] = {}
        for chunk in pd.read_csv(path, usecols=read_cols, dtype=str, chunksize=CHUNK, low_memory=False):
            rows += len(chunk)
            normalized_matrix = chunk[present].astype("string").apply(lambda col: col.str.strip())
            blank_matrix = normalized_matrix.isna() | normalized_matrix.isin(["", "nan", "NaN", "None"])
            nonblank_counts = (~blank_matrix).sum()
            blank_counts = blank_matrix.sum()
            for var in present:
                counts[var]["nonblank_n"] += int(nonblank_counts[var])
                counts[var]["blank_n"] += int(blank_counts[var])

            # Count standard negative sentinels in vectorized passes across the full module matrix.
            for code in NEGATIVE_SENTINELS:
                code_counts = normalized_matrix.eq(code).sum()
                for var, n in code_counts.items():
                    if n:
                        counts[var]["special_code_counts"][code] = counts[var]["special_code_counts"].get(code, 0) + int(n)

            # Positive special categories (e.g. "Skipped", "Don't know") are variable-specific.
            for var, codes in special_codes.items():
                if var not in present:
                    continue
                for code in codes:
                    if code.startswith("-"):
                        continue
                    n = int(normalized_matrix[var].eq(code).sum())
                    if n:
                        counts[var]["special_code_counts"][code] = counts[var]["special_code_counts"].get(code, 0) + n

            # Aggregate the full variable matrix by survey round; only counts are retained.
            if "a0030" in normalized_matrix.columns:
                wave_labels = normalized_matrix["a0030"].fillna("MISSING_WAVE")
                row_counts = wave_labels.value_counts(dropna=False)
                value_matrix = normalized_matrix.drop(columns=["a0030"])
                grouped = value_matrix.groupby(wave_labels).count()
                for label, row_n in row_counts.items():
                    label = str(label)
                    target = wave_counts.setdefault(label, {"rows": 0, "variables": {}})
                    target["rows"] += int(row_n)
                    if label in grouped.index:
                        for var, count in grouped.loc[label].items():
                            item = target["variables"].setdefault(var, {"nonblank_n": 0})
                            item["nonblank_n"] += int(count)
        weight_name = next((w for w in WEIGHTS if w in header), None)
        if wave_counts:
            for wave_label, wave_item in wave_counts.items():
                for var, var_item in wave_item["variables"].items():
                    var_item["nonblank_pct"] = round(100 * var_item["nonblank_n"] / wave_item["rows"], 4) if wave_item["rows"] else None
            wave_availability[filename] = wave_counts
        file_reports.append({
            "file": filename,
            "module": module,
            "status": "audited",
            "rows": rows,
            "columns": len(header),
            "metadata_variables_present": len(present),
            "unmatched_header_columns": sorted(set(header) - set(present)),
            "weight_column": weight_name,
            "weight_module": WEIGHTS.get(weight_name) if weight_name else None,
        })
        for var in present:
            item = counts[var]
            special_counts = item["special_code_counts"]
            nonresponse_n = sum(n for code, n in special_counts.items() if special_types.get(var, {}).get(code) == "nonresponse")
            explicit_unknown_n = sum(n for code, n in special_counts.items() if special_types.get(var, {}).get(code) == "explicit_unknown")
            structural_n = sum(n for code, n in special_counts.items() if special_types.get(var, {}).get(code) == "structural_nonapplicability")
            unclassified_n = sum(n for code, n in special_counts.items() if special_types.get(var, {}).get(code) == "unclassified_special_code")
            scale_usable_n = max(0, item["nonblank_n"] - nonresponse_n - explicit_unknown_n - structural_n - unclassified_n)
            availability[var]["files"].append({
                "file": filename,
                "module": module,
                "rows": rows,
                **item,
                "nonresponse_n": nonresponse_n,
                "explicit_unknown_n": explicit_unknown_n,
                "structural_nonapplicability_n": structural_n,
                "unclassified_special_code_n": unclassified_n,
                "scale_usable_n": scale_usable_n,
                "scale_usable_pct": round(100 * scale_usable_n / rows, 4) if rows else None,
                "nonblank_pct": round(100 * item["nonblank_n"] / rows, 4) if rows else None,
            })

    for var, item in availability.items():
        item.update(metadata[var])
        item["category_labels"] = category_labels.get(var, {})
        item["special_response_labels"] = special_labels.get(var, {})
        item["special_response_types"] = special_types.get(var, {})
        item["category_metadata_status"] = (
            "labels_available" if var in category_labels
            else "no_category_labels_in_regular_module_workbook"
        )
        item["category_metadata_source_status"] = (
            "ECB Microdata Guide v9/v10 override; local category workbook conflict"
            if var == "b5020" else "CES_microdata_categories_labels.xlsx"
        )
        item["weight_role"] = (
            "module survey weight; use only for its documented target estimand"
            if var in WEIGHTS else None
        )
        item["universe_status"] = "not_verified_from_metadata_inventory; questionnaire/specification required"
        item["measurement_status"] = "candidate_only; confirm scale, reference period and coding before modeling"
        item["observed_in_files"] = [x["file"] for x in item["files"]]
        item["observed_modules"] = sorted({x["module"] for x in item["files"]})

    report = {
        "status": "aggregate_availability_inventory",
        "scope": "all official variables from Background, Monthly and Quarterly data modules; aggregate counts only; no respondent identifiers or row-level records exported",
        "metadata_source": str(VARIABLES_BOOK.relative_to(ROOT)),
        "category_metadata_source": str(CATEGORIES_BOOK.relative_to(ROOT)),
        "metadata_reconciliation_warnings": [
            "The local category workbook mislabels B5020 code 1 as Skipped; ECB Microdata Guide v9/v10 defines it as More than EUR 102. The official guide override is applied; -888 is the actual skip code.",
            "The local CES_microdata_variables.xlsx snapshot omits c5014 and c5114 although the ECB Microdata Guide 2026 v10 lists them as Monthly open-ended interest-rate expectations; official guide overrides are applied.",
            "The category workbook includes both older c7110/c7120 and current c7111/c7121 labels. The released files contain both code families; preserve the code-version distinction.",
            "The ECB observation-count workbook's Background total does not match the released Background CSV; retain this discrepancy pending release/version reconciliation."
        ],
        "files": file_reports,
        "wave_availability": wave_availability,
        "variables": availability,
        "module_weight_rules": {
            "Monthly": "WGT (wgt), present in monthly files audited",
            "Quarterly": "WGT_Q (wgt_q), present in quarterly file audited",
            "Topical": "WGT_T (wgt_t), not present in the seven raw files audited",
            "Background": "No weight column observed in the Background CSV; do not borrow Monthly/Quarterly weights without an official documented rule",
        },
        "critical_limits": [
            "Column presence is not proof of response eligibility or valid measurement.",
            "Observed nonblank counts do not establish questionnaire universes or reasons for missingness.",
            "Wave-specific nonblank counts are descriptive only; questionnaire wording, skip logic, fieldwork dates and wave-specific universes remain to be audited.",
            "Official category labels and identified special-response labels are retained separately; nonresponse, structural nonapplicability and unmapped negative sentinel codes are counted separately from substantive answers.",
            "Topical modules are documented in metadata but no corresponding topical respondent CSV is among the seven files audited.",
            "This inventory does not authorize a merge, factor analysis, ACM, clustering or index construction.",
        ],
    }
    output = ROOT / args.out
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    inventory_rows = []
    for variable, item in availability.items():
        for file_item in item["files"]:
            inventory_rows.append({
                "module": file_item["module"],
                "variable": variable,
                "official_label": item.get("official_label"),
                "metadata_module": item.get("metadata_module"),
                "metadata_sheet": item.get("metadata_sheet"),
                "metadata_source_status": item.get("metadata_source_status", "local_variables_workbook"),
                "file": file_item["file"],
                "rows": file_item["rows"],
                "nonblank_n": file_item["nonblank_n"],
                "nonblank_pct": file_item.get("nonblank_pct"),
                "blank_n": file_item["blank_n"],
                "nonresponse_n": file_item.get("nonresponse_n"),
                "explicit_unknown_n": file_item.get("explicit_unknown_n"),
                "structural_nonapplicability_n": file_item.get("structural_nonapplicability_n"),
                "unclassified_special_code_n": file_item.get("unclassified_special_code_n"),
                "scale_usable_n": file_item.get("scale_usable_n"),
                "scale_usable_pct": file_item.get("scale_usable_pct"),
                "special_code_counts_json": json.dumps(file_item.get("special_code_counts", {}), ensure_ascii=False, sort_keys=True),
                "category_labels_json": json.dumps(item.get("category_labels", {}), ensure_ascii=False, sort_keys=True),
                "special_response_types_json": json.dumps(item.get("special_response_types", {}), ensure_ascii=False, sort_keys=True),
                "category_metadata_status": item.get("category_metadata_status"),
                "category_metadata_source_status": item.get("category_metadata_source_status"),
                "weight_role": item.get("weight_role"),
            })
    inventory_path = ROOT / "outputs" / "psychobusiness_ces_variable_inventory.csv"
    pd.DataFrame(inventory_rows).to_csv(inventory_path, index=False, encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "module_variable_codes_in_metadata": len(variables),
        "inventory_rows": len(inventory_rows),
        "audited_files": sum(x["status"] == "audited" for x in file_reports),
        "output": str(output.relative_to(ROOT)),
        "inventory_csv": str(inventory_path.relative_to(ROOT)),
    }))


if __name__ == "__main__":
    main()

# 2026-12-10: rerun aggregate availability inventory after corrected CES coverage audit.

# 2026-12-10: keep explicit unknown, nonresponse and structural skip codes distinct.

# 2026-12-10: inventory every official variable in Background, Monthly and Quarterly files.

# 2026-12-10: vectorized response-code counting across all official CES module fields.

# 2026-12-10: reconcile all monthly columns against ECB Microdata Guide v10.

# 2026-12-10: record guide-vs-workbook provenance for every category label.

# 2026-12-10: retain explicit source provenance for the B5020 category override.
