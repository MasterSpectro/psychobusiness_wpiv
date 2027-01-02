import unittest

from scripts.fetch_eurostat_hicp import build_url, parse_jsonstat


class EurostatHICPExtractorTests(unittest.TestCase):
    def test_build_url_uses_predeclared_filters(self):
        url = build_url("2022-07", "2026-11")
        for item in ("freq=M", "unit=RCH_A", "coicop18=TOTAL", "geo=FR"):
            self.assertIn(item, url)
        self.assertIn("sinceTimePeriod=2022-07", url)
        self.assertIn("untilTimePeriod=2026-11", url)

    def test_parse_jsonstat_values_and_flags(self):
        payload = {
            "id": ["freq", "unit", "coicop18", "geo", "TIME_PERIOD"],
            "size": [2, 1, 1, 1, 2],
            "dimension": {
                "freq": {"category": {"index": {"Q": 0, "M": 1}}},
                "unit": {"category": {"index": {"RCH_A": 0}}},
                "coicop18": {"category": {"index": {"TOTAL": 0}}},
                "geo": {"category": {"index": {"FR": 0}}},
                "TIME_PERIOD": {"category": {"index": {"2022-07": 0, "2022-08": 1}}},
            },
            "value": {"2": 1.7, "3": 1.8},
            "status": {"3": "e"},
        }
        records = parse_jsonstat(payload)
        self.assertEqual(records, [
            {"TIME_PERIOD": "2022-07", "OBS_VALUE": 1.7, "OBS_STATUS": None},
            {"TIME_PERIOD": "2022-08", "OBS_VALUE": 1.8, "OBS_STATUS": "e"},
        ])

    def test_rejects_missing_expected_dimension(self):
        payload = {
            "id": ["freq", "TIME_PERIOD"],
            "size": [1, 1],
            "dimension": {
                "freq": {"category": {"index": {"M": 0}}},
                "TIME_PERIOD": {"category": {"index": {"2022-07": 0}}},
            },
            "value": {"0": 1.0},
        }
        with self.assertRaisesRegex(ValueError, "Expected dimension 'unit' is missing"):
            parse_jsonstat(payload)


if __name__ == "__main__":
    unittest.main()
