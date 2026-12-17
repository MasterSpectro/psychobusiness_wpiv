import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import afrobarometer_togo_r10_audit as audit


class TogoR10AuditTests(unittest.TestCase):
    def test_q6_uses_ordinal_domain_and_separates_nonresponse(self):
        values = pd.Series([1, 2, 3, 4, 5, 8, 9, -1, None])
        result = audit.summarize_item(values, [1, 2, 3, 4, 5])
        self.assertEqual(result["n_substantive"], 5)
        self.assertEqual(result["n_special_nonresponse"], 3)
        self.assertEqual(result["n_system_or_unparseable_missing"], 1)
        self.assertEqual(result["n_unexpected_values"], 0)

    def test_q7_domain_is_zero_to_four_not_one_to_five(self):
        values = pd.Series([0, 1, 2, 3, 4, 5, 8, 9])
        result = audit.summarize_item(values, [0, 1, 2, 3, 4])
        self.assertEqual(result["n_substantive"], 5)
        self.assertEqual(result["n_special_nonresponse"], 2)
        self.assertEqual(result["n_unexpected_values"], 1)
        self.assertEqual(result["observed_unexpected_values"], [5.0])

    def test_ea_area_indicators_are_not_misidentified_as_psu(self):
        columns = ["EA_SVC_A", "EA_FAC_B", "REGION", "URBRUR", "PSU_ID", "withinwt_ea"]
        found = audit.identify_design_candidates(columns, {})
        self.assertEqual(found["possible_psu_fields_requiring_confirmation"], ["PSU_ID"])
        self.assertIn("REGION", found["geographic_fields_not_equivalent_to_psu"])
        self.assertIn("URBRUR", found["geographic_fields_not_equivalent_to_psu"])
        self.assertNotIn("EA_SVC_A", found["possible_psu_fields_requiring_confirmation"])

    def test_report_does_not_claim_design_ready_from_field_names_alone(self):
        frame = pd.DataFrame({
            "Q6": [1, 2, 3, 4, 5],
            "PSU_ID": [1, 1, 2, 2, 3],
            "REGION": [1140, 1140, 1141, 1141, 1142],
            "URBRUR": [1, 1, 2, 2, 1],
            "withinwt_ea": [1.0, 1.0, 1.2, 1.2, 0.8],
        })
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "toy.csv"
            frame.to_csv(path, index=False)
            report = audit.build_report(
                frame, {}, path,
                psu_var="PSU_ID",
                strata_vars=["REGION", "URBRUR"],
                weight_var="withinwt_ea",
            )
        self.assertFalse(report["explicit_design_specification"]["design_based_ready"])
        self.assertTrue(report["explicit_design_specification"]["field_names_present"])
        self.assertFalse(report["explicit_design_specification"]["identifiers_verified_from_producer_documentation"])

    def test_q96_codes_eight_and_nine_are_substantive_education_levels(self):
        spec = audit.VARIABLE_SPECS["Q96"]
        result = audit.summarize_item(
            pd.Series([0, 4, 8, 9, 98, 99]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 4)
        self.assertEqual(result["n_special_nonresponse"], 2)

    def test_q94b_codes_eight_and_nine_are_occupational_categories(self):
        spec = audit.VARIABLE_SPECS["Q94B"]
        result = audit.summarize_item(
            pd.Series([8, 9, 9995, 9998, 9999]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 3)
        self.assertEqual(result["n_special_nonresponse"], 2)

    def test_water_source_codes_eight_and_nine_are_substantive(self):
        spec = audit.VARIABLE_SPECS["Q92"]
        result = audit.summarize_item(
            pd.Series([1, 4, 8, 9, 13, 95, 98, 99]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 6)
        self.assertEqual(result["n_special_nonresponse"], 2)

    def test_electricity_availability_not_applicable_is_special(self):
        spec = audit.VARIABLE_SPECS["Q93B"]
        result = audit.summarize_item(
            pd.Series([1, 2, 3, 4, 5, 7, 8, 9]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 5)
        self.assertEqual(result["n_special_nonresponse"], 3)

    def test_trust_items_use_zero_to_three_domain(self):
        spec = audit.VARIABLE_SPECS["Q37A"]
        result = audit.summarize_item(
            pd.Series([0, 1, 2, 3, 8, 9, 9994]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 4)
        self.assertEqual(result["n_special_nonresponse"], 3)

    def test_government_performance_items_use_one_to_four_domain(self):
        spec = audit.VARIABLE_SPECS["Q47A"]
        result = audit.summarize_item(
            pd.Series([1, 2, 3, 4, 8, 9, 9994]),
            spec["valid"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 4)
        self.assertEqual(result["n_special_nonresponse"], 3)

    def test_lpi_continuous_domain_is_zero_to_four(self):
        spec = audit.VARIABLE_SPECS["LivedPoverty"]
        result = audit.summarize_item(
            pd.Series([0.0, 1.2, 2.4, 4.0, 4.2, -1]),
            valid_min=spec["valid_min"],
            valid_max=spec["valid_max"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 4)
        self.assertEqual(result["n_special_nonresponse"], 1)
        self.assertEqual(result["n_unexpected_values"], 1)

    def test_age_refusal_codes_are_not_treated_as_valid_ages(self):
        spec = audit.VARIABLE_SPECS["Q1"]
        result = audit.summarize_item(
            pd.Series([18, 35, 72, 998, 999]),
            valid_min=spec["valid_min"],
            special_codes=spec["special"],
        )
        self.assertEqual(result["n_substantive"], 3)
        self.assertEqual(result["n_special_nonresponse"], 2)

    def test_weight_summary_flags_nonpositive_values(self):
        result = audit.summarize_weight(pd.Series([1.0, 2.0, 0.0, -1.0, None]))
        self.assertEqual(result["n_positive"], 2)
        self.assertEqual(result["n_zero"], 1)
        self.assertEqual(result["n_negative"], 1)


if __name__ == "__main__":
    unittest.main()


class ComparisonContractTests(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
        import psychobusiness_comparison_contract as contract
        self.contract = contract
        self.baseline = {
            "outcome": "Q6",
            "population": "Togo adults sampled in R10",
            "unit": "respondent",
            "time_window": "survey interview",
            "predictors": ["age", "education"],
            "sample_definition": "complete cases on shared variables",
        }
        self.augmented = {
            **self.baseline,
            "predictors": ["age", "education", "lived_poverty"],
        }

    def test_valid_nested_cross_sectional_comparison(self):
        errors = self.contract.validate_comparison(
            self.baseline, self.augmented,
            design="cross_sectional", purpose="incremental_explanation",
        )
        self.assertEqual(errors, [])

    def test_rejects_different_outcomes_and_samples(self):
        changed = {**self.augmented, "outcome": "Q4A",
                   "sample_definition": "different complete cases"}
        errors = self.contract.validate_comparison(
            self.baseline, changed,
            design="cross_sectional", purpose="incremental_explanation",
        )
        self.assertTrue(any("outcome differs" in item for item in errors))
        self.assertTrue(any("sample definitions" in item for item in errors))

    def test_rejects_non_nested_augmented_model_and_outcome_leakage(self):
        changed = {**self.augmented, "predictors": ["age", "Q6"]}
        errors = self.contract.validate_comparison(
            self.baseline, changed,
            design="cross_sectional", purpose="association",
        )
        self.assertTrue(any("retain all baseline" in item for item in errors))
        self.assertTrue(any("outcome leakage" in item for item in errors))

    def test_rejects_causal_claim_from_cross_sectional_design(self):
        changed = {**self.augmented, "causal_claim": True}
        errors = self.contract.validate_comparison(
            self.baseline, changed,
            design="cross_sectional", purpose="association",
        )
        self.assertTrue(any("cannot assert causal" in item for item in errors))

    def test_prospective_contract_detects_temporal_leakage(self):
        base = {
            "outcome": "future_behavior", "population": "cohort A",
            "unit": "person", "time_window": "baseline to 6 months",
            "predictors": ["age", "baseline_intention"],
            "prediction_origin": 10, "outcome_window_start": 11,
            "predictor_available_at": {"age": 1, "baseline_intention": 10},
            "sample_definition": "enrolled cohort",
            "evaluation_split_id": "holdout-2027",
        }
        augmented = {
            **base, "predictors": ["age", "baseline_intention", "later_income"],
            "predictor_available_at": {
                "age": 1, "baseline_intention": 10, "later_income": 12,
            },
        }
        errors = self.contract.validate_comparison(
            base, augmented, design="prospective", purpose="prediction",
        )
        self.assertTrue(any("temporal leakage" in item for item in errors))

    def test_prospective_comparison_requires_same_holdout(self):
        base = {
            "outcome": "future_behavior", "population": "cohort A",
            "unit": "person", "time_window": "baseline to 6 months",
            "predictors": ["age"], "prediction_origin": 10,
            "outcome_window_start": 11, "predictor_available_at": {"age": 1},
            "sample_definition": "cohort", "evaluation_split_id": "holdout-A",
        }
        augmented = {**base, "predictors": ["age", "baseline_intention"],
                     "predictor_available_at": {"age": 1, "baseline_intention": 9},
                     "evaluation_split_id": "holdout-B"}
        errors = self.contract.validate_comparison(
            base, augmented, design="prospective", purpose="prediction",
        )
        self.assertTrue(any("same prospective evaluation split" in item for item in errors))
