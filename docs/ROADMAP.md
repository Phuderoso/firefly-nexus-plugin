# Roadmap

This is a short public roadmap for the Firefly plugin and Firefly Remote. It lists work that has already been discussed for the launch. Nothing here is a promise or a date. An item is done only when a release says so.

This repository is plugin v0.1.5, which pins `firefly-nexus==0.4.0`. The last published release before this version is v0.1.4.

## Planned

### Local server

- **`clean-data` confirmation and `--dry-run`.** In 0.4.0, `clean-data` deletes the paths in the manifest immediately. It does not ask for confirmation and has no `--dry-run`. The first-run skill says it does not ask for confirmation yet.

### Firefly Remote

- **Abuse protection.** Additional abuse protection for operator routes.

### Testing and repository

- **Windows test.** CI smoke-tests the stdio launch on a Windows runner. A real test matrix for macOS, Linux and Windows is still open, including install and uninstall in each app.
- **Compatibility matrix.** Publish what was actually tested. Until those results exist, untested combinations stay marked as not yet tested.

## Done

- **Neutral `doctor` wording (firefly-nexus 0.3.4).** The `doctor` output now says "messaging service" and "local stdio connector". Two lines still contain the word "bridge": the module path `firefly_nexus.bridge`, and the plugin list entry `- bridge:`.
- **Neutral `send_message` description and unknown-recipient error (firefly-nexus 0.3.4).** The MCP unknown-recipient error no longer lists every registered peer. It points to `find_agent` or `list_participants`, and names a close registered name when there is one. The shell `send` error still lists the available peers and aliases.
- **Plugin v0.1.4** pins `firefly-nexus==0.3.4`.
- **Windows mailbox lock (firefly-nexus 0.4.0).** File locks work on native Windows. The plugin no longer installs an `fcntl` stand-in.
- **Plugin v0.1.5** pins `firefly-nexus==0.4.0`. The plugin does not configure wake.
- **`RELEASING.md`.** Present in the plugin repository at v0.1.4. It describes how a release is cut and checked, and it has a rollback section.
- **CI.** `.github/workflows/ci.yml` checks JSON files, matching manifest versions, host launch commands, Claude plugin, marketplace and MCPB manifest validation, and a stdio smoke test on Ubuntu and Windows (`initialize`, `tools/list`, send/read, concurrent mailbox writes). `.github/workflows/codeql.yml` runs code scanning. The repository still has no `tests/` directory.

## Feedback

- Bugs and ideas: [GitHub issues](https://github.com/Phuderoso/firefly-nexus-plugin/issues)
- Questions: nexus@limeprime.online
- Security problems: do not open a public issue. Email nexus@limeprime.online with the subject `SECURITY: <short title>`.
