import math
import unittest

from research_architecture.predictive_mathematics.forecast_comparison import compare_forecasts
from research_architecture.predictive_mathematics.multivariate_engine import (
    evaluate_multivariate, generate_multivariate_panel,
)


def fixture():
    rows = []
    actuals = [10.0, 12.0, 11.0]
    for model, predictions in {
        "PERSISTENCE": [9.0, 10.0, 12.0],
        "PPM_V2": [10.0, 11.0, 11.5],
    }.items():
        for i, (actual, predicted) in enumerate(zip(actuals, predictions)):
            rows.append({
                "model_id": model, "target_id": "consumer_confidence",
                "origin": f"o{i}", "valid_time": f"t{i+1}", "horizon": 1,
                "actual": actual, "predicted": predicted,
            })
    return rows


class PairedForecastComparisonTests(unittest.TestCase):
    def test_scores_models_on_exact_common_origins(self):
        result = compare_forecasts(fixture(), baseline_model="PERSISTENCE")
        cell = result["cells"][0]
        self.assertEqual(cell["n_common_origins"], 3)
        self.assertEqual(cell["scores"]["PERSISTENCE"]["n_forecasts"], 3)
        self.assertEqual(cell["scores"]["PPM_V2"]["n_forecasts"], 3)
        self.assertGreater(cell["paired_gains"]["PPM_V2"]["mae_gain_vs_baseline"], 0)
        self.assertGreater(cell["paired_gains"]["PPM_V2"]["rmse_gain_vs_baseline"], 0)

    def test_gain_sign_is_negative_when_candidate_is_worse(self):
        rows = fixture()
        for row in rows:
            if row["model_id"] == "PPM_V2":
                row["predicted"] = row["actual"] + 5
        result = compare_forecasts(rows, baseline_model="PERSISTENCE")
        self.assertLess(result["cells"][0]["paired_gains"]["PPM_V2"]["mae_gain_vs_baseline"], 0)

    def test_rejects_non_common_origins(self):
        rows = fixture()[:-1]
        with self.assertRaisesRegex(ValueError, "forecast origins differ"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_rejects_duplicate_model_origin(self):
        rows = fixture()
        rows.append(dict(rows[0]))
        with self.assertRaisesRegex(ValueError, "duplicate forecast"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_rejects_actual_mismatch_between_models(self):
        rows = fixture()
        rows[-1]["actual"] += 1
        with self.assertRaisesRegex(ValueError, "actual value mismatch"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_rejects_valid_time_mismatch_between_models(self):
        rows = fixture()
        rows[-1]["valid_time"] = "wrong-time"
        with self.assertRaisesRegex(ValueError, "valid_time mismatch"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_rejects_missing_baseline(self):
        with self.assertRaisesRegex(ValueError, "baseline model"):
            compare_forecasts(fixture(), baseline_model="MISSING")

    def test_rejects_nonfinite_values(self):
        rows = fixture()
        rows[0]["predicted"] = math.nan
        with self.assertRaisesRegex(ValueError, "finite number"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_rejects_invalid_horizon(self):
        rows = fixture()
        rows[0]["horizon"] = 0
        with self.assertRaisesRegex(ValueError, "positive integer"):
            compare_forecasts(rows, baseline_model="PERSISTENCE")

    def test_separates_targets_and_horizons(self):
        rows = fixture()
        extra = []
        for row in fixture():
            copy = dict(row)
            copy["target_id"] = "household_spending"
            copy["horizon"] = 3
            copy["origin"] = "three_" + copy["origin"]
            copy["valid_time"] = "three_" + copy["valid_time"]
            extra.append(copy)
        result = compare_forecasts(rows + extra, baseline_model="PERSISTENCE")
        self.assertEqual(len(result["cells"]), 2)
        self.assertEqual({(c["target_id"], c["horizon"]) for c in result["cells"]},
                         {("consumer_confidence", 1), ("household_spending", 3)})

    def test_ppm_v2_engine_emits_records_consumable_by_comparator(self):
        panel = generate_multivariate_panel(n=90, seed=71, scenario="shared_signal")
        engine_result = evaluate_multivariate(panel, min_train=30, step=10)
        comparison = compare_forecasts(
            engine_result["forecast_records"], baseline_model="NAIVE_PERSISTENCE"
        )
        self.assertEqual(len(comparison["cells"]), 2)
        for cell in comparison["cells"]:
            self.assertEqual(cell["n_common_origins"], len(engine_result["origins"]))
            self.assertIn("M1_MACRO_PLUS_PSYCH_VECTOR", cell["scores"])
            self.assertIn("NAIVE_DRIFT_LINEAR_TREND", cell["scores"])

    def test_zero_baseline_error_has_no_relative_improvement(self):
        rows = fixture()
        for row in rows:
            if row["model_id"] == "PERSISTENCE":
                row["predicted"] = row["actual"]
        result = compare_forecasts(rows, baseline_model="PERSISTENCE")
        self.assertIsNone(result["cells"][0]["paired_gains"]["PPM_V2"]["relative_mae_improvement"])


if __name__ == "__main__":
    unittest.main()
