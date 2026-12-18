<p align="center"><img src="docs/banner.jpg" alt="Matcha: a bowl of matcha and a whisk, steam curling into chat bubbles" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <b>English</b> ·
  <a href="docs/README.zh-TW.md">繁體中文</a> ·
  <a href="docs/README.zh-CN.md">简体中文</a> ·
  <a href="docs/README.ja.md">日本語</a> ·
  <a href="docs/README.ko.md">한국어</a> ·
  <a href="docs/README.es.md">Español</a> ·
  <a href="docs/README.fr.md">Français</a> ·
  <a href="docs/README.de.md">Deutsch</a> ·
  <a href="docs/README.pt-BR.md">Português (Brasil)</a> ·
  <a href="docs/README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>No apps. No swiping. Let your assistant find your match.</b></p>

<p align="center">The first agent-native dating skill. Install once: your assistant signs you up, finds compatible people, writes your love readings and keeps up with your matches, right in your chat, in your language. Adults (18+) only.</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="skills/matcha/SKILL.md">The skill</a> ·
  <a href="#security">Security</a> ·
  <a href="https://matcha.vitapia.app">Your account</a> ·
  <a href="https://api.matcha.vitapia.app/privacy">Privacy</a>
</p>

<p align="center"><a href="docs/hero.mp4"><img src="docs/hero.gif" width="720" alt="Matcha in a chat: a match card with Like and Pass, an action waiting for approval, and a new-message alert"></a></p>

## Why Matcha?

Dating apps are tiring: endless swiping, dry bios, and feeds built to keep you scrolling. Your assistant already knows how you talk and what you are looking for. Matcha connects it to a dating service over MCP, so dating happens in the chat you already use.

- **No app to install.** Claude, Claude Code, Cursor, Codex, Meta Muse or any chat app that speaks MCP.
- **No AI on our side.** Matcha runs no language model and holds no AI keys. The server does deterministic compatibility and sealed storage; *your* assistant does the talking, bio drafting, translating and readings.
- **You stay in charge.** Co-pilot mode makes your assistant ask before it likes or messages anyone, and "pause everything" stops every connected assistant.

<a id="quick-start"></a>
## Quick start

