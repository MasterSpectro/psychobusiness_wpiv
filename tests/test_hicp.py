import hashlib
import json
import pathlib
import sys
import tempfile
import unittest
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.hicp import (archive_response, ces_month_from_wave, hicp_target_month_from_wave, month_plus, parse_jsonstat)


def sample_jsonstat():
    ids = ["freq", "unit", "coicop18", "geo", "time"]
    categories = {
        "freq": {"M": 0},
        "unit": {"RCH_A": 0},
        "coicop18": {"TOTAL": 0},
        "geo": {"FR": 0},
        "time": {"2025-10": 0, "2025-11": 1, "2025-12": 2},
    }
    return {
        "class": "dataset",
        "updated": "2026-12-01T10:00:00+0100",
        "id": ids,
        "size": [1, 1, 1, 1, 3],
        "dimension": {
            key: {"category": {"index": value}}
            for key, value in categories.items()
        },
        "value": {"0": 1.2, "1": 1.3},
        "status": {"1": "e"},
    }


class HICPTests(unittest.TestCase):
    def test_month_plus_handles_year_boundary(self):
        self.assertEqual(month_plus("2025-11", 12), "2026-11")
        self.assertEqual(month_plus("2025-12", 1), "2026-01")
        self.assertEqual(month_plus("2026-01", -1), "2025-12")

    def test_monthly_ces_wave_mapping_and_twelve_month_target(self):
        self.assertEqual(ces_month_from_wave(4), "2020-04")
        self.assertEqual(ces_month_from_wave(31), "2022-07")
        self.assertEqual(ces_month_from_wave(71), "2025-11")
        self.assertEqual(ces_month_from_wave(79), "2026-07")
        self.assertEqual(hicp_target_month_from_wave(31), "2023-07")
        self.assertEqual(hicp_target_month_from_wave(71), "2026-11")
        with self.assertRaises(ValueError):
            ces_month_from_wave(3)

    def test_month_plus_rejects_ambiguous_or_invalid_month(self):
        for value in ("2026", "2026-13", "26-01", ""):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    month_plus(value)

    def test_parse_jsonstat_preserves_missing_values_and_flags(self):
        rows = parse_jsonstat(sample_jsonstat())
        self.assertEqual([row["time_period"] for row in rows],
                         ["2025-10", "2025-11", "2025-12"])
        self.assertEqual(rows[0]["obs_value"], 1.2)
        self.assertEqual(rows[1]["obs_status"], "e")
        self.assertIsNone(rows[2]["obs_value"])

    def test_parser_rejects_wrong_country_or_unit(self):
        payload = sample_jsonstat()
        payload["dimension"]["geo"]["category"]["index"] = {"DE": 0}
        with self.assertRaises(ValueError):
            parse_jsonstat(payload)

    def test_archive_writes_raw_csv_and_hash_sidecar(self):
        raw = json.dumps(sample_jsonstat()).encode("utf-8")
        with tempfile.TemporaryDirectory() as directory:
            fixed_time = datetime(2026, 12, 1, 10, 0, tzinfo=timezone.utc)
            metadata = archive_response(raw, directory, retrieved_at=fixed_time)
            raw_path = pathlib.Path(directory) / metadata["raw_json_file"]
            csv_path = pathlib.Path(directory) / metadata["normalized_csv_file"]
            self.assertEqual(hashlib.sha256(raw_path.read_bytes()).hexdigest(),
                             metadata["raw_json_sha256"])
            self.assertTrue(csv_path.exists())
            self.assertEqual(metadata["n_periods"], 3)
            self.assertEqual(metadata["n_missing_values"], 1)
            with self.assertRaises(FileExistsError):
                archive_response(raw, directory, retrieved_at=fixed_time)


if __name__ == "__main__":
    unittest.main()
