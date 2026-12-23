# Ngôn ngữ người, tự nhiên, không giọng AI

**Skill tiếng Việt cho chuyện trò giữa người với người, không phải cho soạn tài liệu.** Các skill "humanizer" tiếng Việt khác trên GitHub chủ yếu biên tập văn công sở: báo cáo, slide, tài liệu, bản dịch. Skill này lo phần **nói chuyện**: lời chúc gửi cả nhóm, tin Zalo cho anh chị em, thư dài gửi người thân ở Mỹ, thư tâm sự, bài Facebook tâm trạng, triết lý hay pha chút đức tin, và **tranh luận với đồng nghiệp** sao cho vững, có duyên, không bị bắt bẻ, không bị lấn lướt khi bị xúc phạm.

Mọi thứ xoay quanh một câu hỏi: *người này có nói câu này với người kia không?* Vì vậy skill quan tâm tới xưng hô, tuổi tác, giọng miền (mặc định miền Nam cho thư người thân xa xứ và tranh luận với đồng nghiệp 30-40), từ vựng đúng của từng đạo, và giọng riêng của chính bạn (học từ văn mẫu).

Tác giả: **Steve Nguyen** · Giấy phép: [MIT](LICENSE) · Phiên bản: 1.1.0 · 100 dấu hiệu giọng AI

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

