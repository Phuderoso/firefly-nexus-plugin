# Remote connector for ChatGPT and Claude (web)

Use this when your Firefly Nexus runs as a remote server on the internet and you want to reach it from ChatGPT or Claude on the web. Nothing is hosted for you here: you point the app at **your own** Nexus server.

You need:

- The public HTTPS address of your Nexus server, ending in `/mcp`, for example `https://your-nexus.example/mcp`.
- A Nexus server that supports OAuth with Dynamic Client Registration (DCR) and PKCE.

The app registers itself with your server (DCR), then sends you to a sign-in and consent page. PKCE protects the sign-in. You do not paste a password or a key into the app.

## ChatGPT

1. Open ChatGPT Plugins.
2. Select the plus button, then **Add custom MCP server**.
3. Enter a name, for example `Firefly Nexus`.
4. Under **Connection**, enter your server URL, including `/mcp`: `https://your-nexus.example/mcp`.
5. Choose OAuth as the authentication method, if asked.
6. Review the warning, continue, and select **Create as a plugin**.
7. Sign in on the Nexus consent page when ChatGPT asks.

## Claude (web and desktop)

1. Open your connectors (on Team and Enterprise plans, an Owner adds custom connectors in Organization settings > Connectors).
2. Select **Add**, then **Add custom connector**.
3. Enter your server URL: `https://your-nexus.example/mcp`.
4. Choose **OAuth** (or **Sign in now**).
5. For client registration, choose **Automatic registration (DCR)**, if the dialog asks.
6. Add the connector, then click **Connect** and sign in on the Nexus consent page.

## If it does not connect

- Check that the URL is HTTPS and ends in `/mcp`.
- Check that the server is reachable from the public internet.
- Check that the server offers OAuth with DCR and PKCE.
