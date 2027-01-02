"""Fetch legacy ECOICOP1 HICP first-published values for the 2023 target bridge."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DATASET = "prc_hicp_fp"
BASE_URL = f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{DATASET}"
FILTERS = {"freq": "M", "unit": "RCH_A", "coicop": "CP00", "release": "FIN", "geo": "FR"}


def lookup(container, index):
    if isinstance(container, dict):
        return container.get(str(index))
    if isinstance(container, list) and 0 <= index < len(container):
        return container[index]
    return None


def parse_jsonstat(payload: dict) -> list[dict]:
    ids, sizes, dims = payload.get("id"), payload.get("size"), payload.get("dimension")
    if not isinstance(ids, list) or not isinstance(sizes, list) or not isinstance(dims, dict):
        raise ValueError("Invalid Eurostat JSON-stat response")
    if len(ids) != len(sizes):
        raise ValueError("JSON-stat id/size lengths differ")
    time_dim = next((d for d in ids if d.upper() in {"TIME_PERIOD", "TIME"}), None)
    if time_dim is None:
        raise ValueError("No time dimension")
    positions = {}
    for dim, code in FILTERS.items():
        if dim not in ids:
            raise ValueError(f"Missing dimension {dim}")
        index = dims[dim].get("category", {}).get("index", {})
        if not isinstance(index, dict) or code not in index:
            raise ValueError(f"Filter {dim}={code} unavailable")
        positions[dim] = int(index[code])
    times = dims[time_dim].get("category", {}).get("index", {})
    values, statuses, records = payload.get("value", {}), payload.get("status", {}), []
    for period, time_index in sorted(times.items(), key=lambda item: item[1]):
        coords = [int(time_index) if dim == time_dim else positions[dim] for dim in ids]
        flat = 0
        for coordinate, size in zip(coords, sizes):
            flat = flat * int(size) + coordinate
        records.append({
            "TIME_PERIOD": period,
            "OBS_VALUE": lookup(values, flat),
            "OBS_STATUS": lookup(statuses, flat),
        })
    return records


def build_url(start_period: str, end_period: str) -> str:
    params = {**FILTERS, "sinceTimePeriod": start_period, "untilTimePeriod": end_period, "lang": "en"}
    return f"{BASE_URL}?{urlencode(params)}"


def fetch_series(start_period: str, end_period: str):
    url = build_url(start_period, end_period)
    request = Request(url, headers={"User-Agent": "PsychobusinessResearch/1.0"})
    with urlopen(request, timeout=60) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return parse_jsonstat(payload), url


def write_outputs(records: list[dict], url: str, output: Path, start_period: str, end_period: str):
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["TIME_PERIOD", "OBS_VALUE", "OBS_STATUS"])
        writer.writeheader()
        writer.writerows(records)
    manifest = {
        "dataset_code": DATASET,
        "source": "Eurostat",
        "source_url": "https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_fp",
        "request_url": url,
        "filters": FILTERS,
        "measure": "France all-items HICP annual rate of change, first-published legacy ECOICOP1 value",
        "requested_period": {"start": start_period, "end": end_period},
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "returned_rows": len(records),
        "non_missing_values": sum(row["OBS_VALUE"] is not None for row in records),
        "observation_status_counts": dict(sorted(Counter(
            row["OBS_STATUS"] for row in records if row["OBS_STATUS"]
        ).items())),
        "missing_periods": [row["TIME_PERIOD"] for row in records if row["OBS_VALUE"] is None],
        "csv_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "caveat": "Legacy ECOICOP1 series is frozen/replaced. Do not concatenate with ECOICOP2 without an overlap/comparability audit."
    }
    output.with_suffix(output.suffix + ".manifest.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-period", default="2023-08")
    parser.add_argument("--end-period", default="2023-12")
    parser.add_argument("--output", type=Path, default=Path("outputs/hicp_fr_legacy_first_release.csv"))
    args = parser.parse_args()
    records, url = fetch_series(args.start_period, args.end_period)
    if not records:
        raise SystemExit("Eurostat returned no time observations")
    print(json.dumps(write_outputs(records, url, args.output, args.start_period, args.end_period), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
