import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from sensitivity_benchmark import distribution_summary, run_sensitivity, run_final_holdout


class PPMSensitivityBenchmarkTests(unittest.TestCase):
    def test_distribution_summary_reports_quantiles(self):
        result = distribution_summary([0.0, 10.0])
        self.assertEqual(result["mean"], 5.0)
        self.assertEqual(result["median"], 5.0)
        self.assertEqual(result["q05"], 0.5)
        self.assertEqual(result["q95"], 9.5)

    def test_small_sensitivity_grid_is_deterministic(self):
        kwargs = {
            "seeds": 2,
            "sizes": (80,),
            "base_seed": 23,
            "step": 10,
            "effect_levels": (0.0, 1.0),
            "noise_levels": (0.0, 1.0),
        }
        first = run_sensitivity(**kwargs)
        second = run_sensitivity(**kwargs)
        self.assertEqual(first, second)
        self.assertEqual(len(first["results"]), 20)
        self.assertEqual(first["design"]["step"], 10)
        self.assertTrue(all(cell["seeds"] == 2 for cell in first["results"]))

    def test_final_holdout_is_independent_and_complete(self):
        result = run_final_holdout(seeds=2, sizes=(80,), base_seed=41)
        self.assertEqual(len(result["results"]), 6)
        for cell in result["results"]:
            self.assertEqual(cell["n_train"], 64)
            self.assertEqual(cell["n_test"], 16)
            self.assertEqual(
                set(cell["model_metrics"]),
                {"NAIVE_PERSISTENCE", "M0", "M1", "M2", "M3"},
            )
            self.assertIn("M3_vs_M0", cell["gain_summaries"])

    def test_invalid_grid_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            run_sensitivity(seeds=0, sizes=(80,))
        with self.assertRaises(ValueError):
            run_sensitivity(seeds=2, sizes=(80,), step=0)
        with self.assertRaises(ValueError):
            run_sensitivity(seeds=2, sizes=(80,), effect_levels=())
        with self.assertRaises(ValueError):
            run_final_holdout(seeds=2, sizes=(80,), holdout_fraction=0.05)


if __name__ == "__main__":
    unittest.main()
