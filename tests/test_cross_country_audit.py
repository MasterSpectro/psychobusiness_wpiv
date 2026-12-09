import unittest
import pandas as pd

from scripts.audit_cross_country import audit_chunk, probability_validity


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


if __name__ == "__main__":
    unittest.main()
