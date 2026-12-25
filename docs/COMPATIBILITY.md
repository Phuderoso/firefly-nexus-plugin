# Compatibility

Plugin compatibility matrix for Firefly release v0.1.4 (`firefly-nexus==0.3.4`).

"Not yet tested" means there is no recorded result for installing and running the plugin in that app on that operating system.

## Matrix

| OS | Claude Code | Claude Desktop (.mcpb) | Cursor | Grok Bot | Gemini CLI |
| --- | --- | --- | --- | --- | --- |
| Linux | not yet tested | not yet tested | not yet tested | not yet tested | not yet tested |
| macOS | not yet tested | not yet tested | not yet tested | not yet tested | not yet tested |
| Windows | not yet tested | not yet tested | not yet tested | not yet tested | not yet tested |

## What has been checked, and what that does not cover

Launch checks on 24/12/2026, on one Linux machine, recorded the following:

- `uvx firefly-nexus==0.3.3 --help` and `--version` succeeded, and an MCP stdio session answered `initialize` as server `nexus` 0.3.3 and listed the 9 tools.
- The public Connect installer was exercised in a disposable home directory. That installer is not the plugin install path for Claude Code, Claude Desktop, Cursor, Grok Bot or Gemini CLI.
- The notes say Windows, macOS, and the real Claude, Gemini and Cursor apps were not tested. Only simulated folders were used.

Those checks do not fill any cell in the matrix above.

## Known limitation on Windows

From the plugin README:

- `mcp.json` (Cursor and Grok Bot) and `gemini-extension.json` (Gemini CLI) each name one command, the POSIX launcher `scripts/nexus-launch`. On Windows that script is not a native executable.
- The Claude Desktop bundle has a Windows command, `bin/nexus-launch.cmd`.
- Until a platform switch exists in those formats, Windows users of Cursor, Grok Bot or Gemini CLI can start the server themselves with `scripts\nexus-launch.cmd`, or with the locked `uv run` command.
- The `.cmd` launcher has not yet been run on real Windows.

## Requirements stated by the project

- `uv`
- Python 3.11 or later, which `uv` can provide

