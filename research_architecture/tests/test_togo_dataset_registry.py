import json
import unittest
from pathlib import Path


REGISTRY_PATH = (
    Path(__file__).resolve().parents[1]
    / "data_sources"
    / "togo_pilot"
    / "dataset_registry.json"
)


class TogoDatasetRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with REGISTRY_PATH.open(encoding="utf-8") as stream:
            cls.registry = json.load(stream)
        cls.datasets = cls.registry["datasets"]
        cls.by_id = {item["dataset_id"]: item for item in cls.datasets}

    def test_dataset_ids_are_unique(self):
        ids = [item["dataset_id"] for item in self.datasets]
        self.assertEqual(len(ids), len(set(ids)))

    def test_ehcvm_2018_19_baseline_is_registered(self):
        item = self.by_id["ehcvm_togo_2018_2019_v03"]
        self.assertEqual(item["reference_id"], "TGO_2018_EHCVM_v03_M")
        self.assertIn("/catalog/4298", item["metadata_url"])
        self.assertFalse(item["raw_data_downloaded"])

    def test_ehcvm_2021_22_panel_metadata_is_registered(self):
        item = self.by_id["ehcvm_togo_2021_2022_v02"]
        self.assertEqual(item["reference_id"], "TGO_2021_EHCVM-2_v02_M")
        self.assertIn("/catalog/6279", item["metadata_url"])
        self.assertEqual(item["sampling_design"]["panel_flag_variable"], "PanelHH")
        self.assertEqual(item["sampling_design"]["panel_households_DDI"], 4377)
        self.assertEqual(item["sampling_design"]["non_panel_households_DDI"], 2085)
        self.assertEqual(
            item["panel_linkage"]["baseline_dataset_id"],
            "ehcvm_togo_2018_2019_v03",
        )
        self.assertFalse(item["panel_linkage"]["yes_no_code_mapping_verified"])
        self.assertFalse(item["panel_linkage"]["panel_flag_code_mapping_verified"])
        self.assertEqual(
            item["panel_linkage"]["followup_baseline_cluster_id"], "s00q07f1"
        )
        self.assertEqual(
            item["panel_linkage"]["followup_baseline_household_id"], "s00q07f2"
        )
        self.assertEqual(item["panel_linkage"]["baseline_key"], ["grappe", "menage"])
        self.assertFalse(item["panel_linkage"]["cross_edition_longitudinal_linkage_verified"])
        self.assertFalse(item["raw_data_downloaded"])

    def test_seasonal_waves_are_not_conflated_with_cohort_panel(self):
        item = self.by_id["ehcvm_togo_2021_2022_v02"]
        limitations = " ".join(item["limitations"])
        self.assertIn("two seasonal waves", limitations)
        self.assertIn("cohort panel", limitations)

    def test_ehcvm_weight_roles_are_not_conflated(self):
        baseline = self.by_id["ehcvm_togo_2018_2019_v03"]["weight_roles"]
        followup = self.by_id["ehcvm_togo_2021_2022_v02"]["weight_roles"]
        self.assertEqual(
            baseline["household_level_weight"]["file"], "ehcvm_welfare_tgo2018"
        )
        self.assertEqual(
            baseline["cluster_level_weight"]["file"], "ehcvm_ponderations_tgo2018"
        )
        self.assertFalse(baseline["cluster_weight_broadcast_to_households"])
        self.assertEqual(
            followup["household_level_weight"]["field"], "poids"
        )
        self.assertFalse(followup["panel_weight_adjustment_verified"])
        self.assertEqual(followup["panel_flag_in_weight_file"], "panel")

    def test_global_findex_is_separate_from_ehcvm(self):
        item = self.by_id["global_findex_togo_2024"]
        self.assertIn("/catalog/7986", item["metadata_url"])
        self.assertFalse(item["raw_data_downloaded"])

    def test_world_bank_country_survey_catalogue_is_not_ehcvm(self):
        ehcvm_urls = [
            self.by_id["ehcvm_togo_2018_2019_v03"]["metadata_url"],
            self.by_id["ehcvm_togo_2021_2022_v02"]["metadata_url"],
        ]
        self.assertFalse(any("/catalog/6521" in url for url in ehcvm_urls))


if __name__ == "__main__":
    unittest.main()