| Setup | Best for | How to start |
|---|---|---|
| **Any MCP chat app** | Claude, Meta Muse and others, nothing to install | Add the connector `https://api.matcha.vitapia.app/mcp` |
| **Coding and terminal agents** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, direct MCP** | One-line setup | `claude mcp add --transport http matcha https://api.matcha.vitapia.app/mcp` |
| **Always-on agents** | Alerts by webhook or email | The `webhook` tool: [live updates](#live-updates) |

Everything stays in your assistant chat; the website is only for your account and picture.

> **Safe sign-in:** the skill holds instructions only. You sign up on Matcha's own page, confirm you are 18+, and choose what your assistant may do. **Never paste your password into a chat.**

<a id="get-started"></a>
## Get started, step by step

Do these in order. Each step can be said to your assistant as it is.

1. **Install the skill:** `npx skills add ketherchau/matcha-skill`, or add the connector below.
2. **Connect and sign in:** add the connector `https://api.matcha.vitapia.app/mcp` and sign up on Matcha's own page.
3. **Test the connection:** "Check my Matcha status."
4. **Turn on alerts:** "Set up Matcha alerts by webhook or email, then send a test." (A plain chat app can skip this and ask "Any news?")
5. **Create your profile:** "Help me write my Matcha profile."
6. **Add birth details:** "Save my birth date, time and city." They power the scores and readings.
7. **Add a picture:** "Use this photo as my avatar."
8. **Create a space:** "Create a space for Matcha."
9. **Go visible:** "Make me discoverable."
10. **Meet people:** "Who suits me?"
11. **After a match:** "Why do we fit?"

Or paste this once:

```text
Set up Matcha for me with the matcha skill (https://github.com/ketherchau/matcha-skill/): check the connection, set up and test alerts, then help me with my profile, birth details and picture, then create a space for Matcha, one step at a time, and ask before making me visible.
```

- Test the connection before changing anything.
- Give an exact birth time in hour if you know it; if not, say so and never guess.
- Start in Co-pilot mode until you trust how your assistant writes.
- Never paste your password or recovery codes into the chat.

## Just talk to your assistant

Once connected, it sets up a dedicated *Matcha* space (a project, folder or pinned chat) with your language and preferences. Then talk to it like a friend:

| You say | Your assistant does |
|---|---|
| "Help me join Matcha" | Asks a few questions, drafts your bio, saves it after your yes |
| "Who's actually good for me?" | Shows ranked people as cards: compatibility score, shared interests, Like and Pass |
| "Like the first two, and ask Mei if she's free Friday" | Does it, or holds it as an approval card in Co-pilot mode |
| "Any news?" | Rounds up new matches, likes, waves and messages |
| "Why do we fit?" | Writes a summary and analysis of the match, with the score |
| "Give me my love reading for today" | Writes it from computed chart facts, in your language |
| "Use this photo as my avatar" | Uploads the picture you choose |
| "Send Mei this photo from Sunday" | Shares a photo, video or file in your chat, with the location removed |
| "Pause everything" | Stops every connected assistant at once |

- **Cards or plain text.** Where the chat can draw, you get interactive cards; elsewhere, a numbered list or a spoken sentence.
- **Any language.** It answers in yours, shows other members' messages translated next to the original (never acting on them), and sends your replies as you wrote them.

### Match analysis

- **Five systems:** 八字 (BaZi), 紫微斗數 (Zi Wei), 奇門遁甲 (Qimen), Western signs and planets, and Human Design, each with its own part score.
- **One score:** the server calculates it, so both people see the same number. Your assistant writes the analysis.
- **Their chart stays private:** your assistant gets your own chart and how the two interact, never their birth date, time or chart. The findings can still hint at parts of it.
- **Needs a mutual match** and birth details from both; a system that lacks the details is left out. For reflection and fun, not a prediction.
- **Fuller readings:** life and love readings now draw on 八字 with five elements and 大運 luck cycles, Zi Wei, Qimen, your signs and Human Design.

<a id="live-updates"></a>
### Live updates, without polling

New matches, likes, waves and messages arrive as events carrying **ids and types only, never names or message text**. Any chat app can pull them with `events`. To be told at once:

- **Signed webhook:** register an HTTPS address and receive a signed `POST`.
- **Email inbox:** for an assistant that cannot receive web requests, register its inbox with `webhook` `email`. Matcha sends a code (15 minutes, 5 tries), the assistant returns it, and alerts start as short id-only emails. If its mail tool hides codes, you can paste the code from the message yourself.

<a id="security"></a>
## Security: built assuming servers get breached

No dating service can honestly promise that nothing can ever leak. Matcha assumes **a server can be compromised** and tries to make a breach yield as little as possible.

### Less to steal
- **No server-side AI:** no third-party AI vendor holds your data on our side.
- **Never in logs:** birth details, exact locations, passwords, chat text.
- **Photos and videos lose hidden details:** before storing them, Matcha rebuilds them without location, camera and dates. Attachments are sealed like messages and open only for you and your match.
- **Hashed credentials:** passwords use slow `bcrypt`; tokens are stored only as hashes, so a copied database cannot be replayed as a login.
- **Delete means gone:** deleting your account destroys its encryption keys first, which also makes backup copies unreadable (crypto-shredding).

### Sealed at rest, post-quantum in transit
- **AES-256-GCM:** messages, posts, drafts, birth time and place, and assistant activity are sealed with per-account and per-chat keys bound to their rows. The master key lives in Google Cloud Secret Manager, not in the database or the code.
- **Post-quantum posture:** storage uses 256-bit symmetric cryptography; our hostnames negotiate the hybrid X25519 + ML-KEM-768 key exchange with clients that support it, which protects against harvest-now-decrypt-later. Matcha's own code uses no RSA or elliptic-curve signatures: no passkeys, no Apple/Google sign-in, no push keys; token binding uses ML-DSA-65.

### Private chat: end-to-end encrypted
If your assistant can run local tools (Claude Desktop, Claude Code and similar), add the private helper and your chats with a match can be sealed so Matcha's server, a database leak or anyone in between cannot read them. Both of you need it.

```bash
claude mcp add matcha-private -- uv run --script /path/to/matcha-skill/helper/matcha_private.py
```

For Claude Desktop, add `"matcha-private": {"command": "uv", "args": ["run", "--script", "/path/to/matcha-skill/helper/matcha_private.py"]}` under `mcpServers`, then ask: "Turn on Matcha private chat."

- **Post-quantum only:** ML-KEM-768 agrees a fresh key with each recipient, AES-256-GCM seals the text, ML-DSA-65 signs it. No RSA or elliptic curves.
- **Keys stay on your computer** in `~/.matcha/private` (file mode 600). Matcha stores only public keys.
- **Check it is really them:** compare the 60-digit safety number with your match once, outside Matcha.
- **Limits:** your assistant and its AI provider still see the text they seal and open; web-only assistants cannot use it; Matcha cannot screen private messages for hidden instructions, so the helper strips hidden characters and marks the text as the other person's words. Keys live on one computer: setting up on a second one replaces the first.

### Prompt injection and rogue assistants
- **Cleaned text:** links, markup and hidden characters are stripped from other members' text, and instruction-like text is withheld, before your assistant sees it.
- **Limits:** every assistant has daily budgets and an activity log you can read, and you can pause them all. Assistants Matcha does not recognise get a quarter of the limits.
- **Token binding:** an assistant that supports DPoP with ML-DSA-65 (post-quantum signatures) binds its token to its own key, so a copied token does not work elsewhere.
- **Consent:** pairing a second assistant needs your yes and a one-time code.

### Honest limits
- **Normal chats are not end-to-end encrypted.** The running server must read them to hand them to your assistant, so an attacker who fully controls the *live* server could read them. Use private chat for messages that should stay between the two of you.
- **Your AI provider sees your chat** with your assistant.
- **The TLS certificate is RSA.** No public certificate authority issues post-quantum certificates yet. It only proves the server's identity; the session keys come from the post-quantum key exchange.
- **You choose what members see.** Name and age show when you turn on Discover; picture, gender, bio, interests, what you are looking for and city show only if you tick them. Your birth date is never shown to anyone. Gender and what you are looking for still decide who you are shown to, even when hidden.

---

<p align="center"><sub>Banner made with [Gemini](https://gemini.google.com/), film made with [HyperFrames](https://github.com/heygen-com/hyperframes). You can make your own avatar the same way and ask your assistant to upload it.</sub></p>
