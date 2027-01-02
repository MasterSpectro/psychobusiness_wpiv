import copy
import unittest
from scripts.validate_predictive_benchmark_protocol import validate_benchmark


def valid_spec():
    model_ids = [
        "PPM_V2", "NAIVE_LAST", "NAIVE_EXPANDING_MEAN", "DRIFT",
        "SEASONAL_NAIVE", "ARIMA", "ETS", "ECONOMETRIC_ARIMAX",
    ]
    metrics = [
        "MAE", "RMSE", "MASE", "MEAN_ERROR", "WIS",
        "COVERAGE_80", "COVERAGE_95",
        "MEAN_INTERVAL_WIDTH_80", "MEAN_INTERVAL_WIDTH_95",
    ]
    return {
        "schema_version": "1.0",
        "execution_status": "blocked_pending_data_and_measurement_gates",
        "empirical_execution_authorized": False,
        "authorization_gates": {
            "historical_vintage_authenticated": False,
            "outcome_vintage_and_release_history_authenticated": False,
            "target_definition_and_alignment_verified": False,
            "predictor_availability_at_forecast_origin_verified": False,
            "construct_indicator_stability_approved": False,
            "temporal_comparability_approved": False,
            "analysis_freeze_and_preregistration_signed": False,
        },
        "validation_design": {
            "ordering": "strict_chronological",
            "random_split_allowed": False,
            "final_test_set_used_for_tuning": False,
            "feature_cutoff": "information_available_at_forecast_origin_only",
            "final_holdout_definition": "last_contiguous_20_percent_of_eligible_forecast_origins",
            "minimum_training_window": "pending_authenticated_inventory",
        },
        "models": [{
            "id": mid,
            "tuning_data": "training_window_only",
            "forecast_origin_rule": "no_information_after_origin",
            "implementation_status": "planned_not_implemented",
            "locked_specification_reference": None,
        } for mid in model_ids],
        "evaluation": {
            "common_forecast_origins_required": True,
            "intervals_required": True,
            "metrics": [{"id": metric} for metric in metrics],
            "inferential_feasibility": {
                "minimum_paired_origins_for_inference": "pending_power_and_horizon_dependence_audit",
                "overlapping_horizon_dependence": True,
                "diebold_mariano_hac_minimum_lags": "horizon_minus_one",
                "small_sample_correction": "HLN_only_when_defined_and_sample_size_is_adequate",
                "block_bootstrap_minimum_blocks": "to_be_set_on_development_data_before_final_holdout",
            },
        },
        "decision_rule": {
            "primary_comparison": "PPM_V2_vs_best_baseline_selected_on_development_only",
            "paired_loss_uncertainty": "moving_block_bootstrap_on_forecast_origins",
            "claim_requires_positive_lower_95pct_gain_bound": True,
            "practical_gain_threshold": "to_be_preregistered_before_final_holdout",
            "causal_interpretation_allowed": False,
        },
        "outcome_tracks_separate": True,
    }


class PredictiveBenchmarkProtocolTests(unittest.TestCase):
    def test_locked_scaffold_is_valid_and_blocked(self):
        self.assertEqual(validate_benchmark(valid_spec()), [])

    def test_random_split_is_rejected(self):
        spec = valid_spec()
        spec["validation_design"]["random_split_allowed"] = True
        self.assertTrue(any("random splits" in e for e in validate_benchmark(spec)))

    def test_future_leakage_is_rejected(self):
        spec = valid_spec()
        spec["validation_design"]["feature_cutoff"] = "full_dataset"
        self.assertTrue(any("real-time information" in e for e in validate_benchmark(spec)))

    def test_final_holdout_tuning_is_rejected(self):
        spec = valid_spec()
        spec["validation_design"]["final_test_set_used_for_tuning"] = True
        self.assertTrue(any("prohibited for tuning" in e for e in validate_benchmark(spec)))

    def test_missing_model_comparator_is_rejected(self):
        spec = valid_spec()
        spec["models"] = [m for m in spec["models"] if m["id"] != "ETS"]
        self.assertTrue(any("ETS" in e for e in validate_benchmark(spec)))

    def test_duplicate_model_ids_are_rejected(self):
        spec = valid_spec()
        spec["models"].append(copy.deepcopy(spec["models"][0]))
        self.assertTrue(any("unique" in e for e in validate_benchmark(spec)))

    def test_missing_uncertainty_metrics_are_rejected(self):
        spec = valid_spec()
        spec["evaluation"]["metrics"] = [
            m for m in spec["evaluation"]["metrics"] if m["id"] != "COVERAGE_95"
        ]
        self.assertTrue(any("COVERAGE_95" in e for e in validate_benchmark(spec)))

    def test_ppm_v2_must_be_locked_before_claiming_locked_status(self):
        spec = valid_spec()
        ppm = next(m for m in spec["models"] if m["id"] == "PPM_V2")
        ppm["implementation_status"] = "locked_and_integrated"
        ppm["locked_specification_reference"] = None
        self.assertTrue(any("concrete specification reference" in e for e in validate_benchmark(spec)))

    def test_unlocked_ppm_cannot_carry_a_locked_reference(self):
        spec = valid_spec()
        ppm = next(m for m in spec["models"] if m["id"] == "PPM_V2")
        ppm["locked_specification_reference"] = "docs/placeholder.md"
        self.assertTrue(any("cannot claim a locked specification" in e for e in validate_benchmark(spec)))

    def test_empirical_authorization_cannot_be_enabled_in_scaffold(self):
        spec = valid_spec()
        spec["empirical_execution_authorized"] = True
        self.assertTrue(any("must be false" in e for e in validate_benchmark(spec)))

    def test_inference_sample_requirement_cannot_be_guessed(self):
        spec = valid_spec()
        spec["evaluation"]["inferential_feasibility"] = {
            "minimum_paired_origins_for_inference": 10,
            "diebold_mariano_hac_minimum_lags": "horizon_minus_one",
            "block_bootstrap_minimum_blocks": "to_be_set_on_development_data_before_final_holdout",
        }
        self.assertTrue(any("minimum paired origins" in e for e in validate_benchmark(spec)))

    def test_dm_hac_lag_rule_is_required(self):
        spec = valid_spec()
        spec["evaluation"]["inferential_feasibility"] = {
            "minimum_paired_origins_for_inference": "pending_power_and_horizon_dependence_audit",
            "diebold_mariano_hac_minimum_lags": 0,
            "block_bootstrap_minimum_blocks": "to_be_set_on_development_data_before_final_holdout",
        }
        self.assertTrue(any("horizon_minus_one" in e for e in validate_benchmark(spec)))

    def test_causal_claim_is_rejected(self):
        spec = valid_spec()
        spec["decision_rule"]["causal_interpretation_allowed"] = True
        self.assertTrue(any("causal interpretation" in e for e in validate_benchmark(spec)))

    def test_hicp_and_behavioral_outcomes_must_remain_separate(self):
        spec = valid_spec()
        spec["outcome_tracks_separate"] = False
        self.assertTrue(any("separate tracks" in e for e in validate_benchmark(spec)))


if __name__ == "__main__":
    unittest.main()
