import unittest

from scripts.fetch_eurostat_hicp_first_release import (
    DATASET, FILTERS, build_url, parse_jsonstat,
)


class FirstReleaseHicpTests(unittest.TestCase):
    def test_dataset_is_first_released_series(self):
        self.assertEqual(DATASET, "prc_hicp_fpd")

    def test_france_all_items_annual_rate_filters(self):
        self.assertEqual(FILTERS, {
            "freq": "M", "unit": "RCH_A", "coicop18": "TOTAL", "release": "FIN", "geo": "FR"
        })

    def test_url_contains_dataset_filters_and_period(self):
        url = build_url("2024-01", "2026-11")
        self.assertIn("/prc_hicp_fpd?", url)
        self.assertIn("sinceTimePeriod=2024-01", url)
        self.assertIn("untilTimePeriod=2026-11", url)

    def test_jsonstat_values_and_statuses_are_parsed(self):
        payload = {
            "id": ["freq", "unit", "coicop18", "release", "geo", "TIME_PERIOD"],
            "size": [1, 1, 1, 1, 1, 2],
            "dimension": {
                "freq": {"category": {"index": {"M": 0}}},
                "unit": {"category": {"index": {"RCH_A": 0}}},
                "coicop18": {"category": {"index": {"TOTAL": 0}}},
                "release": {"category": {"index": {"FIN": 0}}},
                "geo": {"category": {"index": {"FR": 0}}},
                "TIME_PERIOD": {"category": {"index": {"2024-01": 0, "2024-02": 1}}},
            },
            "value": {"0": 3.1, "1": 2.9},
            "status": {"1": "p"},
        }
        rows = parse_jsonstat(payload)
        self.assertEqual(rows, [
            {"TIME_PERIOD": "2024-01", "OBS_VALUE": 3.1, "OBS_STATUS": None},
            {"TIME_PERIOD": "2024-02", "OBS_VALUE": 2.9, "OBS_STATUS": "p"},
        ])

    def test_missing_expected_dimension_is_rejected(self):
        payload = {"id": ["TIME_PERIOD"], "size": [1],
                   "dimension": {"TIME_PERIOD": {"category": {"index": {"2024-01": 0}}}},
                   "value": {"0": 1.0}}
        with self.assertRaises(ValueError):
            parse_jsonstat(payload)


if __name__ == "__main__":
    unittest.main()
