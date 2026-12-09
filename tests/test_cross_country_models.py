import unittest
import numpy as np
import pandas as pd

from scripts.run_cross_country import (
    add_country_group_stats, make_country_panel, heterogeneity_q, validate_audit_gate
)


def synthetic_frame():
    rows = []
    for country in ["FR", "DE"]:
        for wave in [30, 31, 32]:
            for i in range(600):
                rows.append({
                    "country": country, "a0010": f"{country}-{i}",
                    "wave": wave, "c1120": float((i % 20) - 10),
                    "wgt": 1.0 + (i % 3), "income_q": (i % 5) + 1,
                    "c6120": float(i % 10), "u_it": 0.2 + (i % 4) * 0.1,
                    "c3010": 2.0, "c3110": 3.0,
                    "age_2": 1.0, "age_3": 0.0, "age_4": 0.0,
                })
    return pd.DataFrame(rows)


class CrossCountryModelTests(unittest.TestCase):
    def test_group_statistics_are_separated_by_country(self):
        d = synthetic_frame()
        out = add_country_group_stats(d)
        cells = out.groupby(["country", "wave", "income_q"]).n_eff.first()
        self.assertEqual(len(cells), 2 * 3 * 5)
        self.assertTrue((cells > 0).all())
        self.assertTrue(out.loc[out.country.eq("FR"), "mu_loo"].notna().any())
        self.assertTrue(out.loc[out.country.eq("DE"), "mu_loo"].notna().any())

    def test_low_effective_n_cells_are_excluded_from_primary_D(self):
        d = synthetic_frame()
        target = (d.country == "FR") & (d.wave == 30) & (d.income_q == 1)
        keep = d.loc[target].head(20)
        d = pd.concat([d.loc[~target], keep], ignore_index=True)
        out = add_country_group_stats(d, min_effective_n=100)
        cell = out.loc[(out.country == "FR") & (out.wave == 30) & (out.income_q == 1)]
        self.assertTrue(cell.mu_loo.isna().all())
        self.assertTrue(cell.d_loo.isna().all())

    def test_next_wave_outcome_requires_consecutive_wave(self):
        d = pd.DataFrame({
            "country": ["FR", "FR", "FR"], "a0010": ["a", "a", "a"],
            "wave": [30, 31, 33], "c6120": [1.0, 2.0, 4.0]
        })
        out = make_country_panel(d)
        self.assertEqual(out.wave.tolist(), [30])
        self.assertEqual(out.c6120_next.tolist(), [2.0])

    def test_audit_gate_rejects_incomplete_coverage(self):
        audit = {
            "status": "audited", "duplicate_country_respondent_wave_keys": 0,
            "six_country_cohort": {"countries_missing": [], "countries_with_wave_gaps": []},
            "eleven_country_cohort": {"countries_missing": ["PT"], "countries_with_wave_gaps": []}
        }
        with self.assertRaises(RuntimeError):
            validate_audit_gate(audit)

    def test_audit_gate_accepts_complete_audit(self):
        audit = {
            "status": "audited", "duplicate_country_respondent_wave_keys": 0,
            "six_country_cohort": {"countries_missing": [], "countries_with_wave_gaps": []},
            "eleven_country_cohort": {"countries_missing": [], "countries_with_wave_gaps": []}
        }
        validate_audit_gate(audit)

    def test_heterogeneity_q_requires_two_countries(self):
        out = heterogeneity_q({
            "FR": {"status": "estimated", "coefficients": {"u_it": {"estimate": 0.2, "std_error": 0.1}}},
            "DE": {"status": "blocked"}
        }, "u_it")
        self.assertEqual(out["status"], "not_available")

    def test_heterogeneity_q_returns_test(self):
        out = heterogeneity_q({
            "FR": {"status": "estimated", "coefficients": {"u_it": {"estimate": 0.2, "std_error": 0.1}}},
            "DE": {"status": "estimated", "coefficients": {"u_it": {"estimate": 0.5, "std_error": 0.1}}}
        }, "u_it")
        self.assertEqual(out["status"], "estimated")
        self.assertEqual(out["df"], 1)
        self.assertGreaterEqual(out["coefficient_dispersion_Q"], 0)


if __name__ == "__main__":
    unittest.main()
