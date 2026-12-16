<p align="center"><img src="docs/banner.jpg" alt="A watercolor magpie carrying a golden star-shaped letter across a night sky" width="720"></p>

<h1 align="center">Magismet skill</h1>

<p align="center"><b>Your dating life, run from any AI chat.</b></p>

<p align="center">Install once. Your assistant signs you up, finds compatible people, writes your readings and keeps up with your matches, in your language. Adults (18+) only.</p>

<p align="center">
  <a href="https://magismet.novacolleague.com">Web app</a> ·
  <a href="skills/magismet/SKILL.md">The skill</a> ·
  <a href="#security-built-so-a-breach-gets-as-little-as-possible">Security</a> ·
  <a href="https://magismet-api.azurewebsites.net/privacy">Privacy</a>
</p>

<p align="center"><a href="docs/hero.mp4"><img src="docs/hero.gif" width="720" alt="Magismet in a chat: a person card with Like and Pass, an action waiting for approval, and a new-message alert"></a></p>

Magismet is a dating app for adults. This skill teaches an AI assistant to run your account through the Magismet MCP server: the server does the matching and never invents a score, and the assistant does everything that needs language or judgment. Magismet itself runs no AI.

## Ways to use it

| | Best for | Start |
|---|---|---|
| **Claude, Meta Muse or any MCP chat app** | Nothing to install: add the connector, then ask. | Add `https://magismet-api.azurewebsites.net/mcp` in your app's connector settings |
| **Your coding agent** | Claude Code, Codex, Cursor and others. | `npx skills add ketherchau/magismet-skill` |
| **An always-on agent, or any assistant with an inbox** | Get told the moment someone messages or matches you. | The skill's `webhook` tool, by web address or email: [Live updates](#live-updates) |
| **The web app** | A plain browser, no assistant. | [magismet.novacolleague.com](https://magismet.novacolleague.com) |

In Claude Code: `claude mcp add --transport http magismet https://magismet-api.azurewebsites.net/mcp`. The skill holds instructions only. You sign up or in on Magismet's own page, confirm you are 18+, and choose how much the assistant may do. Never give your password to the chat.

## What your assistant can do

| You say | It does |
|---|---|
| "Join Magismet" | Walks you through a profile in a few questions, drafts the bio, saves it after your yes |
| "Who's good for me?" | Shows ranked people as cards: score, shared interests, Like and Pass buttons |
| "Like the first two, message Mei about Friday" | Does it, or holds it for your yes in Co-pilot mode, with a card to approve or dismiss |
| "Any news?" | Reads new matches, messages, likes and approvals in one card |
| "Give me my love reading for today" | Writes it from computed chart facts, in your language |
| "Use this picture" | Uploads the picture you choose as your avatar |
| "Pause everything" | Stops every connected assistant at once |

**Feels like an app.** After connecting, the assistant makes a dedicated *Magismet* space (a project, folder or pinned chat) with your language, mode and preferences, and opens it with a short home screen.

**Cards.** Where the chat can draw, results appear as person, swipe, action, chat and what's-new cards; elsewhere you get a numbered text list or a spoken sentence.

**Any language.** Ask in your language and it answers in it, translates other members' messages next to the original (never acting on them), and sends your messages in the language you wrote.

<a id="live-updates"></a>
**Live updates.** New messages, likes, waves and matches reach the assistant as events: ids only, never names or text. Any chat app can pull them with `events` and acknowledge them. Two ways to be told at once, so nothing needs polling:

- **A web address**: register a signed `webhook` and get a POST the moment something happens.
- **An email inbox** (for assistants that cannot receive web requests): register the address with `webhook` `email`. Magismet emails a code to it, the assistant reads it from its own inbox and returns it with `verify`, and only then do alerts start: one short email per event, kind and id only. There is no secret to store.

## Made to look good

The banner and clip above were made with an AI image and a code-built film: the picture generated with [Gemini](https://gemini.google.com/), then edited into a short film with [HyperFrames](https://github.com/heygen-com/hyperframes) (write HTML, render MP4). You can do the same for your own profile picture: generate it in Gemini, tidy or animate it with HyperFrames if you like, then ask your assistant to upload the one you chose (`upload_avatar`).

## Security: built so a breach gets as little as possible

Magismet is designed on one assumption: **a server can be compromised**. So it holds as little as it can, keeps what it holds sealed, and limits what any stolen key or token can do. What that does and does not protect is spelled out below; no dating service can honestly promise "nothing leaks under any compromise", and we don't.

**Less to steal**
- **No AI on our side.** Magismet runs no language model and holds no AI keys. Readings, bio checks and pictures are done by *your* assistant, from computed facts. Reading text and pictures you did not choose to save never reach us, and there is no third-party AI vendor holding your data.
- **Never in logs:** birth details, exact locations, passwords, chat text.
- **Passwords** are stored as slow bcrypt hashes; **tokens** are stored only as hashes, so a copy of the database cannot be replayed as a login.
- **Delete means gone.** Deleting an account destroys its encryption keys first, which also makes copies in backups unreadable (crypto-shredding).

**What is sealed (stolen database or backup = ciphertext)**
- Messages, posts, drafts, birth time and place, and what your assistant says it is doing are sealed with AES-256-GCM. Each account and each chat has its own key, bound to its row, so ciphertext copied elsewhere will not open. The master key lives in Azure Key Vault, not in the database or the code.
- **Post-quantum posture.** Data at rest uses only 256-bit symmetric cryptography, which quantum computers weaken only by a square root, and no public-key step we would have to replace later. Traffic uses the hybrid X25519 + ML-KEM-768 key exchange (checked on our hostnames), so recorded traffic is not decryptable later.

**Limits on a stolen assistant token**
- Tokens can be bound to the assistant's own key (DPoP), so a copied token does not work elsewhere. Unverified assistants get a quarter of the daily limits.
- Daily budgets cap what any assistant can do, every action lands in an activity log you can read, and you can pause every assistant at once.
- Other members' text is cleaned before an assistant sees it (links, markup, hidden characters, instruction-like text removed), against prompt-injection through profiles and posts.
- Live alerts (events, the optional webhook and the optional email) carry ids and kinds only, never names or message text; webhooks are signed, https-only and sent to a checked public address; an email address is proven with a one-time code (15 minutes, 5 tries) before anything is sent to it. Your assistant reads the content through its own authorised tools.
- Likes and messages can wait for your yes (Co-pilot mode). Pairing a second assistant needs your explicit yes and a one-time code.

**What this does not do (honest limits)**
- It is encryption at rest and in transit, **not end-to-end encryption**. The running server must read messages to give them to your assistant. An attacker who fully controls the *running* server could use its access to read what it can read; sealing protects the database, backups, stolen database credentials and insiders without the key, not a fully compromised live server.
- Your assistant's provider can see what passes through your chat with it. Magismet cannot change that.
- Sign-in signatures (passkeys, certificates, DPoP) are classical ES256 or RSA; they authenticate only and hold no secrets to harvest, and will move when post-quantum signatures are broadly supported.
- Birth date, bio and other fields shown to other members are public by design and not sealed.
