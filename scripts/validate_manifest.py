import json
from pathlib import Path
from urllib.parse import urlparse

from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parents[1]
manifest_path = root / "manifest.json"
schema_path = root / "schemas" / "manifest.schema.json"

manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
schema = json.loads(schema_path.read_text(encoding="utf-8"))

errors = sorted(Draft202012Validator(schema).iter_errors(manifest), key=lambda error: list(error.path))
if errors:
    for error in errors:
        location = ".".join(str(part) for part in error.path) or "manifest"
        print(f"{location}: {error.message}")
    raise SystemExit(1)

identifiers = set()
for index, runtime in enumerate(manifest["runtimes"]):
    identifier = runtime["id"]
    if identifier in identifiers:
        raise SystemExit(f"runtimes[{index}].id: duplicate runtime ID {identifier}")
    identifiers.add(identifier)

    parsed = urlparse(runtime["download_url"])
    if parsed.scheme != "https" or not parsed.netloc:
        raise SystemExit(f"runtimes[{index}].download_url: HTTPS URL with a host is required")

print(f"Manifest valid: {len(manifest['runtimes'])} runtime packages, {len(manifest['resources'])} resources")
