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

## Windows launch

Cursor, Grok Bot, Grok Build, Claude Code and Gemini CLI start the server with `uv` and an `args` array. Those hosts do not document a per-OS command switch, so `uv` must be on the host PATH. The Claude Desktop bundle keeps `bin/nexus-launch` on macOS and Linux and `bin/nexus-launch.cmd` on Windows through `platform_overrides.win32`.

CI smoke-tests the `uv` launch on Ubuntu and Windows: `initialize`, `tools/list`, `send_message` and `read_messages` in a temporary mailbox, plus concurrent writers. Ubuntu also starts the POSIX launcher with `PATH=/usr/bin:/bin` and `uv` only in `~/.local/bin`. The Windows job runs the plugin `.cmd` and the MCPB `.cmd` in separate steps. On Windows the plugin entry point installs an `fcntl` stand-in so the pinned 0.3.4 server can load. Installing the plugin in each desktop app is still untested, so the matrix cells stay "not yet tested".

## Requirements stated by the project

- `uv`
- Python 3.11 or later, which `uv` can provide

