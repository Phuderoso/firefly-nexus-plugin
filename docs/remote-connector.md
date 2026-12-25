# Remote connector for ChatGPT and Claude (web)

Use this when you want to reach Firefly Nexus from ChatGPT or Claude on the web over HTTPS.

- **Public Firefly Remote server:** `https://remote.firefly-nexus.limeprime.online/mcp`
- **Account portal:** `https://remote.firefly-nexus.limeprime.online/account`
- **Self-hosted option:** you can also deploy your own instance from `Phuderoso/firefly-remote` and point the app at your own `/mcp` URL.

You need:

- The public HTTPS address of the Firefly Remote server, ending in `/mcp`: `https://remote.firefly-nexus.limeprime.online/mcp`.
- A client that supports OAuth 2.1 with Dynamic Client Registration (DCR) and PKCE (`S256`).

The app registers itself automatically (DCR), then sends you to the sign-in and consent page. PKCE protects the sign-in. You do not paste a password or API key into the app.

## Signing in

Regular accounts sign in by **inbound email** with no stored password:

1. On the sign-in page, copy the one-time 32-byte code shown for your browser session (valid for 10 minutes).
2. Send an email containing that code from your own email address to `login@limeprime.online`.
3. Click **I sent the email — Continue** in the same browser session, then approve OAuth access.

Designated reviewer test accounts use the **Reviewer test account sign-in** section on the same page (no MFA required).

## Managing your account (`/account`)

Open `https://remote.firefly-nexus.limeprime.online/account` in your browser (using your OAuth/login session) to manage your isolated account:

- **Create a one-time invite:** generates a 24-hour invite code to share out-of-band with another user (up to 20 invites/day).
- **Present an invite:** paste another user's invite code to request a mutual link.
- **Confirm a pending invite:** once the other user presents your code, confirm the link so both accounts can exchange messages.
- **Unlink a contact:** remove a mutual link from both accounts at any time.
- **Revoke all OAuth tokens:** immediately invalidates all active access and refresh tokens for your account.
- **Delete my account:** permanently deletes your account's Durable Object, messages, links (including your entry on peers' link lists), tokens, sessions, and invites.

These account-management actions live exclusively on `/account` and are not exposed as MCP tools.

## ChatGPT

1. Open ChatGPT Plugins.
2. Select the plus button, then **Add custom MCP server**.
3. Enter a name, for example `Firefly Nexus`.
4. Under **Connection**, enter: `https://remote.firefly-nexus.limeprime.online/mcp`.
5. Choose OAuth as the authentication method, if asked.
6. Review the warning, continue, and select **Create as a plugin**.
7. Sign in and approve consent when ChatGPT asks.

## Claude (web and desktop)

1. Open your connectors (on Team and Enterprise plans, an Owner adds custom connectors in Organization settings > Connectors).
2. Select **Add**, then **Add custom connector**.
3. Enter your server URL: `https://remote.firefly-nexus.limeprime.online/mcp`.
4. Choose **OAuth** (or **Sign in now**).
5. For client registration, choose **Automatic registration (DCR)**, if the dialog asks.
6. Add the connector, then click **Connect** and sign in on the consent page.

## If it does not connect

- Check that the URL is HTTPS and ends in `/mcp`.
- Check that OAuth metadata responds at `https://remote.firefly-nexus.limeprime.online/.well-known/oauth-authorization-server`.
- If you revoked tokens on `/account`, disconnect and reconnect the connector to re-authorize.
