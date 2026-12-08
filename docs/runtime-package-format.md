# iOS Java Runtime Package Format

The launcher currently imports Java runtimes as XZ-compressed TAR archives (.tar.xz). A catalog entry is not installable merely because it is ARM64: the package must match the launcher's Darwin runtime expectations and be tested on a real iOS device.

## Archive layout

The archive must place the runtime files at its root, not inside an extra enclosing directory. The launcher looks for the release file at ./release while extracting.

The release file must contain at least:

    JAVA_VERSION="21.0.x"
    OS_NAME="Darwin"
    OS_ARCH="aarch64"

Use the actual Java version string for the runtime being packaged. The launcher reads JAVA_VERSION to determine the Java major version and checks OS_NAME and OS_ARCH before registering the runtime.

## Compatibility requirements

Before publishing a package:

1. Build or obtain a runtime specifically prepared for the target iOS environment.
2. Confirm the archive is .tar.xz and contains the release file at its root.
3. Confirm OS_NAME is Darwin and OS_ARCH is aarch64 in that file.
4. Confirm the Java executable and required runtime libraries are present and usable by MISG LAUNCHER.
5. Install it on a physical iOS/iPadOS device using the launcher's runtime manager.
6. Launch a Minecraft version that requires that Java major version.
7. Record the exact archive byte size and SHA-256 checksum.
8. Only then add it to manifest.json with status set to available.

A package that has not passed the device test must not be marked available. Do not publish ordinary macOS, Linux, or Android Java archives as iOS runtimes.

## Manifest entry

Each runtime entry must provide:

- id: stable identifier containing only letters, numbers, dots, underscores, and hyphens
- name: display name
- java_version: Java major version
- platform: ios
- architecture: arm64
- download_url: stable HTTPS URL to the archive
- sha256: SHA-256 digest of the exact archive bytes
- size_bytes: exact archive size in bytes
- status: available, deprecated, or withdrawn

Optional fields include minimum_ios and notes.

## Publishing

Prefer a versioned GitHub Release asset or stable HTTPS object storage for large archives. Keep binary runtime packages out of Git history. Update catalog_version and updated_at whenever the manifest changes.

The GitHub Actions workflow validates the manifest schema, HTTPS package URLs, unique runtime IDs, and validation tests. Passing catalog validation does not prove that a runtime works on iOS; device testing remains mandatory.
