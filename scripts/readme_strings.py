"""README strings, one dict per language. Keep every language in step with "en"; see readme_i18n.py."""
T = {}

T['en'] = dict(
    banner_alt='Matcha: a bowl of matcha and a whisk, steam curling into chat bubbles',
    tagline='No apps. No swiping. Let your assistant find your match.',
    intro='The first agent-native dating skill. Install once: your assistant signs you up, finds compatible people, writes your love readings and keeps up with your matches, right in your chat, in your language. Adults (18+) only.',
    nav=['Quick start', 'The skill', 'Security', 'Your account', 'Privacy'],
    gif_alt='Matcha in a chat: a match card with Like and Pass, an action waiting for approval, and a new-message alert',
    why='Why Matcha?',
    why_body=r'''
Dating apps are tiring: endless swiping, dry bios, and feeds built to keep you scrolling. Your assistant already knows how you talk and what you are looking for. Matcha connects it to a dating service over MCP, so dating happens in the chat you already use.

- **No app to install.** Claude, Claude Code, Cursor, Codex, Meta Muse or any chat app that speaks MCP.
- **No AI on our side.** Matcha runs no language model and holds no AI keys. The server does deterministic compatibility and sealed storage; *your* assistant does the talking, bio drafting, translating and readings.
- **You stay in charge.** Co-pilot mode makes your assistant ask before it likes or messages anyone, and "pause everything" stops every connected assistant.
''',
    quick='Quick start',
    quick_body=r'''
| Setup | Best for | How to start |
|---|---|---|
| **Any MCP chat app** | Claude, Meta Muse and others, nothing to install | Add the connector `{API}/mcp` |
| **Coding and terminal agents** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, direct MCP** | One-line setup | `claude mcp add --transport http matcha {API}/mcp` |
| **Always-on agents** | Alerts by webhook or email | The `webhook` tool: [live updates](#live-updates) |

Everything stays in your assistant chat; the website is only for your account and picture.

> **Safe sign-in:** the skill holds instructions only. You sign up on Matcha's own page, confirm you are 18+, and choose what your assistant may do. **Never paste your password into a chat.**
''',
    start='Get started, step by step',
    start_body=r'''
Do these in order. Each step can be said to your assistant as it is.

1. **Install the skill:** `npx skills add {REPO}`, or add the connector below.
2. **Connect and sign in:** add the connector `{API}/mcp` and sign up on Matcha's own page.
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
Set up Matcha for me with the matcha skill (https://github.com/{REPO}/): check the connection, set up and test alerts, then help me with my profile, birth details and picture, then create a space for Matcha, one step at a time, and ask before making me visible.
```

- Test the connection before changing anything.
- Give an exact birth time in hour if you know it; if not, say so and never guess.
- Start in Co-pilot mode until you trust how your assistant writes.
- Never paste your password or recovery codes into the chat.
''',
    talk='Just talk to your assistant',
    talk_body=r'''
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
''',
    security='Security: built assuming servers get breached',
    security_body=r'''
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
claude mcp add matcha-private -- uv run --script {HELPER}
```

For Claude Desktop, add `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` under `mcpServers`, then ask: "Turn on Matcha private chat."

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
''',
    footer='Banner made with [Gemini](https://gemini.google.com/), film made with [HyperFrames](https://github.com/heygen-com/hyperframes). You can make your own avatar the same way and ask your assistant to upload it.',
)

T['zh-TW'] = dict(
    banner_alt='一碗抹茶和茶筅，熱氣繞成對話泡泡',
    tagline='不用 App，不用滑。讓你的助理幫你找到對的人。',
    intro='首個為 AI 代理而生的交友技能。安裝一次，助理就能幫你註冊、尋找合拍的人、撰寫感情運勢、追蹤配對，全都在你的對話裡，用你的語言。僅限 18 歲以上成人。',
    nav=['快速開始', '技能檔', '安全', '我的帳戶', '隱私權'],
    gif_alt='對話中的 Matcha：可按喜歡或略過的配對卡片、等待你批准的動作，以及新訊息通知',
    why='為什麼選 Matcha？',
    why_body=r'''
交友 App 讓人疲累：滑不完的照片、乏味的自我介紹、只想讓你一直滑下去的動態。你的助理早就知道你怎麼說話、在找什麼樣的人。Matcha 透過 MCP 把它連到交友服務，讓交友就發生在你平常使用的對話裡。

- **不必安裝 App。** Claude、Claude Code、Cursor、Codex、Meta Muse，或任何支援 MCP 的聊天 App 都可以。
- **我們這端沒有 AI。** Matcha 不執行任何語言模型，也不持有 AI 金鑰。伺服器只做固定規則的契合度計算與加密儲存；聊天、草擬自我介紹、翻譯和解讀都由*你的*助理完成。
- **主控權在你手上。** 副駕模式下，助理在按喜歡或傳訊息前會先問你；說一句「全部暫停」，所有已連接的助理立即停止。
''',
    quick='快速開始',
    quick_body=r'''
| 方式 | 適合 | 如何開始 |
|---|---|---|
| **任何 MCP 聊天 App** | Claude、Meta Muse 等，免安裝 | 新增連接器 `{API}/mcp` |
| **程式開發與終端機代理** | Claude Code、Codex、Cursor | `npx skills add {REPO}` |
| **Claude Code 直接連 MCP** | 一行完成 | `claude mcp add --transport http matcha {API}/mcp` |
| **常駐代理** | 用 webhook 或電子郵件接收通知 | 使用 `webhook` 工具：[即時通知](#live-updates) |

一切都在助理的聊天中進行；網站只用於管理帳戶和頭像。

> **安全登入：** 技能檔只包含操作說明。你在 Matcha 自己的頁面註冊、確認已滿 18 歲，並決定助理可以做什麼。**絕對不要把密碼貼到對話裡。**
''',
    start='一步步開始',
    start_body=r'''
請依序完成。每一步都可以直接照著對助理說。

1. **安裝技能：** `npx skills add {REPO}`，或新增下面的連接器。
2. **連接並登入：** 新增連接器 `{API}/mcp`，在 Matcha 自己的頁面註冊。
3. **測試連接：**「查一下我的 Matcha 狀態。」
4. **開啟通知：**「用 webhook 或電子郵件設定 Matcha 通知，然後發一則測試。」（一般聊天 App 可略過，直接問「有什麼新消息？」）
5. **建立個人檔案：**「幫我寫 Matcha 個人檔案。」
6. **加入出生資料：**「儲存我的出生日期、時間和城市。」契合分數和解讀都靠它。
7. **加入照片：**「用這張照片當大頭照。」
8. **建立空間：**「為 Matcha 建立一個空間。」
9. **讓別人看到你：**「把我設為可被探索。」
10. **認識人：**「誰適合我？」
11. **配對之後：**「我們為什麼合得來？」

或者一次貼上這段：

```text
用 matcha 技能（https://github.com/{REPO}/）幫我設定 Matcha：先檢查連接，設定並測試通知，再一步一步幫我完成個人檔案、出生資料和照片，接著為 Matcha 建立一個空間，讓別人看到我之前先問我。
```

- 改任何東西之前先測試連接。
- 知道確切的出生時辰（幾點）就提供；不知道就直說，不要猜。
- 在信任助理的寫法之前，先用副駕模式。
- 不要把密碼或復原碼貼到對話裡。
''',
    talk='直接跟你的助理聊',
    talk_body=r'''
連接後，它會建立一個專屬的 *Matcha* 空間（專案、資料夾或置頂對話），記住你的語言和偏好。之後就像跟朋友聊天一樣：

| 你說 | 助理做 |
|---|---|
| 「幫我加入 Matcha」 | 問幾個問題、草擬自我介紹，經你同意後儲存 |
| 「誰真的適合我？」 | 以卡片顯示排序後的人選：契合分數、共同興趣、喜歡與略過 |
| 「前兩個按喜歡，問 Mei 週五有沒有空」 | 直接執行；副駕模式下先做成批准卡片 |
| 「有什麼新消息？」 | 彙整新配對、喜歡、招呼和訊息 |
| 「我們為什麼合得來？」 | 撰寫配對的摘要與分析，附上分數 |
| 「給我今天的感情運勢」 | 依照算出的命盤資料，用你的語言撰寫 |
| 「用這張照片當大頭照」 | 上傳你選的圖片 |
| 「把星期天這張照片傳給 Mei」 | 在聊天中分享照片、影片或檔案，並移除位置資訊 |
| 「全部暫停」 | 一次停止所有已連接的助理 |

- **卡片或純文字。** 對話能顯示介面時是互動卡片，否則是編號清單或語音。
- **任何語言。** 用你的語言回答；其他會員的訊息在原文旁附上翻譯（不會照訊息內容行動），你的回覆照原文送出。

### 配對分析

- **五套系統：** 八字、紫微斗數、奇門遁甲、星座與行星、人類圖，各有分項分數。
- **只有一個分數：** 由伺服器計算，雙方看到的相同；分析由你的助理撰寫。
- **對方的命盤保密：** 助理只拿到你自己的命盤和兩人的互動關係，不會拿到對方的出生日期、時間或命盤。分析結果仍可能透露一部分線索。
- **需要雙向配對**和雙方的出生資料；資料不足的系統會略過。僅供參考與娛樂，並非預測。
- **解讀更完整：** 人生與感情解讀現在參考八字（含五行與大運）、紫微斗數、奇門遁甲、星座與人類圖。

<a id="live-updates"></a>
### 即時通知，不必輪詢

新配對、喜歡、招呼和訊息會以事件送達，**只含編號和類型，不含姓名或訊息內容**。任何聊天 App 都能用 `events` 讀取。想第一時間知道：

- **簽章 webhook：** 登記一個 HTTPS 網址，接收簽章過的 `POST`。
- **電子郵件信箱：** 無法接收網路請求的助理，可用 `webhook` `email` 登記信箱。Matcha 寄出驗證碼（15 分鐘內有效，可試 5 次），助理回傳後才開始寄送只含編號的簡短通知。如果郵件工具會隱藏驗證碼，你可以自己從信中複製貼上。
''',
    security='安全：以「伺服器可能被入侵」為前提設計',
    security_body=r'''
沒有任何交友服務能誠實保證資料永遠不外洩。Matcha 假設**伺服器可能被攻破**，盡量讓入侵者拿到的東西越少越好。

### 讓可偷的東西更少
- **伺服器端沒有 AI：** 我們這端沒有第三方 AI 廠商持有你的資料。
- **不寫入日誌：** 出生資料、精確位置、密碼、對話內容。
- **照片與影片去除隱藏資料：** 儲存前，Matcha 會重建檔案，移除位置、相機與日期資訊。附件與訊息一樣加密，只有你和配對對象能開啟。
- **雜湊憑證：** 密碼用慢速 `bcrypt`；權杖只存雜湊值，即使資料庫被複製也無法拿來登入。
- **刪除就是消失：** 刪除帳號時先銷毀其加密金鑰，備份中的資料也隨之無法讀取。

### 儲存加密，傳輸抗量子
- **AES-256-GCM：** 訊息、貼文、草稿、出生時間地點和助理活動，以每個帳號、每段對話各自的金鑰加密並綁定資料列。主金鑰存在 Google Cloud Secret Manager，不在資料庫或程式碼裡。
- **後量子防護：** 儲存使用 256 位元對稱加密；我們的網域會與支援的用戶端協商 X25519 + ML-KEM-768 混合金鑰交換，防範「先擷取、日後解密」。Matcha 自己的程式碼不使用 RSA 或橢圓曲線簽章：沒有通行密鑰、沒有 Apple／Google 登入、沒有推播金鑰；權杖綁定使用 ML-DSA-65。

### 私密聊天：端對端加密
如果你的助理能執行本機工具（Claude Desktop、Claude Code 等），加入私密小幫手後，你和配對對象的對話可以被封存，Matcha 伺服器、資料庫外洩或中間任何人都讀不到。雙方都需要安裝。

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Claude Desktop 請在 `mcpServers` 底下加入 `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}`，然後說：「開啟 Matcha 私密聊天。」

- **只用後量子演算法：** ML-KEM-768 與每位收件人協商新金鑰，AES-256-GCM 封存文字，ML-DSA-65 簽章。沒有 RSA 或橢圓曲線。
- **金鑰留在你的電腦上**，存放於 `~/.matcha/private`（檔案權限 600）。Matcha 只儲存公開金鑰。
- **確認真的是對方：** 在 Matcha 以外的管道，和配對對象核對一次 60 位數的安全碼。
- **限制：** 你的助理和它的 AI 供應商仍看得到它封存和開啟的文字；只能在網頁上使用的助理無法使用；Matcha 無法檢查私密訊息裡的隱藏指令，所以小幫手會移除隱藏字元，並標明這是對方說的話。金鑰只存在一台電腦：在第二台電腦設定會取代第一台。

### 提示注入與失控助理
- **文字清理：** 其他會員的文字在送到你的助理前，會移除連結、標記和隱藏字元，並扣住像指令的內容。
- **用量上限：** 每個助理都有每日額度和你可查看的活動紀錄，也能全部暫停。Matcha 不認得的助理只有四分之一額度。
- **權杖綁定：** 支援 ML-DSA-65（後量子簽章）DPoP 的助理會把權杖綁定到自己的金鑰，複製走的權杖無法在別處使用。
- **明確同意：** 配對第二個助理需要你同意和一次性代碼。

### 誠實說明限制
- **一般聊天不是端對端加密。** 運作中的伺服器必須讀取訊息才能交給你的助理，完全控制*運行中*伺服器的攻擊者可以讀到。只想兩人之間知道的訊息，請用私密聊天。
- **你的 AI 供應商看得到**你和助理的對話。
- **TLS 憑證是 RSA。** 目前沒有公開憑證機構簽發後量子憑證。它只用來證明伺服器身分；連線金鑰來自後量子金鑰交換。
- **會員看得到什麼由你決定。** 開啟探索後會顯示名字和年齡；照片、性別、自我介紹、興趣、想找的對象和城市，只有你勾選才會顯示。出生日期永遠不會顯示給任何人。即使隱藏，性別和想找的對象仍會決定你會被推薦給誰。
''',
    footer='橫幅由 [Gemini](https://gemini.google.com/) 生成，短片用 [HyperFrames](https://github.com/heygen-com/hyperframes) 製作。你也可以用同樣方式做自己的大頭照，再請助理上傳。',
)

