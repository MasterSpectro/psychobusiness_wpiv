#!/usr/bin/env python3
"""Run exact pooled leave-France-out and French endpoint-exclusion sensitivities.

Reads the repository's official CES CSV files and writes aggregate model results
only. No respondent identifiers or row-level records are exported.

Run from the repository root:
    python scripts/run_pending_reviewer_sensitivities.py
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import run_wpiv
from scripts import run_cross_country as cross
from scripts import audit_cross_country as cross_audit


ECB_MONTHLY_URL = "https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_{year}_monthly.en.csv"


def ensure_early_monthly_files(raw: Path) -> list[dict]:
    """Fetch the two official monthly source files downloaded by the CI pipeline."""
    raw.mkdir(parents=True, exist_ok=True)
    records = []
    for year in (2020, 2021):
        path = raw / f"ecb.CES_data_{year}_monthly.en.csv"
        if path.exists() and path.stat().st_size > 0:
            records.append({"year": year, "status": "already_present", "bytes": path.stat().st_size})
            continue
        url = ECB_MONTHLY_URL.format(year=year)
        request = urllib.request.Request(
            url, headers={"User-Agent": "Psychobusiness-WPIV-reproducible-audit/1.0"}
        )
        with urllib.request.urlopen(request, timeout=300) as response:
            payload = response.read()
        if not payload:
            raise RuntimeError(f"ECB returned an empty monthly file for {year}.")
        path.write_bytes(payload)
        records.append({
            "year": year, "status": "downloaded", "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(), "url": url,
        })
    return records


def run_leave_france_out(raw: Path) -> dict:
    audit_path = ROOT / "outputs" / "cross_country_comparability.json"
    # Always refresh the comparability audit against the exact local source files;
    # do not trust a stale aggregate report from a different data release.
    cross_audit.main()
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    cross.validate_audit_gate(audit)
    data, source_audit = cross.load_monthly_data(raw)
    data = cross.add_country_group_stats(data)
    panel = cross.make_country_panel(data)
    cohorts = {}
    for name, countries, min_wave in [
        ("six_country_excluding_france", cross.SIX_COUNTRY - {"FR"}, 4),
        ("eleven_country_excluding_france", cross.ELEVEN_COUNTRY - {"FR"}, 28),
    ]:
        result = cross.estimate_cohort(panel, name, countries, min_wave)
        pooled = result.get("pooled_country_wave_FE", {})
        cohorts[name] = {
            "status": result.get("status"),
            "countries": result.get("countries"),
            "first_wave": result.get("first_wave"),
            "last_wave": result.get("last_wave"),
            "individual_complete_case_rows": result.get("individual_complete_case_rows"),
            "group_complete_case_rows": result.get("group_complete_case_rows"),
            "pooled_country_wave_FE_H1_M2": pooled.get("H1_M2_individual_sample", {}),
            "pooled_country_wave_FE_H2_M3": pooled.get("M0_M3_group_sample", {}).get("M3", {}),
            "interpretation": (
                "Exact pooled country-wave fixed-effects re-estimation on the same "
                "cohort definition, excluding France; not a meta-analysis."
            ),
        }
    return {
        "status": "estimated" if all(v["status"] == "estimated" for v in cohorts.values())
                  else "partially_estimated",
        "analysis": "A1.1_exact_pooled_leave_france_out",
        "source_files": source_audit,
        "cohorts": cohorts,
        "privacy": "Aggregate model results only; no respondent identifiers or row-level records exported.",
    }


def run_endpoint_exclusion(raw: Path) -> dict:
    raw_data, audits = run_wpiv.load_data(raw)
    features = run_wpiv.construct_features(raw_data)
    baseline_features = features.copy()
    endpoint_features = features.copy()
    endpoint_mask = endpoint_features.c1120.isin([-100.0, 100.0])
    excluded_rows = int(endpoint_mask.sum())
    # Exclude endpoints from both individual C1120 models and the construction
    # of wave × income-quintile group means/dispersion, while retaining panel rows
    # so consecutive-wave outcome linkage is not broken by dropping records.
    endpoint_features.loc[endpoint_mask, "c1120"] = float("nan")

    results = {}
    for label, frame in [
        ("baseline", baseline_features),
        ("exclude_minus100_plus100", endpoint_features),
    ]:
        frame, _ = run_wpiv.add_group_stats(frame)
        panel = run_wpiv.make_panel(frame)
        with tempfile.TemporaryDirectory(prefix="wpiv_endpoint_audit_") as tmp:
            _, model_results = run_wpiv.fit_models(panel, Path(tmp), weighting=True)
        results[label] = {
            "H1_M2": model_results["individual_sample"]["M2"],
            "H2_M3": model_results["group_sample"].get("M3", {}),
            "panel_rows": int(len(panel)),
            "panel_respondents": int(panel.a0010.nunique()),
            "panel_waves": int(panel.wave.nunique()),
        }

    baseline_h1 = results["baseline"]["H1_M2"]
    beta = baseline_h1.get("params", {}).get("u_it")
    nobs = baseline_h1.get("nobs")
    results["reproduction_check"] = {
        "expected_primary_H1_n": 140352,
        "observed_baseline_H1_n": nobs,
        "matches_frozen_reference_n": nobs == 140352,
        "expected_primary_H1_beta": -0.25490882511320007,
        "observed_baseline_H1_beta": beta,
        "beta_matches_frozen_reference_within_1e-8": (
            beta is not None and abs(beta - (-0.25490882511320007)) < 1e-8
        ),
    }
    return {
        "status": "estimated",
        "analysis": "A1.2_French_endpoint_exclusion",
        "source_files": audits,
        "endpoint_definition": (
            "C1120 exactly -100 or +100; set to missing before group-statistic "
            "construction, so endpoints do not enter C1120 regressions or group dispersion."
        ),
        "endpoint_rows_in_feature_data": excluded_rows,
        "results": results,
        "interpretation": (
            "Sensitivity analysis, not a replacement for the frozen primary specification. "
            "Compare estimates and complete-case sample sizes; exclusion can change both."
        ),
        "privacy": "Aggregate model results only; no respondent identifiers or row-level records exported.",
    }


def main() -> None:
    raw = ROOT / "data" / "raw"
    early_file_downloads = ensure_early_monthly_files(raw)
    report = {
        "method_version": "1.1",
        "early_monthly_source_files": early_file_downloads,
        "status": "running",
        "analyses": {},
        "guardrails": [
            "No GitHub Actions workflow is triggered by this script.",
            "Only aggregate diagnostics and model estimates are written.",
            "Country-wave fixed effects and frozen cohort definitions are preserved for A1.1.",
            "A1.2 excludes C1120 endpoints from both individual regressions and group-statistic construction.",
            "No causal interpretation is made.",
        ],
    }
    report["analyses"]["A1.1"] = run_leave_france_out(raw)
    report["analyses"]["A1.2"] = run_endpoint_exclusion(raw)
    statuses = [x.get("status") for x in report["analyses"].values()]
    report["status"] = "completed" if all(x == "estimated" for x in statuses) else "partially_completed"
    out = ROOT / "outputs" / "pending_reviewer_sensitivities.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "output": str(out.relative_to(ROOT)),
        "analyses": {k: v.get("status") for k, v in report["analyses"].items()},
    }, indent=2))


if __name__ == "__main__":
    main()
