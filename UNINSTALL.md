# Uninstall Firefly

This page explains how to remove the Firefly plugin from each app and how to delete the data it stores. Removing the plugin does not delete the local data; see [Delete local data](#delete-local-data).

The plugin and extension name is `firefly-nexus` in every app.

## Claude Code

In a Claude Code session:

```
/plugin uninstall firefly-nexus@firefly-nexus
```

To also remove the marketplace:

```
/plugin marketplace remove firefly-nexus
```

The same actions are available from the shell as `claude plugin uninstall firefly-nexus@firefly-nexus` and `claude plugin marketplace remove firefly-nexus`. Removing a marketplace can uninstall the plugins installed from it.

The Claude Code marketplace was added after release 0.1.2. If you installed the plugin another way, use that app's steps below.

## Claude Desktop (.mcpb)

1. Open Claude Desktop and go to **Settings > Extensions** (or **Settings > Desktop app**, then **Manage** next to Extensions).
2. Find **Firefly** (`firefly-nexus`) and remove it. [CONFERIR: the exact label of the remove control in Claude Desktop]

## Cursor

1. Open **Customize** in the sidebar, which lists installed plugins.
2. Find **Firefly** (`firefly-nexus`) and uninstall it. [CONFERIR: the exact uninstall control in the Cursor UI]

If you loaded the folder as a local plugin from `~/.cursor/plugins/local`, remove that folder instead. [CONFERIR]

## Grok Bot

[CONFERIR: where Grok Bot lists installed plugins and how to remove one]

## Gemini CLI

```bash
gemini extensions uninstall firefly-nexus
```

Run `gemini extensions list` to check that it is gone.

## Delete local data

The local server stores its data in `~/.firefly-nexus/`.

Option 1: let Nexus remove what it created.

```bash
cat ~/.firefly-nexus/.nexus-manifest.json
uvx firefly-nexus==0.3.4 clean-data
```

`clean-data` deletes only the files and directories listed in `~/.firefly-nexus/.nexus-manifest.json`, the record of what Nexus itself created. It deletes right away, without asking, including stored messages. It does not delete the `~/.firefly-nexus/` folder itself, and it leaves files that Nexus did not create.

Option 2: delete the folder by hand.

```bash
rm -rf ~/.firefly-nexus/
```

On Windows, delete the `.firefly-nexus` folder in your user profile with File Explorer. [CONFERIR: the exact Windows path]

## Firefly Remote

If you connected an app to Firefly Remote (https://remote.firefly-nexus.limeprime.online):

1. Disconnect the Firefly Remote connector in the app.
2. To revoke app access, sign in at https://remote.firefly-nexus.limeprime.online/account and, under **Security & tokens**, click **Revoke all OAuth tokens**. This revokes the tokens of every connected app.
3. To delete the account, on the same page, under **Security & tokens**, click **Delete my account and all data**.

See the privacy policy for what account deletion removes: https://firefly-nexus.limeprime.online/privacy

## Questions

nexus@limeprime.online
