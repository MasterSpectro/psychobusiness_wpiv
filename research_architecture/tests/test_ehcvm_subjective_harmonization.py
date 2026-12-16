import unittest

from research_architecture.data_admissibility.ehcvm_subjective_harmonization import (
    harmonize_subjective_poverty_record,
)


class EHCVMSubjectiveHarmonizationTests(unittest.TestCase):
    def test_core_codes_map_across_editions(self):
        old = {
            "s20q01": 1, "s20q02": 4, "s20q03": 3,
            "s20q04": 6, "s20q05": 3, "s20q06": 250000,
        }
        new = {
            "s20aq01": 1, "s20aq02": 4, "s20aq03": 3,
            "s20aq04": 6, "s20aq05": 3, "s20aq06": 300000,
        }
        h1 = harmonize_subjective_poverty_record(old, "2018-2019")
        h2 = harmonize_subjective_poverty_record(new, "2021-2022")
        for key in (
            "country_poverty", "income_living_standard",
            "relative_to_neighbors", "relative_to_capital", "self_rank",
        ):
            self.assertEqual(h1[key]["category"], h2[key]["category"])
        self.assertEqual(h1["relative_to_capital"]["category"], "not_applicable")
        self.assertEqual(h1["self_rank"]["category"], "poor")

    def test_unknown_and_non_applicable_are_not_numeric_ranks(self):
        row = {
            "s20aq01": 3, "s20aq02": 5, "s20aq03": 5,
            "s20aq04": 6, "s20aq05": 5, "s20aq06": None,
        }
        result = harmonize_subjective_poverty_record(row, "2021-2022")
        self.assertEqual(result["country_poverty"]["category"], "unknown")
        self.assertEqual(result["income_living_standard"]["category"], "unknown")
        self.assertEqual(result["relative_to_capital"]["category"], "not_applicable")
        self.assertIsNone(result["minimum_decent_income"]["raw_value"])

    def test_minimum_decent_income_is_retained_but_not_crosswave_comparable(self):
        row = {
            "s20q01": 1, "s20q02": 2, "s20q03": 3,
            "s20q04": 4, "s20q05": 2, "s20q06": 1_000_000_000,
        }
        result = harmonize_subjective_poverty_record(row, "2018-2019")
        self.assertEqual(result["minimum_decent_income"]["raw_value"], 1_000_000_000.0)
        self.assertFalse(result["minimum_decent_income"]["crosswave_comparable"])
        self.assertEqual(
            result["comparability"]["minimum_decent_income"],
            "not_comparable_without_unit_price_and_outlier_audit",
        )

    def test_undocumented_category_code_is_rejected(self):
        row = {
            "s20aq01": 1, "s20aq02": 4, "s20aq03": 3,
            "s20aq04": 7, "s20aq05": 3, "s20aq06": 250000,
        }
        with self.assertRaises(ValueError):
            harmonize_subjective_poverty_record(row, "2021-2022")

    def test_invalid_amounts_are_rejected(self):
        base = {
            "s20q01": 1, "s20q02": 2, "s20q03": 3,
            "s20q04": 4, "s20q05": 2, "s20q06": 0,
        }
        with self.assertRaises(ValueError):
            harmonize_subjective_poverty_record(base, "2018-2019")

    def test_household_identifiers_and_non_core_items_are_not_copied(self):
        row = {
            "grappe": 99, "menage": 1001, "vague": 1,
            "s20aq01": 1, "s20aq02": 2, "s20aq03": 3,
            "s20aq04": 4, "s20aq05": 2, "s20aq06": 250000,
            "s20aq07__1": 1,
        }
        result = harmonize_subjective_poverty_record(row, "2021-2022")
        self.assertNotIn("grappe", result)
        self.assertNotIn("menage", result)
        self.assertNotIn("vague", result)
        self.assertNotIn("s20aq07__1", result)

    def test_unknown_edition_is_rejected(self):
        with self.assertRaises(ValueError):
            harmonize_subjective_poverty_record({}, "2022-2023")


if __name__ == "__main__":
    unittest.main()
