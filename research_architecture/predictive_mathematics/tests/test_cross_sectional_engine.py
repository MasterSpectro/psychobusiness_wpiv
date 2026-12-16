import sys
import unittest
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from cross_sectional_engine import evaluate_grouped_holdout, grouped_stratified_split


def synthetic_survey(n_groups=24, per_group=8):
    rng = Random(44)
    rows = []
    for g in range(n_groups):
        stratum = "urban" if g % 2 == 0 else "rural"
        group_effect = rng.gauss(0, 0.5)
        for j in range(per_group):
            x = rng.gauss(0, 1)
            psych = rng.gauss(0, 1)
            target = 0.5*x + 0.7*psych + group_effect + rng.gauss(0, 0.4)
            rows.append({
                "psu": f"psu-{g}", "stratum": stratum,
                "weight": 0.5 + rng.random()*2,
                "socio": x, "belief": psych, "target": target,
            })
    return rows


class CrossSectionalEngineTests(unittest.TestCase):
    def test_group_split_never_splits_psus(self):
        rows = synthetic_survey()
        split = grouped_stratified_split(
            rows, group_field="psu", stratum_field="stratum",
            test_fraction=0.25, seed=11,
        )
        self.assertFalse(set(split["train_groups"]) & set(split["test_groups"]))
        self.assertEqual(len(split["train"])+len(split["test"]), len(rows))
        self.assertTrue(split["test_groups"])

    def test_weighted_grouped_evaluation_is_reproducible_and_common_sample(self):
        rows = synthetic_survey()
        kwargs = dict(
            feature_blocks={"M0": ("socio",), "M1": ("socio", "belief")},
            targets=("target",), group_field="psu", stratum_field="stratum",
            weight_field="weight", seeds=(1, 2), single_feature_block=("belief",),
        )
        first = evaluate_grouped_holdout(rows, **kwargs)
        second = evaluate_grouped_holdout(rows, **kwargs)
        self.assertEqual(first, second)
        self.assertEqual(first["status"], "completed_grouped_cross_sectional_validation")
        self.assertEqual(first["n_rows"], len(rows))
        self.assertIn("SINGLE_BELIEF", first["feature_blocks"])
        for run in first["runs"]:
            self.assertEqual(run["n_train"]+run["n_test"], len(rows))
            self.assertFalse(set(run["train_groups"]) & set(run["test_groups"]))


    def test_uniform_weight_rescaling_preserves_weighted_ridge_results(self):
        rows = synthetic_survey()
        scaled = [dict(row, weight=row["weight"] * 10.0) for row in rows]
        kwargs = dict(
            feature_blocks={"M0": ("socio",), "M1": ("socio", "belief")},
            targets=("target",), group_field="psu", stratum_field="stratum",
            weight_field="weight", seeds=(11, 12),
        )
        original = evaluate_grouped_holdout(rows, **kwargs)
        rescaled = evaluate_grouped_holdout(scaled, **kwargs)
        self.assertEqual(
            [run["test_groups"] for run in original["runs"]],
            [run["test_groups"] for run in rescaled["runs"]],
        )
        for left, right in zip(original["runs"], rescaled["runs"]):
            for model in ("M0", "M1"):
                self.assertAlmostEqual(
                    left["models"][model]["target"]["weighted_rmse"],
                    right["models"][model]["target"]["weighted_rmse"],
                    places=10,
                )
                self.assertAlmostEqual(
                    left["models"][model]["target"]["ridge_penalty"],
                    right["models"][model]["target"]["ridge_penalty"],
                    places=12,
                )

    def test_rejects_invalid_weights_and_nonfinite_values(self):
        rows = synthetic_survey()
        rows[0]["weight"] = 0
        with self.assertRaises(ValueError):
            evaluate_grouped_holdout(
                rows, feature_blocks={"M0": ("socio",)}, targets=("target",),
                group_field="psu", stratum_field="stratum", weight_field="weight",
            )
        rows = synthetic_survey()
        rows[0]["belief"] = float("nan")
        with self.assertRaises(ValueError):
            evaluate_grouped_holdout(
                rows, feature_blocks={"M0": ("socio",), "M1": ("belief",)},
                targets=("target",), group_field="psu", stratum_field="stratum",
                weight_field="weight",
            )

    def test_multioutcome_score_is_separate_and_joint(self):
        rows = synthetic_survey()
        for row in rows:
            row["target2"] = -0.3*row["socio"] + 0.2*row["belief"]
        result = evaluate_grouped_holdout(
            rows, feature_blocks={"M0": ("socio",), "M1": ("socio", "belief")},
            targets=("target", "target2"), group_field="psu",
            stratum_field="stratum", weight_field="weight", seeds=(9,),
        )
        self.assertIn("target", result["runs"][0]["models"]["M1"])
        self.assertIn("target2", result["runs"][0]["models"]["M1"])
        self.assertIn("normalized_joint_rmse", result["runs"][0]["models"]["M1"])


if __name__ == "__main__":
    unittest.main()
