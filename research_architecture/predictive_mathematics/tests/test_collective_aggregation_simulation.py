import math
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from collective_aggregation_simulation import (
    SCENARIOS, run_monte_carlo, simulate_aggregate,
)


class CollectiveAggregationSimulationTests(unittest.TestCase):
    def test_reproducible_for_fixed_seed(self):
        first = simulate_aggregate(n_individuals=20, periods=80, seed=7)
        second = simulate_aggregate(n_individuals=20, periods=80, seed=7)
        self.assertEqual(first, second)

    def test_independent_aggregation_variance_tracks_inverse_population(self):
        small = simulate_aggregate(n_individuals=20, periods=12000, seed=11)
        large = simulate_aggregate(n_individuals=200, periods=12000, seed=12)
        self.assertAlmostEqual(small["theoretical_aggregate_variance"], 1 / 20)
        self.assertAlmostEqual(large["theoretical_aggregate_variance"], 1 / 200)
        self.assertLess(large["empirical_aggregate_variance"], small["empirical_aggregate_variance"])

    def test_population_common_shock_leaves_nonzero_variance_floor(self):
        result = simulate_aggregate(
            n_individuals=400, periods=12000, seed=13,
            scenario="population_common_shock",
        )
        self.assertAlmostEqual(result["theoretical_aggregate_variance"], 0.6 + 1 / 400)
        self.assertGreater(result["empirical_aggregate_variance"], 0.5)

    def test_cluster_shocks_are_not_removed_by_individual_count_alone(self):
        result = simulate_aggregate(
            n_individuals=200, periods=12000, seed=14,
            scenario="cluster_common_shocks", groups=10,
        )
        self.assertAlmostEqual(result["theoretical_aggregate_variance"], 0.4 / 10 + 1 / 200)
        self.assertGreater(result["empirical_aggregate_variance"], 0.02)

    def test_heterogeneous_loading_formula_is_reported(self):
        result = simulate_aggregate(
            n_individuals=120, periods=12000, seed=15,
            scenario="heterogeneous_loadings",
        )
        expected = 0.5 * result["mean_factor_loading"] ** 2 + 1 / 120
        self.assertAlmostEqual(result["theoretical_aggregate_variance"], expected)
        self.assertGreater(result["empirical_aggregate_variance"], 0.05)

    def test_common_shock_break_is_reported_by_regime(self):
        result = simulate_aggregate(
            n_individuals=200, periods=12000, seed=16,
            scenario="common_shock_variance_break",
        )
        self.assertLess(result["pre_break_theoretical_variance"],
                        result["post_break_theoretical_variance"])
        self.assertLess(result["pre_break_variance"], result["post_break_variance"])

    def test_multiseed_grid_retains_seed_level_results(self):
        result = run_monte_carlo(
            seeds=3, individuals=(20, 40), periods=80,
            scenarios=("idiosyncratic_only", "population_common_shock"),
        )
        self.assertEqual(result["n_cells"], 4)
        self.assertEqual(result["seeds_per_cell"], 3)
        self.assertEqual(len(result["cells"][0]["seed_level_variances"]), 3)
        self.assertEqual(result["status"], "synthetic_diagnostic_only")

    def test_monte_carlo_uses_valid_group_partition_for_nondivisible_request(self):
        result = run_monte_carlo(
            seeds=2, individuals=(12,), periods=40,
            scenarios=("cluster_common_shocks",), groups=10,
        )
        self.assertEqual(result["n_cells"], 1)
        self.assertAlmostEqual(
            result["cells"][0]["theoretical_aggregate_variance"],
            0.4 / 6 + 1 / 12,
        )

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            simulate_aggregate(n_individuals=1)
        with self.assertRaises(ValueError):
            simulate_aggregate(periods=10)
        with self.assertRaises(ValueError):
            simulate_aggregate(scenario="unknown")
        with self.assertRaises(ValueError):
            run_monte_carlo(seeds=1)


if __name__ == "__main__":
    unittest.main()
