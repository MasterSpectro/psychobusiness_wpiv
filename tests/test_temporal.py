import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.temporal import (
    TemporalLeakageError,
    audit_features_as_of,
    validate_chronological_split,
    validate_feature_as_of,
)


class TemporalTests(unittest.TestCase):
    def test_past_feature_available_at_origin_passes(self):
        validate_feature_as_of({
            "availability_date": "2022-03-01",
            "reference_period_end": "2021-12-31",
        }, "2022-04-01")

    def test_late_publication_fails_even_if_reference_period_is_old(self):
        with self.assertRaises(TemporalLeakageError):
            validate_feature_as_of({
                "availability_date": "2022-05-01",
                "reference_period_end": "2021-12-31",
            }, "2022-04-01")

    def test_future_reference_period_fails(self):
        with self.assertRaises(TemporalLeakageError):
            validate_feature_as_of({
                "availability_date": "2022-03-01",
                "reference_period_end": "2022-06-30",
            }, "2022-04-01")

    def test_missing_availability_fails_closed(self):
        with self.assertRaises(TemporalLeakageError):
            validate_feature_as_of({
                "reference_period_end": "2021-12-31",
            }, "2022-04-01")

    def test_row_audit_reports_rejected_features(self):
        report = audit_features_as_of([
            {"feature_id": "ok", "availability_date": "2022-03-01",
             "reference_period_end": "2021-12-31"},
            {"feature_id": "late", "availability_date": "2022-05-01",
             "reference_period_end": "2021-12-31"},
        ], "2022-04-01")
        self.assertTrue(report["passed"] is False)
        self.assertEqual(report["n_admissible"], 1)
        self.assertEqual(report["rejected"][0]["feature_id"], "late")

    def test_chronological_split_and_embargo(self):
        validate_chronological_split("2022-01-31", "2022-02-03", embargo_days=2)
        with self.assertRaises(TemporalLeakageError):
            validate_chronological_split("2022-01-31", "2022-02-02", embargo_days=2)


if __name__ == "__main__":
    unittest.main()
