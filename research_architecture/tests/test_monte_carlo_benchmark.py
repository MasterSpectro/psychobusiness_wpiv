import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "predictive_mathematics"))
from monte_carlo_benchmark import quantile, summarize, run

class MonteCarloBenchmarkTests(unittest.TestCase):
    def test_quantile_interpolates(self):
        self.assertAlmostEqual(quantile([0, 10], 0.5), 5.0)

    def test_summary_uses_positive_gain_frequency(self):
        result = summarize([-1.0, 0.0, 1.0, 2.0])
        self.assertAlmostEqual(result["positive_gain_rate"], 0.5)
        self.assertAlmostEqual(result["median"], 0.5)

    def test_small_run_is_complete_and_deterministic(self):
        a = run(seeds=2, sizes=(80,), base_seed=17, min_train_fraction=0.4, step=20)
        b = run(seeds=2, sizes=(80,), base_seed=17, min_train_fraction=0.4, step=20)
        self.assertEqual(a, b)
        self.assertEqual(len(a["results"]), 6)
        self.assertEqual(a["design"]["seeds"], 2)

if __name__ == "__main__":
    unittest.main()
