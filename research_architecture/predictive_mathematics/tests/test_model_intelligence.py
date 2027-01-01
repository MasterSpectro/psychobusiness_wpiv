import unittest

from research_architecture.predictive_mathematics.model_intelligence import (
    diagnose_forecasts,
)


def fixture():
    rows = []
    actuals = [10.0 + i for i in range(8)]
    ppm_errors = [0.2, 0.3, 0.4, 0.5, 3.0, 3.0, 3.0, 3.0]
    for model in ("NAIVE", "PPM_V2", "WEAK_MODEL"):
        for i, actual in enumerate(actuals):
            if model == "NAIVE":
                error = 1.0
            elif model == "PPM_V2":
                error = ppm_errors[i]
            else:
                error = 2.0
            rows.append({
                "model_id": model,
                "target_id": "confidence",
                "origin": f"o{i + 1:02d}",
                "valid_time": f"2026-01-{i + 2:02d}",
                "horizon": 1,
                "actual": actual,
                "predicted": actual - error,
            })
    return rows


class ModelIntelligenceTests(unittest.TestCase):
    def test_ranks_models_within_target_horizon(self):
        result = diagnose_forecasts(
            fixture(), baseline_model="NAIVE", evidence_class="synthetic",
            window_size=4, window_step=2, min_window_size=2,
        )
        cell = result["cells"][0]
        self.assertEqual(cell["full_period_ranking"][0]["model_id"], "NAIVE")
        self.assertEqual(cell["full_period_ranking"][1]["model_id"], "PPM_V2")
        self.assertEqual(cell["full_period_ranking"][2]["model_id"], "WEAK_MODEL")

    def test_temporal_windows_detect_deterioration(self):
        result = diagnose_forecasts(
            fixture(), baseline_model="NAIVE", evidence_class="synthetic",
            window_size=4, window_step=2, min_window_size=2,
        )
        cell = result["cells"][0]
        self.assertEqual(len(cell["temporal_windows"]), 3)
        self.assertEqual(cell["temporal_windows"][0]["paired_gains"]["PPM_V2"]["verdict"],
                         "improves_both")
        self.assertEqual(cell["temporal_windows"][-1]["paired_gains"]["PPM_V2"]["verdict"],
                         "worse_on_both")
        self.assertGreater(
            cell["temporal_degradation_summary"]["PPM_V2"]["n_worse_on_mae"], 0
        )

    def test_labels_synthetic_results_without_empirical_claim(self):
        result = diagnose_forecasts(
            fixture(), baseline_model="NAIVE", evidence_class="synthetic",
            window_size=4, window_step=2, min_window_size=2,
        )
        self.assertEqual(result["evidence_class"], "synthetic")
        self.assertIn("no_empirical_validity_claim", result["interpretation_guard"])

    def test_empirical_label_keeps_provenance_unverified(self):
        result = diagnose_forecasts(
            fixture(), baseline_model="NAIVE", evidence_class="empirical",
            window_size=4, window_step=2, min_window_size=2,
        )
        self.assertEqual(result["evidence_class"], "empirical")
        self.assertIn("not_independently_verified", result["interpretation_guard"])

    def test_separates_target_and_horizon_cells(self):
        rows = fixture()
        extra = []
        for row in fixture():
            copy = dict(row)
            copy["target_id"] = "spending"
            copy["horizon"] = 2
            copy["origin"] = "h2_" + copy["origin"]
            copy["valid_time"] = "h2_" + copy["valid_time"]
            extra.append(copy)
        result = diagnose_forecasts(
            rows + extra, baseline_model="NAIVE", evidence_class="synthetic",
            window_size=4, window_step=2, min_window_size=2,
        )
        self.assertEqual(len(result["cells"]), 2)
        self.assertEqual(
            {(cell["target_id"], cell["horizon"]) for cell in result["cells"]},
            {("confidence", 1), ("spending", 2)},
        )

    def test_short_series_reports_no_temporal_windows(self):
        rows = fixture()
        rows = [row for row in rows if row["origin"] in ("o01", "o02", "o03")]
        result = diagnose_forecasts(
            rows, baseline_model="NAIVE", evidence_class="synthetic",
            window_size=6, window_step=3, min_window_size=5,
        )
        cell = result["cells"][0]
        self.assertEqual(cell["temporal_windows"], [])
        self.assertEqual(
            cell["temporal_degradation_summary"]["PPM_V2"]["interpretation"],
            "insufficient_origins_for_temporal_windows",
        )

    def test_rejects_unknown_evidence_class(self):
        with self.assertRaisesRegex(ValueError, "evidence_class"):
            diagnose_forecasts(
                fixture(), baseline_model="NAIVE", evidence_class="simulation",
            )

    def test_rejects_invalid_window_parameters(self):
        with self.assertRaisesRegex(ValueError, "window_size"):
            diagnose_forecasts(
                fixture(), baseline_model="NAIVE", evidence_class="synthetic",
                window_size=1,
            )
        with self.assertRaisesRegex(ValueError, "min_window_size"):
            diagnose_forecasts(
                fixture(), baseline_model="NAIVE", evidence_class="synthetic",
                window_size=4, min_window_size=5,
            )


if __name__ == "__main__":
    unittest.main()
