import unittest

from research_architecture.predictive_mathematics.statistical_evidence import statistical_evidence


def fixture():
    rows = []
    for model, errors in {
        "NAIVE": [1.0] * 12,
        "BETTER": [0.3, 0.4, 0.5, 0.4, 0.5, 0.4, 0.5, 0.4, 0.5, 0.4, 0.5, 0.4],
        "WORSE": [1.8] * 12,
    }.items():
        for i, error in enumerate(errors):
            actual = 10.0 + i
            rows.append({
                "model_id": model, "target_id": "target", "origin": f"o{i:02d}",
                "valid_time": f"2026-{(i // 28) + 1:02d}-{(i % 28) + 1:02d}",
                "horizon": 1, "actual": actual, "predicted": actual - error,
            })
    return rows


class StatisticalEvidenceTests(unittest.TestCase):
    def test_positive_gain_for_better_model_and_negative_for_worse(self):
        result = statistical_evidence(
            fixture(), baseline_model="NAIVE", evidence_class="synthetic",
            n_bootstrap=300, block_length=3,
        )
        models = {x["model_id"]: x for x in result["cells"][0]["models"]}
        self.assertGreater(models["BETTER"]["observed_mae_gain"], 0)
        self.assertLess(models["WORSE"]["observed_mae_gain"], 0)
        self.assertEqual(len(models["BETTER"]["mae_gain_interval"]), 2)

    def test_reproducible_with_fixed_seed(self):
        args = dict(baseline_model="NAIVE", evidence_class="synthetic",
                    n_bootstrap=250, block_length=2, random_seed=77)
        a = statistical_evidence(fixture(), **args)
        b = statistical_evidence(fixture(), **args)
        self.assertEqual(a, b)

    def test_separates_synthetic_from_empirical_claims(self):
        result = statistical_evidence(
            fixture(), baseline_model="NAIVE", evidence_class="empirical",
            n_bootstrap=200,
        )
        self.assertIn("unverified", result["interpretation_guard"])

    def test_rejects_invalid_bootstrap_settings(self):
        with self.assertRaisesRegex(ValueError, "n_bootstrap"):
            statistical_evidence(fixture(), baseline_model="NAIVE",
                                 evidence_class="synthetic", n_bootstrap=20)
        with self.assertRaisesRegex(ValueError, "block_length"):
            statistical_evidence(fixture(), baseline_model="NAIVE",
                                 evidence_class="synthetic", block_length=0)

    def test_rejects_unpaired_records_through_shared_comparator(self):
        rows = fixture()
        rows = [r for r in rows if not (r["model_id"] == "BETTER" and r["origin"] == "o00")]
        with self.assertRaisesRegex(ValueError, "origins differ"):
            statistical_evidence(rows, baseline_model="NAIVE",
                                 evidence_class="synthetic", n_bootstrap=200)


    def test_bootstrap_order_uses_valid_time_not_origin_labels_or_input_order(self):
        rows = fixture()
        renamed = []
        for row in rows:
            copy = dict(row)
            index = int(copy["origin"][1:])
            copy["origin"] = f"z{12 - index:02d}"
            renamed.append(copy)
        args = dict(
            baseline_model="NAIVE", evidence_class="synthetic",
            n_bootstrap=250, block_length=3, random_seed=19,
        )
        original = statistical_evidence(rows, **args)
        shuffled = statistical_evidence(list(reversed(renamed)), **args)
        self.assertEqual(original["cells"][0]["models"], shuffled["cells"][0]["models"])

    def test_rejects_block_length_larger_than_paired_sample(self):
        with self.assertRaisesRegex(ValueError, "cannot exceed"):
            statistical_evidence(
                fixture(), baseline_model="NAIVE", evidence_class="synthetic",
                n_bootstrap=200, block_length=13,
            )


if __name__ == "__main__":
    unittest.main()
