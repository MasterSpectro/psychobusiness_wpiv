import csv
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from wpiv.ingest import IngestionError, ingest_ces_csv, load_ingestion_config


class CesIngestionTests(unittest.TestCase):
    def setUp(self):
        self.mapping = {
            "approved": True,
            "instrument_id": "C1152",
            "respondent_id": "RID",
            "country": "COUNTRY",
            "wave": "WAVE",
            "weight": "WGT",
            "probability_columns": [f"C1152_{i}" for i in range(1, 11)],
        }

    def write_csv(self, rows):
        handle = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8-sig", newline="", suffix=".csv", delete=False
        )
        self.addCleanup(pathlib.Path(handle.name).unlink, missing_ok=True)
        fields = ["RID", "COUNTRY", "WAVE", "WGT"] + self.mapping["probability_columns"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        return handle.name

    def row(self, **updates):
        result = {
            "RID": "r1", "COUNTRY": "FR", "WAVE": "31", "WGT": "1.5",
            **{f"C1152_{i}": ("100" if i == 1 else "0") for i in range(1, 11)},
        }
        result.update(updates)
        return result

    def ingest(self, path, **kwargs):
        return ingest_ces_csv(
            path, mapping=self.mapping, instrument_id="C1152",
            country_value="FR", source_id="ECB_CES",
            source_version="2026-12-17", minimum_wave=31, **kwargs
        )

    def test_ingests_valid_rows_and_rejects_undocumented_negative_value(self):
        path = self.write_csv([self.row(), self.row(RID="r2", C1152_1="-1")])
        result = self.ingest(path)
        self.assertEqual(len(result["rows"]), 1)
        self.assertEqual(result["rows"][0]["p1"], 100.0)
        self.assertEqual(result["audit"]["instrument_id"], "C1152")
        self.assertEqual(result["audit"]["n_input_rows"], 2)
        self.assertEqual(result["audit"]["n_excluded_rows"], 1)
        self.assertEqual(result["audit"]["exclusions"]["probability_outside_0_100"], 1)
        self.assertEqual(result["audit"]["declared_special_values"], [])
        self.assertEqual(len(result["audit"]["source_sha256"]), 64)
        self.assertFalse(result["audit"]["empirical_estimation_performed"])

    def test_blank_probability_is_missing_not_zero(self):
        path = self.write_csv([self.row(RID="r2", C1152_1="")])
        result = self.ingest(path)
        self.assertEqual(len(result["rows"]), 0)
        self.assertEqual(result["audit"]["exclusions"]["probability:non_numeric"], 1)

    def test_repository_json_config_is_loadable_and_explicit(self):
        config_path = pathlib.Path(__file__).resolve().parents[1] / "config" / "ces_ingestion.json"
        config = load_ingestion_config(config_path)
        self.assertTrue(config["mapping"]["approved"])
        self.assertEqual(config["mapping"]["instrument_id"], "C1152")
        self.assertEqual(config["mapping"]["probability_columns"][0], "c1152_1")
        self.assertEqual(config["mapping"]["probability_columns"][-1], "c1152_10")
        self.assertEqual(config["study"]["country_value"], "FR")
        self.assertEqual(config["study"]["special_values"], [])
        self.assertIn("version 9", config["provenance"]["source_metadata_version"])

    def test_unapproved_mapping_fails_closed(self):
        path = self.write_csv([self.row()])
        self.mapping["approved"] = False
        with self.assertRaises(IngestionError):
            self.ingest(path)

    def test_cross_instrument_mapping_fails_closed(self):
        path = self.write_csv([self.row()])
        self.mapping["instrument_id"] = "C1150"
        with self.assertRaises(IngestionError):
            self.ingest(path)

    def test_missing_mapped_column_fails_closed(self):
        path = self.write_csv([self.row()])
        self.mapping["weight"] = "UNKNOWN_WEIGHT"
        with self.assertRaises(IngestionError):
            self.ingest(path)

    def test_invalid_duplicate_does_not_block_later_valid_record(self):
        path = self.write_csv([
            self.row(C1152_1="20"),
            self.row(C1152_1="100"),
        ])
        result = self.ingest(path)
        self.assertEqual(len(result["rows"]), 1)
        self.assertEqual(result["audit"]["exclusions"]["probability_sum_not_100"], 1)

    def test_valid_duplicate_is_excluded(self):
        path = self.write_csv([self.row(), self.row()])
        result = self.ingest(path)
        self.assertEqual(len(result["rows"]), 1)
        self.assertEqual(result["audit"]["exclusions"]["duplicate_respondent_wave"], 1)

    def test_checksum_mismatch_fails_closed(self):
        path = self.write_csv([self.row()])
        with self.assertRaises(IngestionError):
            self.ingest(path, expected_sha256="0" * 64)


if __name__ == "__main__":
    unittest.main()
