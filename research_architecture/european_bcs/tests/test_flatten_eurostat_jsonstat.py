import csv
import json
import tempfile
import unittest
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flatten_eurostat_jsonstat import flatten
from inventory_bcs_archives import series_coverage, sheet_notes
from summarize_eurostat_panel import build_coverage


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


    def test_bcs_series_coverage_detects_monthly_gap(self):
        frame = pd.DataFrame({
            "Unnamed: 0": pd.to_datetime(["1985-01-31", "1985-02-28", "1985-04-30"]),
            "CONS.EU.TOT.1.BS.M": [1.0, 2.0, 3.0],
            "notes": ["a", "b", "c"],
        })
        result = series_coverage(frame)
        self.assertEqual(result["time_column"], "Unnamed: 0")
        self.assertEqual(len(result["series"]), 1)
        series = result["series"][0]
        self.assertEqual(series["series_code"], "CONS.EU.TOT.1.BS.M")
        self.assertEqual(series["n_observations"], 3)
        self.assertEqual(series["first_observation"], "1985-01-31T00:00:00")
        self.assertEqual(series["last_observation"], "1985-04-30T00:00:00")
        self.assertEqual(series["missing_periods_between_observations"], 1)


    def test_quarterly_inflation_estimate_headers(self):
        frame = pd.DataFrame({
            "Unnamed: 0": ["2004Q1", "2004Q2", "2004Q3"],
            "Mean": [17.4, 15.5, 13.8],
            "Median": [13.8, 12.2, 10.5],
        })
        result = series_coverage(frame)
        self.assertEqual(result["time_column"], "Unnamed: 0")
        self.assertEqual({item["frequency"] for item in result["series"]}, {"Q"})
        self.assertEqual(result["series"][0]["first_observation"], "2004-01-01T00:00:00")
        self.assertEqual(result["series"][0]["last_observation"], "2004-07-01T00:00:00")


    def test_eurostat_series_coverage_reports_internal_gap(self):
        frame = pd.DataFrame([
            {"freq_code":"M","indic_code":"I1","s_adj_code":"SA","unit_code":"BAL","geo_code":"FR","time_code":"1985-01","value":1,"indic_label":"I1","geo_label":"France","s_adj_label":"SA"},
            {"freq_code":"M","indic_code":"I1","s_adj_code":"SA","unit_code":"BAL","geo_code":"FR","time_code":"1985-02","value":2,"indic_label":"I1","geo_label":"France","s_adj_label":"SA"},
            {"freq_code":"M","indic_code":"I1","s_adj_code":"SA","unit_code":"BAL","geo_code":"FR","time_code":"1985-03","value":3,"indic_label":"I1","geo_label":"France","s_adj_label":"SA"},
            {"freq_code":"M","indic_code":"I2","s_adj_code":"SA","unit_code":"BAL","geo_code":"FR","time_code":"1985-01","value":4,"indic_label":"I2","geo_label":"France","s_adj_label":"SA"},
            {"freq_code":"M","indic_code":"I2","s_adj_code":"SA","unit_code":"BAL","geo_code":"FR","time_code":"1985-03","value":5,"indic_label":"I2","geo_label":"France","s_adj_label":"SA"},
        ])
        coverage, overlap, duplicates = build_coverage(frame)
        self.assertEqual(duplicates, 0)
        self.assertEqual(len(coverage), 2)
        self.assertEqual(int(coverage.loc[coverage.indic_code == "I2", "n_missing_periods_between_first_last"].iloc[0]), 1)
        self.assertEqual(overlap.iloc[0]["common_start_envelope"], "1985-01")
        self.assertEqual(overlap.iloc[0]["common_end_envelope"], "1985-03")
        self.assertEqual(int(overlap.iloc[0]["n_series_with_internal_gaps"]), 1)


    def test_quarterly_demographic_sheet_uses_date_column_not_numeric_mean(self):
        frame = pd.DataFrame({
            "Unnamed: 0": ["INCOME", None, "2004Q1", "2004Q2", "2004Q3"],
            "Mean": [1.0, None, 17.4, 15.5, 13.8],
            "1st Quartile": [2.0, None, 8.0, 7.1, 6.3],
        })
        result = series_coverage(frame)
        self.assertEqual(result["time_column"], "Unnamed: 0")
        self.assertEqual({item["frequency"] for item in result["series"]}, {"Q"})
        self.assertEqual(len(result["series"]), 2)
        self.assertEqual(result["series"][0]["first_observation"], "2004-01-01T00:00:00")
        self.assertEqual(result["series"][0]["last_observation"], "2004-07-01T00:00:00")


    def test_workbook_info_notes_are_preserved(self):
        frame = pd.DataFrame({
            "date": ["November 2026", "October 2026"],
            "note": ["Estonia survey resumed; prior series level-shifted.", "Croatia survey method changed."]
        })
        notes = sheet_notes(frame)
        self.assertEqual(len(notes), 2)
        self.assertIn("November 2026", notes[0])
        self.assertIn("Estonia survey resumed", notes[0])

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
