import copy
import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_manifest import validate_manifest


MANIFEST = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "schemas" / "manifest.schema.json").read_text(encoding="utf-8"))

RUNTIME = {
    "id": "ios-arm64-java-21-test",
    "name": "Test Java 21",
    "java_version": 21,
    "platform": "ios",
    "architecture": "arm64",
    "download_url": "https://example.com/runtime.tar.xz",
    "sha256": "a" * 64,
    "size_bytes": 1024,
    "status": "available"
}


class ManifestValidationTests(unittest.TestCase):
    def test_current_manifest_is_valid(self):
        self.assertEqual(validate_manifest(copy.deepcopy(MANIFEST), SCHEMA), (len(MANIFEST["runtimes"]), len(MANIFEST["resources"])))

    def test_rejects_http_runtime_download(self):
        manifest = copy.deepcopy(MANIFEST)
        runtime = copy.deepcopy(RUNTIME)
        runtime["download_url"] = "http://example.com/runtime.tar.xz"
        manifest["runtimes"].append(runtime)
        with self.assertRaisesRegex(ValueError, "HTTPS URL"):
            validate_manifest(manifest, SCHEMA)

    def test_rejects_duplicate_runtime_ids(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["runtimes"] = [copy.deepcopy(RUNTIME), copy.deepcopy(RUNTIME)]
        with self.assertRaisesRegex(ValueError, "duplicate runtime ID"):
            validate_manifest(manifest, SCHEMA)

    def test_rejects_invalid_sha256(self):
        manifest = copy.deepcopy(MANIFEST)
        runtime = copy.deepcopy(RUNTIME)
        runtime["sha256"] = "not-a-checksum"
        manifest["runtimes"].append(runtime)
        with self.assertRaisesRegex(ValueError, "sha256"):
            validate_manifest(manifest, SCHEMA)


if __name__ == "__main__":
    unittest.main()
