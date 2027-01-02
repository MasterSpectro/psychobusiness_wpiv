import tempfile
import unittest
from pathlib import Path

from scripts.ces_sample_quality_audit import audit_csv


class CESSampleQualityAuditTests(unittest.TestCase):
    def make_csv(self, content):
        f = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False)
        f.write(content)
        f.close()
        path = Path(f.name)
        self.addCleanup(path.unlink, missing_ok=True)
        return path

    def test_aggregate_missingness_duplicates_ess_and_panel_retention(self):
        path = self.make_csv(
            "wave,country,id,weight,C1152_1,C1152_2\n"
            "34,France,a,1,1,2\n"
            "34,France,a,1,,2\n"
            "34,France,b,2,3,\n"
            "35,France,a,1,2,2\n"
            "35,France,c,1,4,3\n"
            "34,Germany,z,9,9,9\n"
        )
        result = audit_csv(path, "wave", "country", "France", "id",
                           "weight", ["C1152_1", "C1152_2"])
        self.assertEqual(result["selected_country_rows_with_valid_wave"], 5)
        wave34, wave35 = result["waves"]
        self.assertEqual(wave34["n_rows"], 3)
        self.assertEqual(wave34["duplicate_id_excess_n"], 1)
        self.assertEqual(wave34["measures"]["C1152_1"]["missing_n"], 1)
        self.assertAlmostEqual(wave34["weight_effective_sample_size_kish"], 8 / 3)
        transition = result["panel_transitions"][0]
        self.assertEqual(transition["retained_ids_n"], 1)
        self.assertAlmostEqual(transition["retention_rate_from_previous_wave"], 0.5)
        self.assertFalse(result["origin_certifiable"])
        self.assertFalse(result["estimation_authorized"])

    def test_does_not_bridge_missing_wave_numbers(self):
        path = self.make_csv(
            "wave,country,id,weight,C1152_1\n"
            "34,France,a,1,2\n"
            "36,France,a,1,3\n"
        )
        result = audit_csv(path, "wave", "country", "France", "id",
                           "weight", ["C1152_1"])
        self.assertEqual(result["panel_transitions"], [])

    def test_missing_required_column_fails(self):
        path = self.make_csv("wave,country,id,weight\n34,France,a,1\n")
        with self.assertRaisesRegex(ValueError, "measure:C1152_1"):
            audit_csv(path, "wave", "country", "France", "id",
                      "weight", ["C1152_1"])


if __name__ == "__main__":
    unittest.main()
