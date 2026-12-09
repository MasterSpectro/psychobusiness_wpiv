import unittest
import pandas as pd

from scripts.audit_cross_country import audit_chunk, probability_validity, group_cell_weight_stats


def fixture():
    rows = []
    for country, wave, old in [("FR", 30, True), ("DE", 31, False)]:
        row = {
            "a0010": f"id-{country}", "a0020": country, "a0030": wave,
            "wgt": "1.5", "b7040_quintile": "3", "c1120": "2.0",
            "c6120": "1.0", "c3010": "3", "c3110": "4",
            "a1010_age_prec": "2",
        }
        row.update({f"c1150_{i}": "12.5" for i in range(1, 9)})
        row.update({f"c1152_{i}": "10" for i in range(1, 11)})
        rows.append(row)
    return pd.DataFrame(rows)


class CrossCountryAuditTests(unittest.TestCase):
    def test_native_probability_grids_are_validated_by_wave(self):
        d = fixture()
        self.assertEqual(probability_validity(d).tolist(), [True, True])

    def test_invalid_probability_sum_is_rejected(self):
        d = fixture()
        d.loc[0, "c1150_1"] = "30"
        self.assertEqual(probability_validity(d).tolist(), [False, True])

    def test_country_wave_counts_are_separate(self):
        d = fixture()
        out = audit_chunk(d)
        self.assertEqual(set(out.country), {"FR", "DE"})
        self.assertEqual(len(out), 2)
        self.assertEqual(out.rows.tolist(), [1, 1])
        self.assertEqual(out.valid_probability.tolist(), [1, 1])
        self.assertEqual(out.complete_core.tolist(), [1, 1])

    def test_effective_sample_cells_are_country_specific(self):
        d = fixture()
        measurement, model_complete = group_cell_weight_stats(d)
        self.assertEqual(len(measurement), 2)
        self.assertEqual(len(model_complete), 2)
        self.assertEqual(set(measurement.country), {"FR", "DE"})
        self.assertTrue((measurement.n == 1).all())
        self.assertTrue((measurement.sum_w == 1.5).all())
        self.assertTrue((measurement.sum_w2 == 2.25).all())

    def test_effective_n_uses_only_complete_probability_valid_rows(self):
        d = fixture()
        d.loc[0, "c1150_1"] = "30"  # invalid native probability sum in wave 30
        d.loc[1, "a1010_age_prec"] = None  # incomplete core covariate
        measurement, model_complete = group_cell_weight_stats(d)
        # Invalid probability affects joint-model support, not C1120 measurement support.
        self.assertEqual(len(measurement), 2)
        self.assertTrue(model_complete.empty)


if __name__ == "__main__":
    unittest.main()
