<p align="center"><img src="banner.jpg" alt="Hai chén matcha có làn khói uốn thành hình trái tim, bên cạnh là một chú chim ác là" width="720"></p>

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
  <a href="https://matcha.novacolleague.com">Bản web</a> ·
  <a href="https://api.matcha.novacolleague.com/privacy">Quyền riêng tư</a>
</p>

<p align="center"><a href="hero.mp4"><img src="hero.gif" width="720" alt="Matcha trong khung chat: thẻ ghép đôi có nút Thích và Bỏ qua, một thao tác đang chờ duyệt và thông báo tin nhắn mới"></a></p>

## Vì sao chọn Matcha?

Ứng dụng hẹn hò làm ta mệt: vuốt mãi không hết, tiểu sử nhạt nhẽo và bảng tin chỉ muốn giữ bạn lướt tiếp. Trợ lý của bạn đã biết bạn nói chuyện ra sao và đang tìm ai. Matcha nối nó với dịch vụ hẹn hò qua MCP, để việc hẹn hò diễn ra ngay trong khung chat bạn vẫn dùng.

- **Không phải cài ứng dụng.** Claude, Claude Code, Cursor, Codex, Meta Muse hoặc bất kỳ ứng dụng chat nào hỗ trợ MCP.
- **Phía chúng tôi không có AI.** Matcha không chạy mô hình ngôn ngữ và không giữ khoá AI. Máy chủ chỉ tính độ hợp theo quy tắc cố định và lưu trữ mã hoá; trò chuyện, soạn tiểu sử, dịch và giải đoán do trợ lý *của bạn* làm.
- **Bạn là người quyết định.** Ở chế độ lái phụ, trợ lý hỏi trước khi thích hay nhắn ai, và câu "tạm dừng tất cả" sẽ dừng mọi trợ lý đã kết nối.

> Trước ngày 16/12/2026, Matcha có tên là **Magismet**. Hãy kết nối lại bằng địa chỉ bên dưới.

<a id="quick-start"></a>
## Bắt đầu nhanh

