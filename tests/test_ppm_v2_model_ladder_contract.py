import json
import unittest
from pathlib import Path


class PPMV2ModelLadderContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "config" / "ppm_v2_model_ladder_v1.json"
        cls.spec = json.loads(path.read_text(encoding="utf-8"))

    def test_empirical_execution_remains_blocked(self):
        self.assertFalse(self.spec["empirical_execution_authorized"])
        self.assertEqual(self.spec["status"], "operational_design_scaffold_not_frozen")

    def test_nested_model_ladder_order(self):
        models = self.spec["model_ladder"]
        self.assertEqual([m["id"] for m in models], ["M0", "M1", "M2", "M3"])
        self.assertEqual(models[0]["feature_families"], ["target_lags", "optional_predeclared_seasonal_lag"])
        self.assertEqual(models[1]["feature_families"], ["M0", "economic_predictors"])
        self.assertEqual(models[2]["feature_families"], ["M1", "psychological_mean_features"])
        self.assertEqual(models[3]["feature_families"], ["M2", "distributional_features"])

    def test_target_tracks_are_not_pooled(self):
        self.assertTrue(self.spec["target_tracks_must_remain_separate"])
        ids = [track["id"] for track in self.spec["target_tracks"]]
        self.assertIn("HICP_FR_T_PLUS_12", ids)
        self.assertIn("CES_C6120_NEXT_WAVE", ids)
        self.assertIn("CES_C1120_NEXT_WAVE", ids)

    def test_js_disagreement_not_mislabeled_polarization(self):
        excluded = self.spec["model_ladder"][3]["non_features"]
        self.assertIn("jensen_shannon_disagreement_is_not_polarization", excluded)

    def test_final_holdout_is_never_used_for_model_choice(self):
        rules = self.spec["estimation_rules"]
        self.assertTrue(rules["final_holdout_must_not_be_used_for_any_model_choice"])
        self.assertTrue(rules["hyperparameter_tuning_inside_nested_chronological_training_only"])


if __name__ == "__main__":
    unittest.main()
