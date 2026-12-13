#!/usr/bin/env python3
"""Build aggregate-only country-month CES U and D indicators.

Input: official ECB CES monthly CSV releases in data/raw.
Output: country-month aggregate CSV only; no respondent-level data are exported.
This is a measurement-construction step, not a macro forecasting/backtest.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
try:
    from .features import (OLD, NEW, harmonize_probabilities, normalized_entropy,
                           weighted_mean, weighted_population_sd, effective_sample_size)
except ImportError:  # direct script execution from the macro directory
    from features import (OLD, NEW, harmonize_probabilities, normalized_entropy,
                          weighted_mean, weighted_population_sd, effective_sample_size)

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
        header = pd.read_csv(path, nrows=0, encoding="utf-8-sig").columns.str.lower().tolist()
        missing = [c for c in BASE if c not in header]
        if not set(OLD).issubset(header) and not set(NEW).issubset(header):
            missing.append("complete_probability_instrument")
        if missing:
            raise ValueError(f"{path.name}: missing required columns {missing}")
        use = BASE + [c for c in OLD + NEW if c in header]
        for chunk in pd.read_csv(path, usecols=use, dtype=str, chunksize=100_000,
                                 encoding="utf-8-sig", low_memory=False):
            chunk["a0020"] = chunk["a0020"].astype(str).str.upper().str.strip()
            chunk["a0030"] = pd.to_numeric(chunk["a0030"], errors="coerce")
            chunk["wgt"] = pd.to_numeric(chunk["wgt"], errors="coerce")
            chunk["c1120"] = pd.to_numeric(chunk["c1120"], errors="coerce")
            chunk = chunk.dropna(subset=["a0020", "a0030", "wgt"])
            chunk = chunk[(chunk["wgt"] > 0) & np.isfinite(chunk["wgt"]) &
                          (chunk["a0030"] >= 4) & (chunk["a0030"] % 1 == 0)]
            if chunk.empty:
                continue
            rows = []
            for r in chunk.to_dict("records"):
                wave = int(r["a0030"])
                p = harmonize_probabilities(r, wave)
                rows.append(normalized_entropy(p) if p is not None else np.nan)
            chunk["u_i"] = rows
            chunk["wave"] = chunk["a0030"].astype(int)
            for (country, wave), g in chunk.groupby(["a0020", "wave"], sort=True):
                valid_u = g["u_i"].notna()
                valid_d = (g["c1120"].notna() & np.isfinite(g["c1120"]) &
                           g["c1120"].between(-100.0, 100.0, inclusive="both"))
                u = g.loc[valid_u]
                d = g.loc[valid_d]
                rec = {"country": country, "wave": int(wave),
                       "month": wave_to_month(int(wave)),
                       "n_rows": int(len(g)),
                       "n_u": int(len(u)), "n_d": int(len(d)),
                       "n_d_invalid_or_missing": int(len(g) - len(d))}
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
    p = argparse.ArgumentParser()
    p.add_argument("--raw-dir", type=Path, default=ROOT / "data" / "raw")
    p.add_argument("--output", type=Path, default=ROOT / "macro" / "outputs" / "ces_macro_panel.csv")
    args = p.parse_args()
    panel = build(args.raw_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    panel.to_csv(args.output, index=False)
    print(f"Saved {len(panel)} country-month aggregate rows to {args.output}")
    print("No respondent identifiers or individual-level records were exported.")

if __name__ == "__main__":
    main()
