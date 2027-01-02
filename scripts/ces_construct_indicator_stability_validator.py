#!/usr/bin/env python3
"""Validate CES construct-to-indicator stability metadata without inspecting microdata."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

EVIDENCE = {"documented", "not_documented", "not_applicable", "needs_review"}
OPERATIONAL = {"complete", "incomplete", "not_assessed"}
STABILITY = {"stable", "break_detected", "provisional", "not_assessed"}
INVARIANCE = {"established", "rejected", "not_tested", "not_applicable"}
SCORING = {"defined", "not_defined", "not_applicable"}
VALIDITY = {"supported", "unsupported", "not_tested"}
DIMENSIONS = {
    "construct_definition", "operationalization", "indicator_metadata",
    "response_scale_and_coding", "reference_period_and_routing",
    "missingness_and_imputation", "cross_wave_measurement_invariance",
    "criterion_and_predictive_validity",
}


def validate_register(payload: dict) -> list[str]:
    errors: list[str] = []
    if payload.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    constructs = payload.get("constructs")
    if not isinstance(constructs, list):
        return errors + ["constructs must be a list"]

    checklist = payload.get("audit_dimensions")
    if not isinstance(checklist, list):
        errors.append("audit_dimensions must be a list")
    else:
        seen_dimensions = set()
        for i, item in enumerate(checklist):
            if not isinstance(item, dict):
                errors.append(f"audit_dimensions[{i}] must be an object")
                continue
            name, status = item.get("dimension"), item.get("evidence_status")
            if name not in DIMENSIONS:
                errors.append(f"audit_dimensions[{i}].dimension is invalid")
            if name in seen_dimensions:
                errors.append(f"audit_dimensions[{i}].dimension is duplicated")
            seen_dimensions.add(name)
            if status not in EVIDENCE:
                errors.append(f"audit_dimensions[{i}].evidence_status is invalid")
        missing = DIMENSIONS - seen_dimensions
        if missing:
            errors.append("audit_dimensions missing: " + ", ".join(sorted(missing)))

    seen_ids = set()
    for i, item in enumerate(constructs):
        p = f"constructs[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{p} must be an object")
            continue
        required = (
            "construct_id", "construct_name", "definition", "theoretical_role",
            "evidence_status", "operationalization_status", "temporal_stability",
            "measurement_invariance", "invariance_method", "invariance_evidence_id",
            "composite_scoring", "scoring_rule", "criterion_predictive_validity",
            "validity_evidence_id", "vintage_authenticated", "forecast_eligible",
            "indicators",
        )
        for key in required:
            if key not in item:
                errors.append(f"{p}.{key} is required")
        cid = item.get("construct_id")
        if isinstance(cid, str):
            if cid in seen_ids:
                errors.append(f"{p}.construct_id duplicates {cid}")
            seen_ids.add(cid)

        for key, allowed in (
            ("evidence_status", EVIDENCE),
            ("operationalization_status", OPERATIONAL),
            ("temporal_stability", STABILITY),
            ("measurement_invariance", INVARIANCE),
            ("composite_scoring", SCORING),
            ("criterion_predictive_validity", VALIDITY),
        ):
            if item.get(key) not in allowed:
                errors.append(f"{p}.{key} is invalid")

        indicators = item.get("indicators")
        if not isinstance(indicators, list):
            errors.append(f"{p}.indicators must be a list")
            indicators = []
        for j, indicator in enumerate(indicators):
            ip = f"{p}.indicators[{j}]"
            if not isinstance(indicator, dict):
                errors.append(f"{ip} must be an object")
                continue
            if indicator.get("variable_name") and indicator.get("verified_against_vintage_metadata") is not True:
                errors.append(f"{ip}: exact variable names may only be entered after vintage metadata verification")
            if indicator.get("verified_against_vintage_metadata") is True:
                for key in ("source", "source_locator", "vintage_id"):
                    if not str(indicator.get(key) or "").strip():
                        errors.append(f"{ip}: verified indicator requires {key}")

        if item.get("measurement_invariance") == "established":
            if not str(item.get("invariance_method") or "").strip() or not str(item.get("invariance_evidence_id") or "").strip():
                errors.append(f"{p}: established measurement invariance requires method and evidence id")
        if item.get("composite_scoring") == "defined" and not str(item.get("scoring_rule") or "").strip():
            errors.append(f"{p}: defined composite scoring requires scoring_rule")
        if item.get("criterion_predictive_validity") == "supported" and not str(item.get("validity_evidence_id") or "").strip():
            errors.append(f"{p}: supported validity requires validity_evidence_id")

        if item.get("forecast_eligible") is True:
            if item.get("vintage_authenticated") is not True:
                errors.append(f"{p}: forecast eligibility requires authenticated vintage")
            if item.get("evidence_status") != "documented":
                errors.append(f"{p}: forecast eligibility requires documented construct evidence")
            if item.get("operationalization_status") != "complete":
                errors.append(f"{p}: forecast eligibility requires complete operationalization")
            if item.get("temporal_stability") != "stable":
                errors.append(f"{p}: forecast eligibility requires stable temporal measurement")
            if item.get("measurement_invariance") not in {"established", "not_applicable"}:
                errors.append(f"{p}: forecast eligibility requires established or justified non-applicable invariance")
            if item.get("criterion_predictive_validity") != "supported":
                errors.append(f"{p}: forecast eligibility requires supported criterion/predictive validity")
            if not indicators:
                errors.append(f"{p}: forecast eligibility requires at least one verified indicator")
            elif any(not isinstance(ind, dict) or ind.get("verified_against_vintage_metadata") is not True for ind in indicators):
                errors.append(f"{p}: all forecast indicators must be verified against authenticated vintage metadata")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.file.read_text(encoding="utf-8"))
    errors = validate_register(payload)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"CES construct/indicator stability register valid: {len(payload['constructs'])} constructs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
