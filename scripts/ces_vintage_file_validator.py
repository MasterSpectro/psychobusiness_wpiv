#!/usr/bin/env python3
"""Fail-closed structural validator for an authenticated CES CSV vintage.

This tool checks file integrity and declared columns/rows. It does NOT prove
that a file was the first-publication vintage: that requires documentary
provenance and human review outside this script.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.strip().lower())


def inspect_csv(path: Path, wave: int, wave_column: str, country_column: str,
                country_value: str, c1152_column: str, respondent_id_column: str,
                weight_column: str, expected_sha256: str | None = None) -> dict:
    errors: list[str] = []
    if not path.is_file():
        return {"file": str(path), "valid": False, "errors": ["File not found."]}

    actual_hash = sha256_file(path)
    if expected_sha256 and actual_hash.lower() != expected_sha256.lower():
        errors.append("SHA-256 does not match the supplied expected checksum.")

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            sample = stream.read(8192)
            stream.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",;\\t|")
            except csv.Error:
                dialect = csv.excel
            reader = csv.DictReader(stream, dialect=dialect)
            headers = reader.fieldnames or []
            normalized = {normalize(h): h for h in headers}
            requested = {
                "wave": wave_column,
                "country": country_column,
                "C1152": c1152_column,
                "respondent_id": respondent_id_column,
                "weight": weight_column,
            }
            resolved = {}
            for key, name in requested.items():
                actual = normalized.get(normalize(name))
                resolved[key] = actual
                if actual is None:
                    errors.append(f"Required {key} column not found: {name!r}.")

            total_rows = 0
            wave_rows = 0
            country_wave_rows = 0
            c1152_nonempty = 0
            respondent_nonempty = 0
            weight_nonempty = 0
            for row in reader:
                total_rows += 1
                raw_wave = row.get(resolved["wave"], "") if resolved["wave"] else ""
                try:
                    row_wave = int(float(str(raw_wave).strip()))
                except (TypeError, ValueError):
                    row_wave = None
                if row_wave == wave:
                    wave_rows += 1
                    if resolved["country"] and str(row.get(resolved["country"], "")).strip().casefold() == country_value.casefold():
                        country_wave_rows += 1
                        if resolved["C1152"] and str(row.get(resolved["C1152"], "")).strip():
                            c1152_nonempty += 1
                        if resolved["respondent_id"] and str(row.get(resolved["respondent_id"], "")).strip():
                            respondent_nonempty += 1
                        if resolved["weight"] and str(row.get(resolved["weight"], "")).strip():
                            weight_nonempty += 1
    except (OSError, UnicodeError, csv.Error) as exc:
        return {"file": str(path), "sha256": actual_hash, "valid": False,
                "errors": errors + [f"CSV could not be parsed: {exc}"]}

    checks = {
        "wave_present": wave_rows > 0,
        "country_wave_present": country_wave_rows > 0,
        "C1152_nonempty_for_country_wave": c1152_nonempty > 0,
        "respondent_id_nonempty_for_country_wave": respondent_nonempty > 0,
        "weight_nonempty_for_country_wave": weight_nonempty > 0,
    }
    for name, passed in checks.items():
        if not passed:
            errors.append(f"Content check failed: {name}.")

    return {
        "file": str(path),
        "sha256": actual_hash,
        "expected_sha256_match": (actual_hash.lower() == expected_sha256.lower()) if expected_sha256 else None,
        "wave": wave,
        "country": country_value,
        "row_counts": {
            "all_rows": total_rows,
            "wave_rows": wave_rows,
            "country_wave_rows": country_wave_rows,
            "country_wave_C1152_nonempty": c1152_nonempty,
            "country_wave_respondent_id_nonempty": respondent_nonempty,
            "country_wave_weight_nonempty": weight_nonempty,
        },
        "checks": checks,
        "content_checks_passed": not errors,
        "origin_certifiable": False,
        "certification_note": (
            "Structural checks alone never certify first-publication availability. "
            "Documentary release provenance, historical snapshot identity and independent "
            "human review are still required."
        ),
        "valid": not errors,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", required=True, type=Path)
    parser.add_argument("--wave", required=True, type=int)
    parser.add_argument("--wave-column", default="wave")
    parser.add_argument("--country-column", default="country")
    parser.add_argument("--country-value", default="France")
    parser.add_argument("--c1152-column", default="C1152_1-10")
    parser.add_argument("--respondent-id-column", default="respondent_id")
    parser.add_argument("--weight-column", default="weight")
    parser.add_argument("--expected-sha256")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    result = inspect_csv(
        args.file, args.wave, args.wave_column, args.country_column,
        args.country_value, args.c1152_column, args.respondent_id_column,
        args.weight_column, args.expected_sha256,
    )
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    sys.exit(main())
