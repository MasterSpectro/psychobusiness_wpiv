import csv
import json
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flatten_eurostat_jsonstat import flatten


class TestEurostatJsonStatFlatten(unittest.TestCase):
    def test_dense_values_preserve_dimension_order_and_labels(self):
        payload = {
            "class": "dataset",
            "version": "2.0",
            "label": "Synthetic BCS test",
            "source": "test",
            "updated": "2026-12-17T00:00:00+0000",
            "id": ["geo", "time"],
            "size": [2, 2],
            "dimension": {
                "geo": {
                    "label": "Geography",
                    "category": {
                        "index": {"FR": 0, "DE": 1},
                        "label": {"FR": "France", "DE": "Germany"}
                    }
                },
                "time": {
                    "label": "Time",
                    "category": {
                        "index": {"2026-01": 0, "2026-02": 1},
                        "label": {"2026-01": "Jan 2026", "2026-02": "Feb 2026"}
                    }
                }
            },
            "value": [1.0, 2.0, 3.0, 4.0],
            "status": {"1": "p"}
        }
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "out.csv"
            meta_path = Path(tmp) / "meta.json"
            meta = flatten(payload, csv_path, meta_path)
            with csv_path.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(meta["n_non_missing_observations"], 4)
            self.assertEqual(rows[0]["geo_code"], "FR")
            self.assertEqual(rows[0]["time_code"], "2026-01")
            self.assertEqual(rows[1]["status"], "p")
            self.assertEqual(rows[2]["geo_label"], "Germany")
            self.assertEqual(rows[3]["value"], "4.0")
            self.assertTrue(meta_path.exists())

    def test_sparse_values_and_missing_cells(self):
        payload = {
            "id": ["geo", "time"],
            "size": [1, 3],
            "dimension": {
                "geo": {"label": "Geography", "category": {"index": {"BE": 0}, "label": {"BE": "Belgium"}}},
                "time": {"label": "Time", "category": {"index": {"t1": 0, "t2": 1, "t3": 2}, "label": {"t1": "T1", "t2": "T2", "t3": "T3"}}}
            },
            "value": {"0": 7, "2": 9}
        }
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "out.csv"
            meta_path = Path(tmp) / "meta.json"
            meta = flatten(payload, csv_path, meta_path)
            with csv_path.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(meta["n_non_missing_observations"], 2)
            self.assertEqual([row["value"] for row in rows], ["7", "9"])
            self.assertEqual([row["time_code"] for row in rows], ["t1", "t3"])


if __name__ == "__main__":
    unittest.main()
