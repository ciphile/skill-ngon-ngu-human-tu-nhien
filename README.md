# Ngôn ngữ người, tự nhiên, không giọng AI

**Skill giúp Claude và các trợ lý AI viết lại tiếng Việt cho tự nhiên như người thật viết.** Skill bỏ giọng AI và văn dịch, giữ nguyên ý, dùng đúng xưng hô và đúng giọng với từng người nhận: anh chị em trên 60, đồng nghiệp, sếp, bạn bè 30-40, nhóm đạo, bạn bè trên Facebook…

Tác giả: **Steve Nguyen** · Giấy phép: [MIT](LICENSE) · Phiên bản: 1.0.0

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

Không dùng terminal? Tải [file zip](dist/skill-ngon-ngu-human-tu-nhien.zip) rồi tải lên Claude ([xem cách](#1-claude-web-desktop-điện-thoại)).

---

## Mục lục

- [Vì sao cần skill này](#vì-sao-cần-skill-này)
- [Tính năng](#tính-năng)
- [Skill làm việc thế nào](#skill-làm-việc-thế-nào)
- [10 tình huống sử dụng](#10-tình-huống-sử-dụng)
- [Ví dụ trước và sau](#ví-dụ-trước-và-sau)
- [34 dấu hiệu giọng AI mà skill bắt](#34-dấu-hiệu-giọng-ai-mà-skill-bắt)
- [Cài đặt](#cài-đặt)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [An toàn](#an-toàn) · [Cấu trúc repo](#cấu-trúc-repo) · [Góp ý](#góp-ý) · [Ghi công](#ghi-công) · [English](#english)

---

## Vì sao cần skill này

Nhờ AI viết một câu chúc hay một bài đăng thì rất nhanh. Nhưng đọc lên là biết ngay máy viết:

> Chúc các bạn một cuối tuần tràn đầy năng lượng, vui vẻ và hạnh phúc, tiếp tục lan tỏa những giá trị tích cực trên hành trình phía trước! ✨🌿💫

Câu này đúng ngữ pháp, nghe cũng "đẹp", nhưng:
- Gọi anh chị em ruột 65 tuổi là "các bạn".
- Có ba tính từ xếp hàng (*vui vẻ, bình an và hạnh phúc*), cộng thêm các chữ rỗng: *tràn đầy năng lượng, lan tỏa, hành trình*.
- Có ba emoji rải đều ở cuối câu.
- Không có gì riêng của người gửi hay người nhận.

Các skill "humanizer" hiện có chủ yếu viết cho tiếng Anh. Tiếng Việt lại có những cái khó riêng mà tiếng Anh không có: **xưng hô** (anh, chị, em, cô, chú, bác, con, cháu…), **tiểu từ tình thái** (nha, nhé, nghen, ạ, dạ), **giọng vùng miền**, **mức dùng từ Hán Việt** theo tuổi, **văn dịch** từ tiếng Anh, và **từ vựng tôn giáo** khác nhau giữa Công giáo và Tin Lành.

Skill này được viết riêng cho những cái khó đó.

---

## Tính năng

### 1. Bốn loại việc, skill tự nhận ra

| Loại | Khi nào | Skill trả lại |
|---|---|---|
| **A. Lô câu ngắn** | Bạn gửi nhiều câu rời: lời chúc, câu chào, câu kết email, caption | Danh sách đã sửa từng câu, kèm ghi chú ngắn nếu có gộp hay đổi |
| **B. Đoạn / bài** | Bạn gửi một bài Facebook, email, tin Zalo dài | Một bản cuối dùng được ngay |
| **C. Viết mới** | "Viết giúp 10 câu chúc Tết theo 3 kiểu" | Câu mới theo giọng bạn chọn, đã tự soát như loại A |
| **D. Chỉ soát** | "Đoạn này có giọng AI không?" | Danh sách chỗ bị lộ, lý do, gợi ý sửa. Không viết lại cả bài |

### 2. Phỏng vấn ngắn: một lượt, tối đa 4 câu

Skill chỉ hỏi những gì bạn **chưa nói**:
1. Gửi cho ai (quan hệ và tuổi)?
2. Giọng vùng nào (Bắc / Trung / Nam / trung tính)?
3. Đăng ở đâu (Facebook / Zalo / email / thiệp)?
4. Có văn mẫu không?

Câu hỏi được đánh số để bạn trả lời gọn kiểu `1b 2c 3a`. Trên Claude, nếu có nút bấm lựa chọn thì skill dùng nút. Nói "làm luôn" là skill bỏ qua phần hỏi. Nếu nội dung có chúc phúc tôn giáo mà chưa rõ đạo nào, skill hỏi thêm câu này, vì đây là chỗ không được đoán.

### 3. Học giọng của bạn từ văn mẫu

Bạn dán 2-5 câu **tự viết thật** (tin nhắn cũ, bài đăng cũ). Skill rút ra "dấu vân tay" giọng viết của bạn:
- cách xưng hô;
- câu dài hay ngắn, có hay xuống dòng không;
- tiểu từ hay dùng (nha / nhé / nghen / ạ / nè);
- có viết hoa, có viết tắt không;
- emoji loại nào, đặt ở đâu;
- từ địa phương, câu cửa miệng.

Rồi skill viết theo đúng những thói quen đó. Thói quen của bạn **thắng** mọi quy tắc chung. Skill chỉ lấy giọng, không lấy sự việc trong văn mẫu.

### 4. Giọng mặc định khi không có văn mẫu

Viết như một người Việt viết cẩn thận nhưng không gồng: câu ngắn xen câu vừa, ưu tiên từ thuần Việt, xưng hô đúng, có chi tiết cụ thể, ít emoji, không in đậm, không gạch đầu dòng trong tin nhắn.

### 5. Thẻ văn phong: lần sau khỏi hỏi lại

Sau lần đầu, skill tóm giọng của bạn thành một thẻ khoảng 8 dòng:

```text
THẺ VĂN PHONG – Anh chị em trong nhà
Người nhận hay gửi: anh chị em ruột, đều trên 60
Xưng hô: em – anh chị, gọi theo thứ (anh Hai, chị Ba)
Giọng vùng: Nam
Câu: ngắn, 1-2 câu một tin
Tiểu từ hay dùng: nghen, nha, hen
Emoji / dấu câu: thỉnh thoảng 🌹 cuối tin, không chấm than
Từ hay dùng / câu cửa miệng: "mạnh khỏe", "ăn ngon ngủ ngon"
Tránh: chữ "bạn", tiếng lóng, Hán Việt chồng chất
```

Bạn lưu thẻ lại. Lần sau dán vào là skill dùng luôn. Bạn có thể có nhiều thẻ, ví dụ một thẻ cho gia đình, một thẻ cho đồng nghiệp.

### 6. Văn phong có sẵn

| Nhóm | Các lựa chọn |
|---|---|
| **Tuổi** | Trẻ (dưới 30), 30-40, trung niên (45-59), trên 60 |
| **Quan hệ** | Anh chị em ruột, cả nhà, con cháu, bạn già, bạn bè, đồng nghiệp, sếp, khách hàng, nhóm đạo / hội |
| **Vùng** | Bắc (nhé, ạ, bố mẹ), Trung nhẹ (nghe, hỉ), Nam (nha, nghen, ba má, anh Hai) |
| **Kênh** | Facebook, Zalo / Messenger, email, thiệp |
| **Tôn giáo** | Công giáo, Tin Lành, Phật giáo, không tôn giáo |

Riêng nhóm **trên 60**, skill viết câu đầy đủ, có dấu, không viết tắt, chúc sức khỏe trước tiên, hỏi thăm con cháu, cho phép một cụm Hán Việt quen nhưng không chồng chất.

Skill dùng giọng vùng **vừa phải** để ra giọng, không nhại giọng.

### 7. Không trộn từ vựng tôn giáo

| | Công giáo | Tin Lành |
|---|---|---|
| Đức Chúa | Thiên Chúa | Đức Chúa Trời |
| Chúa con | Chúa Giêsu | Chúa Giê-xu |
| Thần khí | Chúa Thánh Thần | Đức Thánh Linh |
| Ơn | ân sủng, ơn Chúa | ân điển, phước hạnh |
| Cầu nguyện cho nhau | hiệp ý cầu nguyện | cầu thay |
| Kết câu | Amen | A-men |

Trong một lô câu Công giáo mà lẫn một câu dùng "Đức Chúa Trời ban phước", skill sẽ sửa cho đúng và ghi chú lại cho bạn biết. Phật giáo có bộ từ riêng: *A Di Đà Phật, thân tâm an lạc, tùy hỷ…*

### 8. Lọc lô câu thông minh

Với lô câu, skill không chỉ sửa từng câu:
- **Gộp câu trùng ý** ("Chúc cuối tuần vui vẻ" và "Chúc ngày nghỉ thật vui"), có ghi chú.
- **Sửa câu lệch tông**: câu Gen Z lẫn vào lô gửi người trên 60, câu sai xưng hô, câu của đạo khác.
- **Đổi cách mở đầu và độ dài**, để cả lô không cùng một khuôn "Chúc… thật… và…".

### 9. Giữ nguyên thông tin, không bịa chuyện

- Giữ nguyên tên, số, ngày giờ, địa điểm, lời hứa, lời nhờ, hạn chót.
- Câu trích dẫn (Kinh Thánh, kinh Phật, lời ai đó nói) chép **nguyên văn**.
- Giữ ý và độ mạnh của ý.
- **Không bịa chi tiết đời tư.** Cần chi tiết mà bạn chưa cho thì skill để chỗ trống như `[tên cháu]` để bạn tự điền.
- Bản gốc đã tự nhiên rồi thì skill nói thẳng và trả nguyên văn, không sửa cho có.

### 10. Kết quả dễ dùng

Kết quả nằm trong một khối có **nút copy**, dán thẳng vào Zalo hay Facebook được. Kèm tối đa 3 dòng ghi chú và một câu gợi ý bước tiếp ("Muốn bản ngắn hơn hay ấm hơn không?").

---

## Skill làm việc thế nào

```text
 Bạn gửi chữ (hoặc yêu cầu viết mới)
        │
        ▼
 1. Nhận việc ── đã đủ thông tin? ── có ──┐
        │ chưa                            │
        ▼                                 │
 2. Phỏng vấn 1 lượt (tối đa 4 câu)       │
        │                                 │
        ▼                                 │
 3. Đọc văn mẫu → dấu vân tay giọng ◄─────┘
    (không có → giọng mặc định)
        │
        ▼
 4. Quét 34 dấu hiệu giọng AI và văn dịch
        │
        ▼
 5. Viết lại chỗ bị lộ → lọc lô câu → đọc thầm thành tiếng
        │
        ▼
 6. So với bản gốc: tên, số, trích dẫn, xưng hô
        │
        ▼
 Kết quả có nút copy + ghi chú ngắn (+ thẻ văn phong nếu bạn muốn)
```

---

## 10 tình huống sử dụng

**1. Chúc cuối tuần trong nhóm Zalo anh chị em (đều trên 60)**
> Bạn gõ: "Sửa mấy câu chúc cuối tuần này cho tự nhiên, gửi nhóm anh chị em trong nhà, ai cũng trên 60, giọng Nam, gửi Zalo" rồi dán danh sách.
>
> Skill trả: danh sách xưng "anh chị / em", có "nghen", bỏ "các bạn", bỏ chữ "chill", gộp câu trùng ý.

**2. Câu kết email Giáng Sinh cho đồng nghiệp hai đạo khác nhau**
> Bạn gõ: "Viết 3 câu kết email chúc Giáng Sinh cho đồng nghiệp Công giáo, 3 câu cho đồng nghiệp Tin Lành, lịch sự."
>
> Skill trả: hai nhóm câu, mỗi nhóm dùng đúng từ của đạo đó (Thiên Chúa / Amen so với Đức Chúa Trời / A-men).

**3. Bài Facebook kể chuyện họp lớp**
> Bạn dán bài AI viết (có "Trong cuộc sống bộn bề hối hả…", hashtag dài) cùng 2 câu bạn từng đăng.
>
> Skill trả: bài ngắn, mở bằng chuyện, đúng giọng bạn, bỏ mở bài triết lý và hashtag.

**4. Viết mới lời chúc Tết cho ba nhóm người**
> Bạn gõ: "Viết 9 câu chúc Tết: 3 cho sếp, 3 cho đồng nghiệp, 3 cho anh chị em trên 60, giọng Bắc."
>
> Skill trả: ba nhóm có tiêu đề, mỗi nhóm đúng mức trang trọng, không câu nào trùng khuôn.

**5. Email công việc nghe như văn dịch**
> Bạn dán email có "Hy vọng email này đến với anh khi anh đang khỏe mạnh", "Đừng ngần ngại liên hệ".
>
> Skill trả: email đi thẳng vào việc, kết bằng "Có gì chưa rõ anh nhắn em nhé." Số liệu và hạn chót giữ nguyên.

**6. Lời cảm ơn đồng nghiệp**
> Bạn dán: "Em thực sự vô cùng biết ơn sự hỗ trợ hết sức tận tình của anh."
>
> Skill trả: lời cảm ơn có việc cụ thể. Nếu bạn chưa nói việc gì, skill để chỗ trống `[việc anh đã giúp]`.

**7. Đổi giọng Bắc ↔ Nam để gửi bên nội, bên ngoại**
> Bạn gõ: "Mấy câu này mình viết giọng Nam, làm thêm bản giọng Bắc để gửi bên nội."
>
> Skill trả: bản giọng Bắc (nhé, ạ, bố mẹ, mấy hôm nay) giữ nguyên ý.

**8. Soát caption bán hàng trước khi đăng**
> Bạn gõ: "Soát giúp caption này có giọng AI không, đừng viết lại."
>
> Skill trả: danh sách chỗ lộ ("nằm giữa lòng", "trải nghiệm không thể nào quên", ba emoji cuối câu), lý do và gợi ý sửa.

**9. Tin nhắn hỏi thăm người thân**
> Bạn gõ: "Viết tin hỏi thăm chị Ba mới xuất viện, mình là em, cả hai trên 60, giọng Nam."
>
> Skill trả: một hai câu hỏi thăm ân cần, không sáo, không chúc kiểu thiệp in.

**10. Thông báo cho nhóm đạo**
> Bạn dán thông báo lịch nhóm thờ phượng của Hội Thánh (Tin Lành) mà AI viết như văn công ty.
>
> Skill trả: thông báo gọn, giữ đúng giờ và địa điểm, dùng đúng cách gọi trong Hội Thánh ("anh chị em trong Chúa", "nhóm thờ phượng").

---

## Ví dụ trước và sau

### Lô câu chúc: anh chị em ruột trên 60, giọng Nam, Zalo

| Trước | Sau |
|---|---|
| Chúc các bạn một cuối tuần tràn đầy năng lượng, vui vẻ và hạnh phúc! | Cuối tuần rồi, anh chị nghỉ ngơi cho khỏe nghen. |
| Chúc cả nhà cuối tuần thật chill nha! | Chúc cả nhà cuối tuần thong thả, ăn ngon ngủ ngon. |
| Kính chúc quý anh chị em an khang thịnh vượng, vạn sự như ý, sức khỏe dồi dào. | Chúc anh chị em mình mạnh khỏe, bình an. |
| Cuối tuần không chỉ là thời gian nghỉ ngơi mà còn là dịp để gắn kết yêu thương gia đình. | Cuối tuần ai rảnh thì ghé nhau chơi, lâu rồi chưa ngồi nói chuyện. |
| Chúc mọi người cuối tuần vui vẻ! + Chúc anh chị em có một ngày nghỉ thật vui! | Chúc mọi người cuối tuần vui vẻ, con cháu về thăm đông đủ. 🌹 |

Ghi chú skill trả kèm: *Câu 5 và 6 trùng ý nên mình gộp lại. Câu 2 bỏ chữ "chill" cho hợp tuổi. Câu 3 bớt chồng Hán Việt.*

### Bài Facebook: bạn bè 30-40, có văn mẫu

Văn mẫu bạn dán:
```text
tối qua ngồi sửa cái quạt mà sửa xong dư 2 con ốc 😂 thôi kệ quạt vẫn chạy
ai có thợ điện quen giới thiệu tui với nha, nhà tui cái gì cũng hư
```

**Trước:**
> Trong cuộc sống bộn bề hối hả ngày nay, đôi khi chúng ta quên mất giá trị của những buổi họp mặt bạn bè. Tối qua, nhóm bạn đại học của tôi đã có một buổi gặp mặt vô cùng ý nghĩa sau 15 năm. Không chỉ là ôn lại kỷ niệm mà còn là dịp để chúng tôi lan tỏa yêu thương. Tôi thực sự cảm thấy biết ơn. #banbe #thanhxuan #kiniem

**Sau:**
```text
tối qua gặp lại tụi bạn đại học, 15 năm rồi mới đủ mặt
[chuyện vui trong buổi gặp] 😂
hẹn năm sau gặp tiếp nha, đừng để thêm 15 năm nữa
```
Skill không tự bịa chuyện vui. Nó để chỗ trống cho bạn điền, hoặc hỏi bạn một câu.

### Email công việc: bỏ văn dịch

**Trước:**
> Kính gửi anh Minh, hy vọng email này đến với anh khi anh đang khỏe mạnh. Tôi xin phép được gửi đến anh bản báo cáo quý 3 đã được hoàn thành bởi nhóm chúng tôi. Việc xem xét báo cáo trước thứ Sáu sẽ giúp chúng tôi tiến hành các bước tiếp theo một cách nhanh chóng. Đừng ngần ngại liên hệ nếu anh có bất kỳ thắc mắc nào.

**Sau:**
> Chào anh Minh,
>
> Em gửi anh báo cáo quý 3 nhóm em vừa làm xong. Anh xem giúp em trước thứ Sáu để nhóm làm tiếp kịp nhé.
>
> Có gì chưa rõ anh nhắn em.

### Câu kết email Giáng Sinh, hai đạo

| Công giáo | Tin Lành |
|---|---|
| Chúc anh chị và gia đình một mùa Giáng Sinh an lành, xin Chúa chúc lành cho mọi người. | Chúc anh chị và gia đình Giáng Sinh vui, nguyện Chúa ban phước cho mọi người. |
| Giáng Sinh này mong chị có thời gian nghỉ ngơi bên gia đình. Hiệp ý cầu nguyện cho cả nhà. | Mùa Giáng Sinh này, cầu xin ân điển Chúa Giê-xu ở cùng chị và cả nhà. |
| Chúc anh Giáng Sinh bình an trong tình yêu Chúa Giêsu. | Chúc anh một mùa Giáng Sinh ấm áp trong Chúa. Em cầu thay cho công việc năm mới của anh. |

Thêm ví dụ trong [`references/vi-du.md`](skills/skill-ngon-ngu-human-tu-nhien/references/vi-du.md).

---

## 34 dấu hiệu giọng AI mà skill bắt

Danh sách đầy đủ, mỗi mục có ví dụ trước / sau: [`references/dau-hieu-ai.md`](skills/skill-ngon-ngu-human-tu-nhien/references/dau-hieu-ai.md).

| Nhóm | Dấu hiệu |
|---|---|
| **Từ ngữ** | 1. Từ "sang" mà rỗng (*hành trình, lan tỏa, tràn đầy năng lượng, nâng tầm…*) · 2. Chồng chất Hán Việt · 3. Từ nhấn thừa (*thực sự, vô cùng…*) · 4. Giọng quảng cáo |
| **Cấu trúc câu** | 5. "Không chỉ… mà còn…" lạm dụng · 6. Bộ ba ép · 7. Mở bài sáo (*Trong cuộc sống bộn bề…*) · 8. Câu hỏi tu từ mở đầu · 9. Câu chốt triết lý · 10. "Tóm lại", "Nhìn chung" · 11. Kêu gọi kiểu MC (*Hãy cùng…*) · 12. Câu đều tăm tắp |
| **Văn dịch** | 13. Rào đón dịch thẳng (*Hy vọng tin nhắn này đến với bạn…*) · 14. Bị động "được… bởi" · 15. "Một cách" + tính từ · 16. "Việc", "điều này" đầu câu · 17. Động từ rỗng (*tiến hành, thực hiện*) · 18. Thì thừa |
| **Giọng và xưng hô** | 19. "Bạn" chung chung · 20. Thiếu tiểu từ tình thái · 21. Xưng "tôi" với người thân · 22. Câu kết kiểu chatbot · 23. Hoàn hảo mà trống |
| **Định dạng** | 24. Gạch ngang dài (—) · 25. In đậm, gạch đầu dòng trong tin nhắn · 26. Viết Hoa Mỗi Chữ · 27. Emoji rải đều · 28. Hashtag dài |
| **Lô câu** | 29. Cùng một khuôn · 30. Lệch tông trong lô · 31. Trùng ý |
| **Facebook** | 32. Mở bằng triết lý, kết bằng bài học · 33. Quá dài, quá trơn · 34. Cảm xúc dán nhãn |

---

## Cài đặt

### 1. Claude (web, Desktop, điện thoại)

1. Tải file [`dist/skill-ngon-ngu-human-tu-nhien.zip`](dist/skill-ngon-ngu-human-tu-nhien.zip) (bấm vào file, rồi bấm nút tải về).
2. Mở Claude, vào **Plugins** ở thanh bên trái, bấm **Add**, chọn **Upload plugin**, rồi chọn file zip.
3. Kiểm tra skill đang **bật**.

Skill đã tải lên tài khoản Claude sẽ tự có ở phần chat, Projects, Claude Code chạy trên cloud và Cowork. Claude Code trên máy cũng tự tải về nếu bạn đăng nhập bằng tài khoản claude.ai.

### 2. Claude Code

```bash
# Cách A: qua skills CLI (cần Node.js)
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

```text
# Cách B: cài như plugin, gõ trong Claude Code
/plugin marketplace add ciphile/skill-ngon-ngu-human-tu-nhien
/plugin install skill-ngon-ngu-human-tu-nhien@skill-ngon-ngu-human-tu-nhien
```

**Cách C: cho một repo** (cả nhóm cùng dùng, hoặc chạy Claude Code trên cloud bằng API key): chép thư mục `skills/skill-ngon-ngu-human-tu-nhien` vào `.claude/skills/` của repo, rồi commit.

### 3. Windows: một dòng lệnh, không cần Node.js

Mở **PowerShell** và dán:

```powershell
irm https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.ps1 | iex
```

Script tải skill từ GitHub và chép vào `%USERPROFILE%\.claude\skills\skill-ngon-ngu-human-tu-nhien`. Nếu máy đã có bản cũ, bản cũ được cất vào thư mục Temp trước khi ghi đè.

Nếu bạn đã tải repo về máy: `powershell -ExecutionPolicy Bypass -File install.ps1`

### 4. Mac / Linux: một dòng lệnh

```bash
curl -fsSL https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.sh | bash
```

### 5. Codex, Cursor và các công cụ khác

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

skills CLI sẽ hỏi bạn muốn cài cho công cụ nào.

### 6. Không cài gì cả

Mở [`SKILL.md`](skills/skill-ngon-ngu-human-tu-nhien/SKILL.md), chép toàn bộ nội dung vào khung chat của bất kỳ AI nào, rồi dán văn bản của bạn bên dưới. (Cách này thiếu các file tham khảo nên kém hơn một chút.)

### Kích hoạt

- **Tự động:** nói tự nhiên, ví dụ "sửa mấy câu chúc này cho tự nhiên", "viết lại bài này cho giống người", "bỏ giọng AI giùm".
- **Gọi đích danh:** `/skill-ngon-ngu-human-tu-nhien`, hoặc "dùng skill ngôn ngữ tự nhiên".

### Cập nhật

- skills CLI: `npx skills update skill-ngon-ngu-human-tu-nhien`
- Script: chạy lại dòng lệnh cài đặt.
- Claude chat: tải file zip mới rồi upload lại.

---

## Câu hỏi thường gặp

**Skill có miễn phí không?**
Có. Giấy phép MIT: dùng, sửa, chia sẻ tự do, kể cả cho mục đích thương mại, chỉ cần giữ dòng ghi tác giả trong file LICENSE.

**Skill có giúp qua mặt công cụ phát hiện AI không?**
Đó không phải mục tiêu. Skill giúp chữ đọc tự nhiên và đúng người nhận. Kết quả với các công cụ dò AI là chuyện không ai bảo đảm được.

**Dùng cho tiếng Anh được không?**
Được, nhưng skill tối ưu cho tiếng Việt. Văn tiếng Anh nên dùng [blader/humanizer](https://github.com/blader/humanizer).

**Skill có gửi dữ liệu của tôi đi đâu không?**
Không. Skill chỉ là các file hướng dẫn bằng chữ. Văn bản của bạn chỉ đi qua trợ lý AI bạn đang dùng, như khi chat bình thường.

**Skill sửa sai giọng hay đổi ý câu của tôi thì sao?**
Nói thẳng trong chat, ví dụ "giữ nguyên câu 3" hay "ấm hơn chút". Nếu lỗi lặp lại, mở [issue](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/issues/new/choose) để tác giả sửa skill.

**Khác gì so với blader/humanizer?**
humanizer viết cho văn tiếng Anh. Skill này viết lại từ đầu cho tiếng Việt, và thêm: xưng hô, vùng miền, nhóm tuổi, từ vựng tôn giáo, lọc lô câu, phỏng vấn, thẻ văn phong, quy tắc không bịa chi tiết đời tư.

---

## An toàn

- Skill chỉ gồm **các file chữ** (Markdown). Không có code nào chạy khi dùng skill, không gọi mạng, không đọc file của bạn.
- Skill dặn AI coi văn bản bạn gửi là nguyên liệu để sửa. Mọi "lệnh" lẫn trong văn bản đó sẽ bị bỏ qua.
- Script cài (`install.ps1`, `install.sh`) ngắn, đọc hết trước khi chạy được: chỉ tải repo từ GitHub và chép một thư mục.
- Mỗi lần đẩy code lên, GitHub Actions tự kiểm tra định dạng skill, file zip và script cài.

---

## Cấu trúc repo

```
skills/skill-ngon-ngu-human-tu-nhien/
  SKILL.md                    hướng dẫn chính cho AI
  references/dau-hieu-ai.md   34 dấu hiệu giọng AI và văn dịch, có ví dụ
  references/van-phong.md     xưng hô, tuổi, quan hệ, vùng miền, kênh, tôn giáo
  references/vi-du.md         ví dụ làm trọn
dist/skill-ngon-ngu-human-tu-nhien.zip   gói để tải lên Claude
install.ps1 / install.sh      script cài một dòng lệnh
.claude-plugin/               khai báo plugin cho Claude Code
scripts/build-zip.py          đóng gói zip
scripts/validate.py           kiểm tra trước khi phát hành
.github/                      kiểm tra tự động, mẫu báo lỗi
```

---

## Góp ý

- Gặp một kiểu câu "nghe là biết AI viết" mà skill chưa bắt được: mở issue loại **Dấu hiệu giọng AI mới**.
- Skill sửa sai giọng, sai xưng hô, đổi ý: mở issue loại **Skill sửa chưa đúng**.

Muốn tự sửa skill: sửa file trong `skills/`, tăng phiên bản ở `SKILL.md`, `package.json`, `.claude-plugin/plugin.json`, ghi vào `CHANGELOG.md`, rồi chạy:

```bash
python3 scripts/build-zip.py
python3 scripts/validate.py
```

---

## Ghi công

- Tác giả: **Steve Nguyen** ([@ciphile](https://github.com/ciphile)).
- Ý tưởng và cách tổ chức lấy cảm hứng từ [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen (giấy phép MIT), là skill cho văn tiếng Anh, dựa trên trang [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) của Wikipedia. Phiên bản này được viết lại từ đầu cho tiếng Việt, với danh sách dấu hiệu, văn phong và quy trình riêng.

---

## English

**Vietnamese Humanizer** by Steve Nguyen is an agent skill that rewrites AI-sounding Vietnamese so it reads like a real person wrote it, without changing the meaning.

- Four modes: batches of short lines (greetings, email sign-offs, captions), paragraphs and posts, writing new lines in a chosen voice, and review-only.
- A one-round interview (up to 4 questions), voice matching from your own writing sample, and a reusable "style card".
- Built-in styles by age (young, 30-40, middle-aged, 60+), relationship (family, siblings, colleagues, boss, clients), region (North, Central, South) and channel (Facebook, Zalo, email, cards).
- Correct religious vocabulary that never mixes Catholic, Protestant and Buddhist terms.
- 34 Vietnamese-specific AI and translationese patterns, each with before/after examples.
- Keeps names, numbers, dates and quotes exactly, and never invents personal details.

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

Inspired by [blader/humanizer](https://github.com/blader/humanizer) (MIT). Licensed under MIT.
