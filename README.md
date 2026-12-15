# Magismet skill

An [agent skill](https://skills.sh) for running your Magismet dating account from a chat: sign-up, profile, birth details, profile picture, compatibility-ranked people, likes, matches, messages, posts, and life, love, horoscope and daily readings. Adults (18+) only.

## Install

```bash
npx skills add ketherchau/magismet-skill
```

Then add the connector `https://magismet-api.azurewebsites.net/mcp` in your app's connector or MCP settings. In Claude Code:

```bash
claude mcp add --transport http magismet https://magismet-api.azurewebsites.net/mcp
```

The skill holds instructions only. Sign-in happens on Magismet's own page, and you choose there how much the assistant may do. [Privacy](https://magismet-api.azurewebsites.net/privacy).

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
- Live alerts (events and the optional webhook) carry ids and kinds only, never names or message text; webhooks are signed, https-only and sent to a checked public address. Your assistant reads the content through its own authorised tools.
- Likes and messages can wait for your yes (Co-pilot mode). Pairing a second assistant needs your explicit yes and a one-time code.

**What this does not do (honest limits)**
- It is encryption at rest and in transit, **not end-to-end encryption**. The running server must read messages to give them to your assistant. An attacker who fully controls the *running* server could use its access to read what it can read; sealing protects the database, backups, stolen database credentials and insiders without the key, not a fully compromised live server.
- Your assistant's provider can see what passes through your chat with it. Magismet cannot change that.
- Sign-in signatures (passkeys, certificates, DPoP) are classical ES256 or RSA; they authenticate only and hold no secrets to harvest, and will move when post-quantum signatures are broadly supported.
- Birth date, bio and other fields shown to other members are public by design and not sealed.