T['zh-CN'] = dict(
    banner_alt='一碗抹茶和茶筅，热气绕成对话气泡',
    tagline='不用 App，不用滑。让你的助理帮你找到对的人。',
    intro='首个为 AI 代理而生的交友技能。安装一次，助理就能帮你注册、寻找合拍的人、撰写感情运势、跟进配对，全部在你的对话里，用你的语言。仅限 18 岁以上成人。',
    nav=['快速开始', '技能文件', '安全', '我的账户', '隐私政策'],
    gif_alt='对话中的 Matcha：可点喜欢或跳过的配对卡片、等待你批准的操作，以及新消息提醒',
    why='为什么选 Matcha？',
    why_body=r'''
交友 App 让人疲惫：滑不完的照片、干巴巴的自我介绍、只想让你一直刷下去的信息流。你的助理早就知道你怎么说话、想找什么样的人。Matcha 通过 MCP 把它连接到交友服务，让交友就发生在你平时用的对话里。

- **无需安装 App。** Claude、Claude Code、Cursor、Codex、Meta Muse，或任何支持 MCP 的聊天 App 都可以。
- **我们这端没有 AI。** Matcha 不运行任何语言模型，也不持有 AI 密钥。服务器只做规则固定的匹配计算和加密存储；聊天、起草自我介绍、翻译和解读都由*你的*助理完成。
- **决定权在你。** 副驾模式下，助理在点喜欢或发消息前会先问你；说一句“全部暂停”，所有已连接的助理立即停止。
''',
    quick='快速开始',
    quick_body=r'''
| 方式 | 适合 | 如何开始 |
|---|---|---|
| **任意 MCP 聊天 App** | Claude、Meta Muse 等，免安装 | 添加连接器 `{API}/mcp` |
| **编程与终端代理** | Claude Code、Codex、Cursor | `npx skills add {REPO}` |
| **Claude Code 直连 MCP** | 一行完成 | `claude mcp add --transport http matcha {API}/mcp` |
| **常驻代理** | 通过 webhook 或邮件接收提醒 | 使用 `webhook` 工具：[实时提醒](#live-updates) |

一切都在助理的聊天中进行；网站只用于管理账户和头像。

> **安全登录：** 技能文件只包含操作说明。你在 Matcha 自己的页面注册、确认已满 18 岁，并决定助理能做什么。**永远不要把密码粘贴到对话里。**
''',
    start='一步步开始',
    start_body=r'''
请按顺序完成。每一步都可以直接照着对助理说。

1. **安装技能：** `npx skills add {REPO}`，或添加下面的连接器。
2. **连接并登录：** 添加连接器 `{API}/mcp`，在 Matcha 自己的页面注册。
3. **测试连接：**“查一下我的 Matcha 状态。”
4. **开启通知：**“用 webhook 或电子邮件设置 Matcha 通知，然后发一条测试。”（普通聊天 App 可跳过，直接问“有什么新消息？”）
5. **创建个人资料：**“帮我写 Matcha 个人资料。”
6. **添加出生信息：**“保存我的出生日期、时间和城市。”匹配分数和解读都靠它。
7. **添加照片：**“用这张照片当头像。”
8. **创建空间：**“为 Matcha 创建一个空间。”
9. **让别人看到你：**“把我设为可被发现。”
10. **认识人：**“谁适合我？”
11. **匹配之后：**“我们为什么合得来？”

或者一次性粘贴这段：

```text
用 matcha 技能（https://github.com/{REPO}/）帮我设置 Matcha：先检查连接，设置并测试提醒，再一步一步帮我完成个人资料、出生信息和照片，然后为 Matcha 创建一个空间，让别人看到我之前先问我。
```

- 改任何东西之前先测试连接。
- 知道确切的出生时辰（几点）就提供；不知道就直说，不要猜。
- 在信任助理的写法之前，先用副驾模式。
- 不要把密码或恢复码粘贴到对话里。
''',
    talk='直接和你的助理聊',
    talk_body=r'''
连接后，它会建立专属的 *Matcha* 空间（项目、文件夹或置顶对话），记住你的语言和偏好。之后像和朋友聊天一样：

| 你说 | 助理做 |
|---|---|
| “帮我加入 Matcha” | 问几个问题、起草自我介绍，你同意后保存 |
| “谁真的适合我？” | 用卡片显示排序后的人选：匹配分数、共同兴趣、喜欢与跳过 |
| “前两个点喜欢，问 Mei 周五有没有空” | 直接执行；副驾模式下先生成批准卡片 |
| “有什么新消息？” | 汇总新配对、喜欢、招呼和消息 |
| “我们为什么合得来？” | 撰写匹配的摘要与分析，附上分数 |
| “给我今天的感情运势” | 根据计算出的命盘数据，用你的语言撰写 |
| “用这张照片当头像” | 上传你选的图片 |
| “把星期天这张照片发给 Mei” | 在聊天中分享照片、视频或文件，并移除位置信息 |
| “全部暂停” | 一次停止所有已连接的助理 |

- **卡片或纯文字。** 对话能显示界面时是互动卡片，否则是编号列表或语音。
- **任何语言。** 用你的语言回答；其他会员的消息在原文旁附上翻译（不会照消息内容行动），你的回复按原文发送。

### 匹配分析

- **五套体系：** 八字、紫微斗数、奇门遁甲、星座与行星、人类图，各有分项分数。
- **只有一个分数：** 由服务器计算，双方看到的相同；分析由你的助理撰写。
- **对方的命盘保密：** 助理只拿到你自己的命盘和两人的互动关系，不会拿到对方的出生日期、时间或命盘。分析结果仍可能透露一部分线索。
- **需要双向匹配**和双方的出生信息；信息不足的体系会略过。仅供参考与娱乐，并非预测。
- **解读更完整：** 人生与感情解读现在参考八字（含五行与大运）、紫微斗数、奇门遁甲、星座与人类图。

<a id="live-updates"></a>
### 实时提醒，无需轮询

新配对、喜欢、招呼和消息以事件送达，**只含编号和类型，不含姓名或消息内容**。任何聊天 App 都能用 `events` 读取。想第一时间知道：

- **签名 webhook：** 登记一个 HTTPS 地址，接收带签名的 `POST`。
- **电子邮箱：** 无法接收网络请求的助理，可用 `webhook` `email` 登记邮箱。Matcha 发送验证码（15 分钟内有效，可试 5 次），助理回传后才开始发送只含编号的简短提醒。如果邮件工具会隐藏验证码，你可以自己从邮件中复制粘贴。
''',
    security='安全：按“服务器可能被攻破”来设计',
    security_body=r'''
没有任何交友服务能诚实地保证数据永不泄露。Matcha 假设**服务器可能被攻破**，尽量让入侵者拿到的东西越少越好。

### 让可偷的东西更少
- **服务器端没有 AI：** 我们这端没有第三方 AI 厂商持有你的数据。
- **不写入日志：** 出生信息、精确位置、密码、聊天内容。
- **照片和视频去除隐藏信息：** 存储前，Matcha 会重建文件，移除位置、相机和日期信息。附件和消息一样加密，只有你和匹配对象能打开。
- **凭证只存哈希：** 密码用慢速 `bcrypt`；令牌只存哈希值，即使数据库被复制也无法用来登录。
- **删除即消失：** 删除账号时先销毁其加密密钥，备份中的数据也随之无法读取。

### 存储加密，传输抗量子
- **AES-256-GCM：** 消息、帖子、草稿、出生时间地点和助理活动，用每个账号、每段对话各自的密钥加密并绑定数据行。主密钥存放在 Google Cloud Secret Manager，不在数据库或代码里。
- **后量子防护：** 存储使用 256 位对称加密；我们的域名会与支持的客户端协商 X25519 + ML-KEM-768 混合密钥交换，防范“先截获、日后解密”。Matcha 自己的代码不使用 RSA 或椭圆曲线签名：没有通行密钥、没有 Apple／Google 登录、没有推送密钥；令牌绑定使用 ML-DSA-65。

### 私密聊天：端到端加密
如果你的助理能运行本地工具（Claude Desktop、Claude Code 等），加上私密助手后，你和匹配对象的聊天可以被封存，Matcha 服务器、数据库泄露或中间任何人都读不到。双方都需要安装。

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Claude Desktop 请在 `mcpServers` 下加入 `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}`，然后说：“开启 Matcha 私密聊天。”

- **只用后量子算法：** ML-KEM-768 与每位收件人协商新密钥，AES-256-GCM 封存文字，ML-DSA-65 签名。没有 RSA 或椭圆曲线。
- **密钥留在你的电脑上**，存放于 `~/.matcha/private`（文件权限 600）。Matcha 只保存公钥。
- **确认真的是对方：** 在 Matcha 以外的渠道，和匹配对象核对一次 60 位数字的安全码。
- **局限：** 你的助理和它的 AI 提供商仍能看到它封存和打开的文字；只能在网页上使用的助理用不了；Matcha 无法检查私密消息里的隐藏指令，所以助手会去掉隐藏字符，并标明这是对方说的话。密钥只在一台电脑上：在第二台电脑上设置会替换第一台。

### 提示注入与失控助理
- **文字清理：** 其他会员的文字送到你的助理前，会去掉链接、标记和隐藏字符，并扣下像指令的内容。
- **用量上限：** 每个助理都有每日额度和你能查看的活动记录，也可以全部暂停。Matcha 不认识的助理只有四分之一额度。
- **令牌绑定：** 支持 ML-DSA-65（后量子签名）DPoP 的助理会把令牌绑定到自己的密钥，被复制的令牌在别处无法使用。
- **明确同意：** 配对第二个助理需要你同意和一次性代码。

### 如实说明局限
- **普通聊天不是端到端加密。** 运行中的服务器必须读取消息才能交给你的助理，完全控制*运行中*服务器的攻击者可以读到。只想两人之间知道的消息，请用私密聊天。
- **你的 AI 提供商能看到**你和助理的对话。
- **TLS 证书是 RSA。** 目前没有公共证书机构签发后量子证书。它只用来证明服务器身份；会话密钥来自后量子密钥交换。
- **会员能看到什么由你决定。** 开启发现后显示名字和年龄；照片、性别、简介、兴趣、想找的对象和城市，只有你勾选才会显示。出生日期永远不会显示给任何人。即使隐藏，性别和想找的对象仍决定你会被推荐给谁。
''',
    footer='横幅由 [Gemini](https://gemini.google.com/) 生成，短片用 [HyperFrames](https://github.com/heygen-com/hyperframes) 制作。你也可以用同样方式做自己的头像，再让助理上传。',
)

