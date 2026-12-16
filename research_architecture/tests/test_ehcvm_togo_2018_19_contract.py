import unittest

from research_architecture.data_admissibility.ehcvm_togo_2018_19 import (
    validate_ehcvm_2018_19_tables,
)


def fixture_tables():
    subjective = [
        {"grappe": 11, "menage": 101, "vague": 1, "s20q01": 1,
         "s20q02": 4, "s20q03": 3, "s20q04": 4, "s20q05": 3, "s20q06": 250000},
        {"grappe": 11, "menage": 102, "vague": 2, "s20q01": 2,
         "s20q02": 3, "s20q03": 2, "s20q04": 4, "s20q05": 2, "s20q06": 300000},
    ]
    welfare = [
        {"grappe": 11, "menage": 101, "vague": 1, "hhweight": 1.2,
         "pcexp": 100000, "dtot": 500000, "zref": 80000},
        {"grappe": 11, "menage": 102, "vague": 2, "hhweight": 0.8,
         "pcexp": 150000, "dtot": 700000, "zref": 80000},
    ]
    cluster_weights = [{"grappe": 11, "hhweight": 120.0}]
    return subjective, welfare, cluster_weights


class EHCVM2018ContractTests(unittest.TestCase):
    def test_valid_household_and_cluster_weight_tables_remain_separate(self):
        subjective, welfare, cluster_weights = fixture_tables()
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["common_household_wave_key_count"], 2)
        self.assertEqual(report["weight_roles"]["household_weight_field"], "welfare.hhweight")
        self.assertEqual(report["weight_roles"]["cluster_weight_field"], "ehcvm_ponderations.hhweight")
        self.assertFalse(report["weight_roles"]["cluster_weight_broadcast_to_households"])
        self.assertFalse(report["privacy"]["household_identifiers_in_report"])

    def test_household_keys_include_wave(self):
        subjective, welfare, cluster_weights = fixture_tables()
        subjective[1]["menage"] = 101
        welfare[1]["menage"] = 101
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["common_household_wave_key_count"], 2)

    def test_exact_duplicate_household_wave_key_blocks(self):
        subjective, welfare, cluster_weights = fixture_tables()
        subjective.append(dict(subjective[0]))
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("duplicate_or_missing_keys", report["structural_blockers"])

    def test_missing_cluster_weight_blocks(self):
        subjective, welfare, cluster_weights = fixture_tables()
        cluster_weights = []
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertGreater(report["missing_cluster_weight_count"], 0)

    def test_invalid_subjective_category_requires_review(self):
        subjective, welfare, cluster_weights = fixture_tables()
        subjective[0]["s20q02"] = 99
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "data_quality_review_required")
        self.assertEqual(report["invalid_value_counts"]["subjective"]["s20q02"], 1)

    def test_unmatched_subjective_records_are_reported_not_silently_dropped(self):
        subjective, welfare, cluster_weights = fixture_tables()
        welfare.pop()
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "data_quality_review_required")
        self.assertEqual(report["common_household_wave_key_count"], 1)
        self.assertEqual(report["unmatched_household_key_counts"]["subjective_not_in_welfare"], 1)

    def test_design_based_inference_blocked_without_verified_strata(self):
        subjective, welfare, cluster_weights = fixture_tables()
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
            design_based_requested=True,
        )
        self.assertEqual(
            report["design_based_status"],
            "blocked_missing_verified_strata_or_variance_metadata",
        )
        self.assertFalse(report["design_based_requirements"]["region_by_residence_strata_inferred"])

    def test_duplicate_cluster_weight_key_blocks(self):
        subjective, welfare, cluster_weights = fixture_tables()
        cluster_weights.append(dict(cluster_weights[0]))
        report = validate_ehcvm_2018_19_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            cluster_weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertGreater(report["cluster_weight_table"]["duplicate_cluster_rows"], 0)


if __name__ == "__main__":
    unittest.main()
