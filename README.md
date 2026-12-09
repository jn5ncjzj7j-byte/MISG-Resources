# MISG Resources

This repository hosts versioned metadata and downloadable resource definitions for MISG LAUNCHER. The iOS app reads `manifest.json` directly from the `main` branch and offers runtime entries marked `available` that match iOS arm64.

## Structure

- `manifest.json` — current resource catalog consumed by the launcher.
- `schemas/manifest.schema.json` — JSON Schema for validating the catalog.
- `CHANGELOG.md` — resource catalog changes.

Large runtime archives are published as versioned GitHub Release assets. The manifest records each archive's platform, architecture, Java version, size, and SHA-256 checksum.

The launcher verifies each downloaded archive against `size_bytes` and `sha256`, extracts it into its app-managed runtime directory, and checks the extracted `release` metadata before registering it. These checks confirm package integrity and platform metadata; they do not replace a physical-device Minecraft launch test.

## Java 8 test runtime

The Java 8 iOS arm64 runtime is published as the `runtime-java8-ios-test` pre-release asset. Its manifest entry includes the exact release URL, archive size, and SHA-256. The Java 8 build workflow and archive checks passed; physical iPad installation and Minecraft launch testing are still required.

## Java 17 test runtime

The Java 17 iOS arm64 runtime is published as the `runtime-java17-ios-test` pre-release asset. Its manifest entry points to the asset in this repository and includes the verified archive size and SHA-256. Build metadata and Mach-O architecture checks passed; physical-device installation and Minecraft launch testing are still required.

## Java 25 test runtime

The `package-java25-candidate.yml` workflow runs automatically when its workflow definition changes and can also be started manually from the Actions tab. It downloads the Java 25 iOS arm64 runtime already referenced by the MISG app build, checks the extracted `release` metadata for Java 25 / Darwin / aarch64, repacks it as the `.tar.xz` archive expected by the app, and calculates the exact size and SHA-256.

The workflow publishes a versioned **pre-release test asset**, then updates `manifest.json` with the exact asset URL, byte size, and checksum. Runtime Manager can then download it directly. The entry is labelled as a test candidate and must be installed on a physical iOS/iPadOS device and tested by launching a Minecraft version that requires Java 25 before it is treated as generally verified.

## Manifest URL

`https://raw.githubusercontent.com/jn5ncjzj7j-byte/MISG-Resources/main/manifest.json`

## Runtime package guide

Java 8, 17, 21, and 25 are published as pre-release test runtimes in this catalog. Each still requires physical iOS/iPadOS installation and Minecraft launch testing before it can be treated as generally verified.

See [docs/runtime-package-format.md](docs/runtime-package-format.md) for the archive layout, compatibility checks, and publishing requirements.

## Validation

GitHub Actions validates the manifest schema, package URLs, duplicate IDs, and regression tests on every push to `main` and pull request.