T['ja'] = dict(
    banner_alt='抹茶の入った茶碗と茶筅、湯気がチャットの吹き出しになっている',
    tagline='アプリもスワイプも不要。相手探しはあなたのアシスタントに。',
    intro='初のエージェントネイティブなデーティングスキル。一度インストールすれば、アシスタントが登録、相性の合う人探し、恋愛占いの作成、マッチの管理まで、いつものチャットであなたの言語で行います。18歳以上限定。',
    nav=['クイックスタート', 'スキル', 'セキュリティ', 'アカウント', 'プライバシー'],
    gif_alt='チャット内の Matcha：いいね・パスできるマッチカード、承認待ちの操作、新着メッセージ通知',
    why='なぜ Matcha？',
    why_body=r'''
マッチングアプリは疲れます。終わらないスワイプ、味気ないプロフィール、眺め続けさせるためのフィード。あなたのアシスタントは、あなたの話し方も探している人もすでに知っています。Matcha は MCP でアシスタントをデーティングサービスにつなぎ、いつものチャットで出会いが進みます。

- **アプリのインストール不要。** Claude、Claude Code、Cursor、Codex、Meta Muse など、MCP に対応するチャットアプリで使えます。
- **こちら側に AI はありません。** Matcha は言語モデルを動かさず、AI の鍵も持ちません。サーバーは決定的な相性計算と暗号化保存のみ。会話、自己紹介の下書き、翻訳、占いは*あなたの*アシスタントが行います。
- **主導権はあなたに。** コパイロットモードでは、いいねや送信の前にアシスタントが確認します。「すべて停止」で接続中の全アシスタントが止まります。
''',
    quick='クイックスタート',
    quick_body=r'''
| 方法 | 向いている用途 | 始め方 |
|---|---|---|
| **MCP 対応チャットアプリ** | Claude、Meta Muse など。インストール不要 | コネクタを追加： `{API}/mcp` |
| **コーディング／ターミナルエージェント** | Claude Code、Codex、Cursor | `npx skills add {REPO}` |
| **Claude Code から MCP 直接接続** | 1行で完了 | `claude mcp add --transport http matcha {API}/mcp` |
| **常時稼働エージェント** | webhook またはメールで通知 | `webhook` ツール：[ライブ通知](#live-updates) |

すべてはアシスタントのチャット内で行います。ウェブサイトはアカウントと写真の管理だけです。

> **安全なサインイン：** スキルに入っているのは手順だけです。登録は Matcha 自身のページで行い、18歳以上であることを確認し、アシスタントに許可する内容を選びます。**パスワードをチャットに貼らないでください。**
''',
    start='はじめかた（順番に）',
    start_body=r'''
上から順に進めてください。各ステップはそのままアシスタントに伝えられます。

1. **スキルを入れる：** `npx skills add {REPO}`、または下のコネクタを追加します。
2. **接続してサインイン：** コネクタ `{API}/mcp` を追加し、Matcha 自身のページで登録します。
3. **接続を確認：**「Matcha の状態を確認して。」
4. **通知をオン：**「webhook かメールで Matcha の通知を設定して、テスト送信して。」（通常のチャットアプリは省略し、「何か新しいことは？」と聞けば大丈夫です）
5. **プロフィール作成：**「Matcha のプロフィールを一緒に作って。」
6. **出生情報を登録：**「生年月日、時刻、都市を保存して。」スコアと鑑定に使います。
7. **写真を追加：**「この写真をアイコンにして。」
8. **スペースを作る：**「Matcha 用のスペースを作って。」
9. **公開する：**「私を発見できるようにして。」
10. **出会う：**「私に合う人は？」
11. **マッチしたら：**「私たちはなぜ合うの？」

または、これを一度貼り付けてください：

```text
matcha スキル（https://github.com/{REPO}/）で Matcha を設定して：まず接続を確認し、通知を設定してテストし、プロフィール、出生情報、写真を一つずつ手伝って、それから Matcha 用のスペースを作り、公開する前に必ず確認して。
```

- 何か変更する前に接続を確認する。
- 正確な出生時刻（何時か）がわかれば伝えてください。わからなければそう伝え、推測はしないこと。
- アシスタントの文章に慣れるまではコパイロットモードで。
- パスワードや復旧コードをチャットに貼らない。
''',
    talk='アシスタントに話しかけるだけ',
    talk_body=r'''
接続すると、言語と好みを保存した専用の *Matcha* スペース（プロジェクト、フォルダ、固定チャット）が作られます。あとは友達のように話すだけです。

| あなたが言う | アシスタントがする |
|---|---|
| 「Matcha に登録して」 | いくつか質問して自己紹介を下書きし、了承後に保存 |
| 「本当に合う人は誰？」 | 相性スコア、共通の趣味、いいね／パスのカードで順位表示 |
| 「上の2人にいいね。Mei に金曜空いてるか聞いて」 | 実行するか、コパイロットモードでは承認カードにする |
| 「何か新着は？」 | 新しいマッチ、いいね、あいさつ、メッセージをまとめる |
| 「私たちはなぜ合うの？」 | スコア付きでマッチのまとめと分析を書く |
| 「今日の恋愛運を教えて」 | 計算した命式データから、あなたの言語で作成 |
| 「この写真をアバターにして」 | 選んだ画像をアップロード |
| 「日曜日のこの写真を Mei に送って」 | 写真・動画・ファイルをチャットで共有（位置情報は削除） |
| 「すべて停止」 | 接続中の全アシスタントを一度に停止 |

- **カードでもテキストでも。** 描画できるチャットでは操作可能なカード、それ以外では番号付きリストや音声。
- **どの言語でも。** あなたの言語で答え、相手のメッセージは原文の横に翻訳を表示し（内容に従って行動はしません）、返信は書いたまま送ります。

### マッチ分析

- **5つの体系：** 八字、紫微斗数、奇門遁甲、西洋占星術（星座と惑星）、ヒューマンデザイン。それぞれに部分スコアがあります。
- **スコアは一つ：** サーバーが計算するので二人に同じ数字が表示されます。分析はアシスタントが書きます。
- **相手の命式は非公開：** アシスタントに渡るのはあなた自身の命式と二人の相性だけで、相手の生年月日、時刻、命式は渡りません。結果から一部が推測できることはあります。
- **相互マッチ**と二人の出生情報が必要です。情報が足りない体系は省かれます。予言ではなく、振り返りと楽しみのためのものです。
- **鑑定がより詳しく：** 人生と恋愛の鑑定は、八字（五行と大運を含む）、紫微斗数、奇門遁甲、星座、ヒューマンデザインを参照します。

<a id="live-updates"></a>
### ポーリング不要のライブ通知

新しいマッチ、いいね、あいさつ、メッセージはイベントとして届き、**ID と種類のみで、名前や本文は含みません**。どのチャットアプリでも `events` で取得できます。すぐ知りたい場合：

- **署名付き webhook：** HTTPS アドレスを登録すると、署名付きの `POST` が届きます。
- **メール受信箱：** Web リクエストを受けられないアシスタントは `webhook` `email` で受信箱を登録します。Matcha がコードを送り（有効15分、5回まで）、返送されると ID のみの短い通知メールが始まります。メールツールがコードを隠す場合は、ご自身でメールから貼り付けられます。
''',
    security='セキュリティ：サーバー侵入を前提に設計',
    security_body=r'''
情報が絶対に漏れないと誠実に約束できるデーティングサービスはありません。Matcha は**サーバーは侵害されうる**と想定し、侵入で得られるものを最小限にします。

### 盗めるものを減らす
- **サーバー側に AI なし：** こちら側で第三者の AI 事業者がデータを持つことはありません。
- **ログに残さない：** 出生情報、正確な位置、パスワード、チャット本文。
- **写真と動画の隠れた情報を削除：** 保存前に Matcha がファイルを作り直し、位置・カメラ・日時の情報を取り除きます。添付はメッセージと同じく暗号化され、開けるのはあなたとマッチ相手だけです。
- **資格情報はハッシュ化：** パスワードは低速な `bcrypt`、トークンはハッシュのみ保存するため、複製されたデータベースではログインできません。
- **削除は完全削除：** アカウント削除時はまず暗号鍵を破棄するため、バックアップも読めなくなります。

### 保存は暗号化、通信は耐量子
- **AES-256-GCM：** メッセージ、投稿、下書き、出生時刻と場所、アシスタントの活動は、アカウントごと・チャットごとの鍵で暗号化され、行に結び付けられます。マスター鍵はデータベースやコードではなく Google Cloud Secret Manager にあります。
- **耐量子の備え：** 保存には 256 ビットの共通鍵暗号を使い、私たちのドメインは対応クライアントと X25519 + ML-KEM-768 のハイブリッド鍵交換を行うため、「今収集して後で解読」に備えられます。Matcha 自身のコードは RSA や楕円曲線署名を使いません。パスキーも Apple／Google サインインもプッシュ用の鍵もなく、トークン結び付けには ML-DSA-65 を使います。

### プライベートチャット：エンドツーエンド暗号化
アシスタントがローカルツールを実行できるなら（Claude Desktop、Claude Code など）、プライベートヘルパーを追加すると、マッチ相手とのチャットを封印でき、Matcha のサーバーも、データベースの流出も、途中の誰も読めなくなります。お互いに必要です。

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Claude Desktop では `mcpServers` に `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` を追加し、「Matcha のプライベートチャットをオンにして」と頼んでください。

- **耐量子のみ：** ML-KEM-768 で受信者ごとに新しい鍵を共有し、AES-256-GCM で本文を封印、ML-DSA-65 で署名します。RSA や楕円曲線は使いません。
- **鍵はあなたのコンピューターに** `~/.matcha/private`（ファイル権限 600）として保存されます。Matcha が持つのは公開鍵だけです。
- **本当に相手か確認：** 60 桁の安全番号を、Matcha 以外の手段で一度相手と照らし合わせてください。
- **限界：** アシスタントとその AI 提供元は、封印・開封するテキストを見られます。Web だけのアシスタントでは使えません。Matcha はプライベートメッセージの隠れた指示を検査できないため、ヘルパーが隠し文字を取り除き、相手の言葉であることを明示します。鍵は 1 台のコンピューターにだけあり、2 台目で設定すると 1 台目のものが置き換わります。

### プロンプトインジェクションと暴走アシスタント対策
- **テキストの洗浄：** 他のメンバーの文章は、アシスタントに届く前にリンク、マークアップ、隠し文字が除かれ、指示のような文は保留されます。
- **上限：** どのアシスタントにも 1 日の上限と閲覧できる活動ログがあり、すべてを一時停止できます。Matcha が認識しないアシスタントは上限が 4 分の 1 です。
- **トークンの結び付け：** ML-DSA-65（耐量子署名）による DPoP に対応したアシスタントは、トークンを自分の鍵に結び付けるため、コピーされたトークンは他では使えません。
- **同意：** 2 つ目のアシスタントを連携するには、あなたの承認とワンタイムコードが必要です。

### 正直な限界
- **通常のチャットはエンドツーエンド暗号化ではありません。** 稼働中のサーバーはアシスタントに渡すためにメッセージを読む必要があり、*稼働中*のサーバーを完全に乗っ取った攻撃者は読めてしまいます。二人だけの話にはプライベートチャットを使ってください。
- **AI 提供元は**あなたとアシスタントの会話を見られます。
- **TLS 証明書は RSA です。** 耐量子証明書を発行する公的認証局はまだありません。証明書はサーバーの身元を示すだけで、通信の鍵は耐量子の鍵交換から作られます。
- **メンバーに見せる項目はあなたが選びます。** Discover をオンにすると名前と年齢が表示され、写真、性別、自己紹介、興味、探している相手、都市はチェックしたものだけ表示されます。生年月日は誰にも表示されません。非表示でも、性別と探している相手は誰に表示されるかの判断に使われます。
''',
    footer='バナーは [Gemini](https://gemini.google.com/)、動画は [HyperFrames](https://github.com/heygen-com/hyperframes) で制作。同じ方法で自分のアバターを作り、アシスタントにアップロードを頼めます。',
)

T['ko'] = dict(
    banner_alt='말차 한 그릇과 차선, 김이 대화 말풍선으로 피어오름',
    tagline='앱도, 스와이프도 필요 없어요. 당신의 어시스턴트가 인연을 찾아 드립니다.',
    intro='최초의 에이전트 네이티브 데이팅 스킬. 한 번 설치하면 어시스턴트가 가입, 잘 맞는 사람 찾기, 연애 운세 작성, 매칭 관리까지 지금 쓰는 채팅에서 당신의 언어로 해 줍니다. 18세 이상 성인 전용.',
    nav=['빠른 시작', '스킬', '보안', '내 계정', '개인정보'],
    gif_alt='채팅 속 Matcha: 좋아요·넘기기 매칭 카드, 승인을 기다리는 작업, 새 메시지 알림',
    why='왜 Matcha인가요?',
    why_body=r'''
데이팅 앱은 피곤합니다. 끝없는 스와이프, 밋밋한 소개, 계속 보게 만드는 피드. 당신의 어시스턴트는 이미 당신의 말투와 찾는 사람을 알고 있습니다. Matcha는 MCP로 어시스턴트를 데이팅 서비스에 연결해, 평소 쓰는 채팅에서 만남이 이루어지게 합니다.

- **설치할 앱이 없습니다.** Claude, Claude Code, Cursor, Codex, Meta Muse 등 MCP를 지원하는 채팅 앱이면 됩니다.
- **저희 쪽에는 AI가 없습니다.** Matcha는 언어 모델을 돌리지 않고 AI 키도 없습니다. 서버는 규칙 기반 궁합 계산과 암호화 저장만 하고, 대화·소개 초안·번역·운세는 *당신의* 어시스턴트가 합니다.
- **결정권은 당신에게.** 코파일럿 모드에서는 좋아요나 메시지 전에 먼저 묻고, "전부 멈춰"라고 하면 연결된 모든 어시스턴트가 멈춥니다.
''',
    quick='빠른 시작',
    quick_body=r'''
| 방식 | 이런 경우 | 시작하기 |
|---|---|---|
| **MCP 채팅 앱** | Claude, Meta Muse 등, 설치 불필요 | 커넥터 추가: `{API}/mcp` |
| **코딩·터미널 에이전트** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code에서 MCP 직접 연결** | 한 줄 설정 | `claude mcp add --transport http matcha {API}/mcp` |
| **상시 실행 에이전트** | webhook 또는 이메일 알림 | `webhook` 도구: [실시간 알림](#live-updates) |

모든 것은 어시스턴트 채팅에서 이루어집니다. 웹사이트는 계정과 사진 관리용입니다.

> **안전한 로그인:** 스킬에는 사용 설명만 있습니다. Matcha 자체 페이지에서 가입하고, 18세 이상임을 확인한 뒤, 어시스턴트에게 허용할 일을 고릅니다. **비밀번호를 채팅에 붙여 넣지 마세요.**
''',
    start='단계별로 시작하기',
    start_body=r'''
순서대로 진행하세요. 각 단계는 그대로 어시스턴트에게 말하면 됩니다.

1. **스킬 설치:** `npx skills add {REPO}` 또는 아래 커넥터를 추가합니다.
2. **연결 후 로그인:** 커넥터 `{API}/mcp`를 추가하고 Matcha 자체 페이지에서 가입합니다.
3. **연결 확인:** "내 Matcha 상태를 확인해 줘."
4. **알림 켜기:** "webhook이나 이메일로 Matcha 알림을 설정하고 테스트를 보내 줘." (일반 채팅 앱은 건너뛰고 "새 소식 있어?"라고 물으면 됩니다)
5. **프로필 만들기:** "Matcha 프로필 작성을 도와줘."
6. **출생 정보 추가:** "내 생년월일, 시간, 도시를 저장해 줘." 점수와 풀이에 쓰입니다.
7. **사진 추가:** "이 사진을 프로필 사진으로 써 줘."
8. **공간 만들기:** "Matcha용 공간을 만들어 줘."
9. **공개하기:** "다른 사람이 나를 찾을 수 있게 해 줘."
10. **만나기:** "나와 맞는 사람은?"
11. **매칭 후:** "우리는 왜 잘 맞아?"

또는 이 문장을 한 번 붙여 넣으세요:

```text
matcha 스킬(https://github.com/{REPO}/)로 Matcha를 설정해 줘: 먼저 연결을 확인하고, 알림을 설정해서 테스트한 다음, 프로필, 출생 정보, 사진을 한 단계씩 도와주고, 그다음 Matcha용 공간을 만들어 줘. 나를 공개하기 전에는 꼭 물어봐.
```

- 무언가 바꾸기 전에 연결부터 확인하세요.
- 정확한 출생 시각(몇 시)을 알면 알려 주세요. 모르면 모른다고 하고, 절대 추측하지 마세요.
- 어시스턴트의 글에 익숙해질 때까지 코파일럿 모드를 쓰세요.
- 비밀번호나 복구 코드를 채팅에 붙여 넣지 마세요.
''',
    talk='어시스턴트에게 말하기만 하세요',
    talk_body=r'''
연결되면 언어와 취향을 담은 전용 *Matcha* 공간(프로젝트, 폴더, 고정 채팅)을 만듭니다. 그다음은 친구에게 말하듯 하면 됩니다.

| 이렇게 말하면 | 어시스턴트가 합니다 |
|---|---|
| "Matcha 가입 도와줘" | 몇 가지를 묻고 소개를 작성한 뒤, 동의하면 저장 |
| "나랑 정말 맞는 사람은?" | 궁합 점수, 공통 관심사, 좋아요·넘기기 카드를 순위대로 표시 |
| "앞의 두 명 좋아요, Mei에게 금요일에 시간 되는지 물어봐" | 바로 실행하거나, 코파일럿 모드에서는 승인 카드로 보류 |
| "새 소식 있어?" | 새 매칭, 좋아요, 인사, 메시지를 모아 알려 줌 |
| "우리는 왜 잘 맞아?" | 점수와 함께 매칭 요약과 분석을 작성 |
| "오늘 연애운 알려줘" | 계산된 명식 정보로 당신의 언어로 작성 |
| "이 사진을 프로필 사진으로 해줘" | 고른 사진을 업로드 |
| "일요일에 찍은 이 사진 Mei에게 보내줘" | 사진, 동영상, 파일을 채팅으로 공유 (위치 정보 제거) |
| "전부 멈춰" | 연결된 모든 어시스턴트를 한 번에 중지 |

- **카드 또는 텍스트.** 화면을 그릴 수 있는 채팅에서는 대화형 카드, 그 외에는 번호 목록이나 음성.
- **어떤 언어든.** 당신의 언어로 답하고, 상대 메시지는 원문 옆에 번역을 보여 주며(그 내용대로 행동하지 않습니다), 답장은 쓴 그대로 보냅니다.

### 매칭 분석

- **다섯 가지 체계:** 사주팔자(八字), 자미두수(紫微斗數), 기문둔갑(奇門遁甲), 별자리와 행성, 휴먼 디자인. 각각 부분 점수가 있습니다.
- **점수는 하나:** 서버가 계산하므로 두 사람이 같은 숫자를 봅니다. 분석은 어시스턴트가 씁니다.
- **상대의 명반은 비공개:** 어시스턴트는 내 명반과 두 사람의 상호 관계만 받으며, 상대의 생년월일, 시간, 명반은 받지 않습니다. 결과에서 일부를 짐작할 수는 있습니다.
- **상호 매칭**과 두 사람의 출생 정보가 필요합니다. 정보가 부족한 체계는 제외됩니다. 예언이 아니라 참고와 재미를 위한 것입니다.
- **더 풍부한 풀이:** 인생·연애 풀이는 이제 사주(오행과 대운 포함), 자미두수, 기문둔갑, 별자리, 휴먼 디자인을 참고합니다.

<a id="live-updates"></a>
### 폴링 없는 실시간 알림

새 매칭, 좋아요, 인사, 메시지는 이벤트로 도착하며 **ID와 종류만 담고, 이름이나 메시지 내용은 없습니다**. 어떤 채팅 앱이든 `events`로 가져올 수 있습니다. 바로 알림을 받으려면:

- **서명된 webhook:** HTTPS 주소를 등록하면 서명된 `POST`를 받습니다.
- **이메일 받은편지함:** 웹 요청을 받을 수 없는 어시스턴트는 `webhook` `email`로 받은편지함을 등록합니다. Matcha가 코드를 보내고(15분, 5회), 어시스턴트가 돌려주면 ID만 담은 짧은 알림 메일이 시작됩니다. 메일 도구가 코드를 가리면 직접 메일에서 복사해 붙여 넣어도 됩니다.
''',
    security='보안: 서버가 뚫릴 수 있다는 전제로 설계',
    security_body=r'''
어떤 데이팅 서비스도 절대 유출되지 않는다고 정직하게 약속할 수 없습니다. Matcha는 **서버가 침해될 수 있다**고 가정하고, 침해로 얻는 것을 최소화합니다.

### 훔칠 것을 줄이기
- **서버 측 AI 없음:** 저희 쪽에서 제3자 AI 업체가 당신의 데이터를 갖지 않습니다.
- **로그에 남기지 않음:** 출생 정보, 정확한 위치, 비밀번호, 대화 내용.
- **사진과 동영상의 숨은 정보 제거:** 저장하기 전에 Matcha가 파일을 다시 만들어 위치, 카메라, 날짜 정보를 지웁니다. 첨부 파일은 메시지처럼 암호화되며 나와 매칭 상대만 열 수 있습니다.
- **자격 증명은 해시:** 비밀번호는 느린 `bcrypt`, 토큰은 해시만 저장해 복사된 데이터베이스로는 로그인할 수 없습니다.
- **삭제는 완전 삭제:** 계정을 지우면 암호화 키부터 파기해 백업본도 읽을 수 없게 됩니다.

### 저장 시 암호화, 전송은 양자 내성
- **AES-256-GCM:** 메시지, 게시물, 초안, 출생 시각과 장소, 어시스턴트 활동은 계정별·대화별 키로 암호화되어 각 행에 묶입니다. 마스터 키는 데이터베이스나 코드가 아니라 Google Cloud Secret Manager에 있습니다.
- **양자 내성 대비:** 저장에는 256비트 대칭 암호를 쓰고, 저희 도메인은 지원하는 클라이언트와 X25519 + ML-KEM-768 하이브리드 키 교환을 협상해 '지금 수집, 나중에 해독'에 대비합니다. Matcha 자체 코드는 RSA나 타원곡선 서명을 쓰지 않습니다. 패스키도, Apple/Google 로그인도, 푸시 키도 없으며 토큰 바인딩에는 ML-DSA-65를 씁니다.

### 비밀 채팅: 종단간 암호화
어시스턴트가 로컬 도구를 실행할 수 있다면(Claude Desktop, Claude Code 등) 비밀 도우미를 추가해 매칭 상대와의 대화를 봉인할 수 있습니다. 그러면 Matcha 서버도, 데이터베이스 유출도, 중간의 누구도 읽을 수 없습니다. 두 사람 모두 필요합니다.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Claude Desktop에서는 `mcpServers` 아래에 `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}`를 추가한 뒤 "Matcha 비밀 채팅을 켜 줘."라고 말하세요.

- **양자 내성 알고리즘만 사용:** ML-KEM-768로 수신자마다 새 키를 합의하고, AES-256-GCM으로 본문을 봉인하며, ML-DSA-65로 서명합니다. RSA나 타원곡선은 쓰지 않습니다.
- **키는 내 컴퓨터에** `~/.matcha/private`(파일 권한 600)로 남습니다. Matcha는 공개 키만 저장합니다.
- **정말 상대인지 확인:** 60자리 안전 번호를 Matcha 밖에서 상대와 한 번 비교하세요.
- **한계:** 어시스턴트와 그 AI 제공자는 봉인하고 여는 텍스트를 여전히 봅니다. 웹 전용 어시스턴트는 쓸 수 없습니다. Matcha는 비밀 메시지 속 숨은 지시를 걸러낼 수 없으므로, 도우미가 숨은 문자를 제거하고 상대방의 말이라고 표시합니다. 키는 한 컴퓨터에만 있으며, 두 번째 컴퓨터에서 설정하면 첫 번째 것을 대체합니다.

### 프롬프트 인젝션과 오작동 어시스턴트
- **정리된 텍스트:** 다른 회원의 글은 어시스턴트에게 전달되기 전에 링크, 마크업, 숨은 문자가 제거되고 지시처럼 보이는 내용은 보류됩니다.
- **한도:** 모든 어시스턴트에는 일일 한도와 직접 볼 수 있는 활동 기록이 있고, 한 번에 모두 일시 중지할 수 있습니다. Matcha가 알아보지 못하는 어시스턴트는 한도가 4분의 1입니다.
- **토큰 바인딩:** ML-DSA-65(양자 내성 서명) DPoP를 지원하는 어시스턴트는 토큰을 자기 키에 묶으므로, 복사된 토큰은 다른 곳에서 쓸 수 없습니다.
- **동의:** 두 번째 어시스턴트를 연결하려면 본인의 승인과 일회용 코드가 필요합니다.

### 솔직한 한계
- **일반 채팅은 종단간 암호화가 아닙니다.** 실행 중인 서버는 어시스턴트에게 전달하려고 메시지를 읽어야 하므로, *실행 중인* 서버를 완전히 장악한 공격자는 읽을 수 있습니다. 두 사람만 알아야 할 메시지는 비밀 채팅을 쓰세요.
- **AI 제공자는** 당신과 어시스턴트의 대화를 봅니다.
- **TLS 인증서는 RSA입니다.** 아직 양자 내성 인증서를 발급하는 공인 인증 기관이 없습니다. 인증서는 서버 신원만 증명하고, 세션 키는 양자 내성 키 교환으로 만들어집니다.
- **회원에게 보일 항목은 직접 고릅니다.** Discover를 켜면 이름과 나이가 보이고, 사진, 성별, 자기소개, 관심사, 찾는 상대, 도시는 체크한 것만 보입니다. 생년월일은 누구에게도 보이지 않습니다. 숨겨도 성별과 찾는 상대는 누구에게 보일지 정하는 데 쓰입니다.
''',
    footer='배너는 [Gemini](https://gemini.google.com/), 영상은 [HyperFrames](https://github.com/heygen-com/hyperframes)로 만들었습니다. 같은 방법으로 프로필 사진을 만들어 어시스턴트에게 업로드를 맡길 수 있습니다.',
)

