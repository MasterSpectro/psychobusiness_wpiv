import csv
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from wpiv.__main__ import audit_csv


class CesCsvAuditTests(unittest.TestCase):
    def write_csv(self, name, rows):
        fields = ["a0010", "a0020", "a0030"] + [f"c1152_{i}" for i in range(1, 11)]
        handle = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8-sig", newline="", suffix=name, delete=False
        )
        self.addCleanup(pathlib.Path(handle.name).unlink, missing_ok=True)
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        return handle.name

    def row(self, respondent, wave, country="FR", first="100"):
        return {
            "a0010": respondent, "a0020": country, "a0030": str(wave),
            **{f"c1152_{i}": (first if i == 1 else "0") for i in range(1, 11)},
        }

    def test_monthly_audit_applies_wave_31_boundary(self):
        path = self.write_csv("_monthly.csv", [
            self.row("before", 30),
            self.row("start", 31),
            self.row("other-country", 31, country="DE"),
        ])
        result = audit_csv(path)
        self.assertEqual(result["dataset_role"], "monthly")
        self.assertEqual(result["country_rows"], 2)
        self.assertEqual(result["c1152_nonempty_before_scope"], 2)
        self.assertEqual(result["c1152_nonempty_in_scope"], 1)
        self.assertEqual(result["c1152_complete_vectors_in_scope"], 1)
        self.assertEqual(result["c1152_invalid_vectors_in_scope"], 0)

    def test_quarterly_file_is_not_mixed_into_monthly_c1152_pool(self):
        path = self.write_csv("_quarterly.csv", [self.row("q1", 31)])
        result = audit_csv(path)
        self.assertEqual(result["dataset_role"], "quarterly")
        self.assertFalse(result["c1152_scope_applied"])
        self.assertEqual(result["c1152_nonempty_in_scope"], 0)


if __name__ == "__main__":
    unittest.main()
