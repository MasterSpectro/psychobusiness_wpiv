import sys
import unittest
import json
from types import SimpleNamespace
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from selection_stability import run_selection_stability, _fit_single_task_lasso


class SelectionStabilityTests(unittest.TestCase):
    def test_small_null_audit_is_deterministic_and_bounded(self):
        kwargs = {
            "n": 90,
            "seeds": 2,
            "base_seed": 31415,
            "scenarios": ("null",),
            "penalty_ratios": (0.3,),
        }
        first = run_selection_stability(**kwargs)
        second = run_selection_stability(**kwargs)
        self.assertEqual(first, second)
        self.assertEqual(first["status"], "synthetic_selection_stability_stress_test")
        self.assertEqual(first["n_cells"], 1)
        cell = first["cells"][0]
        self.assertEqual(cell["convergence_rate"], 1.0)
        self.assertIsNone(cell["psychological_support_recall"])
        self.assertGreaterEqual(cell["psychological_false_positive_rate"], 0.0)
        self.assertLessEqual(cell["psychological_false_positive_rate"], 1.0)
        self.assertGreaterEqual(cell["mean_pairwise_jaccard"], 0.0)
        self.assertLessEqual(cell["mean_pairwise_jaccard"], 1.0)
        self.assertEqual(len(first["configuration_sha256"]), 64)

    def test_latent_proxies_are_not_scored_as_direct_support(self):
        result = run_selection_stability(
            n=90,
            seeds=2,
            base_seed=2718,
            scenarios=("shared_signal", "independent_dimensions"),
            penalty_ratios=(0.3,),
        )
        latent, direct = result["cells"]
        self.assertEqual(latent["support_type"], "latent_proxy_set_not_direct_support")
        self.assertIsNone(latent["psychological_support_recall"])
        self.assertIsNone(latent["psychological_false_positive_rate"])
        self.assertEqual(direct["support_type"], "direct_observed_support")
        self.assertIsNotNone(direct["psychological_support_recall"])
        self.assertIsNone(direct["psychological_false_positive_rate"])

    def test_factorial_grid_covers_declared_scenarios_and_penalties(self):
        result = run_selection_stability(
            n=90,
            seeds=3,
            base_seed=161803,
            scenarios=("null", "shared_signal", "independent_dimensions", "suppressor"),
            penalty_ratios=(0.03, 0.1, 0.3),
        )
        self.assertEqual(result["n_cells"], 12)
        self.assertEqual(
            {cell["scenario"] for cell in result["cells"]},
            {"null", "shared_signal", "independent_dimensions", "suppressor"},
        )
        self.assertEqual(
            {cell["penalty_ratio"] for cell in result["cells"]},
            {0.03, 0.1, 0.3},
        )
        self.assertTrue(all(cell["convergence_rate"] == 1.0 for cell in result["cells"]))
        self.assertTrue(all(len(cell["seed_records"]) == 3 for cell in result["cells"]))
        print("PPM_SELECTION_STABILITY_SUMMARY=" + json.dumps([
            {
                "scenario": cell["scenario"],
                "penalty_ratio": cell["penalty_ratio"],
                "mean_pairwise_jaccard": cell["mean_pairwise_jaccard"],
                "psychological_selection_frequency": cell["psychological_selection_frequency"],
                "psychological_support_recall": cell["psychological_support_recall"],
                "psychological_false_positive_rate": cell["psychological_false_positive_rate"],
                "mean_selected_group_count": cell["mean_selected_group_count"],
                "independent_lasso": {
                    "mean_pairwise_jaccard": cell["independent_lasso"]["mean_pairwise_jaccard"],
                    "psychological_selection_frequency": cell["independent_lasso"]["psychological_selection_frequency"],
                    "psychological_support_recall": cell["independent_lasso"]["psychological_support_recall"],
                    "psychological_false_positive_rate": cell["independent_lasso"]["psychological_false_positive_rate"],
                    "mean_selected_group_count": cell["independent_lasso"]["mean_selected_group_count"],
                },
            }
            for cell in result["cells"]
        ], sort_keys=True))

    def test_independent_lasso_matches_one_feature_closed_form(self):
        rows = []
        for index in range(80):
            x = (index - 39.5) / 10.0
            rows.append(SimpleNamespace(
                belief_confidence=x,
                outcome_economic=2.0 * x,
            ))
        beta, lam, iterations, converged, kkt = _fit_single_task_lasso(
            rows, ("belief_confidence",), "outcome_economic", 0.2
        )
        self.assertTrue(converged)
        self.assertGreater(iterations, 0)
        self.assertGreater(lam, 0.0)
        self.assertLessEqual(kkt, 1e-7)
        x_scale = (sum(row.belief_confidence ** 2 for row in rows) / len(rows)) ** 0.5
        self.assertAlmostEqual(beta[0], 1.6 * x_scale, places=6)

    def test_group_and_independent_lasso_both_report_convergence(self):
        result = run_selection_stability(
            n=90, seeds=2, base_seed=12345,
            scenarios=("null",), penalty_ratios=(0.3,),
        )
        cell = result["cells"][0]
        self.assertEqual(cell["group_lasso"]["convergence_rate"], 1.0)
        self.assertEqual(cell["independent_lasso"]["convergence_rate"], 1.0)
        self.assertGreaterEqual(
            cell["independent_lasso"]["psychological_false_positive_rate"], 0.0
        )
        self.assertLessEqual(
            cell["independent_lasso"]["psychological_false_positive_rate"], 1.0
        )

    def test_noise_and_collinearity_sensitivity_grid(self):
        settings = ((0.5, 0.5), (0.5, 1.5), (1.5, 0.5), (1.5, 1.5))
        reports = []
        for loading, noise in settings:
            reports.append(run_selection_stability(
                n=90,
                seeds=2,
                base_seed=424242,
                scenarios=("null", "independent_dimensions"),
                penalty_ratios=(0.1,),
                latent_loading_scale=loading,
                psych_noise_scale=noise,
            ))
        cells = [cell for report in reports for cell in report["cells"]]
        self.assertEqual(len(cells), 8)
        self.assertEqual(len({report["configuration_sha256"] for report in reports}), 4)
        self.assertTrue(all(cell["convergence_rate"] == 1.0 for cell in cells))
        self.assertTrue(all(
            cell["independent_lasso"]["convergence_rate"] == 1.0
            for cell in cells
        ))
        print("PPM_DGP_SENSITIVITY_SUMMARY=" + json.dumps([
            {
                "scenario": cell["scenario"],
                "latent_loading_scale": cell["latent_loading_scale"],
                "psych_noise_scale": cell["psych_noise_scale"],
                "group_lasso": {
                    "jaccard": cell["group_lasso"]["mean_pairwise_jaccard"],
                    "psych_selection": cell["group_lasso"]["psychological_selection_frequency"],
                    "recall": cell["group_lasso"]["psychological_support_recall"],
                    "false_positive_rate": cell["group_lasso"]["psychological_false_positive_rate"],
                },
                "independent_lasso": {
                    "jaccard": cell["independent_lasso"]["mean_pairwise_jaccard"],
                    "psych_selection": cell["independent_lasso"]["psychological_selection_frequency"],
                    "recall": cell["independent_lasso"]["psychological_support_recall"],
                    "false_positive_rate": cell["independent_lasso"]["psychological_false_positive_rate"],
                },
            }
            for cell in cells
        ], sort_keys=True))

    def test_rejects_invalid_stability_design(self):
        with self.assertRaises(ValueError):
            run_selection_stability(n=79, seeds=2)
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=1)
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=2, scenarios=("unknown",))
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=2, penalty_ratios=(0.0,))
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=2, selection_threshold=float("nan"))
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=2, psych_noise_scale=0.0)
        with self.assertRaises(ValueError):
            run_selection_stability(n=90, seeds=2, latent_loading_scale=float("nan"))


if __name__ == "__main__":
    unittest.main()