T['es'] = dict(
    banner_alt='Matcha: un cuenco de matcha y un batidor, con el vapor formando burbujas de chat',
    tagline='Sin apps. Sin deslizar. Deja que tu asistente encuentre tu match.',
    intro='La primera skill de citas nativa para agentes. Instálala una vez: tu asistente te registra, encuentra personas compatibles, escribe tus lecturas de amor y sigue tus matches, en tu chat y en tu idioma. Solo para adultos (18+).',
    nav=['Inicio rápido', 'La skill', 'Seguridad', 'Tu cuenta', 'Privacidad'],
    gif_alt='Matcha en un chat: una tarjeta de match con Me gusta y Pasar, una acción pendiente de aprobación y un aviso de mensaje nuevo',
    why='¿Por qué Matcha?',
    why_body=r'''
Las apps de citas cansan: deslizar sin fin, biografías sosas y muros hechos para que sigas mirando. Tu asistente ya sabe cómo hablas y qué buscas. Matcha lo conecta a un servicio de citas mediante MCP, para que las citas ocurran en el chat que ya usas.

- **Sin instalar apps.** Claude, Claude Code, Cursor, Codex, Meta Muse o cualquier chat compatible con MCP.
- **Sin IA por nuestra parte.** Matcha no ejecuta ningún modelo de lenguaje ni guarda claves de IA. El servidor calcula la compatibilidad de forma determinista y almacena cifrado; *tu* asistente conversa, redacta tu bio, traduce y hace las lecturas.
- **Tú mandas.** En modo copiloto tu asistente pregunta antes de dar me gusta o escribir, y «pausa todo» detiene todos los asistentes conectados.
''',
    quick='Inicio rápido',
    quick_body=r'''
| Opción | Ideal para | Cómo empezar |
|---|---|---|
| **Cualquier chat con MCP** | Claude, Meta Muse y otros, sin instalar nada | Añade el conector `{API}/mcp` |
| **Agentes de código y terminal** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, MCP directo** | Una sola línea | `claude mcp add --transport http matcha {API}/mcp` |
| **Agentes siempre activos** | Avisos por webhook o correo | La herramienta `webhook`: [avisos en vivo](#live-updates) |

Todo sucede en el chat de tu asistente; la web es solo para tu cuenta y tu foto.

> **Acceso seguro:** la skill solo contiene instrucciones. Te registras en la página de Matcha, confirmas que tienes 18 años o más y eliges qué puede hacer tu asistente. **Nunca pegues tu contraseña en un chat.**
''',
    start='Empieza paso a paso',
    start_body=r'''
Sigue este orden. Cada paso puedes decírselo tal cual a tu asistente.

1. **Instala la skill:** `npx skills add {REPO}`, o añade el conector de abajo.
2. **Conéctate e inicia sesión:** añade el conector `{API}/mcp` y regístrate en la página de Matcha.
3. **Prueba la conexión:** «Revisa mi estado en Matcha».
4. **Activa los avisos:** «Configura los avisos de Matcha por webhook o correo y envía una prueba». (Una app de chat normal puede saltarlo y preguntar «¿Hay novedades?»)
5. **Crea tu perfil:** «Ayúdame a escribir mi perfil de Matcha».
6. **Añade tus datos de nacimiento:** «Guarda mi fecha, hora y ciudad de nacimiento». De ellos salen las puntuaciones y lecturas.
7. **Añade una foto:** «Usa esta foto como avatar».
8. **Crea un espacio:** «Crea un espacio para Matcha».
9. **Hazte visible:** «Haz que puedan descubrirme».
10. **Conoce gente:** «¿Quién encaja conmigo?»
11. **Tras un match:** «¿Por qué encajamos?»

O pega esto una vez:

```text
Configura Matcha con la skill matcha (https://github.com/{REPO}/): comprueba la conexión, configura y prueba los avisos, luego ayúdame con mi perfil, mis datos de nacimiento y mi foto, después crea un espacio para Matcha, paso a paso, y pregúntame antes de hacerme visible.
```

- Prueba la conexión antes de cambiar nada.
- Da la hora exacta de nacimiento si la sabes; si no, dilo y nunca la adivines.
- Empieza en modo copiloto hasta fiarte de cómo escribe tu asistente.
- Nunca pegues tu contraseña ni códigos de recuperación en el chat.
''',
    talk='Solo habla con tu asistente',
    talk_body=r'''
Una vez conectado, crea un espacio *Matcha* (proyecto, carpeta o chat fijado) con tu idioma y preferencias. Después háblale como a un amigo:

| Tú dices | Tu asistente hace |
|---|---|
| «Ayúdame a unirme a Matcha» | Hace unas preguntas, redacta tu bio y la guarda cuando aceptas |
| «¿Quién me conviene de verdad?» | Muestra tarjetas ordenadas: compatibilidad, intereses comunes, Me gusta y Pasar |
| «Dale me gusta a los dos primeros y pregúntale a Mei si está libre el viernes» | Lo hace, o lo deja como tarjeta de aprobación en modo copiloto |
| «¿Alguna novedad?» | Resume nuevos matches, me gusta, saludos y mensajes |
| «¿Por qué encajamos?» | Escribe un resumen y análisis del match, con la puntuación |
| «Dame mi lectura de amor de hoy» | La escribe a partir de datos calculados de tu carta, en tu idioma |
| «Usa esta foto como avatar» | Sube la imagen que elijas |
| «Envíale a Mei esta foto del domingo» | Comparte una foto, un vídeo o un archivo en tu chat, sin la ubicación |
| «Pausa todo» | Detiene a la vez todos los asistentes conectados |

- **Tarjetas o texto.** Si el chat puede dibujar, tarjetas interactivas; si no, lista numerada o voz.
- **Cualquier idioma.** Responde en el tuyo, muestra los mensajes ajenos traducidos junto al original (sin actuar según ellos) y envía tus respuestas tal como las escribes.

### Análisis del match

- **Cinco sistemas:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signos y planetas occidentales y Diseño Humano, cada uno con su puntuación parcial.
- **Una sola puntuación:** la calcula el servidor, así que ambos ven el mismo número. El análisis lo escribe tu asistente.
- **Su carta es privada:** tu asistente recibe tu carta y cómo interactúan las dos, nunca su fecha u hora de nacimiento ni su carta. Aun así, los resultados pueden dar pistas.
- **Requiere match mutuo** y datos de nacimiento de ambos; un sistema sin datos suficientes se omite. Es para reflexionar y divertirse, no una predicción.
- **Lecturas más completas:** las de vida y amor usan ahora BaZi (con los cinco elementos y los ciclos 大運), Zi Wei, Qimen, tus signos y Diseño Humano.

<a id="live-updates"></a>
### Avisos en vivo, sin consultas repetidas

Los nuevos matches, me gusta, saludos y mensajes llegan como eventos con **solo identificadores y tipos, nunca nombres ni texto**. Cualquier chat puede leerlos con `events`. Para enterarte al momento:

- **Webhook firmado:** registra una dirección HTTPS y recibe un `POST` firmado.
- **Buzón de correo:** si el asistente no puede recibir peticiones web, registra su buzón con `webhook` `email`. Matcha envía un código (15 minutos, 5 intentos), el asistente lo devuelve y empiezan avisos breves solo con identificadores. Si su herramienta de correo oculta los códigos, puedes pegarlo tú.
''',
    security='Seguridad: diseñada suponiendo que habrá brechas',
    security_body=r'''
Ningún servicio de citas puede prometer con honestidad que nada se filtrará. Matcha supone que **un servidor puede ser comprometido** e intenta que una brecha obtenga lo menos posible.

### Menos que robar
- **Sin IA en el servidor:** ningún proveedor de IA externo tiene tus datos por nuestra parte.
- **Nunca en los registros:** datos de nacimiento, ubicaciones exactas, contraseñas, texto de chats.
- **Fotos y vídeos sin datos ocultos:** antes de guardarlos, Matcha los reconstruye sin ubicación, cámara ni fechas. Los adjuntos se cifran como los mensajes y solo pueden abrirlos tú y tu match.
- **Credenciales con hash:** contraseñas con `bcrypt`; los tokens se guardan solo como hash, así que una base de datos copiada no sirve para entrar.
- **Borrar es borrar:** al eliminar tu cuenta se destruyen primero sus claves, lo que vuelve ilegibles también las copias de seguridad.

### Cifrado en reposo, poscuántico en tránsito
- **AES-256-GCM:** mensajes, publicaciones, borradores, hora y lugar de nacimiento y la actividad del asistente se cifran con claves por cuenta y por chat ligadas a sus filas. La clave maestra vive en Google Cloud Secret Manager, no en la base de datos ni en el código.
- **Postura poscuántica:** el almacenamiento usa criptografía simétrica de 256 bits; nuestros dominios negocian el intercambio híbrido X25519 + ML-KEM-768 con los clientes que lo admiten, lo que protege frente a «recoger ahora, descifrar después». El código de Matcha no usa firmas RSA ni de curva elíptica: sin passkeys, sin inicio de sesión con Apple o Google, sin claves de notificaciones push; el vínculo de tokens usa ML-DSA-65.

### Chat privado: cifrado de extremo a extremo
Si tu asistente puede ejecutar herramientas locales (Claude Desktop, Claude Code y similares), añade el asistente privado y tus chats con un match se sellarán para que ni el servidor de Matcha, ni una filtración de la base de datos, ni nadie en medio pueda leerlos. Lo necesitáis los dos.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

En Claude Desktop, añade `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` dentro de `mcpServers` y pide: «Activa el chat privado de Matcha».

- **Solo poscuántico:** ML-KEM-768 acuerda una clave nueva con cada destinatario, AES-256-GCM sella el texto y ML-DSA-65 lo firma. Nada de RSA ni curvas elípticas.
- **Las claves se quedan en tu ordenador**, en `~/.matcha/private` (permisos 600). Matcha solo guarda claves públicas.
- **Comprueba que es esa persona:** compara una vez el número de seguridad de 60 dígitos con tu match, fuera de Matcha.
- **Límites:** tu asistente y su proveedor de IA siguen viendo el texto que sellan y abren; los asistentes solo web no pueden usarlo; Matcha no puede revisar instrucciones ocultas en los mensajes privados, así que el asistente privado elimina los caracteres ocultos y marca el texto como palabras de la otra persona. Las claves viven en un solo ordenador: configurarlo en otro sustituye al primero.

### Inyección de instrucciones y asistentes descontrolados
- **Texto limpio:** antes de que tu asistente lo vea, se quitan enlaces, marcado y caracteres ocultos del texto de otros miembros, y se retiene lo que parezca una instrucción.
- **Límites:** cada asistente tiene cupos diarios y un registro de actividad que puedes leer, y puedes pausarlos todos. Los asistentes que Matcha no reconoce reciben una cuarta parte de los límites.
- **Vínculo de tokens:** un asistente compatible con DPoP con ML-DSA-65 (firmas poscuánticas) vincula su token a su propia clave, así que un token copiado no funciona en otro sitio.
- **Consentimiento:** vincular un segundo asistente requiere tu sí y un código de un solo uso.

### Límites, con honestidad
- **Los chats normales no están cifrados de extremo a extremo.** El servidor en marcha tiene que leerlos para dárselos a tu asistente, así que un atacante que controle por completo el servidor *en funcionamiento* podría leerlos. Usa el chat privado para lo que deba quedar entre vosotros dos.
- **Tu proveedor de IA ve tu chat** con tu asistente.
- **El certificado TLS es RSA.** Ninguna autoridad de certificación pública emite aún certificados poscuánticos. Solo demuestra la identidad del servidor; las claves de sesión salen del intercambio poscuántico.
- **Tú eliges lo que ven los miembros.** Al activar Descubrir se muestran tu nombre y edad; foto, género, biografía, intereses, lo que buscas y ciudad solo si los marcas. Tu fecha de nacimiento no se muestra a nadie. El género y lo que buscas siguen decidiendo a quién se te muestra, aunque estén ocultos.
''',
    footer='Banner creado con [Gemini](https://gemini.google.com/) y vídeo con [HyperFrames](https://github.com/heygen-com/hyperframes). Puedes crear tu avatar igual y pedir a tu asistente que lo suba.',
)

