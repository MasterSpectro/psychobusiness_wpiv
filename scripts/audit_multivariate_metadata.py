#!/usr/bin/env python3
"""Create an aggregate inventory from official CES metadata files and archives.

Only metadata are read. Respondent microdata are never loaded or exported.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
METADATA_DIRS = (ROOT / "data" / "metadata", ROOT / "data" / "raw")
CANDIDATE_CODES = {
    "C1120", "C1150", "C1152", "C3010", "C3110", "C3210", "C3220",
    "C3250", "C3251", "C4010", "C4031", "C6020", "C6120", "C6010",
    "C6110", "C7010", "C7111", "C7121", "C8010", "C8011", "B4010",
    "B4020", "B4050", "B4100", "B4150", "B5010", "B5020", "B5030",
    "B5040", "B5050", "B7040", "A0010", "A0020", "A0030", "WGT",
    "WGT_Q", "WGT_T",
}
KEYWORDS = (
    "expect", "inflation", "price", "spend", "consum", "financial",
    "income", "employment", "job", "risk", "trust", "confiden",
    "saving", "wealth", "household", "education", "age", "gender",
    "situation", "probabil", "uncertaint", "expectation", "inequal",
    "planning", "literacy", "credit", "housing",
)
CODE_RE = re.compile(r"(?<![A-Z0-9])(C\d{3,4}|A\d{3,4}|B\d{3,4}|WGT(?:_Q|_T)?)(?![A-Z0-9])")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_path(path: Path) -> str:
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


def inspect_frame(frame: pd.DataFrame, source: str, sheet: str) -> dict:
    frame = frame.fillna("")
    headers = [str(c) for c in frame.columns]
    matched = []
    for row in frame.itertuples(index=False, name=None):
        cells = [str(v).strip() for v in row]
        joined = " | ".join(cells)
        codes = sorted(set(CODE_RE.findall(joined.upper())))
        upper = joined.upper()
        if any(code in CANDIDATE_CODES for code in codes) or any(k.upper() in upper for k in KEYWORDS):
            item = {headers[i]: scalar(row[i]) for i in range(min(len(headers), len(row)))}
            item["_matched_codes"] = [c for c in codes if c in CANDIDATE_CODES]
            matched.append(item)
    return {
        "source": source,
        "sheet_or_table": sheet,
        "rows": int(len(frame)),
        "columns": headers,
        "candidate_rows": matched[:1000],
        "candidate_rows_returned": min(len(matched), 1000),
        "candidate_rows_total": len(matched),
        "candidate_rows_truncated": len(matched) > 1000,
        # Preserve every row from the official metadata tables. These are
        # metadata labels, modalities and observation counts, not respondent data.
        # Candidate rows remain a convenience subset; all_rows is the complete
        # source table required for exact codebook and wave-count audits.
        "all_rows": [
            [scalar(value) for value in row]
            for row in frame.itertuples(index=False, name=None)
        ],
    }


def inspect_workbook_bytes(data: bytes, source: str) -> list[dict]:
    xls = pd.ExcelFile(io.BytesIO(data), engine="openpyxl")
    return [
        inspect_frame(
            pd.read_excel(xls, sheet_name=sheet, dtype=str),
            source,
            sheet,
        )
        for sheet in xls.sheet_names
    ]


def inspect_csv_bytes(data: bytes, source: str) -> dict:
    # Metadata CSVs may use comma, semicolon or tab separators.
    frame = pd.read_csv(
        io.BytesIO(data),
        dtype=str,
        sep=None,
        engine="python",
        encoding="utf-8-sig",
        on_bad_lines="warn",
    )
    return inspect_frame(frame, source, "CSV")


def inspect_archive(path: Path) -> dict:
    result = {
        "file": str(path.relative_to(ROOT)),
        "sha256": sha256_path(path),
        "members": [],
        "metadata_tables": [],
    }
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            member = info.filename
            result["members"].append(member)
            suffix = Path(member).suffix.lower()
            if suffix not in {".csv", ".xlsx", ".xls"}:
                continue
            data = archive.read(member)
            source = f"{path.relative_to(ROOT)}::{member}"
            try:
                if suffix == ".csv":
                    result["metadata_tables"].append(inspect_csv_bytes(data, source))
                elif suffix == ".xlsx":
                    result["metadata_tables"].extend(inspect_workbook_bytes(data, source))
                else:
                    # Legacy .xls requires an optional engine; preserve the member
                    # in the inventory and report that it was not parsed.
                    result["metadata_tables"].append({
                        "source": source,
                        "status": "not_parsed_legacy_xls_engine_not_configured",
                        "bytes": len(data),
                    })
            except Exception as exc:  # retain failures rather than silently dropping members
                result["metadata_tables"].append({
                    "source": source,
                    "status": "parse_error",
                    "error": f"{type(exc).__name__}: {exc}",
                })
        result["member_count"] = len(result["members"])
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        default="outputs/psychobusiness_multivariate_metadata_audit.json",
    )
    args = parser.parse_args()

    report = {
        "status": "incomplete",
        "scope": "official CES metadata inventory only; respondent-level CES CSVs are explicitly excluded from this metadata scan",
        "metadata_search_directories": [
            str(path.relative_to(ROOT)) for path in METADATA_DIRS
        ],
        "candidate_codes_seed": sorted(CANDIDATE_CODES),
        "candidate_keyword_search": list(KEYWORDS),
        "workbooks": [],
        "standalone_csv": [],
        "excluded_microdata_files": [],
        "archives": [],
        "limitations": [
            "Keyword matches are candidate discovery only, not evidence of construct validity.",
            "Questionnaire wording, response scale, reference period, target population and wave comparability require human review.",
            "A code's presence in metadata does not prove availability in every country or wave; observation counts must be reconciled to the released module files.",
            "Legacy XLS members are inventoried but not parsed unless a compatible Excel engine is installed.",
        ],
    }

    existing_dirs = [path for path in METADATA_DIRS if path.exists()]
    if not existing_dirs:
        raise FileNotFoundError(
            "No metadata directory found. Expected data/metadata or data/raw."
        )

    seen = set()
    seen_archive_hashes = set()
    for directory in existing_dirs:
        for path in sorted(directory.glob("*.xlsx")):
            if path in seen:
                continue
            seen.add(path)
            report["workbooks"].append({
                "file": str(path.relative_to(ROOT)),
                "sha256": sha256_path(path),
                "sheets": inspect_workbook_bytes(
                    path.read_bytes(), str(path.relative_to(ROOT))
                ),
            })
        for path in sorted(directory.glob("*.csv")):
            if path in seen:
                continue
            seen.add(path)
            if path.name.startswith("ecb.CES_data_"):
                report["excluded_microdata_files"].append({
                    "file": str(path.relative_to(ROOT)),
                    "sha256": sha256_path(path),
                    "note": "Respondent microdata excluded from metadata-only inventory; audited separately with aggregate-only diagnostics.",
                })
                continue
            try:
                report["standalone_csv"].append({
                    "file": str(path.relative_to(ROOT)),
                    "sha256": sha256_path(path),
                    "table": inspect_csv_bytes(
                        path.read_bytes(), str(path.relative_to(ROOT))
                    ),
                })
            except Exception as exc:
                report["standalone_csv"].append({
                    "file": str(path.relative_to(ROOT)),
                    "sha256": sha256_path(path),
                    "status": "parse_error",
                    "error": f"{type(exc).__name__}: {exc}",
                })
        for path in sorted(directory.glob("*.zip")):
            if path in seen:
                continue
            seen.add(path)
            digest = sha256_path(path)
            if digest in seen_archive_hashes:
                report.setdefault("duplicate_archives", []).append({
                    "file": str(path.relative_to(ROOT)),
                    "sha256": digest,
                    "duplicate_of": next(
                        item["file"] for item in report["archives"]
                        if item["sha256"] == digest
                    ),
                })
                continue
            seen_archive_hashes.add(digest)
            report["archives"].append(inspect_archive(path))

    parsed_tables = (
        sum(len(item.get("sheets", [])) for item in report["workbooks"])
        + len(report["standalone_csv"])
        + sum(len(item.get("metadata_tables", [])) for item in report["archives"])
    )

    # Expose the published observation-count workbook as a first-class audit
    # object so its exact sheet rows can be reconciled with current CSV counts.
    report["published_observation_count_tables"] = []
    for workbook in report["workbooks"]:
        if "numobs" in Path(workbook["file"]).name.lower():
            for sheet in workbook.get("sheets", []):
                report["published_observation_count_tables"].append({
                    "source": workbook["file"],
                    "sha256": workbook["sha256"],
                    "sheet_or_table": sheet["sheet_or_table"],
                    "columns": sheet["columns"],
                    "all_rows": sheet["all_rows"],
                })
    report["status"] = (
        "audited_metadata_inventory" if parsed_tables else "blocked_no_parseable_metadata_tables"
    )
    output = ROOT / args.out
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "workbooks": len(report["workbooks"]),
        "standalone_csv": len(report["standalone_csv"]),
        "archives": len(report["archives"]),
        "parsed_tables": parsed_tables,
        "output": str(output.relative_to(ROOT)),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

# 2026-12-10: re-run official metadata inventory after corrected CES coverage audit.
