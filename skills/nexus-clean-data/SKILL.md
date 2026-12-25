---
name: nexus-clean-data
description: Use when the user asks to remove, reset, or uninstall the local data that Firefly Nexus created, such as the local mailbox and its messages.
---

# Clean up Firefly Nexus data

`uvx firefly-nexus==0.3.2 clean-data` deletes only the files and directories listed in `~/.firefly-nexus/.nexus-manifest.json`, the record of what Nexus itself created. It never deletes the `~/.firefly-nexus/` folder itself and never touches files that are not in the manifest.

## Before running

- `clean-data` has no `--dry-run` and does not ask for confirmation. It deletes right away, including stored messages.
- Show the user what will be removed first:
  ```bash
  cat ~/.firefly-nexus/.nexus-manifest.json
  ```
- Ask the user to confirm, and offer to save a copy of the listed files if the messages matter.

## Run

```bash
uvx firefly-nexus==0.3.2 clean-data
```

The command prints JSON with `removed`, `kept` and `data_root`. Exit code 0 means everything listed was removed. An entry stays in `kept` when it could not be removed, for example a directory that still holds files Nexus did not create; those files are left in place.

## After running

Confirm with the user what was removed. The next start of `uvx firefly-nexus==0.3.2 mcp` creates a fresh local mailbox.
