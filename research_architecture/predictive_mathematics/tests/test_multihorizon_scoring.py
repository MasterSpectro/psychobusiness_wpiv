import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multihorizon_scoring import score_multihorizon_comparison


def feature(feature_id):
    return {
        "feature_id": feature_id, "source_id": "fixture",
        "source_version": "v1", "reference_period_end": "2019-12-31",
        "availability_date": "2020-01-15", "date_quality": "exact",
    }


def build_fixture(n=12):
    cases = []
    for horizon in (12, 24):
        for i in range(n):
            year = 2020 + i
            end_year = year + horizon // 12
            cases.append({
                "case_id": f"h{horizon}-c{i}",
                "origin_date": f"{year:04d}-02-01",
                "horizon_months": horizon,
                "target_period_start": f"{year:04d}-03-01",
                "target_period_end": f"{end_year:04d}-01-31",
                "target_feature_id": "y",
                "feature_metadata": [feature("x"), feature("psych")],
            })
    runs = {}
    for model in ("B0", "B1", "P1"):
        runs[model] = []
        for case in cases:
            # Actual is fixed across models; P1 has lower error in this fixture.
            i = int(case["case_id"].split("c")[1])
            actual = float(i + 1)
            error = 2.0 if model == "B0" else (1.5 if model == "B1" else 0.5)
            runs[model].append({
                "case_id": case["case_id"],
                "feature_ids": ["x"] if model in ("B0", "B1") else ["x", "psych"],
                "prediction": actual + error,
                "actual": actual,
            })
    return cases, runs


class MultiHorizonScoringTests(unittest.TestCase):
    def test_scores_are_separate_by_horizon_and_skill_is_paired(self):
        cases, runs = build_fixture()
        result = score_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24),
            reference_models=("B0", "B1"), bootstrap_replicates=200,
        )
        self.assertEqual(result["status"], "completed_descriptive_scoring")
        self.assertEqual(result["horizons"]["12"]["n_cases"], 12)
        self.assertEqual(result["horizons"]["24"]["n_cases"], 12)
        self.assertAlmostEqual(
            result["horizons"]["12"]["comparisons"]["P1"]["B0"]["skill_score"],
            0.75,
        )
        self.assertLess(
            result["horizons"]["12"]["comparisons"]["P1"]["B0"]["candidate_minus_reference"],
            0,
        )
        self.assertEqual(
            result["horizons"]["12"]["comparisons"]["P1"]["B0"]["uncertainty"]["status"],
            "computed_circular_moving_block_bootstrap",
        )

    def test_too_few_origins_withholds_interval_not_point_scores(self):
        cases, runs = build_fixture(n=6)
        result = score_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24),
            reference_models=("B0",), bootstrap_replicates=200,
        )
        interval = result["horizons"]["12"]["comparisons"]["P1"]["B0"]["uncertainty"]
        self.assertEqual(interval["status"], "unavailable_insufficient_origins")
        self.assertEqual(result["status"], "completed_descriptive_scoring")

    def test_inconsistent_samples_are_rejected_before_scoring(self):
        cases, runs = build_fixture()
        runs["P1"] = runs["P1"][:-1]
        result = score_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24),
            reference_models=("B0",), bootstrap_replicates=200,
        )
        self.assertEqual(result["status"], "rejected")

    def test_zero_error_reference_has_undefined_skill_not_division_error(self):
        cases, runs = build_fixture()
        for row in runs["B0"]:
            row["prediction"] = row["actual"]
        result = score_multihorizon_comparison(
            cases=cases, model_runs=runs, horizons=(12, 24),
            reference_models=("B0",), bootstrap_replicates=200,
        )
        self.assertIsNone(result["horizons"]["12"]["comparisons"]["P1"]["B0"]["skill_score"])

    def test_bootstrap_rejects_too_few_replicates(self):
        cases, runs = build_fixture()
        with self.assertRaises(ValueError):
            score_multihorizon_comparison(
                cases=cases, model_runs=runs, horizons=(12, 24),
                reference_models=("B0",), bootstrap_replicates=100,
            )


if __name__ == "__main__":
    unittest.main()
