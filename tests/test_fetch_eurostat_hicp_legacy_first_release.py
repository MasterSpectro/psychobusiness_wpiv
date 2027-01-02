import unittest

from scripts.fetch_eurostat_hicp_legacy_first_release import (
    DATASET, FILTERS, build_url, parse_jsonstat,
)


class LegacyFirstReleaseHicpTests(unittest.TestCase):
    def test_legacy_dataset_and_filters(self):
        self.assertEqual(DATASET, "prc_hicp_fp")
        self.assertEqual(FILTERS, {
            "freq": "M", "unit": "RCH_A", "coicop": "CP00", "release": "FIN", "geo": "FR"
        })

    def test_url_uses_legacy_dataset_and_period(self):
        url = build_url("2023-08", "2023-12")
        self.assertIn("/prc_hicp_fp?", url)
        self.assertIn("coicop=CP00", url)
        self.assertIn("release=FIN", url)

    def test_jsonstat_parser(self):
        payload = {
            "id": ["freq", "unit", "coicop", "release", "geo", "TIME_PERIOD"],
            "size": [1, 1, 1, 1, 1, 2],
            "dimension": {
                "freq": {"category": {"index": {"M": 0}}},
                "unit": {"category": {"index": {"RCH_A": 0}}},
                "coicop": {"category": {"index": {"CP00": 0}}},
                "release": {"category": {"index": {"FIN": 0}}},
                "geo": {"category": {"index": {"FR": 0}}},
                "TIME_PERIOD": {"category": {"index": {"2023-08": 0, "2023-09": 1}}},
            },
            "value": {"0": 4.8, "1": 4.9},
            "status": {},
        }
        self.assertEqual(parse_jsonstat(payload), [
            {"TIME_PERIOD": "2023-08", "OBS_VALUE": 4.8, "OBS_STATUS": None},
            {"TIME_PERIOD": "2023-09", "OBS_VALUE": 4.9, "OBS_STATUS": None},
        ])


if __name__ == "__main__":
    unittest.main()
