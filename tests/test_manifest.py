import copy
import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from validate_manifest import validate


class ManifestValidationTests(unittest.TestCase):
    def setUp(self):
        self.base = ROOT / "projects.json"

    def test_manifest_is_valid(self):
        self.assertGreater(validate(self.base), 0)

    def test_rejects_javascript_url(self):
        document = json.loads(self.base.read_text(encoding="utf-8"))
        document["projects"][0]["diploma"]["url"] = "javascript:alert(1)"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "negative-javascript.json"
            path.write_text(json.dumps(document), encoding="utf-8")
            with self.assertRaises(ValueError):
                validate(path)

    def test_rejects_verified_control_without_evidence(self):
        document = json.loads(self.base.read_text(encoding="utf-8"))
        document["projects"][0]["securityControls"][0]["status"] = "verified"
        document["projects"][0]["securityControls"][0]["evidence"] = []
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "negative-verified.json"
            path.write_text(json.dumps(document), encoding="utf-8")
            with self.assertRaises(ValueError):
                validate(path)

    def test_rejects_verified_control_with_fake_evidence(self):
        document = json.loads(self.base.read_text(encoding="utf-8"))
        control = document["projects"][0]["securityControls"][0]
        control["status"] = "verified"
        control["evidence"] = [{
            "type": "commit",
            "sha": "0000000",
            "url": "https://example.invalid/commit/0000000",
            "checkedAt": "2026-12-30"
        }]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "negative-fake-evidence.json"
            path.write_text(json.dumps(document), encoding="utf-8")
            with self.assertRaises(ValueError):
                validate(path)


if __name__ == "__main__":
    unittest.main()
