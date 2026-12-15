# Magismet skill

An [agent skill](https://skills.sh) for running your Magismet dating account from a chat: sign-up, profile, birth details, avatar, compatibility-ranked people, likes, matches and messages. Adults (18+) only. Signing up needs an invite code.

## Install

```bash
npx skills add ketherchau/magismet-skill
```

Then add the connector `https://magismet-api.azurewebsites.net/mcp` in your app's connector or MCP settings. In Claude Code:

```bash
claude mcp add --transport http magismet https://magismet-api.azurewebsites.net/mcp
```

The skill holds instructions only. Sign-in happens on Magismet's own page, and you choose there how much the assistant may do. [Privacy](https://magismet-api.azurewebsites.net/privacy).
