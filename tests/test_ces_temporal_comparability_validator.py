import unittest

from scripts.ces_temporal_comparability_validator import validate_register


def row(**overrides):
    value = {
        "record_id": "R1",
        "dimension": "instrument",
        "scope": "France; monthly; wave 31+",
        "evidence_status": "needs_review",
        "source": "",
        "source_locator": "",
        "evidence_excerpt": "",
        "impact_hypothesis": "Potential change in measurement comparability.",
        "severity": "unknown",
        "comparability_decision": "not_assessed",
        "questionnaire_version": None,
        "date_role": "not_applicable",
        "event_label": "",
        "variable_from": None,
        "variable_to": None,
        "bridge_evidence_id": None,
    }
    value.update(overrides)
    return value


class TemporalComparabilityValidatorTests(unittest.TestCase):
    def test_metadata_only_unresolved_register_is_valid(self):
        payload = {"schema_version": "1.0", "records": [row()]}
        self.assertEqual(validate_register(payload), [])

    def test_comparable_requires_documented_evidence_and_version(self):
        payload = {"schema_version": "1.0", "records": [row(
            evidence_status="needs_review",
            comparability_decision="comparable",
            questionnaire_version="Q-v1",
            source="ECB document",
            source_locator="section 2",
            evidence_excerpt="Exact documented wording",
        )]}
        errors = validate_register(payload)
        self.assertTrue(any("comparable requires documented evidence" in e for e in errors))

    def test_c1150_c1152_requires_bridge(self):
        payload = {"schema_version": "1.0", "records": [row(
            evidence_status="documented",
            comparability_decision="comparable",
            questionnaire_version="Q-v1",
            source="ECB documentation",
            source_locator="measurement section",
            evidence_excerpt="Documented measurement transition",
            variable_from="C1150",
            variable_to="C1152",
        )]}
        self.assertTrue(any("bridge_evidence_id" in e for e in validate_register(payload)))

    def test_collection_date_cannot_certify_first_release(self):
        payload = {"schema_version": "1.0", "records": [row(
            event_label="first_release",
            date_role="collection",
            comparability_decision="not_assessed",
        )]}
        self.assertTrue(any("first_release event must use date_role" in e for e in validate_register(payload)))

    def test_comparable_requires_explicit_questionnaire_version(self):
        payload = {"schema_version": "1.0", "records": [row(
            evidence_status="documented",
            comparability_decision="comparable",
            source="ECB document",
            source_locator="p. 4",
            evidence_excerpt="Exact wording",
            questionnaire_version=None,
        )]}
        self.assertTrue(any("questionnaire_version" in e for e in validate_register(payload)))

    def test_duplicate_record_ids_fail(self):
        payload = {"schema_version": "1.0", "records": [row(), row()]}
        self.assertTrue(any("duplicates" in e for e in validate_register(payload)))


if __name__ == "__main__":
    unittest.main()
