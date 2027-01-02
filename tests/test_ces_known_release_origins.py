import json
import unittest
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "ces_known_release_origins.json"


def add_months(value: date, months: int) -> date:
    index = value.year * 12 + value.month - 1 + months
    year, month0 = divmod(index, 12)
    return date(year, month0 + 1, 1)


class KnownCesReleaseOriginsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CONFIG.read_text(encoding="utf-8"))

    def test_only_documented_origins_are_included(self):
        waves = [row["wave"] for row in self.data["documented_origins"]]
        self.assertEqual(waves, [34, 35, 36, 46, 47, 48])

    def test_ces_release_precedes_first_full_hicp_release(self):
        for row in self.data["documented_origins"]:
            self.assertLess(
                date.fromisoformat(row["ces_microdata_release"]),
                date.fromisoformat(row["hicp_first_full_release"]),
            )

    def test_information_lead_days_match_release_dates(self):
        for row in self.data["documented_origins"]:
            expected = (
                date.fromisoformat(row["hicp_first_full_release"])
                - date.fromisoformat(row["ces_microdata_release"])
            ).days
            self.assertEqual(row["days_between_predictor_release_and_target_release"], expected)

    def test_target_month_matches_monthly_a0030_reference_month_plus_twelve(self):
        for row in self.data["documented_origins"]:
            survey_month = add_months(date(2020, 4, 1), row["wave"] - 4)
            self.assertEqual(row["survey_month"], survey_month.strftime("%Y-%m"))
            expected = add_months(survey_month, 12).strftime("%Y-%m")
            self.assertEqual(row["target_hicp_month"], expected)

    def test_claimed_eligible_count_matches_rows(self):
        self.assertEqual(
            self.data["interpretation"]["documented_candidate_origins"],
            len(self.data["documented_origins"]),
        )
        self.assertEqual(
            self.data["interpretation"]["strict_temporal_ordering_passes"],
            len(self.data["documented_origins"]),
        )

    def test_file_content_is_not_misrepresented_as_verified(self):
        self.assertFalse(self.data["interpretation"]["microdata_file_content_verified"])
        self.assertFalse(self.data["interpretation"]["C1152_wave_presence_verified"])
        self.assertIn("provisional_candidates", self.data["interpretation"]["status"])

    def test_remaining_waves_are_explicitly_unverified(self):
        self.assertIn("remain unverified", self.data["unverified"])


if __name__ == "__main__":
    unittest.main()
