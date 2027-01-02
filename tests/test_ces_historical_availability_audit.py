import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = ROOT / "config" / "ces_historical_availability_audit.json"
CSV_PATH = ROOT / "outputs" / "ces_historical_availability_audit.csv"


class CESHistoricalAvailabilityAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        with CSV_PATH.open(encoding="utf-8", newline="") as stream:
            cls.csv_rows = list(csv.DictReader(stream))

    def test_register_covers_monthly_waves_31_to_81_once(self):
        waves = [row["wave"] for row in self.data["rows"]]
        self.assertEqual(waves, list(range(31, 82)))
        self.assertEqual(len(self.csv_rows), 51)

    def test_only_six_documented_release_date_candidates_are_marked(self):
        known = [row for row in self.data["rows"] if row["first_publication_date"]]
        self.assertEqual([row["wave"] for row in known], [34, 35, 36, 46, 47, 48])

    def test_no_candidate_is_misrepresented_as_content_verified(self):
        for row in self.data["rows"]:
            self.assertEqual(row["wave_presence_in_historical_vintage"], "not_verified")
            self.assertEqual(row["C1152_1_10_presence"], "not_verified")
            self.assertFalse(row["estimation_allowed"])
        self.assertEqual(self.data["counts"]["fully_certified_origins"], 0)

    def test_missing_release_dates_are_not_inferred(self):
        unknown = [row for row in self.data["rows"] if not row["first_publication_date"]]
        self.assertEqual(len(unknown), 45)
        self.assertTrue(all(row["candidate_status"] == "not_certifiable_release_date_unknown" for row in unknown))

    def test_json_and_csv_wave_keys_match(self):
        self.assertEqual(
            [str(row["wave"]) for row in self.data["rows"]],
            [row["wave"] for row in self.csv_rows],
        )

    def test_register_keeps_estimation_blocked(self):
        self.assertEqual(self.data["status"], "empirical_execution_blocked")
        self.assertEqual(self.data["counts"]["estimation_permitted_origins"], 0)


if __name__ == "__main__":
    unittest.main()
