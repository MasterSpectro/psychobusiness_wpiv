import unittest

from research_architecture.data_admissibility.global_findex_togo_2024 import (
    validate_global_findex_togo_records,
)


def fixture_rows():
    return [
        {
            "wpid_random": "respondent-1", "wgt": 1.2, "fin24a": 1, "fin24b": 4,
            "fin45": 2, "saved": 1, "borrowed": 0, "account": 1,
            "dig_account": 1, "age": 30, "female": 1, "educ": 3,
            "inc_q": 3, "emp_in": 1, "urbanicity": 2,
        },
        {
            "wpid_random": "respondent-2", "wgt": 0.8, "fin24a": 4, "fin24b": 5,
            "fin45": 8, "saved": 0, "borrowed": 1, "account": 0,
            "dig_account": 0, "age": 40, "female": 2, "educ": 2,
            "inc_q": 1, "emp_in": 2, "urbanicity": 1,
        },
    ]


class GlobalFindexTogoContractTests(unittest.TestCase):
    def test_valid_synthetic_records_are_exploratory_weighted_candidate(self):
        report = validate_global_findex_togo_records(fixture_rows())
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["row_count"], 2)
        self.assertEqual(report["design_based_status"], "not_requested")
        self.assertEqual(report["invalid_weight_count"], 0)
        self.assertFalse(report["privacy"]["respondent_identifiers_in_report"])

    def test_published_weight_range_is_accepted_without_mean_one_assumption(self):
        rows = fixture_rows()
        rows[0]["wgt"] = 0.245520006592973
        rows[1]["wgt"] = 4.17384011208055
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "exploratory_weighted_analysis_candidate")
        self.assertEqual(report["invalid_weight_count"], 0)

    def test_nonresponse_codes_are_separate_from_ordinal_categories(self):
        report = validate_global_findex_togo_records(fixture_rows())
        self.assertEqual(report["nonresponse_category_counts"]["fin24a"], 1)
        self.assertEqual(report["nonresponse_category_counts"]["fin24b"], 1)
        self.assertEqual(report["nonresponse_category_counts"]["fin45"], 1)
        self.assertEqual(report["invalid_category_counts"]["fin45"], 0)

    def test_sociodemographic_codes_follow_codebook_not_binary_zero_one(self):
        rows = fixture_rows()
        rows[0]["female"] = 0
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "data_quality_review_required")
        self.assertEqual(report["invalid_category_counts"]["female"], 1)

    def test_missing_subjective_response_requires_review(self):
        rows = fixture_rows()
        rows[0]["fin24a"] = None
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "data_quality_review_required")
        self.assertEqual(report["missing_category_counts"]["fin24a"], 1)

    def test_invalid_financial_worry_code_requires_review(self):
        rows = fixture_rows()
        rows[0]["fin45"] = 9
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "data_quality_review_required")
        self.assertEqual(report["invalid_category_counts"]["fin45"], 1)

    def test_nonpositive_weight_blocks_analysis(self):
        rows = fixture_rows()
        rows[0]["wgt"] = 0
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "blocked_schema_or_weight_failure")
        self.assertIn("invalid_final_weight", report["structural_blockers"])

    def test_missing_weight_blocks_analysis(self):
        rows = fixture_rows()
        rows[0].pop("wgt")
        report = validate_global_findex_togo_records(rows)
        self.assertEqual(report["status"], "blocked_schema_or_weight_failure")
        self.assertIn("missing_final_weight", report["structural_blockers"])

    def test_design_based_inference_blocked_without_psu_and_strata(self):
        report = validate_global_findex_togo_records(
            fixture_rows(), design_based_requested=True
        )
        self.assertEqual(
            report["design_based_status"],
            "blocked_missing_verified_psu_strata_or_variance_metadata",
        )
        self.assertFalse(report["design_based_requirements"]["wpid_random_is_psu"])

    def test_respondent_id_cannot_be_used_as_psu(self):
        report = validate_global_findex_togo_records(
            fixture_rows(),
            design_based_requested=True,
            psu_field="wpid_random",
            strata_field="strata",
            design_source="official design",
            variance_source="variance manual",
        )
        self.assertEqual(
            report["design_based_status"],
            "blocked_missing_verified_psu_strata_or_variance_metadata",
        )


if __name__ == "__main__":
    unittest.main()
