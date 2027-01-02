import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_ces_hicp_manifest import DEFAULT_PATH, validate_manifest


class CESHICPManifestTests(unittest.TestCase):
    def test_repository_manifest_is_valid(self):
        self.assertEqual(validate_manifest(DEFAULT_PATH), [])

    def test_rejects_commercial_ces_use(self):
        data = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
        data["ces"]["repository_policy"]["commercial_use_allowed"] = True
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn(
                "CES microdata commercial use must remain disallowed",
                validate_manifest(path),
            )

    def test_rejects_wrong_hicp_filters(self):
        data = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
        data["hicp"]["filters"]["unit"] = "I25"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertTrue(any("HICP filters must equal" in e for e in validate_manifest(path)))

    def test_rejects_premature_empirical_execution(self):
        data = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
        data["status"] = "empirical_execution_ready"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn(
                "status must remain empirical_execution_blocked until blockers are cleared",
                validate_manifest(path),
            )


if __name__ == "__main__":
    unittest.main()
