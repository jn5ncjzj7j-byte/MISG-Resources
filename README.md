# MISG Resources

This repository hosts versioned metadata and downloadable resource definitions for MISG LAUNCHER. The iOS app reads `manifest.json` directly from the `main` branch and only offers runtime entries marked `available` that match iOS arm64.

## Structure

- `manifest.json` — current resource catalog consumed by the launcher.
- `schemas/manifest.schema.json` — JSON Schema for validating the catalog.
- `CHANGELOG.md` — resource catalog changes.

Large runtime archives should be published as versioned release assets or hosted at stable HTTPS URLs. The manifest records each archive's platform, architecture, Java version, size, and SHA-256 checksum.

Only runtime packages that have been tested for the target iOS environment should be listed as installable. Desktop Java archives are not automatically compatible with iOS. The launcher verifies each downloaded archive against `size_bytes` and `sha256`, extracts it into its app-managed runtime directory, and checks the extracted `release` metadata before registering it.

The catalog is currently empty by design. Do not add placeholder URLs, invented checksums, or desktop Java archives. A runtime should be added only after its exact package has passed installation and Minecraft launch tests on a physical iOS/iPadOS device.

## Manifest URL

`https://raw.githubusercontent.com/jn5ncjzj7j-byte/MISG-Resources/main/manifest.json`

## Runtime package guide

See [docs/runtime-package-format.md](docs/runtime-package-format.md) for the archive layout, compatibility checks, and publishing requirements.

## Validation

GitHub Actions validates the manifest schema, package URLs, duplicate IDs, and regression tests on every push to `main` and pull request.
