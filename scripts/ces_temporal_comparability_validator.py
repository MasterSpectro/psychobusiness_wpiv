#!/usr/bin/env python3
"""Validate the metadata-only CES temporal-comparability register.

This validator deliberately does not infer questionnaire equivalence.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

EVIDENCE = {"documented", "not_documented", "not_applicable", "needs_review"}
DECISIONS = {"comparable", "not_comparable", "provisional", "not_assessed"}
SEVERITIES = {"critical", "high", "moderate", "low", "unknown"}
DATE_ROLES = {"collection", "first_release", "revision", "reference_period", "retrieval", "not_applicable"}


def validate_register(payload: dict) -> list[str]:
    errors: list[str] = []
    if payload.get("schema_version") != "1.0":
        errors.append("schema_version must be the explicit string '1.0'")
    records = payload.get("records")
    if not isinstance(records, list):
        return errors + ["records must be a list"]

    seen: set[str] = set()
    required = (
        "record_id", "dimension", "scope", "evidence_status", "source",
        "source_locator", "evidence_excerpt", "impact_hypothesis",
        "severity", "comparability_decision", "questionnaire_version",
        "date_role",
    )
    for i, record in enumerate(records):
        prefix = f"records[{i}]"
        if not isinstance(record, dict):
            errors.append(f"{prefix} must be an object")
            continue
        for key in required:
            if key not in record:
                errors.append(f"{prefix}.{key} is required")
        rid = record.get("record_id")
        if isinstance(rid, str):
            if rid in seen:
                errors.append(f"{prefix}.record_id duplicates {rid}")
            seen.add(rid)
        status = record.get("evidence_status")
        decision = record.get("comparability_decision")
        severity = record.get("severity")
        date_role = record.get("date_role")
        if status not in EVIDENCE:
            errors.append(f"{prefix}.evidence_status is invalid")
        if decision not in DECISIONS:
            errors.append(f"{prefix}.comparability_decision is invalid")
        if severity not in SEVERITIES:
            errors.append(f"{prefix}.severity is invalid")
        if date_role not in DATE_ROLES:
            errors.append(f"{prefix}.date_role is invalid")

        if decision == "comparable":
            if status != "documented":
                errors.append(f"{prefix}: comparable requires documented evidence")
            for key in ("source", "source_locator", "evidence_excerpt", "questionnaire_version"):
                if not str(record.get(key) or "").strip():
                    errors.append(f"{prefix}: comparable requires non-empty {key}")
            if date_role == "collection" and record.get("event_label") == "first_release":
                errors.append(f"{prefix}: collection date cannot be used as first-release date")

        if record.get("event_label") == "first_release" and date_role != "first_release":
            errors.append(f"{prefix}: first_release event must use date_role=first_release")
        if date_role == "first_release" and record.get("event_label") == "collection":
            errors.append(f"{prefix}: collection event/date cannot certify first release")

        variable_pair = {record.get("variable_from"), record.get("variable_to")}
        if variable_pair == {"C1150", "C1152"}:
            if decision == "comparable" and not str(record.get("bridge_evidence_id") or "").strip():
                errors.append(f"{prefix}: C1150/C1152 equivalence requires a documented bridge_evidence_id")
            if decision == "comparable" and status != "documented":
                errors.append(f"{prefix}: C1150/C1152 bridge must be documented")

        if status in {"not_documented", "needs_review"} and decision == "comparable":
            errors.append(f"{prefix}: missing/uncertain documentation cannot be auto-classified comparable")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.file.read_text(encoding="utf-8"))
    errors = validate_register(payload)
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print(f"CES comparability register valid: {len(payload['records'])} records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
