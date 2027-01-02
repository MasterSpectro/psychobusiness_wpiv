#!/usr/bin/env python3
"""Build a CES wave-to-HICP calendar from the official monthly A0030 reference month.

This script uses only the public calendar metadata in config/ces_wave_calendar.json.
It does not read or require CES microdata.
"""
from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "config" / "ces_wave_calendar.json"
DEFAULT_OUTPUT = ROOT / "reports" / "ces_wave_hicp_alignment.csv"


def add_months(value: date, months: int) -> date:
    month_index = value.year * 12 + (value.month - 1) + months
    year, month_zero = divmod(month_index, 12)
    return date(year, month_zero + 1, 1)


def build_rows(manifest: dict) -> list[dict[str, str | int]]:
    rules = manifest["rules"]
    coverage_start = rules["hicp_coverage_start"]
    coverage_end = rules["hicp_coverage_end"]
    output = []
    for item in manifest["fieldwork_dates"]:
        start = date.fromisoformat(item["fieldwork_start"])
        end = date.fromisoformat(item["fieldwork_end"])
        if end < start:
            raise ValueError(f"Wave {item['wave']}: fieldwork_end precedes fieldwork_start")
        wave = int(item["wave"])
        survey_month = add_months(date(2020, 4, 1), wave - 4)
        survey_month_text = survey_month.strftime("%Y-%m")
        if item.get("survey_month") != survey_month_text:
            raise ValueError(f"Wave {wave}: A0030-derived survey_month mismatch")
        target = add_months(survey_month, 12)
        target_month = target.strftime("%Y-%m")
        in_coverage = coverage_start <= target_month <= coverage_end
        output.append({
            "wave": wave,
            "survey_month": survey_month_text,
            "fieldwork_start": start.isoformat(),
            "fieldwork_end": end.isoformat(),
            "target_hicp_month": target_month,
            "target_in_extracted_coverage": str(in_coverage).lower(),
            "forecast_origin_date": "UNVERIFIED",
            "operational_oos_status": "NOT_CERTIFIABLE",
        })
    waves = [row["wave"] for row in output]
    if waves != list(range(manifest["wave_start"], manifest["wave_end"] + 1)):
        raise ValueError("Wave calendar must be complete, unique, and sequential")
    return output


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    manifest = json.loads(args.input.read_text(encoding="utf-8"))
    rows = build_rows(manifest)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} wave rows to {args.output}")
    print(f"target months within extracted HICP coverage: {sum(r['target_in_extracted_coverage'] == 'true' for r in rows)}")
    print("target month = monthly A0030 reference month + 12; forecast-origin dates remain unverified")


if __name__ == "__main__":
    main()