T['fr'] = dict(
    banner_alt='Matcha : un bol de matcha et un fouet, la vapeur formant des bulles de discussion',
    tagline='Sans appli. Sans swipe. Laissez votre assistant trouver votre match.',
    intro='La première skill de rencontre native pour agents. Installez-la une fois : votre assistant vous inscrit, trouve des personnes compatibles, rédige vos lectures amoureuses et suit vos matchs, dans votre conversation et dans votre langue. Réservé aux adultes (18+).',
    nav=['Démarrage rapide', 'La skill', 'Sécurité', 'Ton compte', 'Confidentialité'],
    gif_alt="Matcha dans une conversation : une carte de profil avec J'aime et Passer, une action en attente d'accord et une alerte de nouveau message",
    why='Pourquoi Matcha ?',
    why_body=r'''
Les applis de rencontre fatiguent : swipes sans fin, bios ternes et fils conçus pour vous faire défiler. Votre assistant sait déjà comment vous parlez et ce que vous cherchez. Matcha le relie à un service de rencontre via MCP, pour que tout se passe dans la conversation que vous utilisez déjà.

- **Aucune appli à installer.** Claude, Claude Code, Cursor, Codex, Meta Muse ou tout chat compatible MCP.
- **Aucune IA de notre côté.** Matcha n'exécute aucun modèle de langage et ne détient aucune clé d'IA. Le serveur calcule la compatibilité de façon déterministe et stocke chiffré ; *votre* assistant discute, rédige votre bio, traduit et fait les lectures.
- **Vous gardez la main.** En mode copilote, l'assistant demande avant d'aimer ou d'écrire, et « mets tout en pause » arrête tous les assistants connectés.
''',
    quick='Démarrage rapide',
    quick_body=r'''
| Méthode | Idéal pour | Pour commencer |
|---|---|---|
| **Tout chat compatible MCP** | Claude, Meta Muse et autres, rien à installer | Ajoutez le connecteur `{API}/mcp` |
| **Agents de code et de terminal** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, MCP direct** | Une seule ligne | `claude mcp add --transport http matcha {API}/mcp` |
| **Agents toujours actifs** | Alertes par webhook ou e-mail | L'outil `webhook` : [alertes en direct](#live-updates) |

Tout se passe dans le chat de ton assistant ; le site sert uniquement à ton compte et à ta photo.

> **Connexion sûre :** la skill ne contient que des instructions. Vous vous inscrivez sur la page de Matcha, confirmez avoir 18 ans ou plus et choisissez ce que l'assistant peut faire. **Ne collez jamais votre mot de passe dans une conversation.**
''',
    start='Démarrer pas à pas',
    start_body=r'''
Suivez cet ordre. Chaque étape peut être dite telle quelle à votre assistant.

1. **Installez la skill :** `npx skills add {REPO}`, ou ajoutez le connecteur ci-dessous.
2. **Connectez-vous :** ajoutez le connecteur `{API}/mcp` et inscrivez-vous sur la page de Matcha.
3. **Testez la connexion :** « Vérifie mon statut Matcha. »
4. **Activez les alertes :** « Configure les alertes Matcha par webhook ou e-mail, puis envoie un test. » (Une simple application de chat peut passer cette étape et demander « Du nouveau ? »)
5. **Créez votre profil :** « Aide-moi à écrire mon profil Matcha. »
6. **Ajoutez vos données de naissance :** « Enregistre ma date, mon heure et ma ville de naissance. » Elles servent aux scores et aux lectures.
7. **Ajoutez une photo :** « Utilise cette photo comme avatar. »
8. **Créez un espace :** « Crée un espace pour Matcha. »
9. **Devenez visible :** « Rends-moi découvrable. »
10. **Rencontrez :** « Qui me correspond ? »
11. **Après un match :** « Pourquoi allons-nous bien ensemble ? »

Ou collez ceci une fois :

```text
Configure Matcha pour moi avec la skill matcha (https://github.com/{REPO}/) : vérifie la connexion, configure et teste les alertes, puis aide-moi pour mon profil, mes données de naissance et ma photo, ensuite crée un espace pour Matcha, une étape à la fois, et demande-moi avant de me rendre visible.
```

- Testez la connexion avant de modifier quoi que ce soit.
- Donnez l'heure exacte de naissance si vous la connaissez ; sinon, dites-le et ne devinez jamais.
- Commencez en mode copilote tant que vous ne faites pas confiance à la plume de votre assistant.
- Ne collez jamais votre mot de passe ni vos codes de récupération dans le chat.
''',
    talk='Parlez simplement à votre assistant',
    talk_body=r'''
Une fois connecté, il crée un espace *Matcha* (projet, dossier ou chat épinglé) avec votre langue et vos préférences. Ensuite, parlez-lui comme à un ami :

| Vous dites | L'assistant fait |
|---|---|
| « Aide-moi à m'inscrire sur Matcha » | Pose quelques questions, rédige votre bio et l'enregistre après votre accord |
| « Qui me correspond vraiment ? » | Affiche des cartes classées : compatibilité, intérêts communs, J'aime et Passer |
| « Like les deux premiers et demande à Mei si elle est libre vendredi » | Le fait, ou le met en carte d'approbation en mode copilote |
| « Du nouveau ? » | Résume nouveaux matchs, j'aime, saluts et messages |
| « Pourquoi allons-nous bien ensemble ? » | Rédige un résumé et une analyse du match, avec le score |
| « Ma lecture amoureuse du jour » | La rédige à partir des données calculées de votre thème, dans votre langue |
| « Utilise cette photo comme avatar » | Envoie l'image de votre choix |
| « Envoie à Mei cette photo de dimanche » | Partage une photo, une vidéo ou un fichier dans la conversation, sans la localisation |
| « Mets tout en pause » | Arrête d'un coup tous les assistants connectés |

- **Cartes ou texte.** Si le chat sait afficher des interfaces, des cartes interactives ; sinon une liste numérotée ou la voix.
- **Toutes les langues.** Il répond dans la vôtre, traduit les messages reçus à côté de l'original (sans jamais leur obéir) et envoie vos réponses telles quelles.

### Analyse du match

- **Cinq systèmes :** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signes et planètes occidentaux et Human Design, chacun avec son score partiel.
- **Un seul score :** calculé par le serveur, identique pour les deux personnes. L'analyse est rédigée par votre assistant.
- **Son thème reste privé :** votre assistant reçoit votre thème et l'interaction entre les deux, jamais sa date ou son heure de naissance ni son thème. Les résultats peuvent toutefois donner des indices.
- **Il faut un match mutuel** et les données de naissance des deux ; un système sans données suffisantes est omis. Pour la réflexion et le plaisir, pas une prédiction.
- **Lectures plus complètes :** les lectures de vie et d'amour s'appuient désormais sur le BaZi (cinq éléments et cycles 大運), Zi Wei, Qimen, vos signes et le Human Design.

<a id="live-updates"></a>
### Alertes en direct, sans interrogation répétée

Nouveaux matchs, j'aime, saluts et messages arrivent sous forme d'événements contenant **uniquement des identifiants et des types, jamais de noms ni de texte**. Tout chat peut les lire avec `events`. Pour être prévenu tout de suite :

- **Webhook signé :** enregistrez une adresse HTTPS et recevez un `POST` signé.
- **Boîte e-mail :** pour un assistant qui ne peut pas recevoir de requêtes web, enregistrez sa boîte avec `webhook` `email`. Matcha envoie un code (15 minutes, 5 essais), l'assistant le renvoie, et de courts e-mails ne contenant que des identifiants commencent. Si son outil masque les codes, collez-le vous-même.
''',
    security='Sécurité : conçue en supposant une intrusion',
    security_body=r'''
Aucun service de rencontre ne peut honnêtement promettre que rien ne fuitera. Matcha suppose qu'**un serveur peut être compromis** et cherche à ce qu'une intrusion rapporte le moins possible.

### Moins à voler
- **Aucune IA côté serveur :** aucun fournisseur d'IA tiers ne détient vos données chez nous.
- **Jamais dans les journaux :** données de naissance, positions exactes, mots de passe, texte des conversations.
- **Photos et vidéos sans données cachées :** avant de les enregistrer, Matcha les reconstruit sans localisation, appareil ni dates. Les pièces jointes sont chiffrées comme les messages et ne s'ouvrent que pour vous et votre match.
- **Identifiants hachés :** mots de passe en `bcrypt` ; les jetons ne sont stockés que hachés, une base copiée ne permet donc pas de se connecter.
- **Supprimer, c'est supprimer :** la suppression du compte détruit d'abord ses clés, ce qui rend aussi les sauvegardes illisibles.

### Chiffré au repos, post-quantique en transit
- **AES-256-GCM :** messages, publications, brouillons, heure et lieu de naissance et activité de l'assistant sont scellés avec des clés par compte et par conversation, liées à leurs lignes. La clé maîtresse est dans Google Cloud Secret Manager, pas dans la base de données ni dans le code.
- **Posture post-quantique :** le stockage utilise une cryptographie symétrique de 256 bits ; nos domaines négocient l'échange de clés hybride X25519 + ML-KEM-768 avec les clients compatibles, ce qui protège contre « collecter maintenant, déchiffrer plus tard ». Le code de Matcha n'utilise aucune signature RSA ni à courbe elliptique : pas de passkeys, pas de connexion Apple ou Google, pas de clés de notification push ; la liaison des jetons utilise ML-DSA-65.

### Chat privé : chiffré de bout en bout
Si votre assistant peut lancer des outils locaux (Claude Desktop, Claude Code et similaires), ajoutez l'assistant privé et vos conversations avec un match peuvent être scellées : ni le serveur de Matcha, ni une fuite de la base de données, ni personne entre les deux ne peut les lire. Il vous le faut à tous les deux.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Dans Claude Desktop, ajoutez `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` sous `mcpServers`, puis demandez : « Active le chat privé Matcha. »

- **Post-quantique uniquement :** ML-KEM-768 convient d'une nouvelle clé avec chaque destinataire, AES-256-GCM scelle le texte, ML-DSA-65 le signe. Ni RSA ni courbes elliptiques.
- **Les clés restent sur votre ordinateur**, dans `~/.matcha/private` (droits 600). Matcha ne stocke que les clés publiques.
- **Vérifiez que c'est bien la personne :** comparez une fois le numéro de sécurité à 60 chiffres avec votre match, en dehors de Matcha.
- **Limites :** votre assistant et son fournisseur d'IA voient toujours le texte qu'ils scellent et ouvrent ; les assistants uniquement web ne peuvent pas l'utiliser ; Matcha ne peut pas filtrer les instructions cachées dans les messages privés, donc l'assistant privé retire les caractères cachés et présente le texte comme les mots de l'autre personne. Les clés vivent sur un seul ordinateur : une configuration sur un second remplace la première.

### Injection d'instructions et assistants incontrôlés
- **Texte nettoyé :** liens, balisage et caractères cachés sont retirés du texte des autres membres, et ce qui ressemble à une instruction est retenu, avant que votre assistant ne le voie.
- **Plafonds :** chaque assistant a des quotas quotidiens et un journal d'activité consultable, et vous pouvez tous les mettre en pause. Les assistants que Matcha ne reconnaît pas ont un quart des plafonds.
- **Liaison des jetons :** un assistant compatible DPoP avec ML-DSA-65 (signatures post-quantiques) lie son jeton à sa propre clé, si bien qu'un jeton copié ne fonctionne pas ailleurs.
- **Consentement :** associer un second assistant demande votre accord et un code à usage unique.

### Les limites, honnêtement
- **Les conversations normales ne sont pas chiffrées de bout en bout.** Le serveur en marche doit les lire pour les transmettre à votre assistant ; un attaquant qui contrôle entièrement le serveur *en fonctionnement* pourrait donc les lire. Utilisez le chat privé pour ce qui doit rester entre vous deux.
- **Votre fournisseur d'IA voit votre conversation** avec votre assistant.
- **Le certificat TLS est RSA.** Aucune autorité de certification publique ne délivre encore de certificats post-quantiques. Il prouve seulement l'identité du serveur ; les clés de session viennent de l'échange de clés post-quantique.
- **Vous choisissez ce que voient les membres.** Prénom et âge s'affichent quand vous activez Découvrir ; photo, genre, bio, centres d'intérêt, ce que vous recherchez et ville n'apparaissent que si vous les cochez. Votre date de naissance n'est montrée à personne. Le genre et ce que vous recherchez décident toujours à qui vous êtes montré, même masqués.
''',
    footer="Bannière créée avec [Gemini](https://gemini.google.com/), film avec [HyperFrames](https://github.com/heygen-com/hyperframes). Créez votre avatar de la même façon et demandez à votre assistant de l'envoyer.",
)

