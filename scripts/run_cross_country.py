#!/usr/bin/env python3
"""Country-specific and pooled WPIV CES replication after the comparability gate.

Only aggregate diagnostics and model estimates are exported. Respondent IDs and
row-level records remain in memory and are never written to disk.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy.stats import chi2
from linearmodels.panel import PanelOLS

from scripts.run_wpiv import C1150, C1152, entropy, six_bins
from scripts.audit_cross_country import COUNTRIES, SIX_COUNTRY, ELEVEN_COUNTRY, probability_validity
BASE = ["a0010", "a0020", "a0030", "wgt", "c1120", "c6120",
        "c3010", "c3110", "b7040_quintile", "a1010_age_prec"]
MODEL_BASE = ["c6120", "c3010", "c3110", "income_q",
              "age_2", "age_3", "age_4"]
INDIVIDUAL_REQUIRED = ["c6120_next", "c6120", "c1120", "u_it",
                       "c3010", "c3110", "income_q",
                       "age_2", "age_3", "age_4", "wgt"]
GROUP_REQUIRED = INDIVIDUAL_REQUIRED + ["mu_loo", "d_loo"]
MIN_GROUP_ESS = 100


def load_monthly_data(raw: Path) -> tuple[pd.DataFrame, list[dict]]:
    files = sorted(raw.glob("ecb.CES_data_*_monthly.en.csv"))
    if not files:
        raise FileNotFoundError("No monthly ECB CES CSV files found.")
    frames, audit = [], []
    for path in files:
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        missing = [c for c in BASE if c not in header]
        has_old, has_new = set(C1150).issubset(header), set(C1152).issubset(header)
        if not (has_old or has_new):
            missing.append("complete_C1150_or_C1152_block")
        meta = {"file": str(path.relative_to(ROOT)), "missing_columns": missing,
                "bytes": path.stat().st_size}
        if missing:
            meta["status"] = "blocked_missing_columns"
            audit.append(meta)
            continue
        usecols = BASE + [c for c in C1150 + C1152 if c in header]
        chunks, scanned = [], 0
        for chunk in pd.read_csv(path, usecols=usecols, chunksize=100_000,
                                 dtype=str, encoding="utf-8-sig", low_memory=False):
            scanned += len(chunk)
            chunk["a0020"] = chunk.a0020.astype(str).str.upper().str.strip()
            chunk = chunk.loc[chunk.a0020.isin(ELEVEN_COUNTRY)].copy()
            if not chunk.empty:
                chunks.append(chunk)
        meta.update({"status": "audited", "rows_scanned": scanned})
        audit.append(meta)
        if chunks:
            frames.append(pd.concat(chunks, ignore_index=True))
    if not frames:
        raise RuntimeError("No CES records for the pre-specified countries.")
    d = pd.concat(frames, ignore_index=True)
    for col in C1150 + C1152:
        if col not in d:
            d[col] = np.nan
    d["a0010"] = d.a0010.astype(str)
    d["country"] = d.a0020.astype(str).str.upper().str.strip()
    d["wave"] = pd.to_numeric(d.a0030, errors="coerce")
    d = d.loc[d.country.isin(ELEVEN_COUNTRY) & d.wave.notna()].copy()
    d["wave"] = d.wave.astype(int)
    if d.duplicated(["country", "a0010", "wave"]).any():
        n = int(d.duplicated(["country", "a0010", "wave"], keep=False).sum())
        raise RuntimeError(f"Duplicate country-respondent-wave keys: {n}")
    numeric = ["wgt", "c1120", "c6120", "c3010", "c3110",
               "b7040_quintile", "a1010_age_prec"] + C1150 + C1152
    for col in numeric:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    d["income_q"] = d.b7040_quintile
    d.loc[~d.income_q.between(1, 5), "income_q"] = np.nan
    d["age_group"] = d.a1010_age_prec
    d.loc[~d.age_group.isin([1, 2, 3, 4]), "age_group"] = np.nan
    for k in (2, 3, 4):
        d[f"age_{k}"] = np.where(d.age_group.notna(),
                                  (d.age_group == k).astype(float), np.nan)
    for col in ["c1120", "c6120", "c3010", "c3110"]:
        d.loc[~d[col].between(-100, 100), col] = np.nan
    d.loc[~d.wgt.gt(0), "wgt"] = np.nan
    d["prob_valid"] = probability_validity(d)
    q = six_bins(d, d.wave)
    q_valid = (np.isfinite(q).all(axis=1) & (q >= 0).all(axis=1)
               & (q <= 1).all(axis=1)
               & (np.abs(q.sum(axis=1) - 1) <= 0.01))
    valid = d.prob_valid.to_numpy(dtype=bool) & q_valid
    q[valid] = q[valid] / q[valid].sum(axis=1, keepdims=True)
    d["u_it"] = np.nan
    d.loc[valid, "u_it"] = entropy(q[valid])
    return d, audit


def add_country_group_stats(frame: pd.DataFrame,
                            min_effective_n: float = MIN_GROUP_ESS) -> pd.DataFrame:
    """Compute country × wave × income-quintile weighted leave-one-out stats."""
    d = frame.copy()
    z = d.loc[
        d.country.isin(ELEVEN_COUNTRY) & d.c1120.between(-100, 100)
        & d.income_q.between(1, 5) & d.wgt.gt(0)
    ].copy()
    z["wx"] = z.wgt * z.c1120
    z["wx2"] = z.wgt * z.c1120.pow(2)
    z["w2"] = z.wgt.pow(2)
    g = z.groupby(["country", "wave", "income_q"], observed=True).agg(
        sw=("wgt", "sum"), sw2=("w2", "sum"),
        swx=("wx", "sum"), swx2=("wx2", "sum"),
        n=("wgt", "size")
    ).reset_index()
    g["mu"] = g.swx / g.sw
    g["variance"] = (g.swx2 / g.sw) - g.mu.pow(2)
    g["d"] = np.sqrt(g.variance.clip(lower=0))
    g["n_eff"] = g.sw.pow(2) / g.sw2
    d = d.merge(g, on=["country", "wave", "income_q"], how="left",
                validate="many_to_one")
    denom = d.sw - d.wgt
    d["mu_loo"] = (d.swx - d.wgt * d.c1120) / denom
    second = (d.swx2 - d.wgt * d.c1120.pow(2)) / denom
    d["d_loo"] = np.sqrt((second - d.mu_loo.pow(2)).clip(lower=0))
    in_measurement = d.c1120.between(-100, 100) & d.wgt.gt(0) & d.income_q.between(1, 5)
    d.loc[~in_measurement | d.n_eff.lt(min_effective_n),
          ["mu_loo", "d_loo"]] = np.nan
    return d


def make_country_panel(frame: pd.DataFrame) -> pd.DataFrame:
    d = frame.copy()
    d["entity"] = d.country.astype(str) + "::" + d.a0010.astype(str)
    d = d.sort_values(["entity", "wave"]).copy()
    by_entity = d.groupby("entity", sort=False)
    d["next_wave"] = by_entity.wave.shift(-1)
    d["c6120_next"] = by_entity.c6120.shift(-1)
    d = d.loc[d.next_wave.eq(d.wave + 1)].copy()
    country_codes = {c: i + 1 for i, c in enumerate(sorted(ELEVEN_COUNTRY))}
    d["country_wave_time"] = d.country.map(country_codes).astype(int) * 1000 + d.wave
    return d


def model_fit(sample: pd.DataFrame, terms: list[str], pooled: bool = False,
              weighted: bool = True, two_way: bool = False) -> dict:
    if sample.empty:
        return {"status": "blocked", "reason": "No complete-case observations."}
    index_time = "country_wave_time" if pooled else "wave"
    x = sample.set_index(["entity", index_time]).sort_index()
    if x.index.duplicated().any():
        return {"status": "blocked", "reason": "Duplicate entity-time keys in model sample."}
    formula = "c6120_next ~ 1 + " + " + ".join(terms) + " + EntityEffects + TimeEffects"
    try:
        fit = PanelOLS.from_formula(
            formula, data=x, weights=(x.wgt if weighted else None),
            drop_absorbed=True, check_rank=False
        ).fit(cov_type="clustered", cluster_entity=True, cluster_time=two_way)
    except Exception as exc:
        return {"status": "failed", "reason": f"{type(exc).__name__}: {exc}"}
    return {
        "status": "estimated", "nobs": int(fit.nobs),
        "respondents": int(x.index.get_level_values(0).nunique()),
        "time_effects": "country × wave" if pooled else "wave within country",
        "covariance": (
            "respondent-and-country-wave-two-way-clustered" if pooled and two_way
            else "respondent-and-wave-two-way-clustered" if two_way
            else "respondent-clustered"
        ),
        "weight": "WGT" if weighted else "unweighted",
        "coefficients": {
            name: {"estimate": float(fit.params[name]),
                   "std_error": float(fit.std_errors[name]),
                   "p_value": float(fit.pvalues[name])}
            for name in terms if name in fit.params.index
        },
        "rsquared_within": float(fit.rsquared_within)
    }


def heterogeneity_q(estimates: dict, term: str) -> dict:
    vals = []
    for country, result in estimates.items():
        coeff = result.get("coefficients", {}).get(term)
        if result.get("status") == "estimated" and coeff:
            se = coeff["std_error"]
            if np.isfinite(se) and se > 0:
                vals.append((country, coeff["estimate"], se))
    if len(vals) < 2:
        return {"status": "not_available", "countries": len(vals)}
    weights = np.array([1 / (se ** 2) for _, _, se in vals])
    betas = np.array([b for _, b, _ in vals])
    mean = float(np.sum(weights * betas) / np.sum(weights))
    q = float(np.sum(weights * (betas - mean) ** 2))
    return {
        "status": "estimated", "countries": len(vals),
        "countries_in_test": [c for c, _, _ in vals],
        "coefficient_dispersion_Q": q, "df": len(vals) - 1,
        "p_value": float(chi2.sf(q, len(vals) - 1)),
        "method": "inverse-variance Cochran Q across country-specific fixed-effects estimates",
        "interpretation": "Tests equality of country-specific coefficients; it is a heterogeneity diagnostic, not a causal test."
    }



def filter_m3_complete_case_cells(
    group_sample: pd.DataFrame, min_effective_n: float = MIN_GROUP_ESS
) -> tuple[pd.DataFrame, dict]:
    """Apply the effective-N threshold again inside the exact M3 complete-case sample."""
    keys = ["country", "wave", "income_q"]
    if group_sample.empty:
        return group_sample.copy(), {
            "threshold": float(min_effective_n), "cells_before": 0,
            "cells_retained": 0, "cells_excluded": 0,
            "rows_before": 0, "rows_retained": 0, "rows_excluded": 0
        }
    cells = group_sample.groupby(keys, observed=True).agg(
        sum_w=("wgt", "sum"),
        sum_w2=("wgt", lambda x: float(np.square(x).sum())),
        rows=("wgt", "size")
    ).reset_index()
    cells["effective_n"] = cells.sum_w.pow(2) / cells.sum_w2
    eligible = cells.loc[cells.effective_n.ge(min_effective_n), keys]
    strict = group_sample.merge(eligible.assign(_strict_keep=True),
                                on=keys, how="inner", validate="many_to_one")
    return strict.drop(columns="_strict_keep"), {
        "threshold": float(min_effective_n),
        "cells_before": int(len(cells)),
        "cells_retained": int(len(eligible)),
        "cells_excluded": int(len(cells) - len(eligible)),
        "rows_before": int(len(group_sample)),
        "rows_retained": int(len(strict)),
        "rows_excluded": int(len(group_sample) - len(strict)),
        "effective_n_min_retained": float(cells.loc[
            cells.set_index(keys).index.isin(
                eligible.set_index(keys).index
            ), "effective_n"
        ].min()) if len(eligible) else None
    }



def fit_temporal_interaction(
    sample: pd.DataFrame, terms: list[str], split_wave: int,
    min_waves_per_period: int = 8
) -> dict:
    """Estimate late-minus-early U_it slope at a specified absolute wave cutoff."""
    early = sample.loc[sample.wave.le(split_wave)].copy()
    late = sample.loc[sample.wave.gt(split_wave)].copy()
    early_waves, late_waves = int(early.wave.nunique()), int(late.wave.nunique())
    base = {
        "split_wave": int(split_wave),
        "early_waves": early_waves, "late_waves": late_waves,
        "early_n": int(len(early)), "late_n": int(len(late)),
        "early_respondents": int(early.entity.nunique()),
        "late_respondents": int(late.entity.nunique()),
        "minimum_waves_per_period": int(min_waves_per_period),
    }
    if min(early_waves, late_waves) < min_waves_per_period:
        return {**base, "status": "not_available",
                "reason": "Insufficient distinct waves on one side of the cutoff."}
    work = sample.copy()
    work["u_it_late"] = work.u_it * work.wave.gt(split_wave).astype(float)
    fit = model_fit(work, terms + ["u_it_late"], pooled=True, weighted=True)
    coef = fit.get("coefficients", {}).get("u_it_late")
    return {
        **base, "status": fit.get("status"), "model": fit,
        "slope_difference_late_minus_early": coef,
        "test": "Two-sided respondent-clustered Wald test of H0: beta_U_late - beta_U_early = 0."
    }


def temporal_interaction_robustness(
    strict_group: pd.DataFrame, terms: list[str], primary_split: int
) -> dict:
    """Assess absolute-cutoff sensitivity and dependence on individual countries."""
    cutoffs = [40, 46, 55, 65]
    cutoff_results = [
        fit_temporal_interaction(strict_group, terms, cutoff)
        for cutoff in cutoffs
        if strict_group.wave.min() < cutoff < strict_group.wave.max()
    ]
    leave_one_country_out = {}
    for country in sorted(strict_group.country.dropna().unique()):
        reduced = strict_group.loc[strict_group.country.ne(country)].copy()
        leave_one_country_out[country] = fit_temporal_interaction(
            reduced, terms, primary_split
        )
    return {
        "cutoff_sensitivity": {
            "rule": "Common absolute predictor-wave cutoffs; at least eight distinct waves required on each side.",
            "results": cutoff_results
        },
        "leave_one_country_out": {
            "rule": "Re-estimate the interaction at the cohort median cutoff after excluding each country in turn.",
            "results": leave_one_country_out
        }
    }


def estimate_cohort(panel: pd.DataFrame, cohort_name: str,
                    countries: set[str], min_wave: int) -> dict:
    d = panel.loc[panel.country.isin(countries) & panel.wave.ge(min_wave)].copy()
    individual = d.dropna(subset=INDIVIDUAL_REQUIRED).loc[lambda x: x.wgt.gt(0)].copy()
    group = d.dropna(subset=GROUP_REQUIRED).loc[lambda x: x.wgt.gt(0)].copy()
    strict_group, strict_support = filter_m3_complete_case_cells(group)
    country_results = {}
    for country in sorted(countries):
        ci = individual.loc[individual.country.eq(country)].copy()
        cg = group.loc[group.country.eq(country)].copy()
        country_results[country] = {
            "country_name": COUNTRIES[country],
            "individual_sample": {
                "nobs": int(len(ci)), "respondents": int(ci.entity.nunique()),
                "waves": int(ci.wave.nunique()),
                "M2": model_fit(ci, MODEL_BASE + ["c1120", "u_it"])
            },
            "group_sample": {
                "nobs": int(len(cg)), "respondents": int(cg.entity.nunique()),
                "waves": int(cg.wave.nunique()),
                "M3": model_fit(cg, MODEL_BASE + ["c1120", "u_it", "mu_loo", "d_loo"])
            }
        }
    pooled_group_models = {}
    pooled_specs = {
        "M0": MODEL_BASE,
        "M1": MODEL_BASE + ["c1120"],
        "M2": MODEL_BASE + ["c1120", "u_it"],
        "M3": MODEL_BASE + ["c1120", "u_it", "mu_loo", "d_loo"]
    }
    for name, terms in pooled_specs.items():
        pooled_group_models[name] = model_fit(group, terms, pooled=True)
    pooled_h1 = model_fit(individual, MODEL_BASE + ["c1120", "u_it"], pooled=True)
    strict_country_m3 = {}
    for country in sorted(countries):
        strict_ci = strict_group.loc[strict_group.country.eq(country)].copy()
        strict_country_m3[country] = model_fit(
            strict_ci, MODEL_BASE + ["c1120", "u_it", "mu_loo", "d_loo"]
        )
    strict_terms = MODEL_BASE + ["c1120", "u_it", "mu_loo", "d_loo"]
    strict_pooled_m3 = model_fit(
        strict_group, strict_terms, pooled=True
    )

    # Inference sensitivity: cluster by respondent and the relevant time cell.
    # In pooled models, time is country × wave; in country-specific models, wave.
    two_way_reference_pooled_m3 = model_fit(
        group, strict_terms, pooled=True, two_way=True
    )
    two_way_strict_pooled_m3 = model_fit(
        strict_group, strict_terms, pooled=True, two_way=True
    )
    two_way_strict_country_m3 = {
        country: model_fit(
            strict_group.loc[strict_group.country.eq(country)].copy(),
            strict_terms, two_way=True
        )
        for country in sorted(countries)
    }
    strict_unweighted_pooled_m3 = model_fit(
        strict_group, strict_terms, pooled=True, weighted=False
    )
    strict_unweighted_country_m3 = {
        country: model_fit(
            strict_group.loc[strict_group.country.eq(country)].copy(),
            strict_terms, weighted=False
        )
        for country in sorted(countries)
    }
    # Temporal stability: split the strict M3 sample at its median predictor wave.
    # Each half is re-estimated independently with the same specification.
    temporal_split = {"status": "not_available"}
    if strict_group.wave.nunique() >= 4:
        split_wave = int(strict_group.wave.median())
        early = strict_group.loc[strict_group.wave.le(split_wave)].copy()
        late = strict_group.loc[strict_group.wave.gt(split_wave)].copy()
        temporal_split = {
            "status": "estimated",
            "split_rule": "strict M3 sample split at median predictor wave",
            "split_wave": split_wave,
            "early": {
                "first_wave": int(early.wave.min()) if len(early) else None,
                "last_wave": int(early.wave.max()) if len(early) else None,
                "model": model_fit(early, strict_terms, pooled=True)
            },
            "late": {
                "first_wave": int(late.wave.min()) if len(late) else None,
                "last_wave": int(late.wave.max()) if len(late) else None,
                "model": model_fit(late, strict_terms, pooled=True)
            }
        }
    # Formal temporal-slope test and sensitivity to common absolute cutoffs.
    temporal_interaction = {"status": "not_available"}
    temporal_interaction_sensitivity = {"status": "not_available"}
    if strict_group.wave.nunique() >= 4:
        split_wave = int(strict_group.wave.median())
        temporal_interaction = fit_temporal_interaction(
            strict_group, strict_terms, split_wave, min_waves_per_period=2
        )
        temporal_interaction.update({
            "early_period": f"waves <= {split_wave}",
            "late_period": f"waves > {split_wave}",
            "interpretation": "A significant interaction indicates evidence that the U_it slope differs between periods; separate significance/non-significance of split-sample coefficients is not itself a test of their difference."
        })
        temporal_interaction_sensitivity = temporal_interaction_robustness(
            strict_group, strict_terms, split_wave
        )
    country_h1 = {
        c: v["individual_sample"]["M2"] for c, v in country_results.items()
    }
    country_h2 = {
        c: v["group_sample"]["M3"] for c, v in country_results.items()
    }
    group_cells = d.loc[
        d.c1120.between(-100, 100) & d.wgt.gt(0) & d.income_q.between(1, 5)
    ].groupby(["country", "wave", "income_q"], observed=True).agg(
        n_eff=("n_eff", "first")
    ).reset_index()
    eligible_cells = group_cells.loc[group_cells.n_eff.ge(MIN_GROUP_ESS)]
    m3_cells = group.loc[group.c6120_next.notna()].groupby(
        ["country", "wave", "income_q"], observed=True
    ).agg(n=("wgt", "size"), sum_w=("wgt", "sum"),
          sum_w2=("wgt", lambda x: float(np.square(x).sum()))).reset_index()
    m3_cells["effective_n"] = m3_cells.sum_w.pow(2) / m3_cells.sum_w2
    two_way_required_fits = [
        two_way_reference_pooled_m3, two_way_strict_pooled_m3,
        *two_way_strict_country_m3.values()
    ]
    required_fits = [pooled_h1, *pooled_group_models.values(), *two_way_required_fits]
    for country_result in country_results.values():
        required_fits.extend([
            country_result["individual_sample"]["M2"],
            country_result["group_sample"]["M3"]
        ])
    estimated = sum(x.get("status") == "estimated" for x in required_fits)
    cohort_status = "estimated" if estimated == len(required_fits) else (
        "partially_estimated" if estimated else "blocked"
    )
    return {
        "status": cohort_status,
        "model_fit_count": len(required_fits),
        "models_estimated": estimated,
        "cohort": cohort_name, "countries": sorted(countries),
        "first_wave": min_wave, "last_wave": int(d.wave.max()),
        "input_rows": int(len(d)),
        "valid_probability_rows": int(d.prob_valid.sum()),
        "individual_complete_case_rows": int(len(individual)),
        "group_complete_case_rows": int(len(group)),
        "measurement_cells": int(len(group_cells)),
        "measurement_cells_effective_n_ge_100": int(len(eligible_cells)),
        "measurement_cells_effective_n_lt_100": int((group_cells.n_eff < 100).sum()),
        "m3_complete_case_cells": int(len(m3_cells)),
        "m3_complete_case_cells_effective_n_lt_100": int((m3_cells.effective_n < 100).sum()),
        "country_estimates": country_results,
        "pooled_country_wave_FE": {
            "H1_M2_individual_sample": pooled_h1,
            "M0_M3_group_sample": pooled_group_models
        },
        "heterogeneity": {
            "H1_U_it": heterogeneity_q(country_h1, "u_it"),
            "H2_D_gt": heterogeneity_q(country_h2, "d_loo")
        },
        "two_way_cluster_sensitivity": {
            "definition": (
                "Two-way cluster-robust covariance by respondent and time cell; "
                "time cell is country × wave in pooled models and wave in "
                "country-specific models."
            ),
            "reference_pooled_M3": two_way_reference_pooled_m3,
            "strict_pooled_M3": two_way_strict_pooled_m3,
            "strict_country_M3": two_way_strict_country_m3,
            "strict_H1_U_it_heterogeneity": heterogeneity_q(
                two_way_strict_country_m3, "u_it"
            ),
            "strict_H2_D_gt_heterogeneity": heterogeneity_q(
                two_way_strict_country_m3, "d_loo"
            )
        },
        "strict_M3_complete_case_effective_n_sensitivity": {
            "support": strict_support,
            "pooled_M3": strict_pooled_m3,
            "country_M3": strict_country_m3,
            "H1_U_it_heterogeneity": heterogeneity_q(strict_country_m3, "u_it"),
            "H2_D_gt_heterogeneity": heterogeneity_q(strict_country_m3, "d_loo"),
            "robustness": {
                "unweighted_pooled_M3_same_strict_sample": strict_unweighted_pooled_m3,
                "unweighted_country_M3_same_strict_sample": strict_unweighted_country_m3,
                "unweighted_H1_U_it_heterogeneity": heterogeneity_q(strict_unweighted_country_m3, "u_it"),
                "unweighted_H2_D_gt_heterogeneity": heterogeneity_q(strict_unweighted_country_m3, "d_loo"),
                "temporal_split_weighted_M3": temporal_split,
                "temporal_interaction_weighted_M3": temporal_interaction,
                "temporal_interaction_sensitivity": temporal_interaction_sensitivity,
                "interpretation": "Unweighted models assess dependence on WGT; early/late estimates assess temporal stability. Both are sensitivity analyses and do not replace the weighted full-period primary specification."
            },
            "rule": "Recalculate WGT effective N within exact M3 complete-case country × wave × income-quintile cells; retain cells with effective N >= 100."
        },
        "interpretation_guardrail": (
            "Country-specific weighted fixed-effects estimates precede pooled models. "
            "Pooled time effects are country × wave. Cochran Q tests cross-country "
            "coefficient heterogeneity. Associations are not causal."
        )
    }


def validate_audit_gate(audit: dict) -> None:
    """Refuse estimation unless the aggregate comparability audit passed."""
    if audit.get("status") != "audited":
        raise RuntimeError("Cross-country estimation blocked: comparability audit did not pass.")
    if int(audit.get("duplicate_country_respondent_wave_keys", -1)) != 0:
        raise RuntimeError("Cross-country estimation blocked: duplicate country-respondent-wave keys.")
    for key in ["six_country_cohort", "eleven_country_cohort"]:
        cohort = audit.get(key, {})
        if cohort.get("countries_missing") or cohort.get("countries_with_wave_gaps"):
            raise RuntimeError(f"Cross-country estimation blocked: incomplete coverage in {key}.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="outputs/cross_country_estimation.json")
    parser.add_argument("--audit", default="outputs/cross_country_comparability.json")
    args = parser.parse_args()
    audit_path = ROOT / args.audit
    if not audit_path.exists():
        raise RuntimeError("Cross-country estimation blocked: audit report is missing.")
    validate_audit_gate(json.loads(audit_path.read_text(encoding="utf-8")))
    data, source_audit = load_monthly_data(ROOT / "data" / "raw")
    data = add_country_group_stats(data)
    panel = make_country_panel(data)
    results = {
        "status": "pending",
        "source_files": source_audit,
        "duplicate_country_respondent_wave_keys": 0,
        "privacy": "aggregate model outputs only; no respondent identifiers or row-level records exported",
        "group_measurement_definition": "country × wave × B7040_QUINTILE; WGT-weighted C1120 dispersion; leave-one-out; effective N >= 100",
        "outcome_definition": "C6120 at the next consecutive monthly wave (t+1)",
        "six_country_cohort": estimate_cohort(panel, "six_country", SIX_COUNTRY, 4),
        "eleven_country_cohort": estimate_cohort(panel, "eleven_country", ELEVEN_COUNTRY, 28)
    }
    cohort_statuses = [
        results["six_country_cohort"]["status"],
        results["eleven_country_cohort"]["status"]
    ]
    results["status"] = (
        "estimated" if all(x == "estimated" for x in cohort_statuses)
        else "partially_estimated" if any(x in ("estimated", "partially_estimated") for x in cohort_statuses)
        else "blocked"
    )
    out = ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
