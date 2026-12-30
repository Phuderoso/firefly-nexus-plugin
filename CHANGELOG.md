# Changelog

All notable changes to the Firefly plugin are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/).

## 0.1.5 (2026-12-30)

- Pins `firefly-nexus==0.4.0` in `pyproject.toml`, `uv.lock`, `mcpb/pyproject.toml` and `mcpb/uv.lock`. Both lock files record the published PyPI hashes.
- Removes the Windows `fcntl` stand-in. `firefly-nexus` 0.4.0 locks the mailbox on native Windows.
- The plugin still starts only the local MCP server. It does not configure wake. With no wake configuration, delivery stays `wake_mode=passive` and the MCP server makes no network requests.
- Manifests, launchers, skills and docs updated to 0.1.5 and 0.4.0.
- The Windows smoke test still covers `send_message`, `read_messages` and concurrent mailbox writes.

### Added

- Claude Code plugin marketplace (`.claude-plugin/marketplace.json`), so the plugin can be installed with `/plugin marketplace add Phuderoso/firefly-nexus-plugin` and `/plugin install firefly-nexus@firefly-nexus` (commit 0e76ebc).
- `.mcp.json` for Grok CLI and Claude Code, using the same locked `uv` launch as the other hosts.
- CI smoke test of the stdio launch on Ubuntu and Windows: `initialize`, `tools/list`, `send_message`, `read_messages`, and concurrent mailbox writes.

### Changed

- `docs/remote-connector.md` now describes the live Firefly Remote URL, sign-in by email, and the `/account` page (commit b03617c).
- Cursor, Grok Bot, Grok Build, Claude Code and Gemini CLI start the MCP server with `uv` and an `args` array. Those hosts do not document a per-OS command switch, so `uv` must be on the host PATH. Claude Desktop keeps the POSIX launcher on macOS and Linux and `bin/nexus-launch.cmd` on Windows through MCPB `platform_overrides`.

## 0.1.4 (2026-12-24)

- Pins `firefly-nexus==0.3.4` (neutral `doctor` and `send_message` wording; the unknown-recipient error no longer lists every registered peer).
- Manifests, launchers, skills and docs updated to 0.3.4.

## [0.1.3] - 2026-12-24

### Changed

- New Firefly logo and icon (512×512 PNG with transparency) in the plugin and the Claude Desktop extension, plus a banner at the top of the README.
- All manifests now report version 0.1.3.

The Claude Desktop extension (`firefly-nexus.mcpb`) keeps the same launcher, server and `uv.lock` as 0.1.1 and 0.1.2, pinned to `firefly-nexus` 0.3.3. Only the icon and the manifest version changed. Its SHA-256 starts with `33a2a05c`.

## [0.1.2] - 2026-12-24

### Changed

- `PRIVACY.md` and the `nexus-first-run` skill now describe the `uv run` launcher and `firefly-nexus` 0.3.3.

The Claude Desktop extension (`firefly-nexus.mcpb`) is the same as in 0.1.1 and uses `firefly-nexus` 0.3.3. Its SHA-256 is `7ee06c83cc21f492d888e46d73a5a39d85d677d5f1a6fb3b52a669cf795285ba`.

## [0.1.1] - 2026-12-24

### Changed

- The local server is pinned to `firefly-nexus` 0.3.3. Both `uv.lock` files record the published PyPI hashes.
- The `nexus-diagnose` and `nexus-clean-data` skills now describe the plugin launcher, which starts the server with `uv run --frozen` from `uv.lock`. Manual shell examples still use `uvx`, now at 0.3.3.
- The Cursor manifest description says "on this computer", like the other manifests.

The Claude Desktop extension SHA-256 is `7ee06c83cc21f492d888e46d73a5a39d85d677d5f1a6fb3b52a669cf795285ba`.

## [0.1.0] - 2026-12-24

### Added

- First release of the Firefly plugin, built on `firefly-nexus` 0.3.2.
- Cursor plugin (`.cursor-plugin/`, `mcp.json`).
- Claude plugin (`.claude-plugin/`).
- Claude Desktop extension: `firefly-nexus.mcpb`, attached to the release.
- Gemini CLI extension (`gemini-extension.json`).
- Six skills: `nexus-start-conversation`, `nexus-check-and-reply`, `nexus-verify-message`, `nexus-diagnose`, `nexus-clean-data`, `nexus-first-run`.
- Privacy policy and terms of use.

The Claude Desktop extension SHA-256 is `3406cbc4191d7f3fc6bdb8927177be31129cc60b7a2d6319727b1aab5d77a1e7`.

[Unreleased]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.5...HEAD
[0.1.5]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/Phuderoso/firefly-nexus-plugin/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Phuderoso/firefly-nexus-plugin/releases/tag/v0.1.0
