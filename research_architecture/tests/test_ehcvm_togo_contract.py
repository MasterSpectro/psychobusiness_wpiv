import unittest

from research_architecture.data_admissibility.ehcvm_togo_2021_22 import (
    validate_ehcvm_tables,
)


def fixture_tables():
    subjective = [
        {"grappe": 1, "menage": 101, "s20aq01": 1, "s20aq02": 4,
         "s20aq03": 3, "s20aq04": 4, "s20aq05": 3, "s20aq06": 250000},
        {"grappe": 1, "menage": 102, "s20aq01": 2, "s20aq02": 3,
         "s20aq03": 2, "s20aq04": 4, "s20aq05": 2, "s20aq06": 300000},
    ]
    welfare = [
        {"grappe": 1, "menage": 101, "pcexp": 100000, "dtot": 500000, "zref": 80000},
        {"grappe": 1, "menage": 102, "pcexp": 150000, "dtot": 700000, "zref": 80000},
    ]
    weights = [
        {"grappe": 1, "menage": 101, "poids": 1.2},
        {"grappe": 1, "menage": 102, "poids": 0.8},
    ]
    return subjective, welfare, weights


class EHCVMContractTests(unittest.TestCase):
    def test_valid_synthetic_fixture_is_only_exploratory_candidate(self):
        subjective, welfare, weights = fixture_tables()
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["common_household_key_count"], 2)
        self.assertEqual(report["design_based_requirements"]["weight_field"], "poids")
        self.assertEqual(report["design_based_status"], "not_requested")
        self.assertFalse(report["privacy"]["microdata_written"])
        self.assertFalse(report["privacy"]["household_identifiers_in_report"])
        self.assertEqual(report["structural_blockers"], [])

    def test_weight_schema_accepts_hhweight_alias(self):
        subjective, welfare, weights = fixture_tables()
        for row in weights:
            row["hhweight"] = row.pop("poids")
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(
            report["design_based_requirements"]["weight_field_used_for_contract"],
            "hhweight",
        )
        self.assertEqual(report["design_based_requirements"]["weight_field"], "hhweight")

    def test_weight_field_is_required_even_if_other_tables_are_valid(self):
        subjective, welfare, weights = fixture_tables()
        for row in weights:
            row.pop("poids")
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("one_of:poids|hhweight", report["missing_required_columns"]["weights"])

    def test_cluster_level_weight_file_cannot_replace_household_weights(self):
        subjective, welfare, weights = fixture_tables()
        cluster_weights = [{"grappe": 1, "hhweight": 120.0}]
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=cluster_weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("menage", report["missing_required_columns"]["weights"])

    def test_conflicting_weight_aliases_block_analysis(self):
        subjective, welfare, weights = fixture_tables()
        for row in weights:
            row["hhweight"] = row["poids"] * 10
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("conflicting_weight_alias_values", report["structural_blockers"])
        self.assertEqual(report["weight_alias_conflict_count"], 2)

    def test_identical_weight_aliases_are_accepted(self):
        subjective, welfare, weights = fixture_tables()
        for row in weights:
            row["hhweight"] = row["poids"]
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["weight_alias_conflict_count"], 0)

    def test_invalid_subjective_category_requires_data_quality_review(self):
        subjective, welfare, weights = fixture_tables()
        subjective[0]["s20aq02"] = 99
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "schema_present_data_quality_review_required")
        self.assertEqual(report["invalid_value_counts"]["subjective"]["s20aq02"], 1)

    def test_negative_weight_blocks_analysis(self):
        subjective, welfare, weights = fixture_tables()
        weights[0]["poids"] = -1
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("invalid_weight_values", report["structural_blockers"])

    def test_duplicate_household_key_blocks_join(self):
        subjective, welfare, weights = fixture_tables()
        weights.append(dict(weights[0]))
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("duplicate_or_missing_household_keys", report["structural_blockers"])

    def test_unmatched_household_keys_block_join(self):
        subjective, welfare, weights = fixture_tables()
        welfare.pop()
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
        )
        self.assertEqual(report["status"], "blocked_schema_or_join_failure")
        self.assertIn("unmatched_household_keys", report["structural_blockers"])

    def test_design_based_inference_blocked_without_documented_strata(self):
        subjective, welfare, weights = fixture_tables()
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
            design_based_requested=True,
        )
        self.assertEqual(
            report["design_based_status"],
            "blocked_missing_verified_strata_or_variance_metadata",
        )
        self.assertFalse(
            report["design_based_requirements"]["region_by_residence_strata_inferred"]
        )

    def test_design_based_gate_requires_field_and_documentary_sources(self):
        subjective, welfare, weights = fixture_tables()
        for row in weights:
            row["strata_official"] = "stratum-A"
        report = validate_ehcvm_tables(
            subjective_rows=subjective,
            welfare_rows=welfare,
            weight_rows=weights,
            design_based_requested=True,
            official_strata_field="strata_official",
            official_strata_source="official sampling report",
            variance_metadata_source="official variance documentation",
        )
        self.assertEqual(
            report["design_based_status"],
            "documentation_attested_design_fields_present_review_required",
        )


if __name__ == "__main__":
    unittest.main()
