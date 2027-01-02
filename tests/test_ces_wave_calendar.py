import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_ces_wave_calendar import build_rows


ROOT = Path(__file__).resolve().parents[1]


class CesWaveCalendarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(
            (ROOT / "config" / "ces_wave_calendar.json").read_text(encoding="utf-8")
        )

    def test_calendar_has_every_wave_31_to_81_once(self):
        rows = build_rows(self.manifest)
        self.assertEqual(len(rows), 51)
        self.assertEqual([row["wave"] for row in rows], list(range(31, 82)))

    def test_documented_fieldwork_dates_are_preserved(self):
        rows = build_rows(self.manifest)
        self.assertEqual(
            (rows[0]["fieldwork_start"], rows[0]["fieldwork_end"]),
            ("2022-07-07", "2022-08-03"),
        )
        self.assertEqual(
            (rows[-1]["fieldwork_start"], rows[-1]["fieldwork_end"]),
            ("2026-08-27", "2026-09-30"),
        )

    def test_target_is_twelve_calendar_months_after_monthly_a0030_reference_month(self):
        rows = build_rows(self.manifest)
        self.assertEqual((rows[0]["survey_month"], rows[0]["target_hicp_month"]), ("2022-07", "2023-07"))
        self.assertEqual((rows[5]["survey_month"], rows[5]["target_hicp_month"]), ("2022-12", "2023-12"))
        self.assertEqual((rows[-1]["survey_month"], rows[-1]["target_hicp_month"]), ("2026-09", "2027-09"))

    def test_current_hicp_extract_covers_41_target_months(self):
        rows = build_rows(self.manifest)
        covered = [row for row in rows if row["target_in_extracted_coverage"] == "true"]
        self.assertEqual(len(covered), 41)
        self.assertEqual(covered[0]["target_hicp_month"], "2023-07")
        self.assertEqual(covered[-1]["target_hicp_month"], "2026-11")

    def test_no_operational_forecast_origin_is_invented(self):
        rows = build_rows(self.manifest)
        self.assertTrue(all(row["forecast_origin_date"] == "UNVERIFIED" for row in rows))
        self.assertTrue(all(row["operational_oos_status"] == "NOT_CERTIFIABLE" for row in rows))

    def test_incomplete_or_nonsequential_calendar_is_rejected(self):
        altered = dict(self.manifest)
        altered["fieldwork_dates"] = self.manifest["fieldwork_dates"][:-1]
        with self.assertRaises(ValueError):
            build_rows(altered)


if __name__ == "__main__":
    unittest.main()
