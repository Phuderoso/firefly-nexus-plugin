# Contributing

Thanks for helping with the Firefly plugin. This repository packages [firefly-nexus](https://github.com/Phuderoso/firefly-nexus) for Cursor, Grok Bot, Claude Code, Claude Desktop (`.mcpb`) and Gemini CLI. Changes to the server itself belong in the firefly-nexus repository.

## Ground rules

1. **No real paths, session ids, tokens, email addresses or message text** in docs, samples, issues or commit messages. Use placeholders such as `sess-example-0001` and `~/.firefly-nexus/`.
2. **Keep the pinned server version.** Each plugin release pins one reviewed version of `firefly-nexus` in `pyproject.toml` and `uv.lock` (currently `firefly-nexus==0.3.4`). Change the pin only on purpose, in both lock files (`uv.lock` and `mcpb/uv.lock`), and say so in the pull request.
3. **Keep the launcher flags.** The launcher runs `uv run --frozen`, so the lock file must match.
4. **Keep versions in sync.** The version appears in `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json` and `mcpb/manifest.json`.
5. **Do not report security problems in public issues.** See [SECURITY.md](SECURITY.md).

## Dev setup

You need [`uv`](https://docs.astral.sh/uv/) and Python 3.11 or later.

```bash
git clone https://github.com/Phuderoso/firefly-nexus-plugin
cd firefly-nexus-plugin
uv run --directory . --project . --frozen --isolated --no-dev --no-build --no-config --no-python-downloads server.py
```

You can also run `node scripts/nexus-launch.js` on every OS, or `./scripts/nexus-launch` on macOS and Linux.

The command starts the local MCP server over stdio. It waits for JSON-RPC messages on standard input.

## Pull requests

- Keep the change focused.
- Update `README.md` if install steps or behavior change.
- Update `CHANGELOG.md`.
- Say which apps you tested the change in.
