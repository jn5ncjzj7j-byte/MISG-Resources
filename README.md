# MISG Resources

This repository hosts versioned metadata and downloadable resource definitions for MISG LAUNCHER.

## Structure

- `manifest.json` — current resource catalog consumed by the launcher.
- `schemas/manifest.schema.json` — JSON Schema for validating the catalog.
- `CHANGELOG.md` — resource catalog changes.

Large runtime archives should be published as versioned release assets or hosted at stable HTTPS URLs. The manifest records each archive's platform, architecture, Java version, size, and SHA-256 checksum.

Only runtime packages that have been tested for the target iOS environment should be listed as installable. Desktop Java archives are not automatically compatible with iOS.

## Manifest URL

`https://raw.githubusercontent.com/jn5ncjzj7j-byte/MISG-Resources/main/manifest.json`
