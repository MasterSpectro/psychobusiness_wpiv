import unittest

from scripts.ces_construct_indicator_stability_validator import validate_register


def base_construct(**overrides):
    item = {
        "construct_id": "C1",
        "construct_name": "Candidate construct — name to be verified",
        "definition": "",
        "theoretical_role": "",
        "evidence_status": "needs_review",
        "operationalization_status": "not_assessed",
        "temporal_stability": "not_assessed",
        "measurement_invariance": "not_tested",
        "invariance_method": "",
        "invariance_evidence_id": "",
        "composite_scoring": "not_defined",
        "scoring_rule": "",
        "criterion_predictive_validity": "not_tested",
        "validity_evidence_id": "",
        "vintage_authenticated": False,
        "forecast_eligible": False,
        "indicators": [],
    }
    item.update(overrides)
    return item


def payload(constructs=None):
    dimensions = [
        "construct_definition", "operationalization", "indicator_metadata",
        "response_scale_and_coding", "reference_period_and_routing",
        "missingness_and_imputation", "cross_wave_measurement_invariance",
        "criterion_and_predictive_validity",
    ]
    return {
        "schema_version": "1.0",
        "audit_dimensions": [{"dimension": d, "evidence_status": "needs_review"} for d in dimensions],
        "constructs": constructs or [],
    }


class ConstructIndicatorStabilityValidatorTests(unittest.TestCase):
    def test_empty_metadata_scaffold_is_valid(self):
        self.assertEqual(validate_register(payload()), [])

    def test_unverified_variable_name_is_rejected(self):
        item = base_construct(indicators=[{
            "variable_name": "C9999", "verified_against_vintage_metadata": False,
            "source": "", "source_locator": "", "vintage_id": "",
        }])
        self.assertTrue(any("only be entered after vintage metadata verification" in e
                            for e in validate_register(payload([item]))))

    def test_verified_indicator_requires_provenance(self):
        item = base_construct(indicators=[{
            "variable_name": "C1234", "verified_against_vintage_metadata": True,
            "source": "ECB metadata", "source_locator": "table 2", "vintage_id": "",
        }])
        self.assertTrue(any("requires vintage_id" in e for e in validate_register(payload([item]))))

    def test_invariance_claim_requires_method_and_evidence(self):
        item = base_construct(measurement_invariance="established")
        errors = validate_register(payload([item]))
        self.assertTrue(any("requires method and evidence id" in e for e in errors))

    def test_composite_requires_scoring_rule(self):
        item = base_construct(composite_scoring="defined")
        self.assertTrue(any("requires scoring_rule" in e for e in validate_register(payload([item]))))

    def test_forecast_eligibility_requires_all_gates(self):
        item = base_construct(forecast_eligible=True)
        errors = validate_register(payload([item]))
        self.assertGreaterEqual(sum("forecast eligibility" in e for e in errors), 5)

    def test_forecast_eligible_complete_documented_example_passes(self):
        item = base_construct(
            construct_name="Documented test construct",
            definition="Synthetic test definition",
            theoretical_role="Synthetic test role",
            evidence_status="documented",
            operationalization_status="complete",
            temporal_stability="stable",
            measurement_invariance="established",
            invariance_method="Multi-group longitudinal CFA",
            invariance_evidence_id="TEST-INV-01",
            criterion_predictive_validity="supported",
            validity_evidence_id="TEST-VAL-01",
            vintage_authenticated=True,
            forecast_eligible=True,
            indicators=[{
                "variable_name": "TEST_VAR_01",
                "verified_against_vintage_metadata": True,
                "source": "Synthetic test metadata",
                "source_locator": "synthetic table 1",
                "vintage_id": "TEST-VINTAGE-01",
            }],
        )
        self.assertEqual(validate_register(payload([item])), [])

    def test_duplicate_construct_ids_fail(self):
        self.assertTrue(any("duplicates" in e for e in validate_register(payload([
            base_construct(), base_construct()
        ]))))

    def test_missing_audit_dimension_fails(self):
        data = payload()
        data["audit_dimensions"].pop()
        self.assertTrue(any("audit_dimensions missing" in e for e in validate_register(data)))


if __name__ == "__main__":
    unittest.main()
