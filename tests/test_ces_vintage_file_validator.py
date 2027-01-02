import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.ces_vintage_file_validator import inspect_csv


class CESVintageFileValidatorTests(unittest.TestCase):
    def make_csv(self, content: str) -> Path:
        temp = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False)
        temp.write(content)
        temp.close()
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return Path(temp.name)

    def test_valid_structural_file_passes_but_does_not_certify_origin(self):
        path = self.make_csv(
            "wave,country,C1152_1-10,respondent_id,weight\n"
            "34,France,2.5,abc,1.0\n"
            "34,Germany,3.0,def,1.0\n"
            "35,France,2.0,ghi,1.0\n"
        )
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight")
        self.assertTrue(result["valid"])
        self.assertTrue(result["content_checks_passed"])
        self.assertFalse(result["origin_certifiable"])
        self.assertEqual(result["row_counts"]["country_wave_rows"], 1)

    def test_missing_required_column_fails_closed(self):
        path = self.make_csv("wave,country,respondent_id,weight\n34,France,a,1\n")
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight")
        self.assertFalse(result["valid"])
        self.assertTrue(any("C1152" in error for error in result["errors"]))

    def test_absent_wave_fails(self):
        path = self.make_csv(
            "wave,country,C1152_1-10,respondent_id,weight\n"
            "35,France,2.5,abc,1.0\n"
        )
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight")
        self.assertFalse(result["valid"])
        self.assertFalse(result["checks"]["wave_present"])

    def test_checksum_mismatch_fails(self):
        path = self.make_csv(
            "wave,country,C1152_1-10,respondent_id,weight\n"
            "34,France,2.5,abc,1.0\n"
        )
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight",
                             expected_sha256="0" * 64)
        self.assertFalse(result["valid"])
        self.assertFalse(result["expected_sha256_match"])

    def test_semicolon_delimited_file_is_supported(self):
        path = self.make_csv(
            "wave;country;C1152_1-10;respondent_id;weight\n"
            "34;France;2.5;abc;1.0\n"
        )
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight")
        self.assertTrue(result["valid"])


    def test_tab_delimited_file_is_supported(self):
        path = self.make_csv(
            "wave\tcountry\tC1152_1-10\trespondent_id\tweight\n"
            "34\tFrance\t2.5\tabc\t1.0\n"
        )
        result = inspect_csv(path, 34, "wave", "country", "France",
                             "C1152_1-10", "respondent_id", "weight")
        self.assertTrue(result["valid"])


if __name__ == "__main__":
    unittest.main()
