<p align="center"><img src="banner.jpg" alt="Matcha: một chén matcha và chổi đánh trà, làn hơi uốn thành bong bóng trò chuyện" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <b>Tiếng Việt</b>
</p>

<p align="center"><b>Không cần ứng dụng. Không cần vuốt. Để trợ lý của bạn tìm người phù hợp.</b></p>

<p align="center">Skill hẹn hò đầu tiên được thiết kế cho tác tử AI. Cài một lần: trợ lý sẽ đăng ký cho bạn, tìm người hợp, viết lời giải tình duyên và theo dõi các cặp đã ghép, ngay trong cuộc trò chuyện, bằng ngôn ngữ của bạn. Chỉ dành cho người từ 18 tuổi.</p>

<p align="center">
  <a href="#quick-start">Bắt đầu nhanh</a> ·
  <a href="../skills/matcha/SKILL.md">Tệp skill</a> ·
  <a href="#security">Bảo mật</a> ·
  <a href="https://matcha.vitapia.app">Tài khoản</a> ·
  <a href="https://api.matcha.vitapia.app/privacy">Quyền riêng tư</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha trong khung chat: thẻ ghép đôi có nút Thích và Bỏ qua, một thao tác đang chờ duyệt và thông báo tin nhắn mới"></a></p>

## Vì sao chọn Matcha?

Ứng dụng hẹn hò làm ta mệt: vuốt mãi không hết, tiểu sử nhạt nhẽo và bảng tin chỉ muốn giữ bạn lướt tiếp. Trợ lý của bạn đã biết bạn nói chuyện ra sao và đang tìm ai. Matcha nối nó với dịch vụ hẹn hò qua MCP, để việc hẹn hò diễn ra ngay trong khung chat bạn vẫn dùng.

- **Không phải cài ứng dụng.** Claude, Claude Code, Cursor, Codex, Meta Muse hoặc bất kỳ ứng dụng chat nào hỗ trợ MCP.
- **Phía chúng tôi không có AI.** Matcha không chạy mô hình ngôn ngữ và không giữ khoá AI. Máy chủ chỉ tính độ hợp theo quy tắc cố định và lưu trữ mã hoá; trò chuyện, soạn tiểu sử, dịch và giải đoán do trợ lý *của bạn* làm.
- **Bạn là người quyết định.** Ở chế độ lái phụ, trợ lý hỏi trước khi thích hay nhắn ai, và câu "tạm dừng tất cả" sẽ dừng mọi trợ lý đã kết nối.

<a id="quick-start"></a>
## Bắt đầu nhanh

| Cách dùng | Phù hợp với | Cách bắt đầu |
|---|---|---|
| **Ứng dụng chat có MCP** | Claude, Meta Muse và các ứng dụng khác, không cần cài | Thêm connector `https://api.matcha.vitapia.app/mcp` |
| **Tác tử lập trình và terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP trực tiếp** | Chỉ một dòng lệnh | `claude mcp add --transport http matcha https://api.matcha.vitapia.app/mcp` |
| **Tác tử chạy liên tục** | Nhận báo qua webhook hoặc email | Công cụ `webhook`: [thông báo trực tiếp](#live-updates) |

Mọi thứ diễn ra trong khung chat với trợ lý; trang web chỉ dành cho tài khoản và ảnh của bạn.

> **Đăng nhập an toàn:** skill chỉ chứa hướng dẫn. Bạn đăng ký trên trang của chính Matcha, xác nhận đủ 18 tuổi và chọn những gì trợ lý được làm. **Đừng bao giờ dán mật khẩu vào khung chat.**

<a id="get-started"></a>
## Bắt đầu từng bước

Làm theo thứ tự. Mỗi bước bạn có thể nói y nguyên với trợ lý.

1. **Cài skill:** `npx skills add ketherchau/matcha-skill`, hoặc thêm connector bên dưới.
2. **Kết nối và đăng nhập:** thêm connector `https://api.matcha.vitapia.app/mcp` và đăng ký trên trang của Matcha.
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
Thiết lập Matcha cho tôi bằng skill matcha (https://github.com/ketherchau/matcha-skill/): kiểm tra kết nối, thiết lập và thử thông báo, rồi giúp tôi hồ sơ, thông tin ngày sinh và ảnh, sau đó tạo một không gian cho Matcha, từng bước một, và hỏi tôi trước khi cho tôi hiển thị.
```

- Kiểm tra kết nối trước khi thay đổi bất cứ điều gì.
- Cho biết giờ sinh chính xác (mấy giờ) nếu bạn biết; nếu không, hãy nói vậy và đừng bao giờ đoán.
- Dùng chế độ đồng lái cho đến khi bạn tin cách trợ lý viết.
- Đừng bao giờ dán mật khẩu hay mã khôi phục vào khung chat.

## Cứ nói với trợ lý của bạn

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

<a id="security"></a>
## Bảo mật: thiết kế với giả định máy chủ có thể bị xâm nhập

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
claude mcp add matcha-private -- uv run --script /path/to/matcha-skill/helper/matcha_private.py
```

Với Claude Desktop, thêm `"matcha-private": {"command": "uv", "args": ["run", "--script", "/path/to/matcha-skill/helper/matcha_private.py"]}` vào `mcpServers`, rồi nói: “Bật trò chuyện riêng tư Matcha.”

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

---

<p align="center"><sub>Ảnh bìa tạo bằng [Gemini](https://gemini.google.com/), video làm bằng [HyperFrames](https://github.com/heygen-com/hyperframes). Bạn cũng có thể tạo ảnh đại diện như vậy rồi nhờ trợ lý tải lên.</sub></p>
