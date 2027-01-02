import unittest

from research_architecture.predictive_mathematics.diebold_mariano import (
    _student_t_two_sided_p_value, diebold_mariano,
)


def make_records(baseline_errors, candidate_errors, *, horizon=1):
    rows = []
    for model, errors in (("BASE", baseline_errors), ("CANDIDATE", candidate_errors)):
        for i, error in enumerate(errors):
            actual = 100.0 + i
            rows.append({
                "model_id": model, "target_id": "target",
                "origin": f"origin-{i:02d}", "valid_time": f"2025-{i + 1:02d}-01",
                "horizon": horizon, "actual": actual, "predicted": actual - error,
            })
    return rows


class DieboldMarianoTests(unittest.TestCase):
    def test_candidate_with_lower_squared_loss_has_positive_gain(self):
        rows = make_records(
            [2.0, 2.2, 1.8, 2.1, 1.9, 2.0, 2.1, 1.9, 2.0, 2.2, 1.8, 2.1],
            [0.5, 0.7, 0.4, 0.6, 0.5, 0.4, 0.7, 0.5, 0.6, 0.4, 0.5, 0.6],
        )
        result = diebold_mariano(rows, baseline_model="BASE")
        item = result["cells"][0]["candidates"][0]
        self.assertGreater(item["mean_loss_differential_baseline_minus_candidate"], 0)
        self.assertTrue(item["candidate_improves_mean_loss"])
        self.assertEqual(item["hac_lags"], 0)
        self.assertEqual(result["p_value_method"], "two_sided_student_t_df_n_minus_1_after_HLN_correction")
        self.assertGreaterEqual(item["p_value_two_sided"], 0.0)
        self.assertLessEqual(item["p_value_two_sided"], 1.0)

    def test_student_t_tail_probability_matches_reference_value(self):
        self.assertAlmostEqual(
            _student_t_two_sided_p_value(1.0, 10), 0.340893132302057, places=10
        )

    def test_without_hln_uses_asymptotic_normal_reference(self):
        rows = make_records([2.0, 2.2, 1.8, 2.1, 1.9, 2.0, 2.1, 1.9],
                            [0.5, 0.7, 0.4, 0.6, 0.5, 0.4, 0.7, 0.5])
        result = diebold_mariano(rows, baseline_model="BASE",
                                 small_sample_correction=False)
        self.assertEqual(result["p_value_method"], "two_sided_asymptotic_standard_normal")

    def test_worse_candidate_has_negative_mean_loss_differential(self):
        rows = make_records([0.3] * 12, [2.0] * 12)
        item = diebold_mariano(rows, baseline_model="BASE", loss="absolute")["cells"][0]["candidates"][0]
        self.assertLess(item["mean_loss_differential_baseline_minus_candidate"], 0)

    def test_chronological_order_is_independent_of_input_order(self):
        rows = make_records(
            [2, 2.1, 1.9, 2.2, 2, 1.8, 2.1, 2, 1.9, 2.2, 2, 1.8],
            [0.5, 0.7, 0.4, 0.6, 0.5, 0.4, 0.7, 0.5, 0.6, 0.4, 0.5, 0.6],
        )
        args = {"baseline_model": "BASE", "loss": "squared"}
        self.assertEqual(diebold_mariano(rows, **args), diebold_mariano(list(reversed(rows)), **args))

    def test_overlap_horizon_requires_at_least_h_minus_one_lags(self):
        rows = make_records([1.0 + i / 10 for i in range(12)],
                            [0.5 + i / 20 for i in range(12)], horizon=3)
        with self.assertRaisesRegex(ValueError, "at least horizon - 1"):
            diebold_mariano(rows, baseline_model="BASE", hac_lags=0)
        item = diebold_mariano(rows, baseline_model="BASE")["cells"][0]["candidates"][0]
        self.assertEqual(item["hac_lags"], 2)

    def test_rejects_lag_not_smaller_than_sample(self):
        rows = make_records([1.0] * 8, [0.5] * 8, horizon=2)
        with self.assertRaisesRegex(ValueError, "smaller than"):
            diebold_mariano(rows, baseline_model="BASE", hac_lags=8)

    def test_rejects_invalid_loss(self):
        with self.assertRaisesRegex(ValueError, "loss must be"):
            diebold_mariano(make_records([1.0] * 8, [0.5] * 8),
                            baseline_model="BASE", loss="mape")

    def test_holm_adjustment_is_applied_across_candidate_family(self):
        rows = make_records(
            [2.0, 2.2, 1.8, 2.1, 1.9, 2.0, 2.1, 1.9, 2.0, 2.2, 1.8, 2.1],
            [0.5, 0.7, 0.4, 0.6, 0.5, 0.4, 0.7, 0.5, 0.6, 0.4, 0.5, 0.6],
        )
        alt = []
        for row in rows:
            if row["model_id"] == "CANDIDATE":
                copy = dict(row)
                copy["model_id"] = "ALTERNATIVE"
                copy["predicted"] = copy["actual"] - (0.8 + (int(copy["origin"][-2:]) % 3) / 10)
                alt.append(copy)
        result = diebold_mariano(
            rows + alt, baseline_model="BASE", multiplicity_correction="holm"
        )
        candidates = result["cells"][0]["candidates"]
        self.assertEqual(result["multiplicity_correction"], "holm")
        self.assertEqual(len(candidates), 2)
        for candidate in candidates:
            self.assertIsNotNone(candidate["p_value_holm_adjusted"])
            self.assertGreaterEqual(
                candidate["p_value_holm_adjusted"], candidate["p_value_two_sided"]
            )

    def test_rejects_unknown_multiplicity_correction(self):
        rows = make_records([1.0] * 8, [0.5] * 8)
        with self.assertRaisesRegex(ValueError, "multiplicity_correction"):
            diebold_mariano(rows, baseline_model="BASE", multiplicity_correction="bonferroni")

    def test_rejects_invalid_significance_level(self):
        rows = make_records([1.0] * 8, [0.5] * 8)
        with self.assertRaisesRegex(ValueError, "significance_level"):
            diebold_mariano(rows, baseline_model="BASE", significance_level=1.0)

    def test_zero_variance_is_flagged_instead_of_dividing_by_zero(self):
        rows = make_records([2.0] * 10, [1.0] * 10)
        item = diebold_mariano(rows, baseline_model="BASE")["cells"][0]["candidates"][0]
        self.assertEqual(item["variance_status"], "degenerate_zero_hac_variance")
        self.assertIsNone(item["p_value_two_sided"])
        self.assertIsNone(item["reject_equal_predictive_accuracy_at_nominal_level"])

    def test_rejects_unpaired_forecasts(self):
        rows = make_records([1.0] * 8, [0.5] * 8)
        rows = [r for r in rows if not (
            r["model_id"] == "CANDIDATE" and r["origin"] == "origin-00"
        )]
        with self.assertRaisesRegex(ValueError, "origins differ"):
            diebold_mariano(rows, baseline_model="BASE")


if __name__ == "__main__":
    unittest.main()
