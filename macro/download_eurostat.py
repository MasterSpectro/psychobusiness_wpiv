#!/usr/bin/env python3
"""Download reproducible raw Eurostat JSON-stat extracts and SDMX dataflow structures.

This script archives source responses unchanged. It does not yet harmonise or model
observations. JSON-stat values and status flags are preserved in the raw payload.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://ec.europa.eu/eurostat/api"
COUNTRIES = ["AT", "BE", "DE", "EL", "ES", "FI", "FR", "IE", "IT", "NL", "PT"]
SINCE = "2020-04"

SERIES = {
    "retail_volume": {
        "dataset": "sts_trtu_m",
        "filters": {"freq": ["M"], "indic_bt": ["VOL_SLS"], "nace_r2": ["G47"],
                    "s_adj": ["SCA"], "unit": ["I21"]},
    },
    "hicp_annual_all_items": {
        "dataset": "prc_hicp_minr",
        "filters": {"freq": ["M"], "unit": ["RCH_A"], "coicop18": ["TOTAL"]},
    },
    "unemployment_rate": {
        "dataset": "une_rt_m",
        "filters": {"freq": ["M"], "age": ["TOTAL"], "sex": ["T"],
                    "s_adj": ["SA"], "unit": ["PC_ACT"]},
    },
    "consumer_confidence": {
        "dataset": "ei_bsco_m",
        "filters": {"freq": ["M"], "indic": ["BS-CSMCI"], "unit": ["BAL"],
                    "s_adj": ["SA"]},
    },
}


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "Psychobusiness-WPIV-research/0.1"})
    try:
        with urlopen(request, timeout=120) as response:
            payload = response.read()
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"Eurostat request failed: {url}: {exc}") from exc
    return payload


def build_data_url(dataset: str, filters: dict[str, list[str]], since: str = SINCE) -> str:
    params: list[tuple[str, str]] = [("format", "JSON"), ("lang", "EN")]
    for dimension, values in filters.items():
        params.extend((dimension, value) for value in values)
    params.extend(("geo", country) for country in COUNTRIES)
    params.append(("sinceTimePeriod", since))
    return f"{API}/dissemination/statistics/1.0/data/{dataset}?{urlencode(params)}"


def archive(output_dir: Path, since: str = SINCE) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "since_time_period": since,
        "countries": COUNTRIES,
        "api": API,
        "series": {},
        "warning": "Current Eurostat API values are latest revisions, not historical vintages.",
    }
    for name, spec in SERIES.items():
        dataset = spec["dataset"]
        data_url = build_data_url(dataset, spec["filters"], since)
        data_payload = fetch(data_url)
        try:
            decoded = json.loads(data_payload)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"{dataset}: response is not valid JSON-stat") from exc
        if "error" in decoded or "warning" in decoded:
            raise RuntimeError(f"{dataset}: Eurostat API returned {decoded.get('error') or decoded.get('warning')}")
        if decoded.get("class") != "dataset" or "id" not in decoded or "value" not in decoded:
            raise RuntimeError(f"{dataset}: response does not have the expected JSON-stat dataset shape")
        data_path = output_dir / f"{dataset}.json"
        data_path.write_bytes(data_payload)

        structure_url = (
            f"{API}/dissemination/sdmx/2.1/dataflow/ESTAT/{dataset}"
            "?references=descendants&details=referencepartial"
        )
        structure_payload = fetch(structure_url)
        structure_path = output_dir / f"{dataset}.structure.xml"
        structure_path.write_bytes(structure_payload)

        manifest["series"][name] = {
            "dataset": dataset,
            "data_url": data_url,
            "data_file": data_path.name,
            "data_sha256": sha256_bytes(data_payload),
            "data_bytes": len(data_payload),
            "structure_url": structure_url,
            "structure_file": structure_path.name,
            "structure_sha256": sha256_bytes(structure_payload),
            "structure_bytes": len(structure_payload),
            "jsonstat_dimensions": decoded.get("id", []),
            "jsonstat_sizes": decoded.get("size", []),
            "jsonstat_updated": decoded.get("updated"),
        }
        print(f"Archived {dataset}: {len(data_payload):,} data bytes; {len(structure_payload):,} structure bytes")

    manifest_path = output_dir / "download_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Manifest: {manifest_path}")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("macro/outputs/eurostat_raw"))
    parser.add_argument("--since", default=SINCE)
    args = parser.parse_args()
    archive(args.output_dir, args.since)


if __name__ == "__main__":
    main()
