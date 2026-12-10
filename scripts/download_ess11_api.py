#!/usr/bin/env python3
"""Download ESS11 integrated file edition 4.2 through the official ESS API.

The ESS API's userId parameter is for usage statistics, not authentication.
Set ESS_API_USER_ID from the logged-in ESS portal profile; never print it.
Raw microdata are kept in the Actions runner and are not committed or uploaded.
"""
from __future__ import annotations
import csv
import hashlib
import json
import os
from pathlib import Path
import sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DOI_PREFIX = "10.21338"
DOI_SUFFIX = "ess11e04_2"
REQUIRED = {
    "cntry", "anweight", "trstep", "trstun", "trstprl", "trstlgl",
    "trstplt", "trstprt", "ppltrst", "pplfair", "pplhlp",
}
OUT = Path("data/external/ESS11e04_2.csv")
MANIFEST = Path("outputs/ess11_download_manifest.json")


def main() -> int:
    user_id = os.environ.get("ESS_API_USER_ID", "").strip()
    if not user_id:
        print(
            "ESS_API_USER_ID is not configured. Add it as a repository Actions secret "
            "after signing in to the ESS portal, or supply the authentic edition 4.2 CSV "
            "through a secure local workflow. No synthetic substitute is permitted.",
            file=sys.stderr,
        )
        return 2

    query = urlencode({
        "userId": user_id,
        "fileFormat": "csv",
        "recodeMissingValues": "true",
    })
    url = f"https://api.ess.sikt.no/v1/data/dataFile/{DOI_PREFIX}/{DOI_SUFFIX}?{query}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    byte_count = 0
    try:
        request = Request(url, headers={"User-Agent": "Psychobusiness-WPIV-ESS11-validation/1.0"})
        with urlopen(request, timeout=180) as response, OUT.open("wb") as target:
            if response.status != 200:
                raise RuntimeError(f"ESS API returned HTTP {response.status}")
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                target.write(chunk)
                digest.update(chunk)
                byte_count += len(chunk)
    except HTTPError as exc:
        OUT.unlink(missing_ok=True)
        print(f"ESS API download failed (HTTP {exc.code}); check API availability and portal access.", file=sys.stderr)
        return 3
    except (URLError, TimeoutError, RuntimeError) as exc:
        OUT.unlink(missing_ok=True)
        print(f"ESS API download failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 4

    if byte_count < 100_000:
        OUT.unlink(missing_ok=True)
        print("Downloaded file is unexpectedly small; refusing to treat it as ESS microdata.", file=sys.stderr)
        return 5

    try:
        with OUT.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle)
            header = next(reader)
            missing = sorted(REQUIRED.difference(header))
            if missing:
                raise ValueError("missing required columns: " + ", ".join(missing))
            n_rows = sum(1 for _ in reader)
    except Exception as exc:
        OUT.unlink(missing_ok=True)
        print(f"Downloaded file failed CSV/schema validation: {exc}", file=sys.stderr)
        return 6

    manifest = {
        "source": "European Social Survey Round 11 integrated file edition 4.2",
        "doi": "10.21338/ess11e04_2",
        "download_method": "official ESS API",
        "format": "CSV",
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "bytes": byte_count,
        "rows": n_rows,
        "sha256": digest.hexdigest(),
        "required_columns_verified": sorted(REQUIRED),
        "raw_microdata_policy": "runner-local only; not committed or uploaded as artifact",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({
        "status": "downloaded_and_schema_verified",
        "rows": n_rows,
        "bytes": byte_count,
        "sha256": digest.hexdigest(),
        "output": str(OUT),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
