import unittest

from research_architecture.data_admissibility.ehcvm_togo_panel_linkage import (
    validate_ehcvm_cohort_linkage,
)


def fixture_tables():
    baseline = [
        {"grappe": 10, "menage": 1},
        {"grappe": 10, "menage": 2},
        {"grappe": 11, "menage": 1},
    ]
    followup = [
        {"PanelHH": 1, "s00q07d": 1, "s00q07f1": 10, "s00q07f2": 1},
        {"PanelHH": 1, "s00q07d": 1, "s00q07f1": 10, "s00q07f2": 2},
        {"PanelHH": 0, "s00q07d": 2, "s00q07f1": None, "s00q07f2": None},
    ]
    return baseline, followup


class EHCVMPanelLinkageTests(unittest.TestCase):
    def validate(self, baseline, followup):
        return validate_ehcvm_cohort_linkage(
            baseline_households=baseline,
            followup_households=followup,
            previously_interviewed_yes_code=1,
            previously_interviewed_no_code=2,
            panel_household_code=1,
            non_panel_household_code=0,
        )

    def test_valid_panel_links_are_matched_without_exposing_ids(self):
        baseline, followup = fixture_tables()
        report = self.validate(baseline, followup)
        self.assertEqual(
            report["status"],
            "cohort_linkage_candidate_requires_microdata_and_design_review",
        )
        self.assertEqual(report["followup_panel_household_rows"], 2)
        self.assertEqual(report["followup_non_panel_household_rows"], 1)
        self.assertEqual(report["matched_panel_household_keys"], 2)
        self.assertEqual(report["unmatched_panel_household_keys"], 0)
        self.assertFalse(report["privacy"]["household_identifiers_in_report"])
        self.assertTrue(
            report["interpretation_guardrails"]["attrition_and_nonresponse_analysis_required"]
        )

    def test_missing_panel_link_identifiers_block(self):
        baseline, followup = fixture_tables()
        followup[0]["s00q07f2"] = None
        report = self.validate(baseline, followup)
        self.assertEqual(report["status"], "blocked_schema_or_linkage_failure")
        self.assertIn("missing_panel_link_identifiers", report["structural_blockers"])

    def test_unmatched_panel_link_blocks(self):
        baseline, followup = fixture_tables()
        followup[0]["s00q07f1"] = 999
        report = self.validate(baseline, followup)
        self.assertIn("unmatched_panel_links_to_baseline", report["structural_blockers"])

    def test_duplicate_baseline_keys_block(self):
        baseline, followup = fixture_tables()
        baseline.append(dict(baseline[0]))
        report = self.validate(baseline, followup)
        self.assertIn("duplicate_baseline_household_keys", report["structural_blockers"])

    def test_duplicate_panel_links_block(self):
        baseline, followup = fixture_tables()
        followup[1]["s00q07f1"] = 10
        followup[1]["s00q07f2"] = 1
        report = self.validate(baseline, followup)
        self.assertIn("duplicate_panel_link_keys", report["structural_blockers"])

    def test_panel_flag_must_agree_with_previous_interview_answer(self):
        baseline, followup = fixture_tables()
        followup[0]["s00q07d"] = 2
        report = self.validate(baseline, followup)
        self.assertIn("panel_flag_previous_interview_mismatch", report["structural_blockers"])

    def test_non_panel_households_are_not_forced_to_have_old_ids(self):
        baseline, followup = fixture_tables()
        report = self.validate(baseline, followup)
        self.assertEqual(report["panel_rows_missing_link_ids"], 0)
        self.assertEqual(report["structural_blockers"], [])

    def test_panel_flag_code_mapping_is_explicit(self):
        baseline, followup = fixture_tables()
        report = validate_ehcvm_cohort_linkage(
            baseline_households=baseline,
            followup_households=followup,
            previously_interviewed_yes_code=1,
            previously_interviewed_no_code=2,
            panel_household_code=0,
            non_panel_household_code=1,
        )
        self.assertIn("panel_flag_previous_interview_mismatch", report["structural_blockers"])

    def test_yes_no_code_mapping_must_be_explicit(self):
        baseline, followup = fixture_tables()
        report = validate_ehcvm_cohort_linkage(
            baseline_households=baseline,
            followup_households=followup,
            previously_interviewed_yes_code=2,
            previously_interviewed_no_code=1,
            panel_household_code=1,
            non_panel_household_code=0,
        )
        self.assertIn("panel_flag_previous_interview_mismatch", report["structural_blockers"])


if __name__ == "__main__":
    unittest.main()
