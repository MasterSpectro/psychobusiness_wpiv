"""Validate the non-sensitive CES/HICP provenance manifest."""
from __future__ import annotations

import json
from pathlib import Path
import sys


DEFAULT_PATH = Path(__file__).resolve().parents[1] / "config" / "ces_hicp_data_manifest.json"


def validate_manifest(path: Path = DEFAULT_PATH) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot read valid JSON manifest: {exc}"]

    if data.get("schema_version") != 1:
        errors.append("schema_version must equal 1")
    if data.get("status") != "empirical_execution_blocked":
        errors.append("status must remain empirical_execution_blocked until blockers are cleared")

    ces = data.get("ces", {})
    policy = ces.get("repository_policy", {})
    if policy.get("individual_microdata_in_public_git") is not False:
        errors.append("CES individual microdata must not be stored in public Git")
    if policy.get("commercial_use_allowed") is not False:
        errors.append("CES microdata commercial use must remain disallowed")
    if ces.get("real_time_reconstruction_possible") is not False:
        errors.append("CES real-time reconstruction must not be claimed without vintage evidence")
    if ces.get("weight_type") != "cross_sectional_by_wave":
        errors.append("CES weights must be identified as cross-sectional by wave")

    hicp = data.get("hicp", {})
    if hicp.get("dataset_code") != "prc_hicp_minr":
        errors.append("HICP target must use current Eurostat dataset prc_hicp_minr")
    expected_filters = {"freq": "M", "unit": "RCH_A", "coicop18": "TOTAL", "geo": "FR"}
    if hicp.get("filters") != expected_filters:
        errors.append(f"HICP filters must equal {expected_filters}")
    if hicp.get("flags_must_be_preserved") is not True:
        errors.append("HICP observation flags must be preserved")
    legacy = hicp.get("legacy_repository_extract", {})
    if legacy.get("status") != "legacy_only_not_active_target":
        errors.append("Legacy ECB ICP CSV must not be treated as the active HICP target")
    extraction_status = hicp.get("extraction_status")
    if extraction_status not in {"pending", "completed_artifact_only"}:
        errors.append("HICP extraction status must be pending or completed_artifact_only")
    if extraction_status == "completed_artifact_only":
        extraction = hicp.get("extraction", {})
        if not extraction.get("artifact_id") or not extraction.get("csv_sha256"):
            errors.append("Completed HICP artifact must include its artifact ID and CSV SHA-256")
        if extraction.get("returned_rows", 0) <= 0:
            errors.append("Completed HICP artifact must report returned rows")

    if not data.get("blocking_configuration_differences"):
        errors.append("Known configuration differences must remain visible as blockers")
    return errors


def main() -> int:
    errors = validate_manifest()
    if errors:
        print("CES/HICP manifest validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("CES/HICP provenance manifest valid; empirical execution remains blocked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
