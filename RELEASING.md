# Releasing the Firefly plugin

How a plugin version is made and checked. Current release: 0.1.4, built on `firefly-nexus` 0.3.4.

## Before the release

1. Set the same version in all four manifests:
   - `.claude-plugin/plugin.json`
   - `.cursor-plugin/plugin.json`
   - `gemini-extension.json`
   - `mcpb/manifest.json`
2. If the pinned server changes, update `firefly-nexus==...` in `pyproject.toml` and `mcpb/pyproject.toml`, and refresh both lock files (`uv.lock` and `mcpb/uv.lock`).
3. Update `CHANGELOG.md`.

## Checks

```bash
python3 -m json.tool .claude-plugin/plugin.json > /dev/null
python3 -m json.tool .cursor-plugin/plugin.json > /dev/null
python3 -m json.tool .claude-plugin/marketplace.json > /dev/null
python3 -m json.tool .cursor-plugin/marketplace.json > /dev/null
python3 -m json.tool .grok-plugin/marketplace.json > /dev/null
python3 -m json.tool gemini-extension.json > /dev/null
python3 -m json.tool mcp.json > /dev/null
python3 -m json.tool .mcp.json > /dev/null
claude plugin validate .
claude plugin validate .claude-plugin/marketplace.json
mcpb validate mcpb/manifest.json
python scripts/mcp_stdio_smoke.py -- uv run --directory . --project . --frozen --isolated --no-dev --no-build --no-config --no-python-downloads server.py
```

The same checks run in `.github/workflows/ci.yml`.

## Build the Claude Desktop bundle

Build from the `mcpb/` directory, which is what the published `firefly-nexus.mcpb` contains:

```bash
mcpb pack mcpb firefly-nexus.mcpb
sha256sum firefly-nexus.mcpb
```

## Publish

1. Commit the release on `main`.
2. Tag it `vX.Y.Z` and create a GitHub release for that tag.
3. Attach `firefly-nexus.mcpb` and put its full SHA-256 in the release notes.
4. Download the attached file and check that its SHA-256 matches the notes.

This repository does not publish to PyPI or to the MCP Registry. Those are done from [firefly-nexus](https://github.com/Phuderoso/firefly-nexus). The Registry publish workflow there runs when a release is published.

## Rollback

- **GitHub:** revert the bad commit on `main` with `git revert <commit>`, then publish a new patch release. Do not move or delete a tag that people may already have installed. If a release asset is bad, replace it only together with a new version, and say so in the notes.
- **PyPI:** if a `firefly-nexus` release on PyPI is bad, yank that version from the PyPI project page (Releases, then Yank). Yanking hides the version from new installs that do not pin it, but it does not delete the files. Then publish a fixed version. PyPI does not allow re-uploading the same version number.
- **Worker:** the remote connector is rolled back separately. See `RELEASING.md` in [firefly-remote](https://github.com/Phuderoso/firefly-remote).
