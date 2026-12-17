import unittest

from analysis.afrobarometer_togo_r10_region_holdout import (
    clean_category,
    compute_lpi_row,
    model_feature_sets,
)


class AfrobarometerTogoR10ExploratoryAnalysisTests(unittest.TestCase):
    def test_official_lpi_complete_case_formula(self):
        row = {
            "Q7A": "Jamais",
            "Q7B": "Juste 1 ou 2 fois",
            "Q7C": "Quelques fois",
            "Q7D": "Plusieurs fois",
            "Q7E": "Toujours",
        }
        self.assertEqual(compute_lpi_row(row), 2.0)

    def test_lpi_requires_all_five_valid_items(self):
        row = {
            "Q7A": "Jamais",
            "Q7B": "Juste 1 ou 2 fois",
            "Q7C": "Ne sait pas",
            "Q7D": "Plusieurs fois",
            "Q7E": "Toujours",
        }
        self.assertIsNone(compute_lpi_row(row))

    def test_nonresponse_is_a_missing_category_not_an_ordinal_score(self):
        self.assertEqual(clean_category("Ne sait pas"), "Missing")
        self.assertEqual(clean_category("Refuse de répondre"), "Missing")
        self.assertEqual(clean_category("N’en a jamais entendu parler"), "Missing")
        self.assertEqual(clean_category("Meilleures"), "Meilleures")

    def test_primary_models_never_use_lpi_components_as_predictors(self):
        specs = model_feature_sets()
        for name in ("M0", "M1", "M2", "M3"):
            self.assertFalse(any(feature in {f"Q7{x}" for x in "ABCDE"} for feature in specs[name]))

    def test_nested_models_add_predefined_blocks(self):
        specs = model_feature_sets()
        self.assertTrue({"Q3", "Q4A", "Q5A", "Q6"}.issubset(specs["M1"]))
        self.assertTrue({f"Q37{x}" for x in "ABCDEFGHIJKLM"}.issubset(specs["M2"]))
        self.assertTrue({"INT_Q4A_Q6", "INT_Q5A_Q6", "INT_Q6_URBRUR"}.issubset(specs["M3"]))

    def test_personal_living_condition_items_are_sensitivity_only(self):
        specs = model_feature_sets()
        self.assertNotIn("Q4B", specs["M1"])
        self.assertNotIn("Q5B", specs["M1"])
        self.assertIn("Q4B", specs["M1_personal_sensitivity"])
        self.assertIn("Q5B", specs["M1_personal_sensitivity"])


if __name__ == "__main__":
    unittest.main()