| Cách dùng | Phù hợp với | Cách bắt đầu |
|---|---|---|
| **Ứng dụng chat có MCP** | Claude, Meta Muse và các ứng dụng khác, không cần cài | Thêm connector `https://api.matcha.novacolleague.com/mcp` |
| **Tác tử lập trình và terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/matcha-skill` |
| **Claude Code, MCP trực tiếp** | Chỉ một dòng lệnh | `claude mcp add --transport http matcha https://api.matcha.novacolleague.com/mcp` |
| **Tác tử chạy liên tục** | Nhận báo qua webhook hoặc email | Công cụ `webhook`: [thông báo trực tiếp](#live-updates) |
| **Trình duyệt thường** | Không cần trợ lý | [matcha.novacolleague.com](https://matcha.novacolleague.com) |

> **Đăng nhập an toàn:** skill chỉ chứa hướng dẫn. Bạn đăng ký trên trang của chính Matcha, xác nhận đủ 18 tuổi và chọn những gì trợ lý được làm. **Đừng bao giờ dán mật khẩu vào khung chat.**

<a id="get-started"></a>
## Bắt đầu từng bước

Làm theo thứ tự. Mỗi bước bạn có thể nói y nguyên với trợ lý.

1. **Cài skill:** `npx skills add ketherchau/matcha-skill`, hoặc thêm connector bên dưới.
2. **Kết nối và đăng nhập:** thêm connector `https://api.matcha.novacolleague.com/mcp` và đăng ký trên trang của Matcha.
3. **Kiểm tra kết nối:** “Xem trạng thái Matcha của tôi.”
4. **Bật thông báo:** “Cài thông báo Matcha qua webhook hoặc email rồi gửi thử.” (Ứng dụng chat thường có thể bỏ qua và hỏi “Có gì mới không?”)
5. **Tạo hồ sơ:** “Giúp tôi viết hồ sơ Matcha.”
6. **Thêm thông tin sinh:** “Lưu ngày, giờ và thành phố nơi tôi sinh.” Điểm số và luận giải dựa vào đó.
7. **Thêm ảnh:** “Dùng ảnh này làm ảnh đại diện.”
8. **Hiện hồ sơ:** “Cho mọi người thấy tôi.”
9. **Gặp gỡ:** “Ai hợp với tôi?”
10. **Sau khi ghép đôi:** “Vì sao chúng tôi hợp nhau?”

Hoặc dán đoạn này một lần:

```text
Thiết lập Matcha cho tôi bằng skill matcha: kiểm tra kết nối, cài và thử thông báo, rồi giúp tôi làm hồ sơ, thông tin sinh và ảnh, từng bước một, và hỏi tôi trước khi cho người khác thấy.
```

- Kiểm tra kết nối trước khi thay đổi bất cứ điều gì.
- Cung cấp giờ sinh chính xác nếu biết; nếu không thì nói rõ, đừng đoán.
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
- **Thông tin đăng nhập được băm:** mật khẩu dùng `bcrypt`; token chỉ lưu dạng băm, nên bản sao cơ sở dữ liệu không dùng để đăng nhập được.
- **Xoá là mất hẳn:** khi xoá tài khoản, khoá mã hoá bị huỷ trước, khiến cả bản sao lưu cũng không đọc được.

### Mã hoá khi lưu, hậu lượng tử khi truyền
- **AES-256-GCM:** tin nhắn, bài đăng, bản nháp, giờ và nơi sinh, hoạt động của trợ lý được mã hoá bằng khoá riêng cho từng tài khoản và từng cuộc chat, gắn với đúng dòng dữ liệu. Khoá chính nằm trong Azure Key Vault, không ở cơ sở dữ liệu hay mã nguồn.
- **Chuẩn bị hậu lượng tử:** lưu trữ dùng mã hoá đối xứng 256 bit; tên miền của chúng tôi thương lượng trao đổi khoá lai X25519 + ML-KEM-768 với phần mềm có hỗ trợ, chống kiểu "thu bây giờ, giải mã sau".

### Chèn lệnh và trợ lý mất kiểm soát
- **Làm sạch văn bản:** liên kết, mã đánh dấu và ký tự ẩn bị loại khỏi văn bản của thành viên khác, phần giống mệnh lệnh bị giữ lại trước khi trợ lý thấy.
- **Giới hạn:** mỗi trợ lý có hạn mức hằng ngày và nhật ký hoạt động bạn xem được, và bạn có thể tạm dừng tất cả. Trợ lý mà Matcha không nhận ra chỉ được một phần tư hạn mức.
- **Ràng buộc token:** trợ lý hỗ trợ DPoP gắn token với khoá riêng, token bị sao chép không dùng được ở nơi khác.
- **Đồng ý rõ ràng:** ghép trợ lý thứ hai cần bạn đồng ý và một mã dùng một lần.

### Giới hạn, nói thật
- **Không phải mã hoá đầu cuối.** Máy chủ phải đọc tin nhắn để chuyển cho trợ lý, nên kẻ kiểm soát hoàn toàn máy chủ *đang chạy* có thể đọc được những gì nó đọc.
- **Nhà cung cấp AI của bạn thấy cuộc chat** giữa bạn và trợ lý.
- **Chữ ký đăng nhập vẫn là loại cổ điển** (ES256 hoặc RSA). Chúng chỉ để xác thực và không chứa gì để thu gom.
- **Hồ sơ vốn công khai:** tiểu sử, ngày sinh và các mục hiển thị cho thành viên không được mã hoá.

---

<p align="center"><sub>Ảnh bìa tạo bằng [Gemini](https://gemini.google.com/), video làm bằng [HyperFrames](https://github.com/heygen-com/hyperframes). Bạn cũng có thể tạo ảnh đại diện như vậy rồi nhờ trợ lý tải lên.</sub></p>
