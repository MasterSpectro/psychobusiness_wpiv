import csv
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from survey_data_audit import audit_survey_csv


class SurveyDataAuditTests(unittest.TestCase):
    def _file(self, rows):
        tmp = tempfile.NamedTemporaryFile(mode="w", newline="", encoding="utf-8", suffix=".csv", delete=False)
        writer = csv.DictWriter(tmp, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        tmp.close()
        self.addCleanup(lambda: Path(tmp.name).unlink(missing_ok=True))
        return tmp.name

    def test_metadata_only_audit_and_target_leakage_guard(self):
        rows = [
            {"id":"RESPONDENT_PRIVATE_001","psu":"p1","stratum":"urban","weight":"1.2","date":"2024-11-14","x":"2","y":"1","component":"1"},
            {"id":"RESPONDENT_PRIVATE_002","psu":"p1","stratum":"urban","weight":"0.8","date":"2024-11-15","x":"3","y":"0","component":"0"},
            {"id":"RESPONDENT_PRIVATE_003","psu":"p2","stratum":"rural","weight":"1.5","date":"2024-11-16","x":"4","y":"2","component":"2"},
        ]
        path = self._file(rows)
        result = audit_survey_csv(
            path, dataset_id="test", target_fields=("y",), predictor_fields=("x",),
            group_field="psu", stratum_field="stratum", weight_field="weight",
            timestamp_field="date", id_field="id", target_component_fields=("component",),
        )
        self.assertEqual(result["n_rows"], 3)
        self.assertEqual(result["n_groups"], 2)
        self.assertEqual(result["complete_case_rows_for_declared_model"], 3)
        self.assertNotIn("RESPONDENT_PRIVATE_001", str(result))
        self.assertNotIn("RESPONDENT_PRIVATE_002", str(result))
        self.assertNotIn("RESPONDENT_PRIVATE_003", str(result))
        with self.assertRaises(ValueError):
            audit_survey_csv(
                path, dataset_id="test", target_fields=("y",),
                predictor_fields=("x", "component"), group_field="psu",
                stratum_field="stratum", weight_field="weight",
                timestamp_field="date", target_component_fields=("component",),
            )

    def test_detects_group_stratum_conflict_and_bad_weight(self):
        rows = [
            {"id":"a1","psu":"p1","stratum":"urban","weight":"1","date":"2024-11-14","x":"2","y":"1"},
            {"id":"a2","psu":"p1","stratum":"rural","weight":"0","date":"2024-11-15","x":"3","y":"0"},
        ]
        path = self._file(rows)
        with self.assertRaises(ValueError):
            audit_survey_csv(
                path, dataset_id="test", target_fields=("y",), predictor_fields=("x",),
                group_field="psu", stratum_field="stratum", weight_field="weight",
                timestamp_field="date",
            )
        rows[1]["stratum"] = "urban"
        path2 = self._file(rows)
        result = audit_survey_csv(
            path2, dataset_id="test", target_fields=("y",), predictor_fields=("x",),
            group_field="psu", stratum_field="stratum", weight_field="weight",
            timestamp_field="date",
        )
        self.assertEqual(result["invalid_or_nonpositive_weights"], 1)
        self.assertEqual(result["complete_case_rows_for_declared_model"], 1)

    def test_requires_documented_date_format_and_required_fields(self):
        rows = [
            {"id":"a1","psu":"p1","stratum":"urban","weight":"1","date":"45234","x":"2","y":"1"}
        ]
        path = self._file(rows)
        result = audit_survey_csv(
            path, dataset_id="test", target_fields=("y",), predictor_fields=("x",),
            group_field="psu", stratum_field="stratum", weight_field="weight",
            timestamp_field="date",
        )
        self.assertEqual(result["invalid_timestamps"], 1)
        self.assertEqual(result["complete_case_rows_for_declared_model"], 0)


if __name__ == "__main__":
    unittest.main()
