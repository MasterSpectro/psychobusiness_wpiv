#!/usr/bin/env python3
"""Aggregate-only cross-country comparability audit for ECB CES monthly microdata.

No respondent identifiers or row-level observations are written to disk.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
COUNTRIES = {
    "BE": "Belgium", "DE": "Germany", "ES": "Spain", "FR": "France",
    "IT": "Italy", "NL": "Netherlands", "IE": "Ireland", "EL": "Greece",
    "AT": "Austria", "PT": "Portugal", "FI": "Finland",
}
SIX_COUNTRY = {"BE", "DE", "ES", "FR", "IT", "NL"}
ELEVEN_COUNTRY = set(COUNTRIES)
OLD = [f"c1150_{i}" for i in range(1, 9)]
NEW = [f"c1152_{i}" for i in range(1, 11)]
CORE = ["a0010", "a0020", "a0030", "wgt", "b7040_quintile",
        "c1120", "c6120", "c3010", "c3110", "a1010_age_prec"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def probability_validity(frame: pd.DataFrame) -> pd.Series:
    """Validate each wave's native probability grid before any harmonisation."""
    wave = pd.to_numeric(frame["a0030"], errors="coerce")
    valid = pd.Series(False, index=frame.index)
    old_mask = wave.le(30)
    new_mask = wave.ge(31)
    if set(OLD).issubset(frame.columns) and old_mask.any():
        x = frame.loc[old_mask, OLD].apply(pd.to_numeric, errors="coerce")
        valid.loc[old_mask] = (
            x.notna().all(axis=1) & x.ge(0).all(axis=1) & x.le(100).all(axis=1)
            & x.sum(axis=1).sub(100).abs().le(1.0)
        )
    if set(NEW).issubset(frame.columns) and new_mask.any():
        x = frame.loc[new_mask, NEW].apply(pd.to_numeric, errors="coerce")
        valid.loc[new_mask] = (
            x.notna().all(axis=1) & x.ge(0).all(axis=1) & x.le(100).all(axis=1)
            & x.sum(axis=1).sub(100).abs().le(1.0)
        )
    return valid


def audit_chunk(frame: pd.DataFrame) -> pd.DataFrame:
    """Return aggregate country-wave counts for one input chunk."""
    d = frame.copy()
    d["country"] = d.a0020.astype(str).str.upper().str.strip()
    d["wave"] = pd.to_numeric(d.a0030, errors="coerce")
    d = d.loc[d.country.isin(COUNTRIES) & d.wave.notna()].copy()
    d["wave"] = d.wave.astype(int)
    d["weight"] = pd.to_numeric(d.wgt, errors="coerce")
    d["income_q"] = pd.to_numeric(d.b7040_quintile, errors="coerce")
    d["probability_valid"] = probability_validity(d)
    for col in ["c1120", "c6120", "c3010", "c3110", "a1010_age_prec"]:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    d["core_complete"] = (
        d[["c1120", "c6120", "c3010", "c3110", "a1010_age_prec",
           "income_q", "weight"]].notna().all(axis=1)
        & d.income_q.between(1, 5) & d.weight.gt(0)
        & d.probability_valid
    )
    return d.groupby(["country", "wave"], observed=True).agg(
        rows=("a0010", "size"),
        respondents=("a0010", "nunique"),
        positive_weight=("weight", lambda x: int(x.gt(0).sum())),
        valid_income_quintile=("income_q", lambda x: int(x.between(1, 5).sum())),
        valid_probability=("probability_valid", "sum"),
        complete_core=("core_complete", "sum"),
    ).reset_index()


