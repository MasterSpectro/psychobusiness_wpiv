"""Eurostat HICP JSON-stat ingestion and documented monthly CES alignment helpers.

The A0030 mapping applies only to the CES monthly module, not quarterly or
topical files, and never infers a public microdata release date.
"""
from __future__ import annotations

import csv
import hashlib
import math
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DATASET = "prc_hicp_minr"
FILTERS = {"freq": "M", "unit": "RCH_A", "coicop18": "TOTAL", "geo": "FR"}
API_BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"


def month_plus(month: str, months: int = 12) -> str:
    """Shift YYYY-MM by an integer number of months without guessing dates."""
    match = re.fullmatch(r"(\d{4})-(\d{2})", str(month))
    if not match:
        raise ValueError(f"Expected YYYY-MM month, got {month!r}")
    if not isinstance(months, int):
        raise TypeError("months must be an integer")
    year, number = map(int, match.groups())
    if not 1 <= number <= 12:
        raise ValueError(f"Invalid month number in {month!r}")
    absolute = year * 12 + (number - 1) + months
    target_year, zero_month = divmod(absolute, 12)
    if target_year < 1:
        raise ValueError("Month shift precedes year 1")
    return f"{target_year:04d}-{zero_month + 1:02d}"


def ces_month_from_wave(wave: int) -> str:
    """Map monthly-module A0030 to its wave reference month.

    The monthly CES guide defines A0030 as a running monthly round starting
    at 4 for April 2020. This function is not valid for quarterly/topical
    modules and does not infer a publication date.
    """
    if not isinstance(wave, int) or isinstance(wave, bool) or wave < 4:
        raise ValueError(f"Invalid monthly CES A0030 wave: {wave!r}")
    return month_plus("2020-04", wave - 4)


def hicp_target_month_from_wave(wave: int, horizon_months: int = 12) -> str:
    """Return the HICP reference month for a monthly CES wave and horizon."""
    return month_plus(ces_month_from_wave(wave), horizon_months)


def _ordered_categories(payload: dict, dimension: str) -> list[str]:
    try:
        index = payload["dimension"][dimension]["category"]["index"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"Missing JSON-stat category index for {dimension}") from exc
    if isinstance(index, dict):
        return [key for key, _ in sorted(index.items(), key=lambda item: item[1])]
    if isinstance(index, list):
        return list(index)
    raise ValueError(f"Unsupported JSON-stat category index for {dimension}")


def parse_jsonstat(payload: dict) -> list[dict]:
    """Parse a filtered Eurostat JSON-stat response into one row per month."""
    ids = payload.get("id")
    sizes = payload.get("size")
    if not isinstance(ids, list) or not isinstance(sizes, list) or len(ids) != len(sizes):
        raise ValueError("Invalid JSON-stat dimension identifiers/sizes")
    if set(FILTERS) - set(ids) or "time" not in ids:
        raise ValueError(f"Response lacks required dimensions: {ids!r}")

    categories = {dim: _ordered_categories(payload, dim) for dim in ids}
    for dim, expected in FILTERS.items():
        if categories[dim] != [expected]:
            raise ValueError(
                f"Unexpected {dim} selection {categories[dim]!r}; expected [{expected!r}]"
            )
    times = categories["time"]
    if not times or any(not re.fullmatch(r"\d{4}-\d{2}", str(t)) for t in times):
        raise ValueError("Time dimension contains no valid YYYY-MM periods")
    if times != sorted(times):
        raise ValueError("Time periods are not in chronological order")

    value = payload.get("value") or {}
    status = payload.get("status") or {}
    rows = []
    for time_position, period in enumerate(times):
        coordinates = []
        for dim in ids:
            coordinates.append(time_position if dim == "time" else 0)
        flat_index = 0
        for coordinate, size in zip(coordinates, sizes):
            flat_index = flat_index * int(size) + int(coordinate)
        raw_value = value.get(str(flat_index)) if isinstance(value, dict) else (
            value[flat_index] if flat_index < len(value) else None
        )
        flag = status.get(str(flat_index), "") if isinstance(status, dict) else (
            status[flat_index] if flat_index < len(status) else ""
        )
        if raw_value is None:
            numeric = None
        else:
            try:
                numeric = float(raw_value)
                if not math.isfinite(numeric):
                    raise ValueError(f"Non-finite HICP value at {period}: {raw_value!r}")
            except (TypeError, ValueError, OverflowError) as exc:
                raise ValueError(f"Invalid HICP value at {period}: {raw_value!r}") from exc
        rows.append({
            "time_period": period,
            "obs_value": numeric,
            "obs_status": str(flag or ""),
        })
    return rows


def fetch_jsonstat(timeout: int = 90) -> bytes:
    query = urlencode({**FILTERS, "lang": "en"})
    url = f"{API_BASE}{DATASET}?{query}"
    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "Psychobusiness-WPIV-research/1.0 (reproducible academic data retrieval)",
    })
    with urlopen(request, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"Eurostat API returned HTTP {response.status}")
        return response.read()


def archive_response(
    raw: bytes, output_dir: str | Path, *, retrieved_at: datetime | None = None
) -> dict:
    """Archive immutable raw JSON, normalized CSV and a provenance sidecar."""
    payload = json.loads(raw.decode("utf-8"))
    rows = parse_jsonstat(payload)
    retrieved_at = retrieved_at or datetime.now(timezone.utc)
    retrieved_at = retrieved_at.astimezone(timezone.utc)
    retrieved = retrieved_at.strftime("%Y%m%dT%H%M%SZ")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    stem = f"eurostat_{DATASET}_FR_M_RCH_A_TOTAL_{retrieved}"
    raw_path = destination / f"{stem}.json"
    csv_path = destination / f"{stem}.csv"
    metadata_path = destination / f"{stem}.metadata.json"
    if any(path.exists() for path in (raw_path, csv_path, metadata_path)):
        raise FileExistsError(f"Refusing to overwrite an existing HICP vintage: {stem}")
    raw_path.write_bytes(raw)
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["time_period", "obs_value", "obs_status"])
        writer.writeheader()
        writer.writerows(rows)
    metadata = {
        "dataset": DATASET,
        "filters": FILTERS,
        "retrieved_at_utc": retrieved_at.isoformat(),
        "dataset_updated": payload.get("updated"),
        "json_stat_class": payload.get("class"),
        "raw_json_file": raw_path.name,
        "raw_json_sha256": hashlib.sha256(raw).hexdigest(),
        "normalized_csv_file": csv_path.name,
        "normalized_csv_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
        "n_periods": len(rows),
        "first_period": rows[0]["time_period"] if rows else None,
        "last_period": rows[-1]["time_period"] if rows else None,
        "n_missing_values": sum(row["obs_value"] is None for row in rows),
        "observation_flags": sorted({row["obs_status"] for row in rows if row["obs_status"]}),
        "warning": "This is a frozen current vintage, not a first-release real-time vintage.",
    }
    metadata_path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return metadata
