# Release Tags & Verification

[简体中文](verification.zh-CN.md)

Kiko publishes signed binaries and update manifests across two mirrored tracks:

- **Mainland China track**: Shenzhen Aliyun OSS (`https://oss-ainyue.oss-cn-shenzhen.aliyuncs.com/kiko/updates/`)
- **Overseas track**: GitHub Releases on [`inyue946983/kiko`](https://github.com/inyue946983/kiko/releases)

Both tracks are signed with the same offline Ed25519 signing key and verified against the pinned public key embedded in Kiko.

## Release Tag Layout

| Tag                | Purpose                    | Typical Assets                                                         |
| ------------------ | -------------------------- | ---------------------------------------------------------------------- |
| `v<version>`       | macOS Desktop release      | `Kiko.dmg`, `Kiko.zip`, `SHA256SUMS`                                   |
| `updates-stable`   | Signed Stable desktop feed | `stable.json`                                                          |
| `updates-beta`     | Signed Beta desktop feed   | `beta.json`                                                            |
| `daemon-stable`    | Stable Linux remote daemon | `kiko-daemon-<version>-linux-{x64,arm64}.tar.gz`, `daemon-stable.json` |
| `daemon-beta`      | Beta Linux remote daemon   | `kiko-daemon-<version>-linux-{x64,arm64}.tar.gz`, `daemon-beta.json`   |
| `plugins-registry` | Official plugin catalog    | `<plugin-id>-<version>.tar.gz`, `registry.json`                        |

## 1. Verify SHA-256 Checksums

Download `Kiko.dmg` (or `Kiko.zip`) together with `SHA256SUMS` from the same `v<version>` release and run:

```bash
shasum -a 256 -c SHA256SUMS --ignore-missing
```

## 2. Verify macOS Code Signature & Notarization

After dragging `Kiko.app` into `/Applications`, verify its Apple Developer ID signature and Gatekeeper notarization ticket:

```bash
codesign --verify --deep --strict --verbose=2 /Applications/Kiko.app
spctl --assess --type execute --verbose=2 /Applications/Kiko.app
```

## 3. Pinned Ed25519 Public Key

All signed release feeds (`stable.json`, `beta.json`, `daemon-*.json`, and `registry.json`) are signed with Kiko's Ed25519 keypair. The pinned Base64-encoded 32-byte public key is:

```text
bz256O6CVXbg24PqfE76aoE4jjIGU4R5BiuEyQflwBc=
```

Kiko's built-in updater verifies this signature and every downloaded asset's exact SHA-256 digest and size before swapping binaries. Signature or hash mismatches fail closed and never silently fall back to an unverified download.
