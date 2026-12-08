# MISG Resources Changelog

## Unreleased

- Added a manual GitHub Actions workflow to package the existing Java 25 iOS arm64 runtime into the launcher's expected TAR.XZ format.
- The workflow validates Java version, Darwin platform, and arm64 architecture, then records the exact archive size and SHA-256.
- Candidate artifacts are kept out of the installable manifest until a physical-device installation and Minecraft launch test succeeds.

## 1.0.0 — Initial catalog

- Established the versioned resource manifest format.
- Added runtime metadata fields for iOS arm64 packages.
- No Java runtime packages are published yet; compatible packages must be validated before listing them.


## Unreleased

- Added a documented iOS runtime archive format and device-validation checklist.
- Added schema-format checking and automated tests for invalid URLs, duplicate IDs, and checksums.