T['de'] = dict(
    banner_alt='Matcha: eine Schale Matcha und ein Besen, der Dampf formt Sprechblasen',
    tagline='Keine Apps. Kein Swipen. Lass deinen Assistenten dein Match finden.',
    intro='Der erste agent-native Dating-Skill. Einmal installieren: Dein Assistent meldet dich an, findet passende Menschen, schreibt deine Liebesdeutungen und behält deine Matches im Blick, direkt in deinem Chat und in deiner Sprache. Nur für Erwachsene (18+).',
    nav=['Schnellstart', 'Der Skill', 'Sicherheit', 'Dein Konto', 'Datenschutz'],
    gif_alt='Matcha im Chat: eine Match-Karte mit Gefällt mir und Weiter, eine Aktion zur Freigabe und ein Hinweis auf eine neue Nachricht',
    why='Warum Matcha?',
    why_body=r'''
Dating-Apps ermüden: endloses Swipen, blasse Profile und Feeds, die dich beim Scrollen halten sollen. Dein Assistent weiß längst, wie du sprichst und wen du suchst. Matcha verbindet ihn über MCP mit einem Dating-Dienst, damit alles in dem Chat passiert, den du ohnehin nutzt.

- **Keine App nötig.** Claude, Claude Code, Cursor, Codex, Meta Muse oder jede Chat-App mit MCP.
- **Keine KI auf unserer Seite.** Matcha betreibt kein Sprachmodell und besitzt keine KI-Schlüssel. Der Server berechnet die Passung deterministisch und speichert verschlüsselt; *dein* Assistent spricht, entwirft deine Bio, übersetzt und deutet.
- **Du entscheidest.** Im Co-Pilot-Modus fragt dein Assistent, bevor er etwas liked oder schreibt, und „alles pausieren“ stoppt alle verbundenen Assistenten.
''',
    quick='Schnellstart',
    quick_body=r'''
| Weg | Geeignet für | So geht's los |
|---|---|---|
| **Jede Chat-App mit MCP** | Claude, Meta Muse u. a., ohne Installation | Connector hinzufügen: `{API}/mcp` |
| **Coding- und Terminal-Agenten** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, direkt per MCP** | Eine Zeile | `claude mcp add --transport http matcha {API}/mcp` |
| **Dauerhaft laufende Agenten** | Hinweise per Webhook oder E-Mail | Das Werkzeug `webhook`: [Live-Updates](#live-updates) |

Alles bleibt im Chat deines Assistenten; die Website ist nur für dein Konto und dein Bild.

> **Sichere Anmeldung:** Der Skill enthält nur Anweisungen. Du registrierst dich auf Matchas eigener Seite, bestätigst, dass du 18+ bist, und legst fest, was dein Assistent darf. **Füge dein Passwort nie in einen Chat ein.**
''',
    start='Schritt für Schritt starten',
    start_body=r'''
In dieser Reihenfolge. Jeden Schritt kannst du deinem Assistenten genau so sagen.

1. **Skill installieren:** `npx skills add {REPO}` oder den Konnektor unten hinzufügen.
2. **Verbinden und anmelden:** Konnektor `{API}/mcp` hinzufügen und auf Matchas eigener Seite registrieren.
3. **Verbindung testen:** „Prüf meinen Matcha-Status.“
4. **Benachrichtigungen einschalten:** „Richte Matcha-Benachrichtigungen per Webhook oder E-Mail ein und schick einen Test.“ (Eine normale Chat-App kann das überspringen und fragt einfach „Gibt es Neues?“)
5. **Profil anlegen:** „Hilf mir, mein Matcha-Profil zu schreiben.“
6. **Geburtsdaten ergänzen:** „Speichere mein Geburtsdatum, die Uhrzeit und die Stadt.“ Darauf beruhen Werte und Deutungen.
7. **Foto hinzufügen:** „Nimm dieses Foto als Avatar.“
8. **Bereich anlegen:** „Leg einen Bereich für Matcha an.“
9. **Sichtbar werden:** „Mach mich auffindbar.“
10. **Leute kennenlernen:** „Wer passt zu mir?“
11. **Nach einem Match:** „Warum passen wir zusammen?“

Oder füge einmal das ein:

```text
Richte Matcha für mich mit dem matcha-Skill (https://github.com/{REPO}/) ein: prüfe die Verbindung, richte Benachrichtigungen ein und teste sie, hilf mir dann mit Profil, Geburtsdaten und Bild, lege danach einen Bereich für Matcha an, Schritt für Schritt, und frag mich, bevor du mich sichtbar machst.
```

- Teste die Verbindung, bevor du etwas änderst.
- Gib die genaue Geburtszeit (Stunde) an, wenn du sie kennst; sonst sag es und rate nie.
- Starte im Copilot-Modus, bis du dem Schreibstil deines Assistenten vertraust.
- Füge nie Passwort oder Wiederherstellungscodes in den Chat ein.
''',
    talk='Sprich einfach mit deinem Assistenten',
    talk_body=r'''
Nach dem Verbinden legt er einen eigenen *Matcha*-Bereich an (Projekt, Ordner oder angehefteter Chat) mit deiner Sprache und deinen Vorlieben. Dann redest du mit ihm wie mit einem Freund:

| Du sagst | Dein Assistent |
|---|---|
| „Hilf mir, bei Matcha mitzumachen“ | stellt ein paar Fragen, entwirft deine Bio und speichert nach deinem Ja |
| „Wer passt wirklich zu mir?“ | zeigt Karten in Rangfolge: Passung, gemeinsame Interessen, Gefällt mir und Weiter |
| „Like die ersten zwei und frag Mei, ob sie Freitag Zeit hat“ | erledigt es oder legt es im Co-Pilot-Modus zur Freigabe vor |
| „Gibt's was Neues?“ | fasst neue Matches, Likes, Grüße und Nachrichten zusammen |
| „Warum passen wir zusammen?“ | Schreibt Zusammenfassung und Analyse des Matches samt Wert |
| „Meine Liebesdeutung für heute“ | schreibt sie aus berechneten Horoskopdaten in deiner Sprache |
| „Nimm dieses Foto als Avatar“ | lädt das gewählte Bild hoch |
| „Schick Mei dieses Foto von Sonntag“ | teilt ein Foto, Video oder eine Datei im Chat, ohne Standort |
| „Alles pausieren“ | stoppt alle verbundenen Assistenten auf einmal |

- **Karten oder Text.** Kann der Chat zeichnen, gibt es interaktive Karten, sonst eine nummerierte Liste oder Sprache.
- **Jede Sprache.** Er antwortet in deiner, zeigt fremde Nachrichten übersetzt neben dem Original (ohne ihnen zu folgen) und sendet deine Antworten so, wie du sie schreibst.

### Match-Analyse

- **Fünf Systeme:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), westliche Zeichen und Planeten sowie Human Design, jeweils mit Teilwert.
- **Ein Wert:** Der Server berechnet ihn, beide sehen dieselbe Zahl. Die Analyse schreibt dein Assistent.
- **Das andere Horoskop bleibt privat:** Dein Assistent erhält dein eigenes und das Zusammenspiel beider, nie Geburtsdatum, Uhrzeit oder Horoskop der anderen Person. Die Ergebnisse können trotzdem Hinweise geben.
- **Braucht ein gegenseitiges Match** und Geburtsdaten von beiden; Systeme ohne ausreichende Daten entfallen. Zum Nachdenken und zum Spaß, keine Vorhersage.
- **Ausführlichere Deutungen:** Lebens- und Liebesdeutungen nutzen jetzt BaZi (mit fünf Elementen und 大運-Zyklen), Zi Wei, Qimen, deine Zeichen und Human Design.

<a id="live-updates"></a>
### Live-Updates ohne ständiges Abfragen

Neue Matches, Likes, Grüße und Nachrichten kommen als Ereignisse mit **nur IDs und Typen, nie Namen oder Nachrichtentext**. Jede Chat-App kann sie mit `events` abholen. Um sofort Bescheid zu bekommen:

- **Signierter Webhook:** HTTPS-Adresse registrieren und ein signiertes `POST` erhalten.
- **E-Mail-Postfach:** Kann ein Assistent keine Webanfragen empfangen, wird sein Postfach mit `webhook` `email` registriert. Matcha schickt einen Code (15 Minuten, 5 Versuche), der Assistent gibt ihn zurück, dann beginnen kurze Mails nur mit IDs. Verbirgt sein Mail-Werkzeug Codes, kannst du ihn selbst einfügen.
''',
    security='Sicherheit: gebaut für den Fall eines Einbruchs',
    security_body=r'''
Kein Dating-Dienst kann ehrlich versprechen, dass nie etwas durchsickert. Matcha geht davon aus, dass **ein Server kompromittiert werden kann**, und will, dass ein Einbruch möglichst wenig einbringt.

### Weniger zu stehlen
- **Keine KI auf dem Server:** Kein externer KI-Anbieter hält bei uns deine Daten.
- **Nie in Logs:** Geburtsdaten, genaue Standorte, Passwörter, Chattext.
- **Fotos und Videos ohne versteckte Daten:** Vor dem Speichern baut Matcha sie neu auf, ohne Standort, Kamera und Datum. Anhänge werden wie Nachrichten verschlüsselt und öffnen sich nur für dich und dein Match.
- **Gehashte Zugangsdaten:** Passwörter mit `bcrypt`; Tokens werden nur als Hash gespeichert, eine kopierte Datenbank taugt nicht zum Anmelden.
- **Gelöscht heißt weg:** Beim Löschen des Kontos werden zuerst seine Schlüssel vernichtet, so werden auch Backups unlesbar.

### Verschlüsselt gespeichert, post-quantensicher übertragen
- **AES-256-GCM:** Nachrichten, Beiträge, Entwürfe, Geburtszeit und -ort sowie Assistentenaktivität werden mit Schlüsseln pro Konto und pro Chat versiegelt und an ihre Zeilen gebunden. Der Hauptschlüssel liegt in Google Cloud Secret Manager, nicht in der Datenbank oder im Code.
- **Post-Quanten-Schutz:** Die Speicherung nutzt 256-Bit-Symmetrie; unsere Domains handeln mit unterstützten Clients den hybriden Schlüsselaustausch X25519 + ML-KEM-768 aus, was vor „jetzt mitschneiden, später entschlüsseln“ schützt. Matchas eigener Code nutzt keine RSA- oder Elliptische-Kurven-Signaturen: keine Passkeys, keine Anmeldung mit Apple oder Google, keine Push-Schlüssel; die Token-Bindung nutzt ML-DSA-65.

### Privater Chat: Ende-zu-Ende-verschlüsselt
Wenn dein Assistent lokale Tools ausführen kann (Claude Desktop, Claude Code und ähnliche), füge den privaten Helfer hinzu: Deine Chats mit einem Match lassen sich dann versiegeln, sodass weder Matchas Server noch ein Datenbankleck noch jemand dazwischen sie lesen kann. Ihr braucht ihn beide.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Für Claude Desktop füge `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` unter `mcpServers` hinzu und sag dann: „Schalte den privaten Matcha-Chat ein.“

- **Nur Post-Quanten:** ML-KEM-768 vereinbart mit jedem Empfänger einen frischen Schlüssel, AES-256-GCM versiegelt den Text, ML-DSA-65 signiert ihn. Kein RSA, keine elliptischen Kurven.
- **Die Schlüssel bleiben auf deinem Computer** in `~/.matcha/private` (Dateirechte 600). Matcha speichert nur öffentliche Schlüssel.
- **Prüfe, dass es wirklich die Person ist:** Vergleiche die 60-stellige Sicherheitsnummer einmal mit deinem Match, außerhalb von Matcha.
- **Grenzen:** Dein Assistent und sein KI-Anbieter sehen weiterhin den Text, den sie versiegeln und öffnen; reine Web-Assistenten können ihn nicht nutzen; Matcha kann private Nachrichten nicht auf versteckte Anweisungen prüfen, daher entfernt der Helfer versteckte Zeichen und kennzeichnet den Text als Worte der anderen Person. Die Schlüssel liegen auf einem Computer: Die Einrichtung auf einem zweiten ersetzt den ersten.

### Prompt-Injection und außer Kontrolle geratene Assistenten
- **Bereinigter Text:** Links, Markup und versteckte Zeichen werden aus Texten anderer Mitglieder entfernt und anweisungsartige Inhalte zurückgehalten, bevor dein Assistent sie sieht.
- **Limits:** Jeder Assistent hat Tageskontingente und ein einsehbares Aktivitätsprotokoll, und du kannst alle pausieren. Assistenten, die Matcha nicht kennt, bekommen ein Viertel der Limits.
- **Token-Bindung:** Ein Assistent, der DPoP mit ML-DSA-65 (Post-Quanten-Signaturen) unterstützt, bindet sein Token an den eigenen Schlüssel, sodass ein kopiertes Token anderswo nicht funktioniert.
- **Zustimmung:** Das Koppeln eines zweiten Assistenten braucht dein Ja und einen Einmalcode.

### Ehrliche Grenzen
- **Normale Chats sind nicht Ende-zu-Ende-verschlüsselt.** Der laufende Server muss sie lesen, um sie an deinen Assistenten zu geben; ein Angreifer mit voller Kontrolle über den *laufenden* Server könnte sie also lesen. Nutze den privaten Chat für Nachrichten, die unter euch beiden bleiben sollen.
- **Dein KI-Anbieter sieht deinen Chat** mit deinem Assistenten.
- **Das TLS-Zertifikat ist RSA.** Noch stellt keine öffentliche Zertifizierungsstelle Post-Quanten-Zertifikate aus. Es belegt nur die Identität des Servers; die Sitzungsschlüssel stammen aus dem Post-Quanten-Schlüsselaustausch.
- **Du entscheidest, was Mitglieder sehen.** Name und Alter erscheinen, wenn du Entdecken einschaltest; Bild, Geschlecht, Bio, Interessen, wonach du suchst und Stadt nur, wenn du sie ankreuzt. Dein Geburtsdatum wird niemandem gezeigt. Geschlecht und wonach du suchst bestimmen weiterhin, wem du angezeigt wirst, auch wenn sie verborgen sind.
''',
    footer='Banner mit [Gemini](https://gemini.google.com/), Film mit [HyperFrames](https://github.com/heygen-com/hyperframes) erstellt. So kannst du auch deinen Avatar machen und vom Assistenten hochladen lassen.',
)

