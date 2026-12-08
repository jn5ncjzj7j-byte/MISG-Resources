## 1.0.4 — Java 17 release URL correction
- Point the Java 17 runtime entry to the published pre-release asset hosted in MISG-Resources.
- Keep Java 17 marked as a test candidate pending physical iPad installation and Minecraft launch testing.
- Record Java 8 as the next runtime under development; it is not listed as downloadable until its build is validated.

# MISG Resources Changelog

## Unreleased

- Java 25 iOS arm64 packaging publishes a versioned pre-release test package.
- The workflow calculates and publishes the exact archive size and SHA-256, then updates the runtime catalog automatically.
- The app can download the Java 25 test candidate directly from Runtime Manager; physical-device installation and Minecraft launch testing are still required before general verification.

## 1.0.0 — Initial catalog

- Established the versioned resource manifest format.
- Added runtime metadata fields for iOS arm64 packages.
- Added manifest schema validation and automated tests for invalid URLs, duplicate IDs, and checksums.
