import unittest

from scripts.build_ces_hicp_first_release_targets import build_targets


class UnifiedHicpTargetTests(unittest.TestCase):
    def test_builds_40_month_target_series_with_classification_provenance(self):
        legacy = {"2023-07": 5.7, "2023-08": 5.7, "2024-01": 3.4, "2024-02": 3.2}
        current = {"2024-01": 3.4, "2024-02": 3.2}
        # Complete 40-month coverage with simple deterministic fixture values.
        from datetime import date
        year, month = 2023, 7
        for _ in range(41):
            period = f"{year:04d}-{month:02d}"
            if period < "2024-01":
                legacy.setdefault(period, 4.0)
            else:
                current.setdefault(period, 2.0)
            month += 1
            if month == 13:
                year += 1
                month = 1
        rows = build_targets(legacy, current)
        self.assertEqual(len(rows), 41)
        self.assertEqual(rows[0]["TIME_PERIOD"], "2023-08")
        self.assertEqual(rows[-1]["TIME_PERIOD"], "2026-11")
        self.assertEqual(rows[0]["SOURCE_CLASSIFICATION"], "ECOICOP1")
        self.assertEqual(rows[6]["SOURCE_CLASSIFICATION"], "ECOICOP2")

    def test_mismatch_in_overlap_fails_closed(self):
        with self.assertRaises(ValueError):
            build_targets({"2024-01": 3.4}, {"2024-01": 3.5})

    def test_incomplete_coverage_fails_closed(self):
        with self.assertRaises(ValueError):
            build_targets({"2023-08": 5.7}, {"2024-01": 3.4})


if __name__ == "__main__":
    unittest.main()
