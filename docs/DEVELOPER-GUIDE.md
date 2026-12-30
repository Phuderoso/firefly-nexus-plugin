# Developer guide

For people changing the Firefly plugin repository, [Phuderoso/firefly-nexus-plugin](https://github.com/Phuderoso/firefly-nexus-plugin). This guide describes release **v0.1.5**.

The server itself lives in [Phuderoso/firefly-nexus](https://github.com/Phuderoso/firefly-nexus). Firefly Remote lives in [Phuderoso/firefly-remote](https://github.com/Phuderoso/firefly-remote).


## Repository layout

| Path | Role |
| --- | --- |
| `README.md` | Install steps for each app, launcher notes, Windows note |
| `PRIVACY.md`, `TERMS.md`, `LICENSE` | Privacy, terms, Apache-2.0 |
| `pyproject.toml`, `uv.lock` | Pin `firefly-nexus==0.4.0` |
| `server.py` | Entry point. It calls the `firefly-nexus` CLI with `mcp`. `firefly-nexus` 0.4.0 locks the mailbox on Windows |
| `scripts/nexus-launch` | POSIX helper for a manual start on macOS and Linux |
| `scripts/nexus-launch.cmd` | Windows helper for a manual start |
| `scripts/mcp_stdio_smoke.py` | CI smoke test: initialize, tools/list, send/read, concurrent mailbox writes |
| `mcp.json`, `.cursor-plugin/plugin.json` | Cursor and Grok Build Agents Window |
| `.mcp.json` | Grok CLI and Claude Code |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | Claude Code plugin and marketplace |
| `gemini-extension.json`, `GEMINI.md` | Gemini CLI |
| `mcpb/` | Claude Desktop bundle: `bin/nexus-launch`, `bin/nexus-launch.cmd`, `src/server.py`, `pyproject.toml`, `uv.lock`, `manifest.json` |
| `skills/` | `nexus-start-conversation`, `nexus-check-and-reply`, `nexus-verify-message`, `nexus-diagnose`, `nexus-clean-data`, `nexus-first-run` |
| `docs/remote-connector.md` | ChatGPT and Claude web setup for Firefly Remote |
| `assets/` | Logo, icons, banner |

The plugin version in the four manifests of v0.1.5 is `0.1.5`.

## Host launch and lock file

Cursor, Grok Build, Claude Code and Gemini CLI start `uv` with `command` plus `args`. Those formats do not document a per-OS command switch, so the locked command is:

```text
uv run --directory <plugin> --project <plugin> --frozen --isolated --no-dev --no-build --no-config --no-python-downloads <plugin>/server.py
```

Claude Desktop uses MCPB `platform_overrides`: `bin/nexus-launch` on macOS and Linux, `bin/nexus-launch.cmd` on Windows. `scripts/nexus-launch` and `scripts/nexus-launch.cmd` wrap the same locked command for a manual start.

The bundle launcher runs `<plugin>/src/server.py` instead.

`pyproject.toml` requires `firefly-nexus==0.4.0`. `uv.lock` records that version and the SHA-256 of the PyPI wheel and sdist. `--frozen` tells `uv` to use the lock file and not update it. `--no-python-downloads` stops `uv` from downloading a Python interpreter.

`uv lock --check` fails when `pyproject.toml` and `uv.lock` disagree. On a copy of v0.1.3, changing only the pin in `pyproject.toml` made `uv lock --check` fail, while `uv run --frozen` still started the server from the lock file. Keep both files in sync, and change the pin in both `uv.lock` and `mcpb/uv.lock`.

If `uv` is missing, the launcher prints install instructions and exits with code 127.

`server.py` starts the MCP server:

```python
sys.exit(main(["mcp", *sys.argv[1:]]))
```

## Run the server locally

You need `uv` and Python 3.11 or later.

```bash
git clone https://github.com/Phuderoso/firefly-nexus-plugin
cd firefly-nexus-plugin
uv run --directory . --project . --frozen --isolated --no-dev --no-build --no-config --no-python-downloads server.py
```

The server speaks MCP over stdio and waits for JSON-RPC lines on standard input. Stop it with Ctrl+C.

To check the lock file without starting the server:

```bash
uv lock --check
```

## Tests

The CI workflow parses the JSON files, checks that the four manifests report the same version, checks that host manifests start `uv` with the locked arguments, validates the Claude plugin, the marketplace and the MCPB manifest, and smoke-tests the stdio launch on Ubuntu and Windows (`initialize`, `tools/list`, send/read, concurrent mailbox writes). The repository has no `tests/` directory.

Tests that do exist are in the other repositories:

- **firefly-nexus:** `tests/`, run with `pytest -q` after `pip install -e ".[dev]"`, as described in that repository's `CONTRIBUTING.md`. Those tests use fakes. They are not an install test of this plugin in each app.
- **firefly-remote:** `npm install`, `npm run typecheck`, `npm test` (Vitest). Test files are under `test/`.

A manual check of the published server:

```bash
uvx firefly-nexus==0.4.0 --version
uvx firefly-nexus==0.4.0 doctor
```

## Releasing

Follow `RELEASING.md` in the plugin repository. It describes how a release is cut and checked, and it has a rollback section. The release notes on GitHub record the plugin version, the pinned `firefly-nexus` version, and the SHA-256 of `firefly-nexus.mcpb`. For v0.1.4, that SHA-256 is `888c4c2f6cb76aa71e88f3cca0d2ad6efc8db1912ded7c3bef217cf1f87fd60a`. The v0.1.5 hash is recorded on that release when it is published.

## Contribution notes

The draft `CONTRIBUTING.md` for the plugin says:

- do not put real paths, session ids, tokens, email addresses or message text in docs, samples, issues or commit messages;
- keep the pinned server version unless the change is intentional, and update both lock files;
- keep the launcher flags, including `--frozen`;
- keep the plugin version in sync across the manifests;
- do not report security problems in public issues.
