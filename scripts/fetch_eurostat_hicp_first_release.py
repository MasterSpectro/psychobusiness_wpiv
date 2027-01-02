"""Fetch Eurostat HICP values as first released (ECOICOP v2).

This is a public aggregate series. It does not access CES microdata.
"""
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

DATASET = "prc_hicp_fpd"
BASE_URL = f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{DATASET}"
FILTERS = {"freq": "M", "unit": "RCH_A", "coicop18": "TOTAL", "release": "FIN", "geo": "FR"}


def _lookup(container, index):
    if isinstance(container, dict):
        return container.get(str(index))
    if isinstance(container, list) and 0 <= index < len(container):
        return container[index]
    return None


def parse_jsonstat(payload: dict, filters: dict = FILTERS) -> list[dict]:
    ids, sizes, dimensions = payload.get("id"), payload.get("size"), payload.get("dimension")
    if not isinstance(ids, list) or not isinstance(sizes, list) or not isinstance(dimensions, dict):
        raise ValueError("Invalid Eurostat JSON-stat response: missing id/size/dimension")
    if len(ids) != len(sizes):
        raise ValueError("Invalid Eurostat JSON-stat response: id and size lengths differ")
    time_dim = next((d for d in ids if d.upper() in {"TIME_PERIOD", "TIME"}), None)
    if time_dim is None:
        raise ValueError("Eurostat response has no time dimension")
    positions = {}
    for dim, code in filters.items():
        if dim not in ids:
            raise ValueError(f"Expected dimension {dim!r} is missing")
        index = dimensions[dim].get("category", {}).get("index", {})
        if not isinstance(index, dict) or code not in index:
            raise ValueError(f"Filter {dim}={code} is not present in returned categories")
        positions[dim] = int(index[code])
    time_index = dimensions[time_dim].get("category", {}).get("index", {})
    if not isinstance(time_index, dict):
        raise ValueError("Invalid time category index")
    values, statuses, records = payload.get("value", {}), payload.get("status", {}), []
    for period, raw_time_index in sorted(time_index.items(), key=lambda item: item[1]):
        coordinates = [
            int(raw_time_index) if dim == time_dim else positions[dim]
            for dim in ids
        ]
        flat_index = 0
        for coordinate, size in zip(coordinates, sizes):
            flat_index = flat_index * int(size) + coordinate
        records.append({
            "TIME_PERIOD": period,
            "OBS_VALUE": _lookup(values, flat_index),
            "OBS_STATUS": _lookup(statuses, flat_index),
        })
    return records


def build_url(start_period: str, end_period: str) -> str:
    params = {**FILTERS, "sinceTimePeriod": start_period, "untilTimePeriod": end_period, "lang": "en"}
    return f"{BASE_URL}?{urlencode(params)}"


def fetch_series(start_period: str, end_period: str, timeout: int = 60):
    url = build_url(start_period, end_period)
    request = Request(url, headers={"User-Agent": "PsychobusinessResearch/1.0"})
    with urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return parse_jsonstat(payload), url


def write_outputs(records: list[dict], url: str, output: Path, start_period: str, end_period: str):
    output.parent.mkdir(parents=True, exist_ok=True)
    retrieved_at = datetime.now(timezone.utc).isoformat()
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["TIME_PERIOD", "OBS_VALUE", "OBS_STATUS"])
        writer.writeheader()
        writer.writerows(records)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    manifest = {
        "dataset_code": DATASET,
        "source": "Eurostat",
        "source_url": "https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_fpd",
        "request_url": url,
        "filters": FILTERS,
        "measure": "France all-items HICP annual rate of change, first-released value",
        "requested_period": {"start": start_period, "end": end_period},
        "retrieved_at_utc": retrieved_at,
        "returned_rows": len(records),
        "non_missing_values": sum(row["OBS_VALUE"] is not None for row in records),
        "flagged_observations": sum(bool(row["OBS_STATUS"]) for row in records),
        "observation_status_counts": dict(sorted(Counter(
            row["OBS_STATUS"] for row in records if row["OBS_STATUS"]
        ).items())),
        "missing_periods": [row["TIME_PERIOD"] for row in records if row["OBS_VALUE"] is None],
        "csv_sha256": digest,
        "interpretation": "Eurostat first-released data, not a reconstruction of the CES predictor information set.",
        "known_caveat": "Eurostat documents a technical correction to the January 2026 first-released dataset on 3 March 2026.",
        "reuse_notice": "Source: Eurostat, dataset prc_hicp_fpd. Disclose transformations and cite Eurostat."
    }
    output.with_suffix(output.suffix + ".manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-period", default="2024-01")
    parser.add_argument("--end-period", default="2026-11")
    parser.add_argument("--output", type=Path, default=Path("outputs/hicp_fr_first_release.csv"))
    args = parser.parse_args()
    records, url = fetch_series(args.start_period, args.end_period)
    if not records:
        raise SystemExit("Eurostat returned no time observations")
    print(json.dumps(write_outputs(records, url, args.output, args.start_period, args.end_period), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