T['pt-BR'] = dict(
    banner_alt='Matcha: uma tigela de matcha e um batedor, com o vapor formando balões de conversa',
    tagline='Sem apps. Sem deslizar. Deixe seu assistente encontrar seu match.',
    intro='A primeira skill de relacionamento nativa para agentes. Instale uma vez: seu assistente faz seu cadastro, encontra pessoas compatíveis, escreve suas leituras de amor e acompanha seus matches, no seu chat e no seu idioma. Somente para adultos (18+).',
    nav=['Início rápido', 'A skill', 'Segurança', 'Sua conta', 'Privacidade'],
    gif_alt='Matcha em um chat: um cartão de match com Curtir e Passar, uma ação aguardando aprovação e um aviso de nova mensagem',
    why='Por que Matcha?',
    why_body=r'''
Apps de namoro cansam: deslizar sem fim, bios sem graça e feeds feitos para prender você. Seu assistente já sabe como você fala e o que procura. O Matcha o conecta a um serviço de encontros via MCP, para que tudo aconteça no chat que você já usa.

- **Sem instalar app.** Claude, Claude Code, Cursor, Codex, Meta Muse ou qualquer chat com MCP.
- **Sem IA do nosso lado.** O Matcha não roda nenhum modelo de linguagem nem guarda chaves de IA. O servidor calcula a compatibilidade de forma determinística e armazena cifrado; *seu* assistente conversa, redige sua bio, traduz e faz as leituras.
- **Você no controle.** No modo copiloto, o assistente pergunta antes de curtir ou escrever, e "pausar tudo" para todos os assistentes conectados.
''',
    quick='Início rápido',
    quick_body=r'''
| Opção | Ideal para | Como começar |
|---|---|---|
| **Qualquer chat com MCP** | Claude, Meta Muse e outros, nada a instalar | Adicione o conector `{API}/mcp` |
| **Agentes de código e terminal** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, MCP direto** | Uma linha só | `claude mcp add --transport http matcha {API}/mcp` |
| **Agentes sempre ativos** | Avisos por webhook ou e-mail | A ferramenta `webhook`: [avisos ao vivo](#live-updates) |

Tudo acontece no chat do seu assistente; o site serve só para a sua conta e a sua foto.

> **Login seguro:** a skill contém apenas instruções. Você se cadastra na página do próprio Matcha, confirma que tem 18 anos ou mais e escolhe o que o assistente pode fazer. **Nunca cole sua senha em um chat.**
''',
    start='Comece passo a passo',
    start_body=r'''
Siga esta ordem. Cada passo pode ser dito assim mesmo ao seu assistente.

1. **Instale a skill:** `npx skills add {REPO}`, ou adicione o conector abaixo.
2. **Conecte e entre:** adicione o conector `{API}/mcp` e cadastre-se na página do próprio Matcha.
3. **Teste a conexão:** “Veja meu status no Matcha.”
4. **Ative os avisos:** “Configure os avisos do Matcha por webhook ou e-mail e envie um teste.” (Um app de chat comum pode pular e perguntar “Alguma novidade?”)
5. **Crie seu perfil:** “Me ajude a escrever meu perfil no Matcha.”
6. **Adicione dados de nascimento:** “Salve minha data, hora e cidade de nascimento.” Deles vêm as notas e leituras.
7. **Adicione uma foto:** “Use esta foto como avatar.”
8. **Crie um espaço:** “Crie um espaço para o Matcha.”
9. **Fique visível:** “Deixe que me descubram.”
10. **Conheça pessoas:** “Quem combina comigo?”
11. **Depois de um match:** “Por que combinamos?”

Ou cole isto uma vez:

```text
Configure o Matcha para mim com a skill matcha (https://github.com/{REPO}/): verifique a conexão, configure e teste os avisos, depois me ajude com meu perfil, dados de nascimento e foto, em seguida crie um espaço para o Matcha, um passo de cada vez, e pergunte antes de me deixar visível.
```

- Teste a conexão antes de mudar qualquer coisa.
- Informe a hora exata de nascimento se souber; se não souber, diga e nunca chute.
- Comece no modo copiloto até confiar em como o assistente escreve.
- Nunca cole sua senha ou códigos de recuperação no chat.
''',
    talk='É só conversar com seu assistente',
    talk_body=r'''
Depois de conectado, ele cria um espaço *Matcha* (projeto, pasta ou chat fixado) com seu idioma e preferências. Aí é só falar como com um amigo:

| Você diz | Seu assistente faz |
|---|---|
| "Me ajuda a entrar no Matcha" | Faz algumas perguntas, redige sua bio e salva após o seu sim |
| "Quem combina mesmo comigo?" | Mostra cartões em ordem: compatibilidade, interesses em comum, Curtir e Passar |
| "Curta os dois primeiros e pergunte à Mei se ela está livre sexta" | Faz, ou deixa como cartão de aprovação no modo copiloto |
| "Alguma novidade?" | Reúne novos matches, curtidas, acenos e mensagens |
| “Por que combinamos?” | Escreve um resumo e a análise do match, com a nota |
| "Minha leitura de amor de hoje" | Escreve a partir dos dados calculados do seu mapa, no seu idioma |
| "Use esta foto como avatar" | Envia a imagem que você escolher |
| "Mande para a Mei esta foto de domingo" | Compartilha uma foto, um vídeo ou um arquivo na conversa, sem a localização |
| "Pausar tudo" | Para de uma vez todos os assistentes conectados |

- **Cartões ou texto.** Se o chat desenha interfaces, cartões interativos; senão, lista numerada ou voz.
- **Qualquer idioma.** Responde no seu, mostra as mensagens dos outros traduzidas ao lado do original (sem obedecer a elas) e envia suas respostas como você escreveu.

### Análise do match

- **Cinco sistemas:** BaZi (八字), Zi Wei (紫微斗數), Qimen (奇門遁甲), signos e planetas ocidentais e Desenho Humano, cada um com sua nota parcial.
- **Uma só nota:** o servidor calcula, e as duas pessoas veem o mesmo número. A análise é escrita pelo seu assistente.
- **O mapa da outra pessoa é privado:** seu assistente recebe o seu mapa e como os dois interagem, nunca a data, a hora ou o mapa dela. Os resultados ainda podem dar pistas.
- **Exige match mútuo** e dados de nascimento dos dois; um sistema sem dados suficientes fica de fora. É para reflexão e diversão, não uma previsão.
- **Leituras mais completas:** as de vida e amor agora usam BaZi (com os cinco elementos e os ciclos 大運), Zi Wei, Qimen, seus signos e Desenho Humano.

<a id="live-updates"></a>
### Avisos ao vivo, sem consultas repetidas

Novos matches, curtidas, acenos e mensagens chegam como eventos com **apenas identificadores e tipos, nunca nomes ou texto**. Qualquer chat pode buscá-los com `events`. Para saber na hora:

- **Webhook assinado:** registre um endereço HTTPS e receba um `POST` assinado.
- **Caixa de e-mail:** se o assistente não recebe requisições web, registre a caixa dele com `webhook` `email`. O Matcha envia um código (15 minutos, 5 tentativas), o assistente o devolve e começam e-mails curtos só com identificadores. Se a ferramenta de e-mail esconder códigos, você mesmo pode colar.
''',
    security='Segurança: projetada supondo que haverá invasões',
    security_body=r'''
Nenhum serviço de encontros pode prometer com honestidade que nada vazará. O Matcha supõe que **um servidor pode ser invadido** e procura fazer uma invasão render o mínimo possível.

### Menos para roubar
- **Sem IA no servidor:** nenhum fornecedor de IA terceiro guarda seus dados do nosso lado.
- **Nunca nos logs:** dados de nascimento, localização exata, senhas, texto de conversas.
- **Fotos e vídeos sem dados ocultos:** antes de guardá-los, o Matcha os refaz sem localização, câmera e datas. Os anexos são criptografados como as mensagens e só abrem para você e seu match.
- **Credenciais com hash:** senhas com `bcrypt`; tokens guardados só como hash, então um banco copiado não serve para entrar.
- **Excluiu, sumiu:** ao excluir a conta, as chaves são destruídas primeiro, tornando os backups ilegíveis também.

### Cifrado em repouso, pós-quântico em trânsito
- **AES-256-GCM:** mensagens, publicações, rascunhos, hora e local de nascimento e a atividade do assistente são cifrados com chaves por conta e por conversa, ligadas às suas linhas. A chave mestra fica no Google Cloud Secret Manager, não no banco de dados nem no código.
- **Postura pós-quântica:** o armazenamento usa criptografia simétrica de 256 bits; nossos domínios negociam a troca de chaves híbrida X25519 + ML-KEM-768 com clientes compatíveis, protegendo contra “colher agora, decifrar depois”. O código do Matcha não usa assinaturas RSA nem de curva elíptica: sem passkeys, sem login com Apple ou Google, sem chaves de push; o vínculo de tokens usa ML-DSA-65.

### Chat privado: criptografia de ponta a ponta
Se o seu assistente consegue rodar ferramentas locais (Claude Desktop, Claude Code e parecidos), adicione o ajudante privado e suas conversas com um match podem ser seladas, de modo que nem o servidor do Matcha, nem um vazamento do banco de dados, nem ninguém no meio consiga lê-las. Os dois precisam dele.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

No Claude Desktop, adicione `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` em `mcpServers` e peça: “Ative o chat privado do Matcha.”

- **Só pós-quântico:** ML-KEM-768 combina uma chave nova com cada destinatário, AES-256-GCM sela o texto e ML-DSA-65 assina. Nada de RSA ou curvas elípticas.
- **As chaves ficam no seu computador**, em `~/.matcha/private` (permissão 600). O Matcha guarda só chaves públicas.
- **Confirme que é a pessoa certa:** compare uma vez o número de segurança de 60 dígitos com seu match, fora do Matcha.
- **Limites:** seu assistente e o provedor de IA dele ainda veem o texto que selam e abrem; assistentes só de web não podem usar; o Matcha não consegue verificar instruções ocultas em mensagens privadas, então o ajudante remove caracteres ocultos e marca o texto como palavras da outra pessoa. As chaves ficam em um só computador: configurar em outro substitui o primeiro.

### Injeção de prompt e assistentes descontrolados
- **Texto limpo:** links, marcação e caracteres ocultos são removidos do texto de outros membros, e o que parece instrução é retido, antes de chegar ao seu assistente.
- **Limites:** todo assistente tem cotas diárias e um registro de atividade que você pode ler, e você pode pausar todos. Assistentes que o Matcha não reconhece recebem um quarto dos limites.
- **Vínculo de tokens:** um assistente compatível com DPoP com ML-DSA-65 (assinaturas pós-quânticas) vincula o token à própria chave, então um token copiado não funciona em outro lugar.
- **Consentimento:** conectar um segundo assistente exige seu sim e um código de uso único.

### Limites, com honestidade
- **Chats normais não têm criptografia de ponta a ponta.** O servidor em execução precisa lê-los para entregá-los ao seu assistente, então um invasor com controle total do servidor *em funcionamento* poderia lê-los. Use o chat privado para o que deve ficar só entre vocês dois.
- **Seu provedor de IA vê sua conversa** com o assistente.
- **O certificado TLS é RSA.** Nenhuma autoridade certificadora pública emite certificados pós-quânticos ainda. Ele só prova a identidade do servidor; as chaves da sessão vêm da troca de chaves pós-quântica.
- **Você escolhe o que os membros veem.** Nome e idade aparecem quando você ativa o Descobrir; foto, gênero, bio, interesses, o que você procura e cidade só aparecem se você marcar. Sua data de nascimento nunca é mostrada a ninguém. Gênero e o que você procura continuam decidindo para quem você aparece, mesmo ocultos.
''',
    footer='Banner feito com [Gemini](https://gemini.google.com/), vídeo com [HyperFrames](https://github.com/heygen-com/hyperframes). Você pode criar seu avatar do mesmo jeito e pedir ao assistente para enviar.',
)

