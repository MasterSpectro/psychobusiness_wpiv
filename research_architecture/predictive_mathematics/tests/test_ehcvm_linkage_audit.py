import csv
import json
from pathlib import Path

import pytest

from research_architecture.predictive_mathematics.ehcvm_linkage_audit import audit_ehcvm_linkage


def _write(path, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def test_ehcvm_linkage_audit_counts_exact_matches_and_ambiguity(tmp_path):
    old = tmp_path / "old.csv"
    new = tmp_path / "new.csv"
    _write(old, [
        {"grappe": "10", "menage": "1"},
        {"grappe": "10", "menage": "2"},
        {"grappe": "11", "menage": "3"},
        {"grappe": "11", "menage": "3"},
    ])
    _write(new, [
        {"PanelHH": "1", "s00q07d": "1", "s00q07e": "1", "s00q07f1": "10", "s00q07f2": "1"},
        {"PanelHH": "1", "s00q07d": "1", "s00q07e": "2", "s00q07f1": "11", "s00q07f2": "3"},
        {"PanelHH": "0", "s00q07d": "2", "s00q07e": "", "s00q07f1": "", "s00q07f2": ""},
        {"PanelHH": "1", "s00q07d": "1", "s00q07e": "1", "s00q07f1": "99", "s00q07f2": "9"},
    ])

    report = audit_ehcvm_linkage(old, new)
    counts = report["counts"]
    assert counts["old_rows"] == 4
    assert counts["new_rows"] == 4
    assert counts["old_unique_keys"] == 2
    assert counts["old_duplicate_keys"] == 1
    assert counts["new_rows_with_unique_exact_old_key_match"] == 1
    assert counts["new_rows_with_ambiguous_old_key_match"] == 1
    assert counts["new_rows_without_old_key_match"] == 1
    assert counts["recalled_old_key_missing"] == 1
    assert counts["same_dwelling_raw_codes"] == {"1": 2, "2": 1, "MISSING": 1}
    assert report["status"] == "aggregate_linkage_audit_only"


def test_ehcvm_linkage_audit_preserves_identifier_format(tmp_path):
    old = tmp_path / "old.csv"
    new = tmp_path / "new.csv"
    _write(old, [{"grappe": "10", "menage": "2"}])
    _write(new, [{
        "PanelHH": "1", "s00q07d": "1", "s00q07e": "1",
        "s00q07f1": "10.0", "s00q07f2": "2.0",
    }])
    report = audit_ehcvm_linkage(old, new)
    assert report["counts"]["new_rows_with_unique_exact_old_key_match"] == 0
    assert report["counts"]["new_rows_without_old_key_match"] == 1


def test_ehcvm_linkage_audit_fails_closed_on_missing_fields(tmp_path):
    old = tmp_path / "old.csv"
    new = tmp_path / "new.csv"
    _write(old, [{"grappe": "10"}])
    _write(new, [{
        "PanelHH": "1", "s00q07d": "1", "s00q07e": "1",
        "s00q07f1": "10", "s00q07f2": "2",
    }])
    with pytest.raises(ValueError, match="missing columns"):
        audit_ehcvm_linkage(old, new)


def test_report_contains_no_household_identifiers_or_rows(tmp_path):
    old = tmp_path / "old.csv"
    new = tmp_path / "new.csv"
    _write(old, [{"grappe": "SECRET_CLUSTER", "menage": "SECRET_HH"}])
    _write(new, [{
        "PanelHH": "1", "s00q07d": "1", "s00q07e": "1",
        "s00q07f1": "SECRET_CLUSTER", "s00q07f2": "SECRET_HH",
    }])
    serialized = json.dumps(audit_ehcvm_linkage(old, new))
    assert "SECRET_CLUSTER" not in serialized
    assert "SECRET_HH" not in serialized
