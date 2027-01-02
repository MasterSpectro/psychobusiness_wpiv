"""Build a single 40-month HICP first-release target series from both classifications."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def read_rows(path: Path) -> dict[str, float]:
    result = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row.get("OBS_VALUE") not in (None, ""):
                result[row["TIME_PERIOD"]] = float(row["OBS_VALUE"])
    return result


def build_targets(legacy: dict[str, float], ecoicop2: dict[str, float]) -> list[dict]:
    overlap = sorted(set(legacy) & set(ecoicop2))
    mismatches = [
        (period, legacy[period], ecoicop2[period])
        for period in overlap if legacy[period] != ecoicop2[period]
    ]
    if mismatches:
        raise ValueError(f"First-release ECOICOP overlap mismatch: {mismatches[:5]}")
    periods = sorted(set(legacy) | set(ecoicop2))
    expected = []
    year, month = 2023, 8
    for _ in range(40):
        expected.append(f"{year:04d}-{month:02d}")
        month += 1
        if month == 13:
            year += 1
            month = 1
    if periods != expected:
        raise ValueError(
            f"Expected exactly 40 consecutive target months 2023-08..2026-11; "
            f"got {len(periods)} periods ({periods[:1]}..{periods[-1:]})"
        )
    rows = []
    for period in periods:
        if period < "2024-01":
            rows.append({"TIME_PERIOD": period, "OBS_VALUE": legacy[period], "SOURCE_CLASSIFICATION": "ECOICOP1"})
        else:
            rows.append({"TIME_PERIOD": period, "OBS_VALUE": ecoicop2[period], "SOURCE_CLASSIFICATION": "ECOICOP2"})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy", type=Path, required=True)
    parser.add_argument("--ecoicop2", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("outputs/ces_hicp_first_release_targets.csv"))
    args = parser.parse_args()
    rows = build_targets(read_rows(args.legacy), read_rows(args.ecoicop2))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["TIME_PERIOD", "OBS_VALUE", "SOURCE_CLASSIFICATION"])
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "rows": len(rows),
        "start": rows[0]["TIME_PERIOD"],
        "end": rows[-1]["TIME_PERIOD"],
        "legacy_rows": sum(row["SOURCE_CLASSIFICATION"] == "ECOICOP1" for row in rows),
        "ecoicop2_rows": sum(row["SOURCE_CLASSIFICATION"] == "ECOICOP2" for row in rows),
        "overlap_policy": "overlap must match exactly at published precision; use ECOICOP1 before 2024-01 and ECOICOP2 from 2024-01",
        "target": "France all-items HICP annual rate of change, first-released final publication"
    }
    args.output.with_suffix(args.output.suffix + ".manifest.json").write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
