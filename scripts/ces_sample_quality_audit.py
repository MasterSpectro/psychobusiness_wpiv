#!/usr/bin/env python3
"""Aggregate-only quality audit for a local CES microdata CSV.

No row-level records or respondent identifiers are written to the report.
This is a diagnostic tool, not a survey-design estimator or origin certifier.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.strip().lower())


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def number(value: str):
    try:
        x = float(str(value).strip().replace(",", "."))
        return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def audit_csv(path: Path, wave_col: str, country_col: str, country: str,
              respondent_col: str, weight_col: str, measure_cols: list[str]) -> dict:
    if not path.is_file():
        raise FileNotFoundError(path)

    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        sample = stream.read(8192)
        stream.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(stream, dialect=dialect)
        headers = reader.fieldnames or []
        header_map = {norm(h): h for h in headers}
        requested = {
            "wave": wave_col, "country": country_col,
            "respondent_id": respondent_col, "weight": weight_col,
            **{f"measure:{c}": c for c in measure_cols},
        }
        resolved = {k: header_map.get(norm(v)) for k, v in requested.items()}
        missing = [f"{k} ({v})" for k, v in requested.items() if resolved[k] is None]
        if missing:
            raise ValueError("Required columns missing: " + ", ".join(missing))

        # Keep identifiers only in memory for within-wave duplicate and panel-transition counts.
        groups = defaultdict(lambda: {
            "rows": 0, "ids": [], "weights": [], "measure_nonempty": Counter(),
            "measure_numeric": Counter(), "measure_numeric_sum": Counter(),
            "measure_numeric_n": Counter(), "measure_categories": defaultdict(Counter),
        })
        total = 0
        selected = 0
        for row in reader:
            total += 1
            if str(row.get(resolved["country"], "")).strip().casefold() != country.casefold():
                continue
            raw_wave = str(row.get(resolved["wave"], "")).strip()
            wave_num = number(raw_wave)
            if wave_num is None or not wave_num.is_integer():
                continue
            wave = int(wave_num)
            g = groups[wave]
            selected += 1
            g["rows"] += 1
            rid = str(row.get(resolved["respondent_id"], "")).strip()
            if rid:
                g["ids"].append(rid)
            w = number(row.get(resolved["weight"], ""))
            if w is not None:
                g["weights"].append(w)
            for col in measure_cols:
                value = str(row.get(resolved[f"measure:{col}"], "")).strip()
                if value:
                    g["measure_nonempty"][col] += 1
                    # Category frequencies are descriptive only; no semantic recoding is applied.
                    g["measure_categories"][col][value] += 1
                    x = number(value)
                    if x is not None:
                        g["measure_numeric"][col] += 1
                        g["measure_numeric_sum"][col] += x
                        g["measure_numeric_n"][col] += 1

    report_waves = []
    ids_by_wave = {}
    for wave in sorted(groups):
        g = groups[wave]
        ids = g["ids"]
        counts = Counter(ids)
        unique_ids = set(ids)
        duplicate_excess = sum(n - 1 for n in counts.values() if n > 1)
        weights = g["weights"]
        positive = [w for w in weights if w > 0]
        sum_w = sum(positive)
        sum_w2 = sum(w * w for w in positive)
        ess = (sum_w * sum_w / sum_w2) if sum_w2 else None
        measure_report = {}
        for col in measure_cols:
            nonempty = g["measure_nonempty"][col]
            numeric_n = g["measure_numeric_n"][col]
            measure_report[col] = {
                "nonempty_n": nonempty,
                "missing_n": g["rows"] - nonempty,
                "missing_rate": (g["rows"] - nonempty) / g["rows"] if g["rows"] else None,
                "numeric_n": numeric_n,
                "numeric_mean_unweighted": (
                    g["measure_numeric_sum"][col] / numeric_n if numeric_n else None
                ),
                "distinct_observed_values": len(g["measure_categories"][col]),
            }
        ids_by_wave[wave] = unique_ids
        report_waves.append({
            "wave": wave,
            "n_rows": g["rows"],
            "respondent_id_nonempty_n": len(ids),
            "respondent_id_missing_n": g["rows"] - len(ids),
            "respondent_id_unique_n": len(unique_ids),
            "duplicate_id_excess_n": duplicate_excess,
            "weight_nonempty_n": len(weights),
            "weight_missing_or_non_numeric_n": g["rows"] - len(weights),
            "weight_zero_n": sum(w == 0 for w in weights),
            "weight_negative_n": sum(w < 0 for w in weights),
            "weight_positive_n": len(positive),
            "weight_effective_sample_size_kish": ess,
            "weight_ess_fraction_of_positive_n": ess / len(positive) if positive else None,
            "measures": measure_report,
        })

    transitions = []
    ordered = sorted(ids_by_wave)
    for previous, current in zip(ordered, ordered[1:]):
        if current != previous + 1:
            continue
        prev_ids, curr_ids = ids_by_wave[previous], ids_by_wave[current]
        retained = prev_ids & curr_ids
        transitions.append({
            "from_wave": previous,
            "to_wave": current,
            "previous_unique_ids_n": len(prev_ids),
            "current_unique_ids_n": len(curr_ids),
            "retained_ids_n": len(retained),
            "not_observed_in_next_wave_n": len(prev_ids - curr_ids),
            "new_or_returning_ids_n": len(curr_ids - prev_ids),
            "retention_rate_from_previous_wave": len(retained) / len(prev_ids) if prev_ids else None,
            "note": "Panel transition is descriptive; gaps in observed waves are not bridged or treated as adjacent months.",
        })

    return {
        "audit_type": "aggregate_sample_quality_diagnostics",
        "file_name": path.name,
        "sha256": sha256_file(path),
        "country_filter": country,
        "total_file_rows": total,
        "selected_country_rows_with_valid_wave": selected,
        "waves": report_waves,
        "panel_transitions": transitions,
        "limitations": [
            "No survey strata, PSU, replicate weights, or design-based variance estimates are inferred.",
            "Kish effective sample size is a weight-dispersion diagnostic, not a replacement for the official survey design.",
            "Panel retention is based on the supplied respondent identifier and observed consecutive wave numbers only.",
            "Measure values are not recoded or interpreted; confirm official labels, units, and skip patterns first.",
            "This report contains aggregate counts only and does not certify first-publication availability or forecast-origin eligibility.",
        ],
        "origin_certifiable": False,
        "estimation_authorized": False,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--file", required=True, type=Path)
    p.add_argument("--wave-column", required=True)
    p.add_argument("--country-column", required=True)
    p.add_argument("--country", default="France")
    p.add_argument("--respondent-id-column", required=True)
    p.add_argument("--weight-column", required=True)
    p.add_argument("--measure-columns", nargs="+", required=True,
                   help="Exact CES variable names; can include multiple C1152 item columns.")
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    result = audit_csv(a.file, a.wave_column, a.country_column, a.country,
                       a.respondent_id_column, a.weight_column, a.measure_columns)
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if a.output:
        a.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