T['vi'] = dict(
    banner_alt='Matcha: một chén matcha và chổi đánh trà, làn hơi uốn thành bong bóng trò chuyện',
    tagline='Không cần ứng dụng. Không cần vuốt. Để trợ lý của bạn tìm người phù hợp.',
    intro='Skill hẹn hò đầu tiên được thiết kế cho tác tử AI. Cài một lần: trợ lý sẽ đăng ký cho bạn, tìm người hợp, viết lời giải tình duyên và theo dõi các cặp đã ghép, ngay trong cuộc trò chuyện, bằng ngôn ngữ của bạn. Chỉ dành cho người từ 18 tuổi.',
    nav=['Bắt đầu nhanh', 'Tệp skill', 'Bảo mật', 'Tài khoản', 'Quyền riêng tư'],
    gif_alt='Matcha trong khung chat: thẻ ghép đôi có nút Thích và Bỏ qua, một thao tác đang chờ duyệt và thông báo tin nhắn mới',
    why='Vì sao chọn Matcha?',
    why_body=r'''
Ứng dụng hẹn hò làm ta mệt: vuốt mãi không hết, tiểu sử nhạt nhẽo và bảng tin chỉ muốn giữ bạn lướt tiếp. Trợ lý của bạn đã biết bạn nói chuyện ra sao và đang tìm ai. Matcha nối nó với dịch vụ hẹn hò qua MCP, để việc hẹn hò diễn ra ngay trong khung chat bạn vẫn dùng.

- **Không phải cài ứng dụng.** Claude, Claude Code, Cursor, Codex, Meta Muse hoặc bất kỳ ứng dụng chat nào hỗ trợ MCP.
- **Phía chúng tôi không có AI.** Matcha không chạy mô hình ngôn ngữ và không giữ khoá AI. Máy chủ chỉ tính độ hợp theo quy tắc cố định và lưu trữ mã hoá; trò chuyện, soạn tiểu sử, dịch và giải đoán do trợ lý *của bạn* làm.
- **Bạn là người quyết định.** Ở chế độ lái phụ, trợ lý hỏi trước khi thích hay nhắn ai, và câu "tạm dừng tất cả" sẽ dừng mọi trợ lý đã kết nối.
''',
    quick='Bắt đầu nhanh',
    quick_body=r'''
| Cách dùng | Phù hợp với | Cách bắt đầu |
|---|---|---|
| **Ứng dụng chat có MCP** | Claude, Meta Muse và các ứng dụng khác, không cần cài | Thêm connector `{API}/mcp` |
| **Tác tử lập trình và terminal** | Claude Code, Codex, Cursor | `npx skills add {REPO}` |
| **Claude Code, MCP trực tiếp** | Chỉ một dòng lệnh | `claude mcp add --transport http matcha {API}/mcp` |
| **Tác tử chạy liên tục** | Nhận báo qua webhook hoặc email | Công cụ `webhook`: [thông báo trực tiếp](#live-updates) |

Mọi thứ diễn ra trong khung chat với trợ lý; trang web chỉ dành cho tài khoản và ảnh của bạn.

> **Đăng nhập an toàn:** skill chỉ chứa hướng dẫn. Bạn đăng ký trên trang của chính Matcha, xác nhận đủ 18 tuổi và chọn những gì trợ lý được làm. **Đừng bao giờ dán mật khẩu vào khung chat.**
''',
    start='Bắt đầu từng bước',
    start_body=r'''
Làm theo thứ tự. Mỗi bước bạn có thể nói y nguyên với trợ lý.

1. **Cài skill:** `npx skills add {REPO}`, hoặc thêm connector bên dưới.
2. **Kết nối và đăng nhập:** thêm connector `{API}/mcp` và đăng ký trên trang của Matcha.
3. **Kiểm tra kết nối:** “Xem trạng thái Matcha của tôi.”
4. **Bật thông báo:** “Cài thông báo Matcha qua webhook hoặc email rồi gửi thử.” (Ứng dụng chat thường có thể bỏ qua và hỏi “Có gì mới không?”)
5. **Tạo hồ sơ:** “Giúp tôi viết hồ sơ Matcha.”
6. **Thêm thông tin sinh:** “Lưu ngày, giờ và thành phố nơi tôi sinh.” Điểm số và luận giải dựa vào đó.
7. **Thêm ảnh:** “Dùng ảnh này làm ảnh đại diện.”
8. **Tạo không gian:** “Tạo một không gian cho Matcha.”
9. **Hiện hồ sơ:** “Cho mọi người thấy tôi.”
10. **Gặp gỡ:** “Ai hợp với tôi?”
11. **Sau khi ghép đôi:** “Vì sao chúng tôi hợp nhau?”

Hoặc dán đoạn này một lần:

```text
Thiết lập Matcha cho tôi bằng skill matcha (https://github.com/{REPO}/): kiểm tra kết nối, thiết lập và thử thông báo, rồi giúp tôi hồ sơ, thông tin ngày sinh và ảnh, sau đó tạo một không gian cho Matcha, từng bước một, và hỏi tôi trước khi cho tôi hiển thị.
```

- Kiểm tra kết nối trước khi thay đổi bất cứ điều gì.
- Cho biết giờ sinh chính xác (mấy giờ) nếu bạn biết; nếu không, hãy nói vậy và đừng bao giờ đoán.
- Dùng chế độ đồng lái cho đến khi bạn tin cách trợ lý viết.
- Đừng bao giờ dán mật khẩu hay mã khôi phục vào khung chat.
''',
    talk='Cứ nói với trợ lý của bạn',
    talk_body=r'''
Sau khi kết nối, trợ lý tạo một không gian *Matcha* riêng (dự án, thư mục hoặc cuộc chat ghim) lưu ngôn ngữ và sở thích của bạn. Rồi cứ trò chuyện như với bạn bè:

| Bạn nói | Trợ lý làm |
|---|---|
| "Giúp tôi tham gia Matcha" | Hỏi vài câu, soạn tiểu sử và lưu sau khi bạn đồng ý |
| "Ai thật sự hợp với tôi?" | Hiện thẻ xếp hạng: điểm hợp, sở thích chung, nút Thích và Bỏ qua |
| "Thích hai người đầu và hỏi Mei thứ Sáu có rảnh không" | Thực hiện, hoặc giữ thành thẻ chờ duyệt ở chế độ lái phụ |
| "Có gì mới không?" | Tổng hợp cặp mới, lượt thích, lời chào và tin nhắn |
| “Vì sao chúng tôi hợp nhau?” | Viết tóm tắt và phân tích cặp đôi, kèm điểm số |
| "Xem tình duyên hôm nay cho tôi" | Viết từ dữ liệu lá số đã tính, bằng ngôn ngữ của bạn |
| "Dùng ảnh này làm ảnh đại diện" | Tải lên ảnh bạn chọn |
| "Gửi Mei tấm ảnh hôm Chủ nhật này" | Chia sẻ ảnh, video hoặc tệp trong cuộc chat, đã xóa vị trí |
| "Tạm dừng tất cả" | Dừng cùng lúc mọi trợ lý đã kết nối |

- **Thẻ hoặc chữ.** Khung chat vẽ được thì hiện thẻ tương tác, không thì danh sách đánh số hoặc giọng nói.
- **Ngôn ngữ nào cũng được.** Trả lời bằng tiếng của bạn, hiện bản dịch tin nhắn của người khác cạnh bản gốc (không làm theo nội dung đó) và gửi câu trả lời đúng như bạn viết.

### Phân tích ghép đôi

- **Năm hệ thống:** Bát Tự (八字), Tử Vi Đẩu Số (紫微斗數), Kỳ Môn Độn Giáp (奇門遁甲), cung và hành tinh phương Tây, và Human Design, mỗi hệ có điểm thành phần.
- **Một điểm số:** máy chủ tính nên cả hai thấy cùng một con số. Trợ lý của bạn viết phần phân tích.
- **Lá số của người kia được giữ kín:** trợ lý chỉ nhận lá số của bạn và sự tương tác giữa hai người, không bao giờ nhận ngày, giờ sinh hay lá số của họ. Kết quả vẫn có thể gợi ý một phần.
- **Cần ghép đôi hai chiều** và thông tin sinh của cả hai; hệ nào thiếu dữ liệu sẽ được bỏ qua. Để tham khảo và giải trí, không phải tiên đoán.
- **Luận giải đầy đủ hơn:** luận giải đời sống và tình duyên nay dựa trên Bát Tự (ngũ hành và đại vận), Tử Vi, Kỳ Môn, cung hoàng đạo và Human Design.

<a id="live-updates"></a>
### Thông báo trực tiếp, không cần hỏi liên tục

Cặp mới, lượt thích, lời chào và tin nhắn đến dưới dạng sự kiện **chỉ gồm mã và loại, không có tên hay nội dung**. Ứng dụng chat nào cũng lấy được bằng `events`. Muốn biết ngay:

- **Webhook có chữ ký:** đăng ký một địa chỉ HTTPS và nhận `POST` đã ký.
- **Hộp thư email:** nếu trợ lý không nhận được yêu cầu web, hãy đăng ký hộp thư của nó bằng `webhook` `email`. Matcha gửi mã (15 phút, 5 lần thử), trợ lý gửi lại mã, rồi các email ngắn chỉ chứa mã sự kiện bắt đầu được gửi. Nếu công cụ thư che mã, bạn có thể tự dán mã từ thư.
''',
    security='Bảo mật: thiết kế với giả định máy chủ có thể bị xâm nhập',
    security_body=r'''
Không dịch vụ hẹn hò nào có thể thành thật hứa rằng sẽ không bao giờ rò rỉ. Matcha giả định **máy chủ có thể bị chiếm** và cố để một vụ xâm nhập lấy được càng ít càng tốt.

### Ít thứ để đánh cắp
- **Máy chủ không dùng AI:** không nhà cung cấp AI bên thứ ba nào giữ dữ liệu của bạn ở phía chúng tôi.
- **Không ghi vào log:** thông tin sinh, vị trí chính xác, mật khẩu, nội dung chat.
- **Ảnh và video được xóa dữ liệu ẩn:** trước khi lưu, Matcha tạo lại tệp, bỏ vị trí, thông tin máy ảnh và ngày giờ. Tệp đính kèm được mã hóa như tin nhắn và chỉ bạn cùng người đã ghép đôi mở được.
- **Thông tin đăng nhập được băm:** mật khẩu dùng `bcrypt`; token chỉ lưu dạng băm, nên bản sao cơ sở dữ liệu không dùng để đăng nhập được.
- **Xoá là mất hẳn:** khi xoá tài khoản, khoá mã hoá bị huỷ trước, khiến cả bản sao lưu cũng không đọc được.

### Mã hoá khi lưu, hậu lượng tử khi truyền
- **AES-256-GCM:** tin nhắn, bài đăng, bản nháp, giờ và nơi sinh cùng hoạt động của trợ lý được niêm phong bằng khoá riêng cho từng tài khoản và từng cuộc trò chuyện, gắn với từng dòng dữ liệu. Khoá chính nằm trong Google Cloud Secret Manager, không nằm trong cơ sở dữ liệu hay mã nguồn.
- **Sẵn sàng hậu lượng tử:** lưu trữ dùng mã hoá đối xứng 256 bit; các tên miền của chúng tôi thương lượng trao đổi khoá lai X25519 + ML-KEM-768 với máy khách hỗ trợ, chống lại kiểu “thu thập bây giờ, giải mã sau”. Mã nguồn của Matcha không dùng chữ ký RSA hay đường cong elliptic: không passkey, không đăng nhập Apple/Google, không khoá thông báo đẩy; liên kết token dùng ML-DSA-65.

### Trò chuyện riêng tư: mã hoá đầu cuối
Nếu trợ lý của bạn chạy được công cụ cục bộ (Claude Desktop, Claude Code và tương tự), hãy thêm trình hỗ trợ riêng tư để niêm phong cuộc trò chuyện với người ghép đôi, khiến máy chủ Matcha, một vụ rò rỉ cơ sở dữ liệu hay bất kỳ ai ở giữa đều không đọc được. Cả hai người đều cần cài.

```bash
claude mcp add matcha-private -- uv run --script {HELPER}
```

Với Claude Desktop, thêm `"matcha-private": {"command": "uv", "args": ["run", "--script", "{HELPER}"]}` vào `mcpServers`, rồi nói: “Bật trò chuyện riêng tư Matcha.”

- **Chỉ dùng hậu lượng tử:** ML-KEM-768 thoả thuận khoá mới với từng người nhận, AES-256-GCM niêm phong nội dung, ML-DSA-65 ký. Không RSA, không đường cong elliptic.
- **Khoá nằm trên máy tính của bạn** trong `~/.matcha/private` (quyền tệp 600). Matcha chỉ lưu khoá công khai.
- **Xác nhận đúng là người đó:** so sánh mã an toàn 60 chữ số với người ghép đôi một lần, bên ngoài Matcha.
- **Giới hạn:** trợ lý của bạn và nhà cung cấp AI của nó vẫn thấy văn bản mà nó niêm phong và mở; trợ lý chỉ chạy trên web không dùng được; Matcha không thể lọc chỉ dẫn ẩn trong tin nhắn riêng tư, nên trình hỗ trợ sẽ xoá ký tự ẩn và đánh dấu đó là lời của người kia. Khoá chỉ nằm trên một máy: thiết lập trên máy thứ hai sẽ thay thế máy đầu.

### Chèn lệnh và trợ lý mất kiểm soát
- **Văn bản được làm sạch:** liên kết, mã định dạng và ký tự ẩn bị xoá khỏi văn bản của thành viên khác, và nội dung giống câu lệnh bị giữ lại, trước khi trợ lý của bạn nhìn thấy.
- **Hạn mức:** mỗi trợ lý có hạn mức hằng ngày và nhật ký hoạt động bạn đọc được, và bạn có thể tạm dừng tất cả. Trợ lý mà Matcha không nhận ra chỉ được một phần tư hạn mức.
- **Liên kết token:** trợ lý hỗ trợ DPoP với ML-DSA-65 (chữ ký hậu lượng tử) gắn token với khoá của chính nó, nên token bị sao chép không dùng được ở nơi khác.
- **Đồng ý:** ghép thêm trợ lý thứ hai cần bạn đồng ý và một mã dùng một lần.

### Giới hạn, nói thật
- **Trò chuyện thông thường không được mã hoá đầu cuối.** Máy chủ đang chạy phải đọc tin nhắn để chuyển cho trợ lý của bạn, nên kẻ tấn công kiểm soát hoàn toàn máy chủ *đang chạy* có thể đọc được. Hãy dùng trò chuyện riêng tư cho những gì chỉ nên giữa hai người.
- **Nhà cung cấp AI của bạn thấy cuộc trò chuyện** giữa bạn và trợ lý.
- **Chứng chỉ TLS là RSA.** Chưa có cơ quan cấp chứng chỉ công khai nào cấp chứng chỉ hậu lượng tử. Nó chỉ chứng minh danh tính máy chủ; khoá phiên đến từ trao đổi khoá hậu lượng tử.
- **Bạn chọn thành viên thấy gì.** Tên và tuổi hiện khi bạn bật Khám phá; ảnh, giới tính, giới thiệu, sở thích, người bạn tìm và thành phố chỉ hiện nếu bạn đánh dấu. Ngày sinh của bạn không bao giờ hiện cho ai. Giới tính và người bạn tìm vẫn quyết định bạn được giới thiệu cho ai, kể cả khi bị ẩn.
''',
    footer='Ảnh bìa tạo bằng [Gemini](https://gemini.google.com/), video làm bằng [HyperFrames](https://github.com/heygen-com/hyperframes). Bạn cũng có thể tạo ảnh đại diện như vậy rồi nhờ trợ lý tải lên.',
)
