import json
from pathlib import Path
from urllib.parse import urlparse

from jsonschema import Draft202012Validator, FormatChecker


def validate_manifest(manifest, schema):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(manifest), key=lambda error: list(error.path))
    if errors:
        messages = []
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "manifest"
            messages.append(f"{location}: {error.message}")
        raise ValueError("\\n".join(messages))

    identifiers = set()
    for index, runtime in enumerate(manifest["runtimes"]):
        identifier = runtime["id"]
        if identifier in identifiers:
            raise ValueError(f"runtimes[{index}].id: duplicate runtime ID {identifier}")
        identifiers.add(identifier)

        parsed = urlparse(runtime["download_url"])
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError(f"runtimes[{index}].download_url: HTTPS URL with a host is required")

    return len(manifest["runtimes"]), len(manifest["resources"])


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    schema = json.loads((root / "schemas" / "manifest.schema.json").read_text(encoding="utf-8"))
    runtimes, resources = validate_manifest(manifest, schema)
    print(f"Manifest valid: {runtimes} runtime packages, {resources} resources")


if __name__ == "__main__":
    main()
