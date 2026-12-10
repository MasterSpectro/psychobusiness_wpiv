#!/usr/bin/env python3
"""Compare repository CES Background file with the live ECB release; aggregate output only."""
from __future__ import annotations
import hashlib, io, json, urllib.request, zipfile
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / "data/raw/ecb.CES_data_background.en.csv"
CSV_URL = "https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_background.en.csv"
META_URL = "https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_metadata.en.zip"
PAGE_URL = "https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html"

def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Psychobusiness-research-audit/1.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def background_counts(data: bytes) -> dict:
    counts = {}
    distinct_ids = set()
    missing_ids = 0
    rows = 0
    for chunk in pd.read_csv(io.BytesIO(data), dtype=str, chunksize=50000, low_memory=False):
        rows += len(chunk)
        cols = {c.lower(): c for c in chunk.columns}
        id_col, country_col = cols.get("a0010"), cols.get("a0020")
        if not id_col or not country_col:
            raise ValueError("Official Background file lacks A0010 or A0020")
        ids = chunk[id_col].astype("string").str.strip()
        valid = ids.notna() & ~ids.isin(["", "nan", "NaN", "None"])
        missing_ids += int((~valid).sum())
        distinct_ids.update(ids[valid].astype(str).unique().tolist())
        countries = chunk[country_col].astype("string").fillna("NA").astype(str)
        for country, n in countries.value_counts().items():
            counts[str(country)] = counts.get(str(country), 0) + int(n)
    return {"rows": rows, "id_nonblank_rows": rows-missing_ids,
            "id_missing_rows": missing_ids, "n_distinct_ids": len(distinct_ids),
            "duplicate_id_rows_beyond_first": rows-missing_ids-len(distinct_ids),
            "country_rows": dict(sorted(counts.items()))}

def official_background_numobs(zip_bytes: bytes) -> int | None:
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as z:
        candidates = [n for n in z.namelist() if n.lower().endswith("ces_microdata_numobs.xlsx")]
        if not candidates:
            raise ValueError("CES_microdata_numobs.xlsx not found in official metadata ZIP")
        book = pd.ExcelFile(io.BytesIO(z.read(candidates[0])))
        sheet = next((s for s in book.sheet_names if "background" in s.lower()), book.sheet_names[0])
        df = pd.read_excel(book, sheet_name=sheet, header=None, dtype=str)
        for i in range(len(df)):
            label = str(df.iloc[i, 0]).strip().lower()
            if label == "all countries":
                return int(float(str(df.iloc[i, 1]).replace(",", "")))
        raise ValueError("All countries total not found in Background numobs table")

def main():
    local_bytes = LOCAL.read_bytes()
    live_csv = fetch(CSV_URL)
    live_meta = fetch(META_URL)
    local = background_counts(local_bytes)
    live = background_counts(live_csv)
    official_meta_n = official_background_numobs(live_meta)
    result = {
        "status": "audited",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_page_url": PAGE_URL,
        "official_csv_url": CSV_URL,
        "official_metadata_url": META_URL,
        "privacy": "Only aggregate counts and SHA-256 hashes are emitted; respondent identifiers are never serialized.",
        "repository_background": {"sha256": sha(local_bytes), **local},
        "live_ecb_background": {"sha256": sha(live_csv), **live},
        "live_ecb_metadata": {"sha256": sha(live_meta), "official_background_unique_observations": official_meta_n},
        "comparisons": {
            "repository_vs_live_csv_sha256_equal": sha(local_bytes) == sha(live_csv),
            "repository_vs_live_rows_difference": local["rows"] - live["rows"],
            "repository_vs_live_distinct_ids_difference": local["n_distinct_ids"] - live["n_distinct_ids"],
            "live_csv_vs_live_metadata_unique_n_difference": live["n_distinct_ids"] - official_meta_n,
            "repository_vs_live_country_row_differences": {
                c: local["country_rows"].get(c, 0) - live["country_rows"].get(c, 0)
                for c in sorted(set(local["country_rows"]) | set(live["country_rows"]))
            }
        },
        "limitations": [
            "A difference between current live files and repository files indicates release/version drift, not by itself a data error.",
            "No respondent-level linkage or identifier values are exported.",
            "The audit does not authorize merging modules or multivariate modeling."
        ]
    }
    out = ROOT / "outputs/psychobusiness_ces_release_provenance.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": result["status"], "repository_rows": local["rows"],
        "live_rows": live["rows"], "metadata_unique_n": official_meta_n,
        "sha_equal": result["comparisons"]["repository_vs_live_csv_sha256_equal"],
        "output": str(out.relative_to(ROOT))}))

if __name__ == "__main__":
    main()
