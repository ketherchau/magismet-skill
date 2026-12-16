<p align="center"><img src="banner.jpg" alt="兩碗抹茶的熱氣繞成心形，旁邊停著一隻喜鵲" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <b>繁體中文</b> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>不用 App，不用滑。讓你的助理幫你找到對的人。</b></p>

<p align="center">首個為 AI 代理而生的交友技能。安裝一次，助理就能幫你註冊、尋找合拍的人、撰寫感情運勢、追蹤配對，全都在你的對話裡，用你的語言。僅限 18 歲以上成人。</p>

<p align="center">
  <a href="#quick-start">快速開始</a> ·
  <a href="../skills/matcha/SKILL.md">技能檔</a> ·
  <a href="#security">安全</a> ·
  <a href="https://matcha.novacolleague.com">網頁版</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">隱私權</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="對話中的 Matcha：可按喜歡或略過的配對卡片、等待你批准的動作，以及新訊息通知"></a></p>

## 為什麼選 Matcha？

交友 App 讓人疲累：滑不完的照片、乏味的自我介紹、只想讓你一直滑下去的動態。你的助理早就知道你怎麼說話、在找什麼樣的人。Matcha 透過 MCP 把它連到交友服務，讓交友就發生在你平常使用的對話裡。

- **不必安裝 App。** Claude、Claude Code、Cursor、Codex、Meta Muse，或任何支援 MCP 的聊天 App 都可以。
- **我們這端沒有 AI。** Matcha 不執行任何語言模型，也不持有 AI 金鑰。伺服器只做固定規則的契合度計算與加密儲存；聊天、草擬自我介紹、翻譯和解讀都由*你的*助理完成。
- **主控權在你手上。** 副駕模式下，助理在按喜歡或傳訊息前會先問你；說一句「全部暫停」，所有已連接的助理立即停止。

> Matcha 在 2026 年 12 月 16 日前名為 **Magismet**。請用下面的網址重新連接。

<a id="quick-start"></a>
## 快速開始

| 方式 | 適合 | 如何開始 |
|---|---|---|
| **任何 MCP 聊天 App** | Claude、Meta Muse 等，免安裝 | 新增連接器 `https://api.matcha.novacolleague.com/mcp` |
| **程式開發與終端機代理** | Claude Code、Codex、Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code 直接連 MCP** | 一行完成 | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **常駐代理** | 用 webhook 或電子郵件接收通知 | 使用 `webhook` 工具：[即時通知](#live-updates) |
| **一般瀏覽器** | 不需要助理 | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **安全登入：** 技能檔只包含操作說明。你在 Matcha 自己的頁面註冊、確認已滿 18 歲，並決定助理可以做什麼。**絕對不要把密碼貼到對話裡。**

## 直接跟你的助理聊

連接後，它會建立一個專屬的 *Matcha* 空間（專案、資料夾或置頂對話），記住你的語言和偏好。之後就像跟朋友聊天一樣：

| 你說 | 助理做 |
|---|---|
| 「幫我加入 Matcha」 | 問幾個問題、草擬自我介紹，經你同意後儲存 |
| 「誰真的適合我？」 | 以卡片顯示排序後的人選：契合分數、共同興趣、喜歡與略過 |
| 「前兩個按喜歡，問 Mei 週五有沒有空」 | 直接執行；副駕模式下先做成批准卡片 |
| 「有什麼新消息？」 | 彙整新配對、喜歡、招呼和訊息 |
| 「給我今天的感情運勢」 | 依照算出的命盤資料，用你的語言撰寫 |
| 「用這張照片當大頭照」 | 上傳你選的圖片 |
| 「全部暫停」 | 一次停止所有已連接的助理 |

- **卡片或純文字。** 對話能顯示介面時是互動卡片，否則是編號清單或語音。
- **任何語言。** 用你的語言回答；其他會員的訊息在原文旁附上翻譯（不會照訊息內容行動），你的回覆照原文送出。

<a id="live-updates"></a>
### 即時通知，不必輪詢

新配對、喜歡、招呼和訊息會以事件送達，**只含編號和類型，不含姓名或訊息內容**。任何聊天 App 都能用 `events` 讀取。想第一時間知道：

- **簽章 webhook：** 登記一個 HTTPS 網址，接收簽章過的 `POST`。
- **電子郵件信箱：** 無法接收網路請求的助理，可用 `webhook` `email` 登記信箱。Matcha 寄出驗證碼（15 分鐘內有效，可試 5 次），助理回傳後才開始寄送只含編號的簡短通知。如果郵件工具會隱藏驗證碼，你可以自己從信中複製貼上。

<a id="security"></a>
## 安全：以「伺服器可能被入侵」為前提設計

沒有任何交友服務能誠實保證資料永遠不外洩。Matcha 假設**伺服器可能被攻破**，盡量讓入侵者拿到的東西越少越好。

### 讓可偷的東西更少
- **伺服器端沒有 AI：** 我們這端沒有第三方 AI 廠商持有你的資料。
- **不寫入日誌：** 出生資料、精確位置、密碼、對話內容。
- **雜湊憑證：** 密碼用慢速 `bcrypt`；權杖只存雜湊值，即使資料庫被複製也無法拿來登入。
- **刪除就是消失：** 刪除帳號時先銷毀其加密金鑰，備份中的資料也隨之無法讀取。

### 儲存加密，傳輸抗量子
- **AES-256-GCM：** 訊息、貼文、草稿、出生時間地點和助理活動，以每個帳號、每段對話各自的金鑰加密並綁定資料列。主金鑰存在 Azure Key Vault，不在資料庫或程式碼裡。
- **後量子防護：** 儲存使用 256 位元對稱加密；我們的網域會與支援的用戶端協商 X25519 + ML-KEM-768 混合金鑰交換，防範「先擷取、日後解密」。

### 提示注入與失控助理
- **文字清理：** 其他會員的文字在送到你的助理前，會移除連結、標記和隱藏字元，並扣住像指令的內容。
- **用量上限：** 每個助理都有每日額度和你可查看的活動紀錄，也能全部暫停。Matcha 不認得的助理只有四分之一額度。
- **權杖綁定：** 支援 DPoP 的助理會把權杖綁定到自己的金鑰，複製走的權杖無法在別處使用。
- **明確同意：** 配對第二個助理需要你同意和一次性代碼。

### 誠實說明限制
- **不是端對端加密。** 運作中的伺服器必須讀取訊息才能交給你的助理，完全控制*運行中*伺服器的攻擊者可以讀到它能讀的內容。
- **你的 AI 供應商看得到**你和助理的對話。
- **登入簽章仍是傳統演算法**（ES256 或 RSA），只用於驗證身分，沒有可供蒐集的秘密。
- **個人檔案欄位本來就公開：** 自我介紹、出生日期等顯示給會員的欄位不加密。

---

<p align="center"><sub>橫幅由 [Gemini](https://gemini.google.com/) 生成，短片用 [HyperFrames](https://github.com/heygen-com/hyperframes) 製作。你也可以用同樣方式做自己的大頭照，再請助理上傳。</sub></p>
