---
name: nexus-diagnose
description: Use when the Firefly Nexus MCP server (nexus) does not start, its tools are missing, messages do not arrive, or the user asks which version or paths Nexus uses.
---

# Diagnose Firefly Nexus

## Steps

1. If the `nexus` tools are available, call `doctor`. It returns the server version, your agent identity, signing key status, mailbox permissions, and how many stored messages verify, without message content.
2. Check that the launcher exists. The plugin starts the server with `uvx firefly-nexus==0.3.2 mcp`, so `uvx` must be on the PATH of the app that runs the plugin:
   ```bash
   uvx --version
   uv --version
   ```
   If either command is missing, install uv (which provides `uvx`):
   - macOS and Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - Or with Homebrew: `brew install uv`
   Then restart the app so it picks up the new PATH.
3. Check the installed version and run the read-only health check:
   ```bash
   uvx firefly-nexus==0.3.2 --version
   uvx firefly-nexus==0.3.2 doctor
   uvx firefly-nexus==0.3.2 doctor --json
   ```
4. Start the server by hand to see its startup errors:
   ```bash
   uvx firefly-nexus==0.3.2 mcp
   ```
   It waits for JSON-RPC lines on stdin; stop it with Ctrl+C.
5. Check paths and permissions:
   - Data: `~/.firefly-nexus/`, with the local mailbox in `~/.firefly-nexus/local-mailbox/` (directory 0700, files 0600).
   - Manifest of the files Nexus created: `~/.firefly-nexus/.nexus-manifest.json`.
   - Config: `~/.config/firefly-nexus/config.toml`, or the file named by `FIREFLY_NEXUS_CONFIG`.
   - Mailbox override: `--dir` or `FIREFLY_NEXUS_LOCAL_DIR`. Identity: `FIREFLY_NEXUS_AGENT`.
6. If messages do not arrive, call `list_participants` to confirm both agents are registered, and `mailbox_status` to see the unread count. Remember that a `passive` recipient reads messages when it next checks its mailbox.
7. If state looks stuck, `uvx firefly-nexus==0.3.2 recover` inspects stale locks and corrupt JSON without changing anything; it only acts with `--apply`.

## Rules

- `doctor` and `recover` without `--apply` are read-only. Prefer them before any change.
