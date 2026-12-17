import unittest
from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from temporal_admissibility import add_months, audit_forecast_case


def feature(**overrides):
    item = {
        "feature_id": "consumer_confidence",
        "source_id": "official_survey",
        "source_version": "release-2",
        "reference_period_end": "2024-10-31",
        "availability_date": "2024-12-15",
        "date_quality": "exact",
    }
    item.update(overrides)
    return item


class TemporalAdmissibilityTests(unittest.TestCase):
    def audit(self, features=None, **overrides):
        args = {
            "origin_date": "2025-01-01",
            "horizon_months": 12,
            "features": [feature()] if features is None else features,
            "target_period_start": "2025-12-01",
            "target_period_end": "2026-01-01",
        }
        args.update(overrides)
        return audit_forecast_case(**args)

    def test_valid_past_only_feature_passes(self):
        result = self.audit()
        self.assertEqual(result["status"], "admissible")
        self.assertEqual(result["feature_checks"][0]["status"], "admissible")

    def test_future_publication_is_rejected(self):
        result = self.audit([feature(availability_date="2025-01-02")])
        self.assertIn(
            "consumer_confidence:feature_not_yet_available_at_forecast_origin",
            result["errors"],
        )

    def test_future_reference_period_is_rejected(self):
        result = self.audit([feature(reference_period_end="2025-01-02")])
        self.assertIn(
            "consumer_confidence:reference_period_ends_after_forecast_origin",
            result["errors"],
        )

    def test_future_vintage_is_rejected(self):
        result = self.audit([feature(vintage_date="2025-02-01")])
        self.assertIn(
            "consumer_confidence:data_vintage_postdates_forecast_origin",
            result["errors"],
        )

    def test_unknown_or_inferred_date_quality_fails_closed(self):
        for quality in ("unknown", "inferred", ""):
            with self.subTest(quality=quality):
                result = self.audit([feature(date_quality=quality)])
                self.assertEqual(result["status"], "rejected")

    def test_missing_availability_metadata_fails_closed(self):
        item = feature()
        del item["availability_date"]
        result = self.audit([item])
        self.assertEqual(result["status"], "rejected")
        self.assertIn("availability_date", result["errors"][0])

    def test_target_must_start_after_origin(self):
        result = self.audit(
            target_period_start="2025-01-01",
            target_period_end="2025-02-01",
        )
        self.assertIn("target_period_must_start_strictly_after_origin", result["errors"])

    def test_target_must_fit_inside_declared_horizon(self):
        result = self.audit(
            target_period_start="2026-01-01",
            target_period_end="2026-01-02",
        )
        self.assertIn("target_period_exceeds_declared_horizon", result["errors"])

    def test_target_cannot_be_reused_as_predictor(self):
        result = self.audit(
            [feature(feature_id="future_income")],
            target_feature_id="future_income",
        )
        self.assertIn(
            "future_income:target_feature_cannot_be_a_predictor",
            result["errors"],
        )

    def test_duplicate_feature_ids_are_rejected(self):
        result = self.audit([feature(), feature()])
        self.assertIn("consumer_confidence:duplicate_feature_id", result["errors"])

    def test_interval_date_requires_conservative_upper_bound(self):
        result = self.audit([feature(
            date_quality="source_reported_interval",
            reference_period_end="2024-12-31",
        )])
        self.assertEqual(result["status"], "admissible")

    def test_malformed_dates_fail_closed(self):
        result = self.audit([feature(availability_date="01/02/2025")])
        self.assertIn(
            "consumer_confidence:availability_date_invalid_or_unknown",
            result["errors"],
        )

    def test_calendar_month_arithmetic_clips_month_end(self):
        self.assertEqual(add_months("2024-02-29", 12), date(2025, 2, 28))
        self.assertEqual(add_months("2025-01-31", 1), date(2025, 2, 28))

    def test_invalid_horizons_are_rejected(self):
        for value in (0, -1, True, 1.5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.audit(horizon_months=value)


if __name__ == "__main__":
    unittest.main()
