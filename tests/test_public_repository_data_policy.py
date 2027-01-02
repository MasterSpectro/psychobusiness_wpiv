import unittest

from scripts.check_public_repository_data_policy import violations


class PublicRepositoryDataPolicyTests(unittest.TestCase):
    def test_rejects_tracked_ces_individual_files(self):
        paths = [
            "data/raw/ecb.CES_data_2026_monthly.en.csv",
            "data/raw/ecb.CES_data_background.en.csv",
        ]
        self.assertEqual(violations(paths), sorted(paths))

    def test_allows_metadata_and_aggregate_series(self):
        paths = [
            "data/metadata/CES_microdata_variables.xlsx",
            "data/raw/fr_hicp_annual_rate.csv",
            "docs/CES_OFFICIAL_METADATA_AUDIT_PRELIMINARY.md",
        ]
        self.assertEqual(violations(paths), [])

    def test_does_not_flag_unrelated_files_with_similar_suffix(self):
        self.assertEqual(
            violations(["examples/ecb.CES_data_dictionary.csv"]),
            [],
        )


if __name__ == "__main__":
    unittest.main()