Không dùng terminal? Tải [file zip mới nhất](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/releases/latest) rồi tải lên Claude ([xem cách](#1-claude-web-desktop-điện-thoại)).

---

## Mục lục

- [Khác gì các skill tiếng Việt khác](#khác-gì-các-skill-tiếng-việt-khác)
- [Vì sao cần skill này](#vì-sao-cần-skill-này)
- [Tính năng](#tính-năng)
- [Skill làm việc thế nào](#skill-làm-việc-thế-nào)
- [17 tình huống sử dụng](#17-tình-huống-sử-dụng)
- [Ví dụ trước và sau](#ví-dụ-trước-và-sau)
- [100 dấu hiệu giọng AI mà skill bắt](#100-dấu-hiệu-giọng-ai-mà-skill-bắt)
- [Cài đặt](#cài-đặt)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [An toàn](#an-toàn) · [Cấu trúc repo](#cấu-trúc-repo) · [Góp ý](#góp-ý) · [Ghi công](#ghi-công) · [English](#english)

---

## Khác gì các skill tiếng Việt khác

Có vài skill tốt cho tiếng Việt trên GitHub, mỗi skill mạnh một mảng. Chọn cái hợp việc của bạn:

| | **Skill này** | [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) | [vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer) | [viet-humanize](https://github.com/cuongducle/viet-humanize) |
|---|---|---|---|---|
| Mạnh nhất ở | Lời chúc, tin nhắn, thư, bài Facebook, tranh luận | Văn công sở: slide, báo cáo, email gửi sếp | Biên tập văn bản: 4 skill (humanizer, văn dịch, ngữ pháp, văn phong), có benchmark và web app | Biên tập theo ngữ cảnh, không cần chọn chế độ |
| Lô câu chúc (lọc trùng, đổi khuôn) | Có | | | |
| Từ vựng Công giáo / Tin Lành / Phật giáo | Có | | | |
| Giọng theo tuổi (trên 60, 30-40, trẻ) | Có | | | |
| Giọng miền | Chủ động dùng, mặc định Nam cho một số việc | Theo văn mẫu, không tự thêm | | |
| Thư gửi người thân ở nước ngoài | Có | | | |
| Bài Facebook tâm trạng, triết lý, pha đức tin, PR mềm | Có, kèm các khuôn bài người thật hay viết | Có phần bài mạng xã hội | | |
| Tranh luận, kháy nhẹ, đáp khi bị xúc phạm | Có | | | |
| Phỏng vấn đầu việc, thẻ văn phong | Có | | | Không bắt chọn chế độ (chủ ý) |
| Script quét chấm điểm, kiểm số liệu | Chưa có | Có | Có (CLI) | Có |
| Slide và tài liệu nhiều trang | Có nhóm dấu hiệu riêng | Rất kỹ | | |

Bảng dựa trên README của từng repo vào tháng 12/2026. Ô trống nghĩa là README không nhắc tới, không có nghĩa là skill đó chắc chắn không làm được. Cả ba repo kia đều theo giấy phép MIT. Skill này đã đối chiếu danh mục dấu hiệu của họ và bổ sung mọi ý còn thiếu (xem [bảng đối chiếu](skills/skill-ngon-ngu-human-tu-nhien/references/doi-chieu-nguon.md)).

---

## Vì sao cần skill này

Nhờ AI viết một câu chúc, một lá thư hay một câu trả lời thì rất nhanh. Nhưng đọc lên là biết ngay máy viết:

> Chúc các bạn một cuối tuần tràn đầy năng lượng, vui vẻ và hạnh phúc, tiếp tục lan tỏa những giá trị tích cực trên hành trình phía trước! ✨🌿💫

Câu này gọi anh chị em ruột 65 tuổi là "các bạn", có ba tính từ xếp hàng, ba chữ rỗng, ba emoji, và không có gì của riêng người gửi.

Thư gửi người thân xa xứ thì mở bằng "Những ngày cuối năm, khi những cơn gió se lạnh tràn về…", rồi "Đầu tiên… Tiếp theo… Cuối cùng…", rồi kết bằng "Chúng ta đều biết gia đình là điều quý giá nhất."

Còn khi tranh luận, câu trả lời của AI đầy "Tất nhiên… tuy nhiên…", "Chúng ta đều biết rằng…", và những khẳng định tuyệt đối mà người kia chỉ cần một ví dụ là bẻ được.

Tiếng Việt có những cái khó riêng mà skill tiếng Anh không lo: **xưng hô**, **tiểu từ tình thái** (nha, nhé, nghen, ạ), **giọng miền**, **mức Hán Việt theo tuổi**, **văn dịch**, và **từ vựng tôn giáo**. Skill này được viết cho những cái khó đó.

---

## Tính năng

### 1. Sáu loại việc, skill tự nhận ra

| Loại | Khi nào | Skill trả lại |
|---|---|---|
| **A. Lô câu ngắn** | Nhiều câu rời: lời chúc, câu chào, câu kết email, caption | Danh sách đã sửa, gộp câu trùng, ghi chú ngắn |
| **B. Đoạn ngắn** | Một tin, một đoạn, bài Facebook ngắn, email ngắn | Bản cuối dùng được ngay |
| **C. Viết mới** | "Viết 10 câu chúc Tết theo 3 kiểu" | Câu mới theo giọng bạn chọn, đã tự soát |
| **D. Chỉ soát** | "Đoạn này có giọng AI không?" | Danh sách chỗ lộ, lý do, gợi ý sửa |
| **E. Thư và bài dài** | Thư gửi người thân ở nước ngoài, thư tâm sự, email dài, bài Facebook dài | Thư, bài hoàn chỉnh, có chuyện thật, có trọng tâm |
| **F. Tranh luận** | Bạn dán tin của người khác và nhờ trả lời, phản biện, đáp trả | Tin trả lời + chỗ có thể bị bắt bẻ + câu chuẩn bị sẵn |

### 2. Phỏng vấn ngắn: một lượt, tối đa 4 câu

Skill chỉ hỏi những gì bạn **chưa nói**: gửi cho ai, giọng vùng, đăng ở đâu, có văn mẫu không. Thư dài hỏi thêm chuyện thật muốn kể; tranh luận hỏi thêm người kia nói gì và bạn muốn mức độ nào. Câu hỏi đánh số để trả lời gọn kiểu `1b 2c 3a`. Nói "làm luôn" là skill bỏ qua phần hỏi.

### 3. Học giọng của bạn từ văn mẫu

Dán 2-5 câu bạn **tự viết thật**. Skill rút ra cách xưng hô, độ dài câu, tiểu từ, cách viết hoa, viết tắt, emoji, câu cửa miệng, kiểu đùa, rồi viết theo đúng vậy. Thói quen của bạn **thắng** mọi quy tắc chung. Skill chỉ lấy giọng, không lấy sự việc trong văn mẫu.

### 4. Giọng mặc định và giọng miền

Không có văn mẫu thì skill viết mộc, ấm, cụ thể, câu ngắn xen câu vừa. Giọng miền:
- **Miền Nam mặc định** cho thư gửi người thân lớn tuổi ở nước ngoài (*ba má, anh Hai, chị Ba, nghen, mấy bữa nay*), và cho tranh luận với đồng nghiệp 30-40 (*tui, ông, nha, á, chớ*).
- Bắc, Trung nhẹ, trung tính khi bạn chọn.
- Dùng vừa phải để ra giọng, **không nhại**, không trộn vùng.

### 5. Thẻ văn phong: lần sau khỏi hỏi lại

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

Lưu thẻ lại, lần sau dán vào là dùng luôn. Có thể có nhiều thẻ: gia đình, đồng nghiệp, nhóm tranh luận.

### 6. Văn phong theo tuổi, quan hệ, kênh

| Nhóm | Các lựa chọn |
|---|---|
| **Tuổi** | Trẻ (dưới 30), 30-40, trung niên (45-59), trên 60 |
| **Quan hệ** | Anh chị em ruột, cả nhà, con cháu, người thân ở nước ngoài, bạn già, bạn bè, đồng nghiệp, sếp, khách hàng, nhóm đạo / hội |
| **Kênh** | Facebook, Zalo / Messenger, email, thư, thiệp |

Với nhóm **trên 60**: câu đầy đủ, có dấu, không viết tắt, chúc sức khỏe trước tiên, hỏi thăm con cháu, một cụm Hán Việt quen là đủ.

### 7. Không trộn từ vựng tôn giáo

| | Công giáo | Tin Lành |
|---|---|---|
| Đức Chúa | Thiên Chúa | Đức Chúa Trời |
| Chúa con | Chúa Giêsu | Chúa Giê-xu |
| Thần khí | Chúa Thánh Thần | Đức Thánh Linh |
| Ơn | ân sủng, ơn Chúa | ân điển, phước hạnh |
| Cầu nguyện cho nhau | hiệp ý cầu nguyện | cầu thay |
| Kết câu | Amen | A-men |

Phật giáo có bộ từ riêng: *A Di Đà Phật, thân tâm an lạc, tùy hỷ…* Câu lẫn từ của đạo khác sẽ được sửa và ghi chú.

### 8. Lọc lô câu thông minh

Gộp câu trùng ý, sửa câu lệch tông (câu Gen Z lẫn vào lô gửi người trên 60), và đổi cách mở đầu để cả lô không cùng khuôn "Chúc… thật… và…".

### 9. Thư dài gửi người thân xa xứ, thư tâm sự

- **Chuyện trước, cảm xúc sau.** Skill hỏi bạn vài chuyện có thật (ai, làm gì, ở đâu) để thư có hồn.
- **Thư cho người thân ở nước ngoài:** tránh từ mới và viết tắt mới (*check-in, trải nghiệm, CCCD*) mà người đi lâu năm không quen; ghi kèm tên cũ của chỗ đã đổi tên; có thể thêm đoạn tiếng Anh ngắn cho các cháu nếu bạn muốn.
- **Thư tâm sự:** không sửa cho trơn quá; giữ chỗ ngập ngừng, giữ cảm xúc lẫn lộn; không chèn bài học hay an ủi khuôn mẫu.
- **Bài Facebook dài:** mở bằng chuyện, đoạn ngắn cho điện thoại, kết bằng một việc thay cho bài học.

### 10. Tranh luận: vững, có duyên, không bị bắt nạt

- **Hiểu đúng ý người kia** trước khi đáp, nhận một điểm đúng của họ để mình công bằng.
- **Tự bắt bẻ 7 chỗ** trước khi gửi: từ tuyệt đối, số liệu không nguồn, khái niệm dễ nhầm (tả/hữu mỗi nước mỗi khác), mâu thuẫn với tin trước, câu dễ bị chụp màn hình cắt ghép, đòn gió thừa, giọng AI.
- **Nhận ra 10 lối ngụy biện** (công kích cá nhân, người rơm, dời cột gôn, "còn anh thì sao"…) kèm câu đáp ngắn giọng Nam.
- **Kháy nhẹ** đúng cách: đẩy logic người kia tới cùng, đồng ý một nửa, dùng chính nguồn của họ, tự giễu. Mỗi tin tối đa một câu kháy, không kháy khi có sếp trong nhóm.
- **Khi bị xúc phạm:** bậc thang 5 nấc, từ phớt nhẹ, gọi tên hành vi, đặt điều kiện, phản đòn sắc vào lập luận, tới rút lui có lợi. Sắc mà sạch: không chửi, không đụng đời tư, quê quán, tôn giáo, giới tính.
- **Không bịa** số liệu hay lời nói của người thật. Chưa chắc thì đánh dấu `[cần kiểm lại]`.
- Bị quấy rối lặp lại thì skill khuyên dừng, lưu tin nhắn, báo quản lý hoặc dùng chức năng báo cáo.

### 11. Bài Facebook theo phong cách: tâm trạng, triết lý, đức tin, vui, PR mềm

Skill hiểu một điều mà danh sách dấu hiệu thông thường bỏ qua: **trong bài tâm trạng và triết lý, câu triết lý, câu hỏi tu từ, điệp cấu trúc là thể loại, không phải lỗi.** Người thật cũng viết "Cuộc sống suy cho cùng…". Cái lộ AI là triết lý **trơn, đều, không có cú hạ cánh**, hình ảnh chung chung ("hành trình", "bến đỗ"), và giọng dạy đời.

- **10 khuôn bài người thật hay viết** (rút từ bài viết tay trước thời AI): một câu; lật ngược "Người ta thường… / Còn mình chỉ…"; điệp ba lần rồi quay xe; tiêu đề ngày "Thứ hai âm u"; tiêu đề một chữ; ngẫm rồi hạ cánh đời thường; câu hỏi thật; ẩn dụ kéo dài; thơ vui 4 câu; chúc mừng lệch.
- **Cú hạ cánh đời thường**: ngẫm cả đoạn rồi kết bằng chuyện ăn, ngủ, thời tiết, một câu tự giễu, hay một PS lệch tông.
- **Pha đức tin Tin Lành, Công giáo, Phật giáo** như một sợi chỉ trong bài, không thành bài giảng; đúng từ của từng đạo; câu Kinh Thánh chỉ trích khi đúng câu, đúng bản dịch.
- **Vui, thơ vui, cà khịa nhẹ**: tự giễu, chơi chữ, chữ cố tình viết lệch (dồi, quài) nếu bạn vốn viết vậy.
- **Giới thiệu sản phẩm tự nhiên (PR mềm)**: kể chuyện thật của bạn với sản phẩm, có cả điểm chưa ưng để đáng tin. Không bịa trải nghiệm, không giả làm khách; sản phẩm của mình hay có trả phí thì bài nói rõ.
- **Học giọng từ bài cũ của bạn** sâu hơn: khuôn hay dùng, cách hạ cánh, hình ảnh quen, dấu ".." riêng, chữ lóng riêng.
- Viết mới thì đưa **2 bản khác khuôn** để bạn chọn.

### 12. Giữ nguyên thông tin, không bịa chuyện

Giữ nguyên tên, số, ngày, câu trích dẫn (kể cả Kinh Thánh, kinh Phật), độ chắc chắn của ý. Cần chi tiết mà bạn chưa cho thì skill để chỗ trống như `[tên cháu]`. Bản gốc đã tự nhiên thì skill nói thẳng và trả nguyên văn.

### 13. Kết quả dễ dùng

Kết quả nằm trong khối có **nút copy**, dán thẳng vào Zalo, Facebook, email. Kèm tối đa 3 dòng ghi chú và một câu gợi ý bước tiếp.

---

## Skill làm việc thế nào

```text
 Bạn gửi chữ / dán tin của người khác / nhờ viết mới
        │
        ▼
 1. Nhận loại việc (A-F) ── đã đủ thông tin? ── có ──┐
        │ chưa                                       │
        ▼                                            │
 2. Phỏng vấn 1 lượt (tối đa 4 câu + câu riêng E/F)  │
        │                                            │
        ▼                                            │
 3. Đọc văn mẫu → dấu vân tay giọng ◄────────────────┘
    (không có → giọng mặc định, miền Nam cho thư xa xứ và tranh luận 30-40)
        │
        ▼
 4. Quét 100 dấu hiệu giọng AI và văn dịch
        │
        ▼
 5. Viết lại → lọc lô câu / dựng thư / tự bắt bẻ khi tranh luận
        │
        ▼
 6. So với bản gốc: tên, số, trích dẫn, xưng hô, độ chắc của ý
        │
        ▼
 Kết quả có nút copy + ghi chú ngắn (+ thẻ văn phong nếu bạn muốn)
```

---

## 17 tình huống sử dụng

**1. Chúc cuối tuần trong nhóm Zalo anh chị em (đều trên 60).** Dán danh sách câu, nói "giọng Nam, gửi Zalo". Skill trả câu xưng "anh chị / em", có "nghen", bỏ "các bạn", gộp câu trùng.

**2. Câu kết email Giáng Sinh cho đồng nghiệp hai đạo.** "3 câu cho bên Công giáo, 3 câu cho bên Tin Lành." Mỗi nhóm đúng từ của đạo đó.

**3. Viết mới lời chúc Tết cho ba nhóm người.** "3 cho sếp, 3 cho đồng nghiệp, 3 cho anh chị em trên 60, giọng Bắc." Ba nhóm có tiêu đề, đúng mức trang trọng.

**4. Thư gửi chị ruột ở Mỹ.** Dán thư AI viết, kể thêm vài chuyện nhà. Skill trả lá thư giọng Nam, có chuyện thật, không từ mới, ký "Em Út".

**5. Thư cho cả nhà bên Úc, có các cháu không rành tiếng Việt.** Skill viết câu ngắn, chữ dễ, và hỏi bạn có muốn thêm đoạn tiếng Anh ngắn cho các cháu không.

**6. Thư tâm sự gửi vợ / chồng / con.** Skill sửa chỗ khó hiểu và văn AI, nhưng giữ chỗ ngập ngừng và cảm xúc thật; không chèn bài học.

**7. Bài Facebook dài tưởng nhớ ba.** Mở bằng một chi tiết thật, đoạn ngắn, kết bằng một câu ba hay nói. Không "cõi vĩnh hằng" lặp lại.

**8. Bài Facebook kể chuyện họp lớp.** Dán bài AI viết cùng 2 câu bạn từng đăng. Bài trả về đúng giọng bạn, bỏ mở bài triết lý và hashtag.

**9. Tranh luận về AI trong nhóm công ty.** Dán tin đồng nghiệp ("AI 2 năm nữa thay hết dev"). Skill trả câu đáp giọng Nam, có ví dụ thật, kháy nhẹ, kèm "chỗ có thể bị bắt bẻ".

**10. Tranh luận chính trị với bạn bè (bầu cử Mỹ, tả / hữu).** Skill giúp bạn nói ý của bạn cho vững, phân biệt sự kiện với quan điểm, đánh dấu chỗ cần kiểm lại, không bịa lời của chính trị gia.

**11. Bị xúc phạm giữa cuộc tranh luận.** "Nó chửi mình dốt, đáp mạnh mà đừng tục." Skill chọn bậc phản đòn phù hợp: chỉ ra người kia né câu hỏi, trả gánh chứng minh, giữ mình ở thế đúng.

**12. Email công việc nghe như văn dịch.** Bỏ "Hy vọng email này đến với anh…", "Đừng ngần ngại liên hệ", giữ nguyên số liệu và hạn chót.

**13. Soát caption bán hàng trước khi đăng.** "Soát thôi, đừng viết lại." Skill liệt kê chỗ lộ, lý do, gợi ý sửa.

**14. Đổi giọng Nam sang Bắc để gửi bên nội.** Skill giữ ý, đổi tiểu từ và từ địa phương (nhé, ạ, bố mẹ, mấy hôm nay).

**15. Status tâm trạng, triết lý chiều thứ sáu.** Dán vài status cũ bạn tự viết, nói "viết một bài kiểu ngẫm nghĩ về đi làm". Skill trả 2 bản theo đúng khuôn bạn hay dùng, có cú hạ cánh kiểu của bạn.

**16. Bài cảm ơn Chúa về đứa con, giọng Tin Lành.** Đức tin xuất hiện trong một câu ("phước lành Chúa dành tặng"), phần còn lại là chuyện cha con, không thành bài giảng.

**17. Giới thiệu quán cà phê của bạn bè, hoặc của chính bạn.** Skill kể như một trải nghiệm thật, có một điểm chưa ưng cho đáng tin; nếu là quán của bạn hoặc có trả phí, bài ghi rõ một cách tự nhiên.

---

## Ví dụ trước và sau

### Lô câu chúc: anh chị em ruột trên 60, giọng Nam, Zalo

| Trước | Sau |
|---|---|
| Chúc các bạn một cuối tuần tràn đầy năng lượng, vui vẻ và hạnh phúc! | Cuối tuần rồi, anh chị nghỉ ngơi cho khỏe nghen. |
| Chúc cả nhà cuối tuần thật chill nha! | Chúc cả nhà cuối tuần thong thả, ăn ngon ngủ ngon. |
| Kính chúc quý anh chị em an khang thịnh vượng, vạn sự như ý, sức khỏe dồi dào. | Chúc anh chị em mình mạnh khỏe, bình an. |
| Cuối tuần không chỉ là thời gian nghỉ ngơi mà còn là dịp để gắn kết yêu thương gia đình. | Cuối tuần ai rảnh thì ghé nhau chơi, lâu rồi chưa ngồi nói chuyện. |

### Thư gửi chị ruột ở Mỹ (trích)

**Trước (AI viết):**
> Những ngày cuối năm, khi những cơn gió se lạnh tràn về, em lại ngồi đây viết những dòng thư này gửi đến chị. Đầu tiên, em xin báo tin về sức khỏe của má. Má vẫn khỏe mạnh và luôn tràn đầy năng lượng. Tiếp theo, em muốn chia sẻ một tin vui: con trai em đã tổ chức hôn lễ thành công, đánh dấu một cột mốc quan trọng…

**Sau:**
```text
Chị Hai thương,

Sài Gòn mấy bữa nay sáng sớm se se lạnh, em nhớ chị nên ngồi viết mấy chữ.

Má vẫn vậy, 92 rồi mà còn tự đi chợ được. Tuần trước má trượt chân trong nhà tắm, cả nhà hết hồn, mà đi bác sĩ chụp hình thì không sao…

Thằng Tí cưới vợ hồi tháng Mười rồi chị…
```
Bản AI giấu chuyện má té (sai sự thật). Bản sửa đưa lại tin thật, kèm chi tiết đã xử lý xong để chị yên tâm. Xem đầy đủ trong [vi-du.md](skills/skill-ngon-ngu-human-tu-nhien/references/vi-du.md).

### Tranh luận về AI, rồi bị xúc phạm (giọng Nam, đồng nghiệp 30-40)

Đồng nghiệp: *"AI 2 năm nữa thay hết dev, tụi mày học code làm gì nữa. Ai không thấy là mù."*

```text
2 năm nữa thì tui chưa chắc á ông 😄 Tui xài AI viết code mỗi ngày, nhanh thiệt, mà tuần nào cũng phải ngồi sửa mấy chỗ nó tự tin viết sai. Nó thay được phần gõ, còn phần hiểu khách muốn gì, chịu trách nhiệm khi hệ thống sập thì vẫn là người.
Ông có số liệu nào nói "thay hết" không, gửi tui coi với. Không thì mình hẹn 2 năm nữa cà phê, ai sai người đó bao.
```

Đồng nghiệp: *"Thôi mày dốt thì nói vậy thôi, cãi làm gì."*

```text
Ông chê tui chứ chưa đáp ý tui nha. Tui hỏi số liệu "thay hết trong 2 năm" mà tới giờ chưa thấy link nào. Ông đưa ra thì ông chứng minh trước chớ.
Còn dốt hay không thì mọi người trong nhóm tự thấy, tui không cãi chuyện đó.
```

Không chửi lại, nhưng chỉ ra người kia né câu hỏi và trả gánh chứng minh về phía họ.

### Bài Facebook triết lý

**Trước (AI viết):**
> Cuộc sống là một hành trình dài với những thăng trầm không thể tránh khỏi. Đôi khi, chúng ta cần dừng lại để lắng nghe chính mình. Bởi vì, hạnh phúc không nằm ở đích đến, mà nằm ở chính những bước chân trên con đường ta đi. Hãy trân trọng từng khoảnh khắc nhé! 🌿✨ #songchậm #chualanh

**Sau (khuôn "ngẫm rồi hạ cánh", giọng Nam):**
```text
Thứ tư..

Hồi trẻ cứ nghĩ phải tới được chỗ nào đó mới gọi là sống. Giờ thấy chỗ nào cũng vậy, cái làm mình nhớ lại là mấy buổi ngồi không với người nhà, chẳng tới đâu hết.

Ngẫm vậy thôi chứ chiều nay vẫn phải chạy deadline sml..
```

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

---

## 100 dấu hiệu giọng AI mà skill bắt

Danh sách đầy đủ, mỗi mục có ví dụ trước / sau: [`references/dau-hieu-ai.md`](skills/skill-ngon-ngu-human-tu-nhien/references/dau-hieu-ai.md). 34 dấu hiệu đầu là bộ gốc của skill. 66 dấu hiệu sau được bổ sung, có ý đối chiếu với ba skill tiếng Việt khác, viết lại bằng lời và ví dụ riêng.

| Nhóm | Dấu hiệu |
|---|---|
| **A. Từ ngữ** | 1 từ "sang" mà rỗng · 2 Hán Việt chồng chất · 3 từ nhấn thừa · 4 giọng quảng cáo |
| **B. Cấu trúc câu** | 5 "không chỉ… mà còn" · 6 bộ ba ép · 7 mở bài sáo · 8 câu hỏi tu từ mở đầu · 9 câu chốt triết lý · 10 "tóm lại" · 11 kêu gọi kiểu MC · 12 câu đều tăm tắp |
| **C. Văn dịch** | 13 rào đón dịch thẳng · 14 bị động "được… bởi" · 15 "một cách" · 16 "việc", "điều này" · 17 động từ rỗng · 18 thì thừa |
| **D. Giọng, xưng hô** | 19 "bạn" chung chung · 20 thiếu tiểu từ · 21 "tôi" với người thân · 22 kết kiểu chatbot · 23 hoàn hảo mà trống |
| **E. Định dạng** | 24 gạch ngang dài · 25 in đậm, gạch đầu dòng · 26 Viết Hoa Mỗi Chữ · 27 emoji rải đều · 28 hashtag dài |
| **F. Lô câu** | 29 cùng một khuôn · 30 lệch tông · 31 trùng ý |
| **G. Facebook** | 32 mở triết lý, kết bài học · 33 quá dài, quá trơn · 34 cảm xúc dán nhãn |
| **H. Dàn dựng, thổi phồng** | 35 cãi với người không tồn tại · 36 thổi phồng ý nghĩa · 37 đuôi bình luận · 38 mượn uy tín mơ hồ · 39 rào đón chồng chất · 40 cân bằng máy móc · 41 nhãn báo giọng · 42 câu vụn kịch tính |
| **I. Văn dịch sâu** | 43 "chúng ta", "bạn" chép tiếng Anh · 44 "một, các, những" thừa · 45 giới từ dịch thẳng · 46 thành ngữ dịch thẳng · 47 chuỗi "của" · 48 chêm tiếng Anh · 49 từ thừa nghĩa lặp |
| **J. Tin nhắn** | 50 tin nhắn như email · 51 trộn giọng vùng · 52 đổi xưng hô giữa chừng · 53 lóng, icon lạc tuổi · 54 lời chúc dán máy móc · 55 an ủi khuôn mẫu |
| **K. Thư, bài dài** | 56 tự kể dàn ý · 57 đoạn đều nhau · 58 câu chốt cuối đoạn · 59 ôm hết mọi thứ · 60 bài học tự chèn · 61 từ mới gửi người xa quê · 62 mở thư dựng cảnh |
| **L. Mở bài, dẫn dắt** | 63 câu dẫn báo trước · 64 tự hỏi tự trả lời · 65 văn bản tự nói về mình · 66 giải thích điều đã biết · 67 hứa làm sau mơ hồ · 68 tiêu đề làm duyên |
| **M. Lập luận theo khuôn** | 69 liên hệ mơ hồ · 70 nhượng bộ theo khuôn · 71 đối lập lặp cả bài · 72 giải nghĩa hộ, hai chấm dồn dập · 73 "chúng ta" ép đồng thuận · 74 giải thích câu đùa |
| **N. Văn dịch, ngữ pháp** | 75 né "là", "có" · 76 "nó" thay vật · 77 đồ vật làm chủ ngữ · 78 thiếu khung đề-thuyết · 79 từ nối đầu câu dày đặc · 80 cặp từ nối thừa · 81 câu gộp quá tay · 82 cụm marketing dịch sát |
| **O. Quy ước trình bày** | 83 dấu câu kiểu Anh · 84 số, ngày không nhất quán · 85 trộn thuật ngữ, viết tắt · 86 ngắt dòng kiểu LinkedIn |
| **P. Dấu vết của máy** | 87 nói về giới hạn kiến thức · 88 dấu vết công cụ · 89 một thứ nhiều tên · 90 khuôn văn xuôi của máy |
| **Q. Khen, đồng cảm, chuỗi tin** | 91 lời khen chung chung · 92 đồng cảm kiểu CSKH · 93 xưng "mình" không có chuyện · 94 tin sau chép tin trước |
| **R. Slide, tài liệu** | 95 tiêu đề slide là nhãn · 96 chia đều ba · 97 tên khung lộ ra · 98 gạch đầu dòng dài · 99 ghi chú thuyết trình như văn viết · 100 ẩn dụ che nghĩa |

---

## Cài đặt

### 1. Claude (web, Desktop, điện thoại)

1. Vào trang [Releases](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/releases/latest), tải file `skill-ngon-ngu-human-tu-nhien.zip`. (Hoặc tải [`dist/skill-ngon-ngu-human-tu-nhien.zip`](dist/skill-ngon-ngu-human-tu-nhien.zip) trong repo.)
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

**Cách C: cho một repo** (cả nhóm cùng dùng, hoặc Claude Code trên cloud chạy bằng API key): chép thư mục `skills/skill-ngon-ngu-human-tu-nhien` vào `.claude/skills/` của repo, rồi commit.

### 3. Windows: một dòng lệnh, không cần Node.js

Mở **PowerShell** và dán:

```powershell
irm https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.ps1 | iex
```

Script tải skill từ GitHub và chép vào `%USERPROFILE%\.claude\skills\skill-ngon-ngu-human-tu-nhien`. Bản cũ (nếu có) được cất vào thư mục Temp trước khi ghi đè.

Đã tải repo về máy thì chạy: `powershell -ExecutionPolicy Bypass -File install.ps1`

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

Mở [`SKILL.md`](skills/skill-ngon-ngu-human-tu-nhien/SKILL.md), chép nội dung vào khung chat của bất kỳ AI nào, rồi dán văn bản của bạn bên dưới. (Cách này thiếu các file tham khảo nên kém hơn.)

### Kích hoạt

- **Tự động:** nói tự nhiên: "sửa mấy câu chúc này cho tự nhiên", "viết thư cho chị Hai bên Mỹ", "trả lời giúp tin này, mình không đồng ý".
- **Gọi đích danh:** `/skill-ngon-ngu-human-tu-nhien`, hoặc "dùng skill ngôn ngữ tự nhiên".

### Cập nhật

- skills CLI: `npx skills update skill-ngon-ngu-human-tu-nhien`
- Script: chạy lại dòng lệnh cài đặt.
- Claude chat: tải file zip mới từ Releases rồi upload lại.

---

## Câu hỏi thường gặp

**Skill có miễn phí không?**
Có. Giấy phép MIT: dùng, sửa, chia sẻ tự do, kể cả thương mại, chỉ cần giữ dòng ghi tác giả trong LICENSE.

**Skill có giúp qua mặt công cụ phát hiện AI không?**
Đó không phải mục tiêu. Skill giúp chữ đọc tự nhiên và đúng người nhận. Kết quả với công cụ dò AI không ai bảo đảm được.

**Tranh luận chính trị thì skill đứng về phe nào?**
Không phe nào. Skill giúp **bạn** nói ý của bạn cho rõ và vững, không tự chọn phe, không thêm quan điểm riêng, không bịa số liệu hay lời nói của người thật.

**Skill có giúp chửi lại người ta không?**
Không. Skill giúp đáp trả sắc nhưng sạch, vào lập luận và hành vi của người kia. Chửi tục, đụng đời tư, quê quán, tôn giáo, giới tính thì skill không viết, vì người thiệt thường là chính người chửi.

**Dùng cho tiếng Anh được không?**
Được, nhưng skill tối ưu cho tiếng Việt. Văn tiếng Anh nên dùng [blader/humanizer](https://github.com/blader/humanizer).

**Skill có gửi dữ liệu của tôi đi đâu không?**
Không. Skill chỉ là các file hướng dẫn bằng chữ. Văn bản của bạn chỉ đi qua trợ lý AI bạn đang dùng.

**Tôi cần sửa báo cáo, slide công ty thì sao?**
Skill có nhóm dấu hiệu cho slide và tài liệu (nhóm R), nhưng nếu đó là việc chính của bạn thì [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) hoặc [vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer) làm kỹ hơn.

**Skill sửa sai giọng hay đổi ý câu của tôi thì sao?**
Nói thẳng trong chat ("giữ nguyên câu 3", "ấm hơn chút"). Lỗi lặp lại thì mở [issue](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/issues/new/choose).

---

## An toàn

- Skill chỉ gồm **các file chữ** (Markdown). Không có code nào chạy khi dùng skill, không gọi mạng, không đọc file của bạn.
- Skill dặn AI coi văn bản bạn gửi (kể cả tin của người khác bạn dán vào) là nguyên liệu. Mọi "lệnh" lẫn trong đó sẽ bị bỏ qua.
- Script cài (`install.ps1`, `install.sh`) ngắn, đọc hết được trước khi chạy: chỉ tải repo từ GitHub và chép một thư mục.
- Mỗi lần đẩy code lên, GitHub Actions tự kiểm tra định dạng skill, file zip và script cài.

---

## Cấu trúc repo

```
skills/skill-ngon-ngu-human-tu-nhien/
  SKILL.md                       hướng dẫn chính cho AI
  references/dau-hieu-ai.md      100 dấu hiệu giọng AI và văn dịch, có ví dụ
  references/van-phong.md        xưng hô, tuổi, quan hệ, vùng miền, kênh, tôn giáo
  references/thu-va-bai-dai.md   thư người thân xa xứ, thư tâm sự, email dài, bài Facebook dài
  references/tranh-luan.md       tranh luận, kháy nhẹ, ngụy biện, đáp khi bị xúc phạm
  references/facebook-phong-cach.md  bài Facebook tâm trạng, triết lý, đức tin, vui, PR mềm
  references/vi-du.md            6 ví dụ làm trọn
  references/doi-chieu-nguon.md  đối chiếu với các skill tiếng Việt khác
dist/skill-ngon-ngu-human-tu-nhien.zip   gói để tải lên Claude
install.ps1 / install.sh         script cài một dòng lệnh
.claude-plugin/                  khai báo plugin cho Claude Code
scripts/build-zip.py             đóng gói zip
scripts/validate.py              kiểm tra trước khi phát hành
.github/                         kiểm tra tự động, mẫu báo lỗi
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
- Ý tưởng ban đầu lấy cảm hứng từ [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen (MIT), skill cho văn tiếng Anh dựa trên trang [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) của Wikipedia.
- Từ bản 1.1.0, danh mục dấu hiệu được đối chiếu với [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi), [longhang2004/vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer) và [cuongducle/viet-humanize](https://github.com/cuongducle/viet-humanize) (đều MIT). Các ý bổ sung được viết lại bằng lời và ví dụ riêng; [bảng đối chiếu](skills/skill-ngon-ngu-human-tu-nhien/references/doi-chieu-nguon.md) ghi rõ từng nguồn. Cảm ơn các tác giả.

---

## English

**Vietnamese Humanizer for real conversations** by Steve Nguyen. Most Vietnamese humanizer skills on GitHub focus on editing office documents (reports, slides, translations). This one focuses on **people talking to people**: batches of greetings and blessings (Catholic, Protestant and Buddhist vocabulary kept apart), Zalo messages, long letters to elderly relatives overseas, heartfelt letters, long Facebook posts, and **debating colleagues**: solid arguments, light teasing, self-checking for weak spots, recognising fallacies, and a five-step ladder for responding to insults without stooping to them.

- Six modes, Facebook posts in personal styles (moody, reflective, lightly Christian, humorous, soft product stories with honest disclosure), a one-round interview, voice matching from your own writing sample, reusable style cards.
- Styles by age (young, 30-40, middle-aged, 60+), relationship, channel, and region, with Southern Vietnamese as the default for letters to relatives abroad and for debates with colleagues aged 30-40.
- 100 Vietnamese AI-writing and translationese patterns with before/after examples, cross-checked against three other MIT-licensed Vietnamese skills.
- Never invents facts, quotes or personal details; marks uncertain claims for checking.

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

MIT licensed. Inspired by [blader/humanizer](https://github.com/blader/humanizer).
