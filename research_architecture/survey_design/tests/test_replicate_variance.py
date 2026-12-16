import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE.parents[2] / "predictive_mathematics"))

from replicate_variance import replicate_covariance, fit_weighted_ols_with_replicates


class ReplicateVarianceTests(unittest.TestCase):
    def test_known_full_estimate_center_covariance(self):
        result = replicate_covariance(
            [1.0, 2.0],
            [[1.1, 2.1], [0.9, 1.9]],
            scale=0.5,
            rscales=[1.0, 1.0],
            center="full_estimate",
        )
        self.assertAlmostEqual(result["variance_covariance"][0][0], 0.01)
        self.assertAlmostEqual(result["variance_covariance"][1][1], 0.01)
        self.assertAlmostEqual(result["variance_covariance"][0][1], 0.01)
        self.assertAlmostEqual(result["standard_errors"][0], 0.1)
        self.assertEqual(result["n_replicates"], 2)

    def test_replicate_mean_center_is_explicit(self):
        full_center = replicate_covariance(
            [0.0], [[1.0], [3.0]], scale=1.0,
            rscales=[1.0, 1.0], center="full_estimate",
        )
        replicate_center = replicate_covariance(
            [0.0], [[1.0], [3.0]], scale=1.0,
            rscales=[1.0, 1.0], center="replicate_mean",
        )
        self.assertAlmostEqual(full_center["standard_errors"][0], 10.0 ** 0.5)
        self.assertAlmostEqual(replicate_center["standard_errors"][0], 2.0 ** 0.5)

    def test_replicate_covariance_rejects_invalid_design_metadata(self):
        with self.assertRaises(ValueError):
            replicate_covariance([1.0], [[1.1]], scale=1.0, rscales=[1.0], center="full_estimate")
        with self.assertRaises(ValueError):
            replicate_covariance([1.0], [[1.1], [0.9]], scale=-1.0, rscales=[1.0, 1.0], center="full_estimate")
        with self.assertRaises(ValueError):
            replicate_covariance([1.0], [[1.1], [0.9]], scale=1.0, rscales=[1.0], center="full_estimate")
        with self.assertRaises(ValueError):
            replicate_covariance([1.0], [[1.1], [0.9]], scale=1.0, rscales=[1.0, -1.0], center="full_estimate")
        with self.assertRaises(ValueError):
            replicate_covariance([1.0], [[1.1], [0.9]], scale=1.0, rscales=[1.0, 1.0], center="automatic")

    def test_weighted_ols_replicates_return_design_based_variance(self):
        pairs = [(0, 1.0), (1, 2.0), (2, 2.0), (3, 4.0), (4, 4.0), (5, 6.0)]
        rows = [SimpleNamespace(x=float(x), target_next=float(y)) for x, y in pairs]
        full_weights = [1.0] * len(rows)
        replicate_weights = [
            [2.0, 0.0, 1.0, 1.0, 1.0, 1.0],
            [1.0, 1.0, 1.0, 1.0, 0.0, 2.0],
            [1.0, 2.0, 0.0, 2.0, 1.0, 1.0],
        ]
        result = fit_weighted_ols_with_replicates(
            rows,
            ("x",),
            full_weights,
            replicate_weights,
            scale=1.0 / 3.0,
            rscales=[1.0, 1.0, 1.0],
            center="full_estimate",
            replicate_method="user_defined_test_design",
        )
        self.assertEqual(result["replicate_method"], "user_defined_test_design")
        self.assertEqual(result["n_replicates"], 3)
        self.assertEqual(len(result["standard_errors"]), 2)
        self.assertGreater(result["standard_errors"][1], 0.0)

    def test_identical_replicates_have_zero_variance(self):
        pairs = [(0, 1.0), (1, 2.0), (2, 2.0), (3, 4.0), (4, 4.0), (5, 6.0)]
        rows = [SimpleNamespace(x=float(x), target_next=float(y)) for x, y in pairs]
        weights = [1.0] * len(rows)
        result = fit_weighted_ols_with_replicates(
            rows, ("x",), weights, [weights, weights, weights],
            scale=1.0 / 3.0, rscales=[1.0, 1.0, 1.0],
            center="full_estimate", replicate_method="identical_replicates",
        )
        self.assertAlmostEqual(result["standard_errors"][0], 0.0)
        self.assertAlmostEqual(result["standard_errors"][1], 0.0)

    def test_method_and_replicate_counts_are_required(self):
        pairs = [(0, 1.0), (1, 2.0), (2, 2.0), (3, 4.0), (4, 4.0), (5, 6.0)]
        rows = [SimpleNamespace(x=float(x), target_next=float(y)) for x, y in pairs]
        weights = [1.0] * len(rows)
        with self.assertRaises(ValueError):
            fit_weighted_ols_with_replicates(
                rows, ("x",), weights, [weights, weights],
                scale=1.0, rscales=[1.0, 1.0],
                center="full_estimate", replicate_method="",
            )
        with self.assertRaises(ValueError):
            fit_weighted_ols_with_replicates(
                rows, ("x",), weights, [weights],
                scale=1.0, rscales=[1.0],
                center="full_estimate", replicate_method="test",
            )


if __name__ == "__main__":
    unittest.main()
