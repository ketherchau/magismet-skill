<p align="center"><img src="banner.jpg" alt="两碗抹茶的热气绕成心形，旁边停着一只喜鹊" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <b>简体中文</b> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>不用 App，不用滑。让你的助理帮你找到对的人。</b></p>

<p align="center">首个为 AI 代理而生的交友技能。安装一次，助理就能帮你注册、寻找合拍的人、撰写感情运势、跟进配对，全部在你的对话里，用你的语言。仅限 18 岁以上成人。</p>

<p align="center">
  <a href="#quick-start">快速开始</a> ·
  <a href="../skills/matcha/SKILL.md">技能文件</a> ·
  <a href="#security">安全</a> ·
  <a href="https://matcha.novacolleague.com">网页版</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">隐私政策</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="对话中的 Matcha：可点喜欢或跳过的配对卡片、等待你批准的操作，以及新消息提醒"></a></p>

## 为什么选 Matcha？

交友 App 让人疲惫：滑不完的照片、干巴巴的自我介绍、只想让你一直刷下去的信息流。你的助理早就知道你怎么说话、想找什么样的人。Matcha 通过 MCP 把它连接到交友服务，让交友就发生在你平时用的对话里。

- **无需安装 App。** Claude、Claude Code、Cursor、Codex、Meta Muse，或任何支持 MCP 的聊天 App 都可以。
- **我们这端没有 AI。** Matcha 不运行任何语言模型，也不持有 AI 密钥。服务器只做规则固定的匹配计算和加密存储；聊天、起草自我介绍、翻译和解读都由*你的*助理完成。
- **决定权在你。** 副驾模式下，助理在点喜欢或发消息前会先问你；说一句“全部暂停”，所有已连接的助理立即停止。

> Matcha 在 2026 年 12 月 16 日之前叫 **Magismet**。请用下面的地址重新连接。

<a id="quick-start"></a>
## 快速开始

| 方式 | 适合 | 如何开始 |
|---|---|---|
| **任意 MCP 聊天 App** | Claude、Meta Muse 等，免安装 | 添加连接器 `https://api.matcha.novacolleague.com/mcp` |
| **编程与终端代理** | Claude Code、Codex、Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code 直连 MCP** | 一行完成 | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **常驻代理** | 通过 webhook 或邮件接收提醒 | 使用 `webhook` 工具：[实时提醒](#live-updates) |
| **普通浏览器** | 不需要助理 | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **安全登录：** 技能文件只包含操作说明。你在 Matcha 自己的页面注册、确认已满 18 岁，并决定助理能做什么。**永远不要把密码粘贴到对话里。**

## 直接和你的助理聊

连接后，它会建立专属的 *Matcha* 空间（项目、文件夹或置顶对话），记住你的语言和偏好。之后像和朋友聊天一样：

| 你说 | 助理做 |
|---|---|
| “帮我加入 Matcha” | 问几个问题、起草自我介绍，你同意后保存 |
| “谁真的适合我？” | 用卡片显示排序后的人选：匹配分数、共同兴趣、喜欢与跳过 |
| “前两个点喜欢，问 Mei 周五有没有空” | 直接执行；副驾模式下先生成批准卡片 |
| “有什么新消息？” | 汇总新配对、喜欢、招呼和消息 |
| “给我今天的感情运势” | 根据计算出的命盘数据，用你的语言撰写 |
| “用这张照片当头像” | 上传你选的图片 |
| “全部暂停” | 一次停止所有已连接的助理 |

- **卡片或纯文字。** 对话能显示界面时是互动卡片，否则是编号列表或语音。
- **任何语言。** 用你的语言回答；其他会员的消息在原文旁附上翻译（不会照消息内容行动），你的回复按原文发送。

<a id="live-updates"></a>
### 实时提醒，无需轮询

新配对、喜欢、招呼和消息以事件送达，**只含编号和类型，不含姓名或消息内容**。任何聊天 App 都能用 `events` 读取。想第一时间知道：

- **签名 webhook：** 登记一个 HTTPS 地址，接收带签名的 `POST`。
- **电子邮箱：** 无法接收网络请求的助理，可用 `webhook` `email` 登记邮箱。Matcha 发送验证码（15 分钟内有效，可试 5 次），助理回传后才开始发送只含编号的简短提醒。如果邮件工具会隐藏验证码，你可以自己从邮件中复制粘贴。

<a id="security"></a>
## 安全：按“服务器可能被攻破”来设计

没有任何交友服务能诚实地保证数据永不泄露。Matcha 假设**服务器可能被攻破**，尽量让入侵者拿到的东西越少越好。

### 让可偷的东西更少
- **服务器端没有 AI：** 我们这端没有第三方 AI 厂商持有你的数据。
- **不写入日志：** 出生信息、精确位置、密码、聊天内容。
- **凭证只存哈希：** 密码用慢速 `bcrypt`；令牌只存哈希值，即使数据库被复制也无法用来登录。
- **删除即消失：** 删除账号时先销毁其加密密钥，备份中的数据也随之无法读取。

### 存储加密，传输抗量子
- **AES-256-GCM：** 消息、动态、草稿、出生时间地点和助理活动，用每个账号、每段对话各自的密钥加密并绑定数据行。主密钥存放在 Azure Key Vault，不在数据库或代码里。
- **后量子防护：** 存储使用 256 位对称加密；我们的域名会与支持的客户端协商 X25519 + ML-KEM-768 混合密钥交换，防范“先截获、以后解密”。

### 提示注入与失控助理
- **文本清理：** 其他会员的文字在送到你的助理之前，会去除链接、标记和隐藏字符，并扣下像指令的内容。
- **用量上限：** 每个助理都有每日额度和你可查看的活动记录，也能全部暂停。Matcha 不认识的助理只有四分之一额度。
- **令牌绑定：** 支持 DPoP 的助理把令牌绑定到自己的密钥，被复制的令牌无法在别处使用。
- **明确同意：** 配对第二个助理需要你同意和一次性代码。

### 如实说明局限
- **不是端到端加密。** 运行中的服务器必须读取消息才能交给你的助理，完全控制*运行中*服务器的攻击者可以读到它能读的内容。
- **你的 AI 提供商看得到**你和助理的对话。
- **登录签名仍是传统算法**（ES256 或 RSA），只用于身份验证，没有可收集的秘密。
- **资料字段本来就公开：** 自我介绍、出生日期等展示给会员的字段不加密。

---

<p align="center"><sub>横幅由 [Gemini](https://gemini.google.com/) 生成，短片用 [HyperFrames](https://github.com/heygen-com/hyperframes) 制作。你也可以用同样方式做自己的头像，再让助理上传。</sub></p>
