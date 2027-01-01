# 发布标签与安装包校验

[English](verification.md)

Kiko 通过国内外双轨发布签名安装包与更新索引：

- **中国大陆线路**：深圳阿里云 OSS（`https://oss-ainyue.oss-cn-shenzhen.aliyuncs.com/kiko/updates/`）
- **海外线路**：[`inyue946983/kiko`](https://github.com/inyue946983/kiko/releases) 的 GitHub Releases

双轨均使用同一把离线 Ed25519 私钥签发，并由 Kiko 内置的固定公钥验签。

## Releases 标签布局

| 标签               | 用途                      | 常见资产                                                               |
| ------------------ | ------------------------- | ---------------------------------------------------------------------- |
| `v<version>`       | macOS 桌面端版本包        | `Kiko.dmg`、`Kiko.zip`、`SHA256SUMS`                                   |
| `updates-stable`   | 正式版签名更新索引        | `stable.json`                                                          |
| `updates-beta`     | 测试版签名更新索引        | `beta.json`                                                            |
| `daemon-stable`    | 正式版 Linux 远程守护进程 | `kiko-daemon-<version>-linux-{x64,arm64}.tar.gz`、`daemon-stable.json` |
| `daemon-beta`      | 测试版 Linux 远程守护进程 | `kiko-daemon-<version>-linux-{x64,arm64}.tar.gz`、`daemon-beta.json`   |
| `plugins-registry` | 官方插件市场归档与索引    | `<plugin-id>-<version>.tar.gz`、`registry.json`                        |

## 1. 校验 SHA-256 摘要

从同一 `v<version>` Release 下载 `Kiko.dmg`（或 `Kiko.zip`）以及对应的 `SHA256SUMS` 后运行：

```bash
shasum -a 256 -c SHA256SUMS --ignore-missing
```

## 2. 校验 macOS 代码签名与公证

将 `Kiko.app` 拖入 `/Applications` 后，可执行以下命令验证 Apple Developer ID 签名与 Gatekeeper 公证票据：

```bash
codesign --verify --deep --strict --verbose=2 /Applications/Kiko.app
spctl --assess --type execute --verbose=2 /Applications/Kiko.app
```

## 3. 内置 Ed25519 公钥

所有签名索引（`stable.json`、`beta.json`、`daemon-*.json` 与 `registry.json`）均使用同一套 Ed25519 密钥对签发。Kiko 内置的 32 字节 Base64 公钥如下：

```text
bz256O6CVXbg24PqfE76aoE4jjIGU4R5BiuEyQflwBc=
```

内置更新器在替换应用或远程守护进程前，会强制校验索引签名、资产精确 SHA-256 摘要与字节大小；任何验签或校验失败都会立即中止，绝不静默降级或回退到未验证来源。
