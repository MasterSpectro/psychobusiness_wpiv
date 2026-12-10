#!/usr/bin/env python3
"""Create an aggregate metadata inventory for the CES multivariate study.

This script reads only official CES metadata workbooks and metadata archives.
It never loads respondent microdata and never exports respondent-level records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
METADATA = ROOT / "data" / "metadata"
CANDIDATE_CODES = {
    "C1120", "C1150", "C1152", "C3010", "C3110", "C6020", "C6120",
    "B7040", "A1010", "A0010", "A0020", "A0030",
}
KEYWORDS = (
    "expect", "inflation", "price", "spend", "consum", "financial",
    "income", "employment", "job", "risk", "trust", "confiden",
    "saving", "wealth", "household", "education", "age", "gender",
    "situation", "probabil", "uncertaint", "expectation",
)
CODE_RE = re.compile(r"(?<![A-Z0-9])(C\d{3,4}|A\d{3,4}|B\d{3,4}|WGT(?:_Q)?)(?![A-Z0-9])")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def scalar(value):
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        value = value.item()
    return str(value)[:1000]


def inspect_workbook(path: Path) -> dict:
    xls = pd.ExcelFile(path, engine="openpyxl")
    result = {"file": str(path.relative_to(ROOT)), "sha256": sha256(path), "sheets": []}
    for sheet in xls.sheet_names:
        frame = pd.read_excel(xls, sheet_name=sheet, dtype=str).fillna("")
        headers = [str(c) for c in frame.columns]
        matched = []
        for row in frame.itertuples(index=False, name=None):
            cells = [str(v).strip() for v in row]
            joined = " | ".join(cells)
            codes = sorted(set(CODE_RE.findall(joined)))
            upper = joined.upper()
            if any(code in CANDIDATE_CODES for code in codes) or any(k.upper() in upper for k in KEYWORDS):
                item = {headers[i]: scalar(row[i]) for i in range(min(len(headers), len(row)))}
                item["_matched_codes"] = [c for c in codes if c in CANDIDATE_CODES]
                matched.append(item)
        result["sheets"].append({
            "sheet": sheet,
            "rows": int(len(frame)),
            "columns": headers,
            "candidate_rows": matched[:500],
            "candidate_rows_returned": min(len(matched), 500),
            "candidate_rows_total": len(matched),
        })
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/psychobusiness_multivariate_metadata_audit.json")
    args = parser.parse_args()
    report = {
        "status": "incomplete",
        "scope": "official CES metadata only; no respondent microdata loaded",
        "candidate_codes_seed": sorted(CANDIDATE_CODES),
        "candidate_keyword_search": list(KEYWORDS),
        "workbooks": [],
        "archives": [],
        "limitations": [
            "Keyword matches are candidate discovery only, not evidence of construct validity.",
            "Questionnaire wording, response scale, reference period, target population and wave comparability require human review.",
            "A code's presence in a metadata workbook does not prove availability in every country or wave.",
        ],
    }
    if not METADATA.exists():
        raise FileNotFoundError(f"Metadata directory not found: {METADATA}")
    for path in sorted(METADATA.glob("*.xlsx")):
        report["workbooks"].append(inspect_workbook(path))
    for path in sorted(METADATA.glob("*.zip")):
        with zipfile.ZipFile(path) as archive:
            report["archives"].append({
                "file": str(path.relative_to(ROOT)),
                "sha256": sha256(path),
                "members": archive.namelist()[:1000],
                "member_count": len(archive.namelist()),
            })
    report["status"] = "audited_metadata_inventory" if report["workbooks"] else "blocked_no_workbooks"
    output = ROOT / args.out
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "workbooks": len(report["workbooks"]),
        "archives": len(report["archives"]),
        "output": str(output.relative_to(ROOT)),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
