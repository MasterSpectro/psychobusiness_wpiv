#!/usr/bin/env python3
"""Build aggregate-only country-month CES U and D indicators."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
try:
    from .features import OLD, NEW, harmonize_probabilities, normalized_entropy, weighted_mean, weighted_population_sd, effective_sample_size
except ImportError:
    from features import OLD, NEW, harmonize_probabilities, normalized_entropy, weighted_mean, weighted_population_sd, effective_sample_size

ROOT = Path(__file__).resolve().parents[1]
BASE = ["a0020", "a0030", "wgt", "c1120"]

def wave_to_month(wave: int) -> str:
    wave = int(wave)
    if wave < 4:
        raise ValueError(f"CES monthly wave must be >= 4; got {wave}")
    return str(pd.Period("2020-04", freq="M") + (wave - 4))

def build(raw_dir: Path) -> pd.DataFrame:
    files = sorted(raw_dir.glob("ecb.CES_data_*_monthly.en.csv"))
    if not files:
        raise FileNotFoundError(f"No monthly CES files found in {raw_dir}")
    aggregates = []
    for path in files:
        header = pd.read_csv(path, nrows=0, encoding="utf-8-sig").columns.str.strip().str.lower().tolist()
        missing = [c for c in BASE if c not in header]
        if not set(OLD).issubset(header) and not set(NEW).issubset(header):
            missing.append("complete_probability_instrument")
        if missing:
            raise ValueError(f"{path.name}: missing required columns {missing}")
        wanted = set(BASE + [c for c in OLD + NEW if c in header])
        for chunk in pd.read_csv(path, usecols=lambda col: col.strip().lower() in wanted,
                                 dtype=str, chunksize=100_000, encoding="utf-8-sig",
                                 low_memory=False):
            chunk.columns = chunk.columns.str.strip().str.lower()
            chunk["a0020"] = chunk["a0020"].astype(str).str.upper().str.strip()
            chunk["a0030"] = pd.to_numeric(chunk["a0030"], errors="coerce")
            chunk["wgt"] = pd.to_numeric(chunk["wgt"], errors="coerce")
            chunk["c1120"] = pd.to_numeric(chunk["c1120"], errors="coerce")
            chunk = chunk.dropna(subset=["a0020", "a0030", "wgt"])
            chunk = chunk[(chunk["wgt"] > 0) & np.isfinite(chunk["wgt"]) &
                          (chunk["a0030"] >= 4) & (chunk["a0030"] % 1 == 0)]
            if chunk.empty:
                continue
            entropies = []
            for row in chunk.to_dict("records"):
                probs = harmonize_probabilities(row, int(row["a0030"]))
                entropies.append(normalized_entropy(probs) if probs is not None else np.nan)
            chunk["u_i"] = entropies
            chunk["wave"] = chunk["a0030"].astype(int)
            for (country, wave), group in chunk.groupby(["a0020", "wave"], sort=True):
                valid_u = group["u_i"].notna()
                valid_d = (group["c1120"].notna() & np.isfinite(group["c1120"]) &
                           group["c1120"].between(-100.0, 100.0, inclusive="both"))
                u, d = group.loc[valid_u], group.loc[valid_d]
                rec = {"country": country, "wave": int(wave), "month": wave_to_month(wave),
                       "n_rows": int(len(group)), "n_u": int(len(u)), "n_d": int(len(d)),
                       "n_d_invalid_or_missing": int(len(group) - len(d))}
                if len(u):
                    rec["U_entropy"] = weighted_mean(u["u_i"], u["wgt"])
                    rec["U_ess"] = effective_sample_size(u["wgt"])
                else:
                    rec["U_entropy"], rec["U_ess"] = np.nan, 0.0
                if len(d):
                    rec["D_sd_C1120"] = weighted_population_sd(d["c1120"], d["wgt"])
                    rec["D_ess"] = effective_sample_size(d["wgt"])
                    rec["mean_C1120"] = weighted_mean(d["c1120"], d["wgt"])
                else:
                    rec["D_sd_C1120"], rec["D_ess"], rec["mean_C1120"] = np.nan, 0.0, np.nan
                aggregates.append(rec)
    if not aggregates:
        raise RuntimeError("No country-wave aggregates could be constructed.")
    out = pd.DataFrame(aggregates).sort_values(["country", "wave"])
    if out.duplicated(["country", "wave"]).any():
        raise RuntimeError("Duplicate country-wave aggregates across input releases.")
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output", type=Path, default=ROOT / "macro" / "outputs" / "ces_macro_panel.csv")
    args = parser.parse_args()
    panel = build(args.raw_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    panel.to_csv(args.output, index=False)
    print(f"Saved {len(panel)} country-month aggregate rows to {args.output}")
    print("No respondent identifiers or individual-level records were exported.")

if __name__ == "__main__":
    main()
