import unittest
import numpy as np
import pandas as pd

from scripts.run_cross_country import (
    add_country_group_stats, make_country_panel, heterogeneity_q, validate_audit_gate,
    filter_m3_complete_case_cells, model_fit, fit_temporal_interaction,
    temporal_interaction_robustness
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

    def test_strict_m3_support_filters_low_effective_n_cells(self):
        rows = []
        for country, count in [("FR", 120), ("DE", 20)]:
            for i in range(count):
                rows.append({
                    "country": country, "wave": 40, "income_q": 1,
                    "wgt": 1.0, "c6120_next": 1.0, "d_loo": 0.5
                })
        strict, diag = filter_m3_complete_case_cells(pd.DataFrame(rows), 100)
        self.assertEqual(set(strict.country), {"FR"})
        self.assertEqual(len(strict), 120)
        self.assertEqual(diag["cells_before"], 2)
        self.assertEqual(diag["cells_retained"], 1)
        self.assertEqual(diag["cells_excluded"], 1)
        self.assertEqual(diag["rows_excluded"], 20)
        self.assertGreaterEqual(diag["effective_n_min_retained"], 100)

    def test_strict_m3_support_preserves_all_cells_above_threshold(self):
        # Construct the exact M3 complete-case subset expected by the filter.
        strict, diag = filter_m3_complete_case_cells(
            pd.DataFrame({
                "country": ["FR"] * 120 + ["DE"] * 120,
                "wave": [40] * 240, "income_q": [1] * 240,
                "wgt": [1.0] * 240
            }), 100
        )
        self.assertEqual(len(strict), 240)
        self.assertEqual(diag["cells_excluded"], 0)

    def test_unweighted_model_fit_runs_without_WGT(self):
        rng = np.random.default_rng(20261209)
        rows = []
        for entity in range(80):
            entity_effect = rng.normal()
            for wave in range(4):
                u = rng.normal()
                d = rng.normal()
                rows.append({
                    "entity": f"R{entity}", "wave": wave,
                    "wgt": float(rng.uniform(0.5, 2.0)),
                    "c6120_next": 0.4 * u - 0.2 * d + entity_effect + rng.normal(),
                    "u_it": u, "d_loo": d
                })
        fit = model_fit(pd.DataFrame(rows), ["u_it", "d_loo"],
                        pooled=False, weighted=False)
        self.assertEqual(fit["status"], "estimated")
        self.assertEqual(fit["weight"], "unweighted")
        self.assertIn("u_it", fit["coefficients"])

    def test_temporal_interaction_model_estimates_slope_difference(self):
        rng = np.random.default_rng(20261210)
        rows = []
        for entity in range(120):
            entity_effect = rng.normal()
            for wave in range(8):
                u = rng.normal()
                late = float(wave >= 4)
                y = 0.5 * u - 0.7 * u * late + entity_effect + rng.normal(scale=0.5)
                rows.append({
                    "entity": f"R{entity}", "country_wave_time": wave,
                    "wgt": float(rng.uniform(0.5, 2.0)),
                    "c6120_next": y, "u_it": u, "u_it_late": u * late,
                    "d_loo": rng.normal()
                })
        fit = model_fit(
            pd.DataFrame(rows), ["u_it", "u_it_late", "d_loo"],
            pooled=True, weighted=True
        )
        self.assertEqual(fit["status"], "estimated")
        self.assertIn("u_it_late", fit["coefficients"])
        self.assertLess(fit["coefficients"]["u_it_late"]["estimate"], 0)

    def test_temporal_interaction_requires_minimum_waves_each_side(self):
        rows = []
        rng = np.random.default_rng(20261211)
        for country_idx, country in enumerate(["FR", "DE"]):
            for entity in range(20):
                entity_id = f"{country}-{entity}"
                entity_effect = rng.normal()
                for wave in range(30, 50):
                    u = rng.normal()
                    late = float(wave > 40)
                    y = 0.4 * u - 0.3 * u * late + entity_effect + rng.normal(scale=0.4)
                    rows.append({
                        "country": country, "entity": entity_id, "wave": wave,
                        "country_wave_time": (country_idx + 1) * 100 + wave,
                        "wgt": 1.0, "u_it": u, "c6120_next": y
                    })
        sample = pd.DataFrame(rows)
        fit = fit_temporal_interaction(sample, ["u_it"], 40)
        self.assertEqual(fit["status"], "estimated")
        self.assertIn("u_it_late", fit["model"]["coefficients"])
        robustness = temporal_interaction_robustness(sample, ["u_it"], 40)
        cutoff_40 = next(x for x in robustness["cutoff_sensitivity"]["results"]
                         if x["split_wave"] == 40)
        self.assertEqual(cutoff_40["status"], "estimated")
        self.assertEqual(set(robustness["leave_one_country_out"]["results"]), {"FR", "DE"})
        self.assertTrue(all(x["status"] == "estimated"
                            for x in robustness["leave_one_country_out"]["results"].values()))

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
