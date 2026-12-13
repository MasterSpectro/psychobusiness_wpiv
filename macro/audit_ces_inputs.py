#!/usr/bin/env python3
"""Aggregate-only audit of local ECB CES monthly microdata inputs."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
import pandas as pd
import numpy as np
try:
    from .features import OLD, NEW, harmonize_probabilities, normalized_entropy
except ImportError:
    from features import OLD, NEW, harmonize_probabilities, normalized_entropy

ROOT = Path(__file__).resolve().parents[1]
BASE = ["a0020", "a0030", "wgt", "c1120"]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def wave_to_month(wave: int) -> str:
    if int(wave) < 4:
        raise ValueError(f"CES monthly wave must be >= 4; got {wave}")
    return str(pd.Period("2020-04", freq="M") + (int(wave) - 4))

def _read_header(path: Path) -> list[str]:
    return pd.read_csv(path, nrows=0, encoding="utf-8-sig").columns.str.strip().str.lower().tolist()

def _read_chunks(path: Path, wanted: set[str], chunk_size: int):
    # CES releases may capitalize variable names; select case-insensitively,
    # then normalize names before any downstream column access.
    for chunk in pd.read_csv(path, usecols=lambda col: col.strip().lower() in wanted,
                             dtype=str, chunksize=chunk_size, encoding="utf-8-sig",
                             low_memory=False):
        chunk.columns = chunk.columns.str.strip().str.lower()
        yield chunk

def audit(raw_dir: Path, chunk_size: int = 100_000):
    files = sorted(raw_dir.glob("ecb.CES_data_*_monthly.en.csv"))
    if not files:
        raise FileNotFoundError(f"No CES monthly CSV files found in {raw_dir}")
    manifest, cells, seen_file_keys = [], {}, {}
    for path in files:
        file_keys = set()
        header = _read_header(path)
        missing = [c for c in BASE if c not in header]
        has_old, has_new = set(OLD).issubset(header), set(NEW).issubset(header)
        if not (has_old or has_new):
            missing.append("complete_C1150_or_C1152_block")
        item = {"file": path.name, "bytes": path.stat().st_size,
                "sha256": sha256(path), "missing_columns": ";".join(missing)}
        if missing:
            item["status"] = "blocked_missing_columns"
            manifest.append(item)
            continue
        wanted = set(BASE + [c for c in OLD + NEW if c in header])
        rows_scanned = 0
        for chunk in _read_chunks(path, wanted, chunk_size):
            rows_scanned += len(chunk)
            chunk["country"] = chunk["a0020"].astype(str).str.upper().str.strip()
            chunk["wave"] = pd.to_numeric(chunk["a0030"], errors="coerce")
            chunk["weight"] = pd.to_numeric(chunk["wgt"], errors="coerce")
            chunk["c1120_num"] = pd.to_numeric(chunk["c1120"], errors="coerce")
            chunk = chunk.dropna(subset=["country", "wave"])
            chunk = chunk[(chunk["wave"] % 1 == 0) & (chunk["wave"] >= 4)]
            if chunk.empty:
                continue
            chunk["wave"] = chunk["wave"].astype(int)
            for (country, wave), group in chunk.groupby(["country", "wave"], sort=False):
                key = (country, int(wave))
                file_keys.add(key)
                acc = cells.setdefault(key, {"n_rows": 0, "n_weight_invalid": 0, "n_u": 0, "n_d": 0,
                    "sum_w_u": 0.0, "sum_wu": 0.0, "sum_w_d": 0.0,
                    "sum_wd": 0.0, "sum_wd2": 0.0, "sum_wu2": 0.0,
                    "sum_wd_sq": 0.0})
                acc["n_rows"] += int(len(group))
                valid_weight = (group["weight"].notna() & np.isfinite(group["weight"]) &
                                (group["weight"] > 0))
                acc["n_weight_invalid"] += int((~valid_weight).sum())
                group = group.loc[valid_weight]
                if group.empty:
                    continue
                u_values, u_weights = [], []
                for row in group.to_dict("records"):
                    p = harmonize_probabilities(row, int(wave))
                    if p is not None:
                        u_values.append(normalized_entropy(p))
                        u_weights.append(float(row["weight"]))
                if u_weights:
                    u = np.asarray(u_values, float)
                    w = np.asarray(u_weights, float)
                    acc["n_u"] += len(w)
                    acc["sum_w_u"] += float(w.sum())
                    acc["sum_wu"] += float(np.dot(w, u))
                    acc["sum_wu2"] += float(np.square(w).sum())
                d = group.loc[group["c1120_num"].between(-100, 100, inclusive="both")]
                if not d.empty:
                    x = d["c1120_num"].to_numpy(float)
                    w = d["weight"].to_numpy(float)
                    acc["n_d"] += len(d)
                    acc["sum_w_d"] += float(w.sum())
                    acc["sum_wd"] += float(np.dot(w, x))
                    acc["sum_wd2"] += float(np.dot(w, x*x))
                    acc["sum_wd_sq"] += float(np.square(w).sum())
        overlap = file_keys.intersection(seen_file_keys)
        if overlap:
            raise RuntimeError(f"Overlapping country-wave cells across CES files: {sorted(overlap)[:5]}")
        for key in file_keys:
            seen_file_keys[key] = path.name
        item.update({"rows_scanned": rows_scanned, "country_wave_cells": len(file_keys), "status": "audited"})
        manifest.append(item)
    output = []
    for (country, wave), a in sorted(cells.items()):
        u_mean = a["sum_wu"] / a["sum_w_u"] if a["sum_w_u"] else np.nan
        u_ess = a["sum_w_u"]**2 / a["sum_wu2"] if a["sum_wu2"] else 0.0
        d_mean = a["sum_wd"] / a["sum_w_d"] if a["sum_w_d"] else np.nan
        d_var = a["sum_wd2"] / a["sum_w_d"] - d_mean**2 if a["sum_w_d"] else np.nan
        d_sd = float(np.sqrt(max(d_var, 0.0))) if np.isfinite(d_var) else np.nan
        d_ess = a["sum_w_d"]**2 / a["sum_wd_sq"] if a["sum_wd_sq"] else 0.0
        output.append({"country": country, "wave": wave, "month": wave_to_month(wave),
            "n_rows": a["n_rows"], "n_weight_invalid": a["n_weight_invalid"],
            "n_u": a["n_u"], "n_d": a["n_d"], "U_entropy": u_mean,
            "U_ess": u_ess, "D_sd_C1120": d_sd, "D_mean_C1120": d_mean, "D_ess": d_ess})
    panel = pd.DataFrame(output)
    if panel.duplicated(["country", "wave"]).any():
        raise RuntimeError("Duplicate country-wave cells detected.")
    return pd.DataFrame(manifest), panel

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "macro" / "outputs" / "audit")
    parser.add_argument("--chunk-size", type=int, default=100_000)
    args = parser.parse_args()
    manifest, panel = audit(args.raw_dir, args.chunk_size)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest.to_csv(args.output_dir / "ces_file_manifest.csv", index=False)
    panel.to_csv(args.output_dir / "ces_country_wave_audit.csv", index=False)
    print(f"Files audited: {len(manifest)}")
    print(f"Country-wave aggregates: {len(panel)}")
    print("Outputs contain aggregates and file hashes only; no respondent-level records.")

if __name__ == "__main__":
    main()