def group_cell_weight_stats(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return measurement support for D_gt and stricter joint-core support.

    D_gt is a weighted dispersion of C1120, so its cell effective N must be
    based on valid C1120, WGT and country-wave income quintile. Requiring the
    dependent variable or model controls here would incorrectly redefine the
    measurement population. The second table separately describes complete
    cases available for joint U_it/D_gt measurement and current-wave controls.
    """
    d = frame.copy()
    d["country"] = d.a0020.astype(str).str.upper().str.strip()
    d["wave"] = pd.to_numeric(d.a0030, errors="coerce")
    d["income_q"] = pd.to_numeric(d.b7040_quintile, errors="coerce")
    d["weight"] = pd.to_numeric(d.wgt, errors="coerce")
    d["probability_valid"] = probability_validity(d)
    for col in ["c1120", "c6120", "c3010", "c3110", "a1010_age_prec"]:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    # Match the primary C1120 measurement domain used by the French pipeline.
    measurement = (
        d.c1120.between(-100, 100) & d.income_q.between(1, 5) & d.weight.gt(0)
    )
    complete = (
        measurement
        & d[["c6120", "c3010", "c3110", "a1010_age_prec"]].notna().all(axis=1)
        & d.a1010_age_prec.isin([1, 2, 3, 4])
        & d[["c6120", "c3010", "c3110"]].apply(
            lambda col: col.between(-100, 100)
        ).all(axis=1)
        & d.probability_valid
    )
    def aggregate(mask: pd.Series) -> pd.DataFrame:
        z = d.loc[d.country.isin(COUNTRIES) & d.wave.notna() & mask].copy()
        z["wave"] = z.wave.astype(int)
        z["weight_sq"] = z.weight.pow(2)
        return z.groupby(["country", "wave", "income_q"], observed=True).agg(
            n=("weight", "size"), sum_w=("weight", "sum"),
            sum_w2=("weight_sq", "sum")
        ).reset_index()
    return aggregate(measurement), aggregate(complete)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/cross_country_comparability.json")
    parser.add_argument("--chunksize", type=int, default=100_000)
    args = parser.parse_args()

    raw = ROOT / "data" / "raw"
    files = sorted(raw.glob("ecb.CES_data_*_monthly.en.csv"))
    report = {
        "status": "blocked", "source_files": [], "countries": {},
        "six_country_cohort": {}, "eleven_country_cohort": {},
        "country_wave": [], "privacy": "aggregate counts only; no respondent IDs or row-level records exported",
        "harmonisation": {
            "C1150": "waves <= 30; eight bins",
            "C1152": "waves >= 31; ten bins",
            "probability_sum_tolerance_points": 1.0,
            "note": "Audit validates native grids; six-bin transformation is not re-estimated in this audit."
        }
    }
    if not files:
        report["reason"] = "No monthly CES source files found."
        out = ROOT / args.out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2), encoding="utf-8")
        raise SystemExit("No monthly CES files found.")

    accum = defaultdict(lambda: {
        "rows": 0, "respondents": 0, "positive_weight": 0,
        "valid_income_quintile": 0, "valid_probability": 0, "complete_core": 0
    })
    respondent_sets = defaultdict(set)
    respondent_sets_by_wave = defaultdict(set)
    seen_keys = set()
    measurement_cell_accum = defaultdict(lambda: {"n": 0, "sum_w": 0.0, "sum_w2": 0.0})
    model_cell_accum = defaultdict(lambda: {"n": 0, "sum_w": 0.0, "sum_w2": 0.0})
    duplicate_keys = 0
    for path in files:
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        missing = [c for c in CORE if c not in header]
        has_old = set(OLD).issubset(header)
        has_new = set(NEW).issubset(header)
        if not (has_old or has_new):
            missing.append("complete_C1150_or_C1152_block")
        meta = {"file": str(path.relative_to(ROOT)), "sha256": sha256(path),
                "bytes": path.stat().st_size, "missing_columns": missing}
        if missing:
            meta["status"] = "blocked_missing_columns"
            report["source_files"].append(meta)
            continue
        usecols = CORE + [c for c in OLD + NEW if c in header]
        rows_scanned = 0
        country_rows = defaultdict(int)
        for chunk in pd.read_csv(path, usecols=usecols, chunksize=args.chunksize,
                                 dtype=str, encoding="utf-8-sig", low_memory=False):
            rows_scanned += len(chunk)
            chunk["a0010"] = chunk.a0010.astype(str)
            chunk["a0020"] = chunk.a0020.astype(str).str.upper().str.strip()
            chunk["a0030"] = pd.to_numeric(chunk.a0030, errors="coerce")
            keys = chunk.loc[chunk.a0020.isin(COUNTRIES) & chunk.a0030.notna(),
                             ["a0020", "a0010", "a0030"]]
            for country, rid, wave in keys.itertuples(index=False, name=None):
                key = (country, rid, int(wave))
                if key in seen_keys:
                    duplicate_keys += 1
                else:
                    seen_keys.add(key)
                respondent_sets[country].add(rid)
                respondent_sets_by_wave[(country, int(wave))].add(rid)
            measurement_stats, model_stats = group_cell_weight_stats(chunk)
            for stats, accumulator in [
                (measurement_stats, measurement_cell_accum),
                (model_stats, model_cell_accum),
            ]:
                for row in stats.itertuples(index=False):
                    cell = accumulator[(row.country, int(row.wave), int(row.income_q))]
                    cell["n"] += int(row.n)
                    cell["sum_w"] += float(row.sum_w)
                    cell["sum_w2"] += float(row.sum_w2)
            agg = audit_chunk(chunk)
            for row in agg.itertuples(index=False):
                key = (row.country, int(row.wave))
                a = accum[key]
                for field in ("rows", "respondents", "positive_weight",
                              "valid_income_quintile", "valid_probability", "complete_core"):
                    a[field] += int(getattr(row, field))
                country_rows[row.country] += int(row.rows)
        meta.update({"status": "audited", "rows_scanned": rows_scanned,
                     "country_rows": dict(country_rows)})
        report["source_files"].append(meta)

    country_wave = []
    for (country, wave), values in sorted(accum.items()):
        country_wave.append({"country": country, "country_name": COUNTRIES[country],
                             "wave": wave, **{**values, "respondents": len(respondent_sets_by_wave[(country, wave)])}})
    report["country_wave"] = country_wave
    def summarise_cell_support(accumulator: dict, definition: str) -> dict:
        cells = []
        for (country, wave, income_q), values in sorted(accumulator.items()):
            neff = values["sum_w"] ** 2 / values["sum_w2"] if values["sum_w2"] > 0 else 0.0
            cells.append({
                "country": country, "wave": wave, "income_quintile": income_q,
                "n": values["n"], "effective_n": round(neff, 4)
            })
        neffs = [x["effective_n"] for x in cells]
        by_country = {}
        for country in COUNTRIES:
            country_neffs = [x["effective_n"] for x in cells if x["country"] == country]
            if country_neffs:
                by_country[country] = {
                    "cells": len(country_neffs),
                    "cells_below_effective_n_100": sum(x < 100 for x in country_neffs),
                    "minimum_effective_n": min(country_neffs),
                    "median_effective_n": round(float(np.median(country_neffs)), 4)
                }
        return {
            "definition": definition,
            "minimum_effective_n_threshold": 100,
            "cells": cells,
            "number_of_cells": len(cells),
            "cells_below_effective_n_100": sum(x < 100 for x in neffs),
            "minimum_effective_n": min(neffs) if neffs else None,
            "median_effective_n": float(np.median(neffs)) if neffs else None,
            "by_country": by_country
        }
    report["group_cell_support"] = summarise_cell_support(
        measurement_cell_accum,
        "D_gt measurement population: valid C1120 in [-100,100], valid country-wave income quintile, and positive WGT; no outcome/control/probability-grid restriction."
    )
    report["group_cell_support"]["interpretation"] = (
        "Cells below threshold must not contribute to primary D_gt group means; "
        "retain them only in explicitly labelled sensitivity analyses."
    )
    report["joint_core_cell_support"] = summarise_cell_support(
        model_cell_accum,
        "Joint-core support: D_gt measurement population plus valid current-wave C6120, C3010, C3110, age group, and native probability grid; next-wave C6120 linkage is not assessed by this chunked audit."
    )
    report["duplicate_country_respondent_wave_keys"] = duplicate_keys
    report["countries"] = {
        c: {
            "country_name": COUNTRIES[c],
            "unique_respondents_across_files": len(respondent_sets[c]),
            "waves": sorted(w for cc, w in accum if cc == c),
            "first_wave": min((w for cc, w in accum if cc == c), default=None),
            "last_wave": max((w for cc, w in accum if cc == c), default=None),
            "rows": sum(v["rows"] for (cc, _), v in accum.items() if cc == c),
            "valid_probability_rows": sum(v["valid_probability"] for (cc, _), v in accum.items() if cc == c),
            "complete_core_rows": sum(v["complete_core"] for (cc, _), v in accum.items() if cc == c),
        } for c in sorted(respondent_sets)
    }

    def cohort_summary(countries: set[str], min_wave: int) -> dict:
        rows = [r for r in country_wave if r["country"] in countries and r["wave"] >= min_wave]
        by_country = {}
        for c in sorted(countries):
            cr = [r for r in rows if r["country"] == c]
            waves = [r["wave"] for r in cr]
            expected_waves = set(range(min_wave, 82))
            missing_waves = sorted(expected_waves - set(waves))
            by_country[c] = {
                "country_name": COUNTRIES[c],
                "waves": len(waves),
                "first_wave": min(waves) if waves else None,
                "last_wave": max(waves) if waves else None,
                "missing_waves": missing_waves,
                "rows": sum(r["rows"] for r in cr),
                "valid_probability_rows": sum(r["valid_probability"] for r in cr),
                "complete_core_rows": sum(r["complete_core"] for r in cr),
            }
        return {
            "countries_requested": sorted(countries),
            "minimum_wave": min_wave,
            "expected_waves": len(range(min_wave, 82)),
            "countries_present": sorted(c for c, v in by_country.items() if v["waves"]),
            "countries_missing": sorted(c for c, v in by_country.items() if not v["waves"]),
            "countries_with_wave_gaps": sorted(c for c, v in by_country.items() if v["missing_waves"]),
            "by_country": by_country,
            "pooled_rows": sum(v["rows"] for v in by_country.values()),
            "pooled_valid_probability_rows": sum(v["valid_probability_rows"] for v in by_country.values()),
            "pooled_complete_core_rows": sum(v["complete_core_rows"] for v in by_country.values()),
        }

    report["six_country_cohort"] = cohort_summary(SIX_COUNTRY, 4)
    report["eleven_country_cohort"] = cohort_summary(ELEVEN_COUNTRY, 28)
    required_countries_present = (
        set(report["six_country_cohort"]["countries_present"]) == SIX_COUNTRY
        and set(report["eleven_country_cohort"]["countries_present"]) == ELEVEN_COUNTRY
    )
    continuous_wave_coverage = (
        not report["six_country_cohort"]["countries_with_wave_gaps"]
        and not report["eleven_country_cohort"]["countries_with_wave_gaps"]
    )
    files_ok = all(x["status"] == "audited" for x in report["source_files"])
    report["status"] = "audited" if files_ok and required_countries_present and continuous_wave_coverage and duplicate_keys == 0 else "partially_audited"
    if not required_countries_present:
        report["warning"] = "One or more expected CES countries have no observations in the specified cohort windows."
    if duplicate_keys:
        report["warning_duplicates"] = "Duplicate country × respondent × wave keys detected."
    out = ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "source_files": len(report["source_files"]),
        "countries": sorted(report["countries"]),
        "duplicate_country_respondent_wave_keys": duplicate_keys,
        "six_country_rows": report["six_country_cohort"]["pooled_rows"],
        "eleven_country_rows": report["eleven_country_cohort"]["pooled_rows"],
        "output": str(out.relative_to(ROOT)),
    }, indent=2))
    if report["status"] != "audited":
        raise SystemExit("Cross-country comparability audit did not pass all coverage gates.")


if __name__ == "__main__":
    main()
