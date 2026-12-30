---
name: nexus-diagnose
description: Use when the Firefly Nexus MCP server (nexus) does not start, its tools are missing, messages do not arrive, or the user asks which version or paths Nexus uses.
---

# Diagnose Firefly Nexus

## Steps

1. If the `nexus` tools are available, call `doctor`. It returns the server version, your agent identity, signing key status, mailbox permissions, and how many stored messages verify, without message content.
2. Check that `uv` is installed. Cursor, Grok Bot, Claude Code and Gemini CLI start the server with `uv run --frozen` from the plugin's `uv.lock`, which pins one reviewed version by hash. `uv` must be on the PATH of the app. An app opened from the macOS Dock often starts with `PATH=/usr/bin:/bin`, so link `uv` into `/usr/local/bin` or start the app from a terminal. The helper scripts (`scripts/nexus-launch`, and `scripts/nexus-launch.cmd` on Windows) also look in `~/.local/bin`, `~/.cargo/bin`, `/opt/homebrew/bin` and `/usr/local/bin`. If a helper script cannot find `uv`, it prints install instructions and exits with code 127.
   ```bash
   uv --version
   ```
   If it is missing, install uv (which also provides `uvx`):
   - macOS and Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - Or with Homebrew: `brew install uv`
   Then restart the app so it picks up the new PATH.
3. Check the version and run the read-only health check from a shell (`uvx` runs the same pinned version outside the plugin):
   ```bash
   uvx firefly-nexus==0.4.0 --version
   uvx firefly-nexus==0.4.0 doctor
   uvx firefly-nexus==0.4.0 doctor --json
   ```
4. Start the server by hand the same way the plugin does, to see its startup errors:
   ```bash
   uv run --directory <plugin-folder> --project <plugin-folder> --frozen --isolated --no-dev --no-build --no-config --no-python-downloads <plugin-folder>/server.py
   ```
   On macOS and Linux you can also run `<plugin-folder>/scripts/nexus-launch`. On Windows, use `<plugin-folder>\scripts\nexus-launch.cmd`. It waits for JSON-RPC lines on stdin; stop it with Ctrl+C.
5. Check paths and permissions:
   - Data: `~/.firefly-nexus/`, with the local mailbox in `~/.firefly-nexus/local-mailbox/` (directory 0700, files 0600).
   - Manifest of the files Nexus created: `~/.firefly-nexus/.nexus-manifest.json`.
   - Config: `~/.config/firefly-nexus/config.toml`, or the file named by `FIREFLY_NEXUS_CONFIG`.
   - Mailbox override: `--dir` or `FIREFLY_NEXUS_LOCAL_DIR`. Identity: `FIREFLY_NEXUS_AGENT`.
6. If messages do not arrive, call `list_participants` to confirm both agents are registered, and `mailbox_status` to see the unread count. Remember that a `passive` recipient reads messages when it next checks its mailbox.
7. If state looks stuck, `uvx firefly-nexus==0.4.0 recover` inspects stale locks and corrupt JSON without changing anything; it only acts with `--apply`.

## Rules

- `doctor` and `recover` without `--apply` are read-only. Prefer them before any change.
