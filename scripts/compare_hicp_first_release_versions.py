"""Compare overlapping first-released HICP annual rates across ECOICOP vintages."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def read_series(path: Path) -> dict[str, float]:
    result = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row.get("OBS_VALUE") not in (None, ""):
                result[row["TIME_PERIOD"]] = float(row["OBS_VALUE"])
    return result


def compare(legacy: dict[str, float], current: dict[str, float]) -> dict:
    overlap = sorted(set(legacy) & set(current))
    diffs = [{"period": p, "legacy": legacy[p], "ecoicop2": current[p],
              "difference": current[p] - legacy[p]} for p in overlap]
    abs_diffs = [abs(row["difference"]) for row in diffs]
    return {
        "overlap_count": len(overlap),
        "overlap_start": overlap[0] if overlap else None,
        "overlap_end": overlap[-1] if overlap else None,
        "exact_matches": sum(value == 0 for value in abs_diffs),
        "mean_absolute_difference_pp": sum(abs_diffs) / len(abs_diffs) if abs_diffs else None,
        "maximum_absolute_difference_pp": max(abs_diffs) if abs_diffs else None,
        "by_period": diffs,
        "interpretation": "Descriptive bridge diagnostic only; not proof of methodological equivalence."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--legacy", type=Path, required=True)
    parser.add_argument("--ecoicop2", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("outputs/hicp_first_release_bridge.json"))
    args = parser.parse_args()
    result = compare(read_series(args.legacy), read_series(args.ecoicop2))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "by_period"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
