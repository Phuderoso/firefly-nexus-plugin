"""Entry point for the local Firefly Nexus MCP server.

Started by the plugin launcher as:
  uv run --directory <plugin> --project <plugin> --frozen --isolated --no-dev --no-build --no-config --no-python-downloads server.py
The dependency firefly-nexus==0.3.4 is pinned with hashes in uv.lock.
"""

import sys

if sys.platform == "win32":
    import win_compat

    win_compat.install()

from firefly_nexus.cli import main

if __name__ == "__main__":
    sys.exit(main(["mcp", *sys.argv[1:]]))
