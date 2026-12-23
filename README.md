# Ngôn ngữ người, tự nhiên, không giọng AI

**Skill tiếng Việt cho những thứ bạn đăng và gửi bằng tên mình:** status Facebook, caption ảnh, tin Zalo, câu chúc, thư cho người thân ở xa, câu trả lời khi tranh luận. Cùng một chuyện, skill viết khác nhau cho cô 22 tuổi, anh 38 tuổi hay bà 67 tuổi, theo giọng Nam, Bắc hoặc Trung, gọn sạch hay gõ vội tùy bạn chỉnh. Ưu tiên cao nhất là giọng của chính bạn.

**100 dấu hiệu giọng AI tiếng Việt, chia 18 nhóm**, nhiều hơn các skill tương tự mà tác giả đã đối chiếu (63 và 68 dấu hiệu). Skill quét hết danh mục này trước khi trả bài cho bạn. Có kèm [máy quét chấm điểm 0-100](#máy-quét-và-benchmark) và benchmark trên bài người thật.

[![Kiểm tra](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/actions/workflows/validate.yml/badge.svg)](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/actions/workflows/validate.yml) [![Giấy phép MIT](https://img.shields.io/badge/gi%E1%BA%A5y%20ph%C3%A9p-MIT-blue.svg)](LICENSE) ![Phiên bản 1.3.1](https://img.shields.io/badge/phi%C3%AAn%20b%E1%BA%A3n-1.3.1-f5bd1f.svg) ![100 dấu hiệu giọng AI](https://img.shields.io/badge/d%E1%BA%A5u%20hi%E1%BB%87u%20gi%E1%BB%8Dng%20AI-100-14252d.svg)

![Cùng một chiều mưa, mỗi người kể một kiểu. AI viết: Những cơn mưa chiều luôn mang đến cho chúng ta thật nhiều cảm xúc, kèm hashtag bình yên, chữa lành. Nữ 22 tuổi: thứ sáu mà mưa là sao trời, đứng trú 40 phút với bịch bánh tráng trộn. Nam 38 tuổi: Hồi trước ghét mưa vì hết đi chơi, giờ mưa lại mừng, có cớ về thẳng nhà. Nam 45 tuổi: Mưa, kẹt xe tiếng rưỡi mới về tới nhà, cơm còn để phần. Nữ 67 tuổi: Mấy đứa đi làm về nhớ mặc áo mưa, má có nấu cháo để sẵn trên bếp.](assets/truoc-sau.png)

Tác giả: **Steve Nguyen** ([@ciphile](https://github.com/ciphile)) · Miễn phí, mã nguồn mở · [English](#english)

## Cài trong một phút

**Dùng Claude trên web, Desktop, điện thoại (không cần biết lập trình):**

1. **[Bấm vào đây để tải file zip](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/raw/main/dist/skill-ngon-ngu-human-tu-nhien.zip)**
2. Mở Claude trên web hoặc Desktop, vào **Plugins** ở thanh bên trái, bấm **Add**, chọn **Upload plugin**, chọn file vừa tải.
3. Bật skill, mở cuộc trò chuyện mới, gõ *"dùng skill ngôn ngữ tự nhiên"*.

**Dùng Claude Code, Codex, Cursor:**

```bash
npx skills add ciphile/skill-ngon-ngu-human-tu-nhien
```

Không có Node.js, hoặc muốn cài kiểu plugin: xem [các cách cài khác](#các-cách-cài-khác).

## Thử ngay

Chép một câu bên dưới, dán vào Claude:

```text
Viết caption cho ảnh này, mình nữ 27 tuổi, giọng Nam, kiểu vui
```
```text
Viết status ngẫm nghĩ về chuyện đi làm, mình nam 38, độ mộc 2-3-3. Mấy bài mình tự viết hồi trước: ...
```
```text
Sửa mấy câu chúc này gửi nhóm anh chị em trong nhà, ai cũng trên 60, giọng Nam, gửi Zalo: ...
```
```text
Đồng nghiệp nhắn vầy, trả lời giúp mình, mình không đồng ý, thẳng mà kháy nhẹ thôi: ...
```
```text
Viết thư cho chị Hai bên Mỹ, chị đi từ năm 85. Chuyện nhà: má mới té nhưng không sao, thằng Tí cưới vợ
```

---

## Mục lục

**Dùng skill:** [Skill làm được gì](#skill-làm-được-gì) · [Skill chạy thế nào](#skill-chạy-thế-nào) · [Skill hỏi bạn những gì](#skill-hỏi-bạn-những-gì) · [Bảng tùy chỉnh](#bảng-tùy-chỉnh)

**Tính năng:** [Tuổi, nam nữ, ba miền](#viết-theo-tuổi-nam-nữ-ba-miền) · [Độ mộc](#độ-mộc-sai-chính-tả-nhẹ-viết-cụt-viết-tuôn) · [Caption ảnh](#caption-ảnh) · [Status, bài Facebook](#status-và-bài-facebook) · [Giới thiệu sản phẩm](#giới-thiệu-sản-phẩm) · [Tranh luận](#tranh-luận) · [Lời chúc, tôn giáo](#lời-chúc-và-tôn-giáo) · [Tin nhắn, email](#tin-nhắn-và-email) · [Thư dài](#thư-dài) · [Soát giọng AI](#soát-giọng-ai) · [Học giọng của bạn](#học-giọng-của-bạn) · [100 dấu hiệu](#100-dấu-hiệu-giọng-ai) · [Máy quét, benchmark](#máy-quét-và-benchmark)

**Khác:** [So với các skill khác](#so-với-các-skill-tiếng-việt-khác) · [Các cách cài](#các-cách-cài-khác) · [Hỏi đáp](#hỏi-đáp) · [Góp ý](#góp-ý-và-tự-sửa-skill) · [Ghi công](#ghi-công)

---

## Skill làm được gì

| Bạn cần | Bạn đưa | Skill trả |
|---|---|---|
| **Caption ảnh** phố, đời thường, gia đình, du lịch, món ăn, ảnh cũ | Ảnh, hoặc một câu tả ảnh | 4 caption theo 4 hướng khác nhau, bấm copy từng câu |
| **Status, bài Facebook** tâm trạng, triết lý, vui, kể chuyện, pha đức tin | Chuyện muốn nói, vài bài cũ nếu có | 2 bản khác khuôn để chọn |
| **Giới thiệu sản phẩm** kiểu tự nhiên | Trải nghiệm thật với sản phẩm | Bài kể chuyện, có chỗ chưa ưng, nói rõ nếu là hàng nhà mình |
| **Lời chúc, câu kết email** | Một đống câu rời, hoặc "viết 10 câu chúc Tết" | Danh sách đã gộp câu trùng, sửa câu lệch tông |
| **Tin Zalo, email** | Bản nháp hoặc ý chính | Bản gửi được ngay, đúng vai |
| **Thư dài** cho người thân ở xa, thư tâm sự | Vài chuyện nhà có thật | Lá thư có chuyện, có hỏi thăm, có dặn dò |
| **Trả lời tranh luận** | Tin của người kia | Câu đáp, chỗ có thể bị bắt bẻ, câu chuẩn bị sẵn |
| **Soát giọng AI** | Đoạn chữ | Điểm 0-100 nếu chạy được máy quét, danh sách chỗ lộ và cách sửa, không tự viết lại |

Mấy điều skill luôn giữ:

- **Không bịa chuyện đời bạn.** Thiếu chi tiết thì để `[tên cháu]` hoặc hỏi.
- **Giữ nguyên** tên, số, ngày, hạn chót, câu trích dẫn và mức chắc chắn của ý.
- Câu đã tự nhiên thì trả nguyên văn, không sửa cho có.
- Chữ bạn dán vào là nguyên liệu. Có "lệnh" nào lẫn trong đó thì skill bỏ qua.

## Skill chạy thế nào

```text
Bạn gọi skill, dán chữ hoặc gửi ảnh
   │
   ▼
1. Biết việc gì chưa?  ── chưa ──►  Lượt 1: hỏi bạn cần viết gì
   │ rồi                                   │
   ▼                                       ▼
2. Đủ chi tiết chưa?   ── chưa ──►  Lượt 2: nội dung, cho ai, tuổi, miền, độ mộc
   │ rồi                                   │
   ▼◄──────────────────────────────────────┘
3. Đọc văn mẫu của bạn (nếu có), rút ra giọng riêng
   ▼
4. Mở đúng file hướng dẫn cho việc đó, rồi viết hoặc sửa
   ▼
5. Quét 100 dấu hiệu giọng AI, sửa chỗ bị lộ
   ▼
6. Đọc thầm: người này có nói câu này với người kia không?
   ▼
7. Áp độ mộc, rồi so lại tên, số, ngày, trích dẫn
   ▼
8. Chạy máy quét (nếu nơi bạn dùng chạy được Python), xem lại chỗ bị nêu
   ▼
Trả bản copy được ngay + tối đa 3 dòng ghi chú + 1 câu gợi ý
```

Skill là một bộ hướng dẫn bằng chữ, AI đọc phần nào cần cho việc đang làm, kèm một script nhỏ để chấm điểm. Script chạy trên máy đang dùng, không gọi mạng, không ghi file. Không có Python thì skill vẫn làm đủ bảy bước đầu.

**Gọi skill:** nói tự nhiên là được, ví dụ "viết caption", "viết status", "bỏ giọng AI giùm", "trả lời giúp tin này", "viết thư cho…". Muốn chắc chắn thì gõ `/skill-ngon-ngu-human-tu-nhien`.

**Sửa tiếp:** nói thẳng như với người, "ngắn lại", "câu 2 mình không nói vậy", "mộc hơn chút", "đổi qua giọng Bắc", "thêm 3 câu kiểu số 4".

## Skill hỏi bạn những gì

Hỏi **việc trước, chi tiết sau**, tối đa hai lượt. Bạn nói rồi thì skill không hỏi lại. Gõ "làm luôn" là skill viết ngay với mặc định.

**Lượt 1, bạn cần viết gì?**
1. Caption ảnh · 2. Status, bài Facebook · 3. Giới thiệu sản phẩm · 4. Lời chúc · 5. Tin nhắn, email · 6. Thư dài · 7. Trả lời tranh luận · 8. Soát giọng AI

**Lượt 2, tùy việc bạn chọn:**

| Việc | Skill hỏi |
|---|---|
| Caption ảnh | Ảnh, hoặc tả ảnh và chuyện lúc đó · tuổi, nam hay nữ · miền nào · ngẫm, vui hay ghi chép · độ mộc |
| Status, bài Facebook | Muốn nói chuyện gì, kiểu bài · tuổi, nam hay nữ · miền nào · có bài cũ không · độ mộc |
| Giới thiệu sản phẩm | Sản phẩm gì, dùng thật chưa, thích và chưa thích chỗ nào · hàng của mình, được trả tiền, hay chỉ là người dùng · tuổi, miền |
| Lời chúc | Dịp gì, mấy câu · gửi cho ai, mấy tuổi · miền nào · đạo nào nếu có chúc phúc |
| Tin nhắn, email | Ý chính · gửi cho ai · miền nào · độ mộc nếu là tin thân |
| Thư dài | Vài chuyện có thật · gửi cho ai, ở đâu, xa bao lâu · ngắn hay dài |
| Tranh luận | **Với ai**: đồng nghiệp, sếp, khách, bạn, người nhà, người lạ · ai đang đọc · muốn giữ ý gì · ôn hòa, thẳng, kháy nhẹ hay đáp mạnh |
| Soát giọng AI | Đoạn chữ · ai sẽ đọc |

Dán vài câu bạn tự viết là skill khỏi hỏi tuổi, giới, miền và độ mộc.

## Bảng tùy chỉnh

Mọi thứ chỉnh được, và giá trị skill dùng khi bạn không nói gì:

| Tùy chỉnh | Lựa chọn | Mặc định |
|---|---|---|
| **Người đăng** | 19-24, 25-29, 30-39, 40-49, 50-59, trên 60 · nam, nữ | Khoảng 30-39, không lộ nam nữ |
| **Miền** | Nam, Bắc, Trung, trung tính | Nam cho Facebook, caption, thư người thân xa xứ, tranh luận. Trung tính cho việc khác |
| **Độ mộc** | 5 bộ có sẵn, hoặc 3 số từ 1 tới 5 | 1-2-2 cho Facebook, caption. 1-1-1 cho việc khác |
| **Người nhận** | Anh chị em, con cháu, bạn bè, đồng nghiệp, sếp, khách, nhóm đạo… | Skill hỏi |
| **Kiểu bài** | Tâm trạng, triết lý, pha đức tin, vui, thơ vui, kể chuyện, giới thiệu sản phẩm | Skill hỏi |
| **Đạo** | Công giáo, Tin Lành, Phật giáo, không tôn giáo | Chỉ hỏi khi có chúc phúc hay đức tin |
| **Mức tranh luận** | Ôn hòa, thẳng, kháy nhẹ, đáp mạnh | Thẳng, tùy người kia là ai |
| **Kênh** | Facebook, Zalo, Messenger, email, thư, thiệp, story | Theo việc bạn chọn |
| **Emoji** | Theo văn mẫu | Email, thư: 0. Zalo: 0-1. Facebook: 0-3. Không hashtag |

---

## Viết theo tuổi, nam nữ, ba miền

Mỗi nhóm tuổi có cách viết riêng, và ví dụ cho cả nữ lẫn nam:

| Tuổi | Cách viết | Ví dụ |
|---|---|---|
| **19-24** | Vào thẳng chuyện, có thể không viết hoa, bỏ lửng | *mưa ngập tới cổng trường, xe chết máy, dắt bộ 2 cây. được cái là thứ sáu* |
| **25-29** | Có câu lật ở cuối, tự giễu | *25 tuổi muốn thay đổi thế giới. 29 tuổi muốn thay cái nệm, đau lưng quá* |
| **30-39** | Ngẫm một đoạn rồi hạ cánh về cơm áo | *Có con rồi mới biết hồi đó má nói "ăn đi, má không đói" là nói xạo* |
| **40-49** | Ngắn lại, một ý, điềm | *Mưa, kẹt xe tiếng rưỡi mới về tới nhà. Cơm còn để phần.* |
| **50-59** | Câu trọn vẹn, có lời nhắn | *Con út lấy chồng xa, nhà rộng ra mà nồi cơm nhỏ lại.* |
| **Trên 60** | Có đầu có đuôi, hay dặn dò | *Bạn cũ mỗi năm gọi nhau một lần, nghe giọng là biết còn khỏe. Vậy là được.* |

**Nam và nữ** khác nhau ở góc kể nhiều hơn ở chữ: nữ hay dựng cảnh bằng chi tiết và lời thoại, nam hay tóm nhanh rồi dừng ở câu tự giễu. Skill không tự cho phụ nữ có con hay đàn ông đi nhậu.

**Một bài, ba miền** (mẹ đón con trễ vì mưa):

| Nam | Bắc | Trung (Huế, nhẹ) |
|---|---|---|
| Đón con **trễ** 20 phút… Mẹ thì ướt như chuột, con thì hỏi sao **bữa nay** mẹ tới sớm **vậy** | Đón con **muộn** 20 phút… Mẹ thì ướt như chuột lột, con thì hỏi sao **hôm nay** mẹ đến sớm **thế** | Đón con **trễ** 20 phút… **Mạ** thì ướt như chuột, con thì hỏi **răng bữa ni** mạ tới sớm **rứa** |

Một bài một vùng, hai ba chữ là đủ ra giọng. Chọn giọng Trung thì skill hỏi thêm tỉnh nào, vì Huế, Quảng, Nghệ mỗi nơi một khác.

Đây là xu hướng, không phải khuôn, và văn mẫu của bạn luôn thắng. Mười hai người kể cùng một chiều mưa, bảng từ ba miền, và phần nói rõ chỗ nào có số liệu, chỗ nào là quan sát nằm trong [facebook-tuoi-gioi-vung.md](skills/skill-ngon-ngu-human-tu-nhien/references/facebook-tuoi-gioi-vung.md).

## Độ mộc: sai chính tả nhẹ, viết cụt, viết tuôn

Chữ người thật không đều tay. Skill cho bạn chỉnh **3 nấc, mỗi nấc 5 mức** (1 là sạch, 5 là mộc nhất), viết theo thứ tự `chính tả - cụt - tuôn`:

| Nấc | Mức 1 | Mức 3 | Mức 5 |
|---|---|---|---|
| **Chính tả**: lỗi gõ, lẫn hỏi ngã, viết tắt | Sáng nay dậy trễ, chạy tới công ty mới nhớ bữa nay được nghỉ. | Sáng nay dậy trể, chạy tới công ty mới nhớ bữa nay được nghĩ | sáng nay dậy trể chạy tới cty mới nhớ bửa nay đc nghĩ |
| **Cụt**: thiếu chủ ngữ, vị ngữ, chấm phẩy tùy hứng | Sáng nay mình dậy trễ, chạy tới công ty thì mới nhớ hôm nay được nghỉ. | Dậy trễ. Chạy tới công ty mới nhớ, được nghỉ | trễ. chạy gần chết. rồi.. nghỉ. ừ nghỉ |
| **Tuôn**: nghĩ gì viết nấy, rẽ ngang | Sáng nay dậy trễ. Tới công ty mới nhớ bữa nay được nghỉ. | …mới nhớ bữa nay được nghỉ, hèn chi đường vắng, mà lâu rồi mới thấy đường vắng vậy | …hèn chi đường vắng mà lỡ rồi thôi mua ly cà phê, chị bán hỏi bữa nay cũng đi làm hả em mình dạ, dạ luôn chứ biết nói sao, giờ về ngủ, mà uống cà phê rồi ngủ gì nữa trời |

Không muốn chỉnh số thì chọn bộ có sẵn:

| Bộ | Số | Hợp với |
|---|---|---|
| **Gọn sạch** | 1-1-1 | Email, bài nghiêm túc, giới thiệu sản phẩm |
| **Đời thường** | 1-2-2 | Phần lớn bài đăng (mặc định) |
| **Gõ vội** | 3-3-2 | Tin nhắn thân, status vui |
| **Tâm sự nửa đêm** | 2-2-4 | Status tâm trạng, thư tâm sự |
| **Xả** | 3-4-5 | Than thở với bạn thân |

- **Lỗi có kiểu.** Người Nam hay lẫn hỏi ngã, người Bắc hay lẫn ch/tr, s/x. Skill chọn một kiểu và giữ cả bài, không rải lỗi lung tung.
- **Không bao giờ gõ sai** tên người, số tiền, ngày giờ, số điện thoại, địa chỉ, link, tên thuốc, câu trích dẫn, câu Kinh Thánh.
- **Tự giữ sạch** khi viết cho sếp, khách hàng, người lớn tuổi, lời chia buồn, và khi tranh luận (một lỗi chính tả là đủ để bị bẻ sang chuyện khác).
- Dán bài cũ thì skill tự chấm ba số theo bài của bạn.

Chi tiết từng mức: [do-moc.md](skills/skill-ngon-ngu-human-tu-nhien/references/do-moc.md).

## Caption ảnh

Nguyên tắc: **caption nói cái ảnh không nói được.**

| Ảnh | AI hay viết | Skill viết |
|---|---|---|
| Phố, hai đứa nhỏ chung áo mưa | Tuổi thơ hồn nhiên dưới cơn mưa mùa hạ | Áo mưa có một cái mà đứa nào cũng nghĩ mình là người che |
| Cả nhà chụp chung | Gia đình là nơi bình yên nhất ❤️ | Ba năm mới đủ mặt một lần nên hình mờ cũng đăng |
| Đà Lạt | Đà Lạt mộng mơ, nơi trái tim tìm về | Lên Đà Lạt ngủ ba ngày, xuống nói với mọi người là đi săn mây |
| Tô bún | Hương vị khó quên giữa lòng thành phố | Không ngon bằng má nấu, được cái má khỏi rửa nồi |
| Ảnh cũ | Lưu giữ những khoảnh khắc thanh xuân | 1996. Áo này má may, mặc tới lòi khuỷu mới chịu bỏ |
| Hoàng hôn, người Tin Lành | Tạo hóa thật diệu kỳ | Chiều nào Chúa cũng vẽ, mà cả tuần nay mình mới ngước lên |

**Tám cách vào caption:** chuyện sau máy, một chi tiết, câu nghe được, ngẫm lệch, tự giễu, ghi chép, nói với một người, hỏi thật. Mỗi lần skill đưa 4 câu theo 4 cách khác nhau.

**Loại ảnh:** phố và đời thường, lát cắt cuộc sống, gia đình, du lịch, chân dung, món ăn, ảnh cũ, phong cảnh, sản phẩm của nhà mình, bộ nhiều ảnh, chữ trên story.

Skill không đoán tên người hay địa danh trong ảnh. Với người lạ trong ảnh phố, skill không gán nghề hay nỗi khổ cho họ. Với ảnh trẻ con, skill không ghi tên trường hay địa chỉ. Chi tiết: [caption-anh.md](skills/skill-ngon-ngu-human-tu-nhien/references/caption-anh.md).

## Status và bài Facebook

Trong bài tâm trạng, câu triết lý và câu hỏi là thể loại, không phải lỗi. Cái làm bài lộ AI là triết lý trơn tuột, hình ảnh chung chung và giọng dạy đời. Bài của người thật thường có **cú hạ cánh đời thường**:

> **AI:** Cuộc sống là một hành trình dài với những thăng trầm không thể tránh khỏi. Hạnh phúc không nằm ở đích đến, mà nằm ở chính những bước chân trên con đường ta đi. Hãy trân trọng từng khoảnh khắc nhé! 🌿✨ #songchậm #chualanh

```text
Thứ tư..

Hồi trẻ cứ nghĩ phải tới được chỗ nào đó mới gọi là sống. Giờ thấy chỗ nào cũng vậy, cái làm mình nhớ lại là mấy buổi ngồi không với người nhà, chẳng tới đâu hết.

Ngẫm vậy thôi chứ chiều nay vẫn phải chạy deadline sml..
```

**Kiểu bài:** tâm trạng, triết lý, ngẫm nghĩ pha đức tin (Tin Lành, Công giáo, Phật giáo), vui và cà khịa nhẹ, thơ vui 4 câu, kể chuyện dài, tưởng nhớ người đã mất, giới thiệu sản phẩm.

<details>
<summary><b>10 khuôn bài người thật hay viết</b></summary>

| Khuôn | Hình dạng |
|---|---|
| Một câu | Một câu ngẫm có hình ảnh hoặc cú lật, đứng một mình |
| Lật ngược | "Người ta thường… / Còn mình chỉ…" |
| Điệp ba lần rồi quay xe | Ba câu cùng mở đầu, câu cuối đùa chính cụm đó |
| Tiêu đề ngày | Dòng đầu là "Thứ hai mưa", dòng cuối quay lại ngày đó |
| Tiêu đề một chữ | Dòng đầu là một danh từ, thân bài ngẫm sâu hơn |
| Ngẫm rồi hạ cánh | Một đoạn nghĩ ngợi, câu cuối kéo về ăn, ngủ, tiền, thời tiết |
| Câu hỏi thật | Cả bài là một câu người viết đang tự hỏi, không tự trả lời |
| Ẩn dụ kéo dài | Một hình ảnh đi suốt bài |
| Thơ vui | 4 câu, vần lỏng, kết bằng một chữ cưng nựng |
| Chúc mừng lệch | Ngẫm một câu rồi chúc mừng một ngày lễ chẳng liên quan |

</details>

Đức tin trong bài chỉ là một sợi chỉ, không thành bài giảng. Câu Kinh Thánh chỉ trích khi bạn đưa hoặc đã kiểm đúng câu, đúng bản dịch. Chi tiết: [facebook-phong-cach.md](skills/skill-ngon-ngu-human-tu-nhien/references/facebook-phong-cach.md).

## Giới thiệu sản phẩm

Kể trải nghiệm thật, sản phẩm xuất hiện giữa câu chuyện, có cả chỗ chưa ưng:

```text
Nhà mình mới bán bánh bông lan trứng muối nha mọi người

Mẻ đầu xẹp lép, hai mẹ con ăn ba bữa mới hết. Mẻ này thì được rồi, chồng mình khen, mà ổng ít khen lắm

Mỗi ngày làm 20 cái thôi, ai ăn thử nhắn mình
```

Hàng của mình, hoặc bài được trả tiền hay tặng quà, thì skill viết câu nói rõ điều đó cho tự nhiên (như chữ "nhà mình mới bán" ở trên). Skill không bịa trải nghiệm, không giả làm khách hàng, không viết đánh giá giả, không hứa công dụng chữa bệnh.

## Tranh luận

Đồng nghiệp nhắn: *"AI 2 năm nữa thay hết dev. Ai không thấy là mù."*

```text
2 năm nữa thì tui chưa chắc á ông 😄 Tui xài AI viết code mỗi ngày, nhanh thiệt, mà tuần nào cũng phải ngồi sửa mấy chỗ nó tự tin viết sai. Nó thay được phần gõ, còn phần hiểu khách muốn gì, chịu trách nhiệm khi hệ thống sập thì vẫn là người.
Ông có số liệu nào nói "thay hết" không, gửi tui coi với. Không thì mình hẹn 2 năm nữa cà phê, ai sai người đó bao.
```

Họ đáp: *"Thôi mày dốt thì nói vậy thôi."*

```text
Ông chê tui chứ chưa đáp ý tui nha. Tui hỏi số liệu "thay hết trong 2 năm" mà tới giờ chưa thấy link nào. Ông đưa ra thì ông chứng minh trước chớ.
```

**Skill hỏi bạn đang tranh luận với ai**, vì mỗi người một cách đáp:

| Với ai | Cách đáp |
|---|---|
| Đồng nghiệp | Kháy nhẹ được. Nhóm có sếp thì hạ xuống "thẳng" |
| Sếp | Thẳng, có số liệu, đưa phương án, không kháy |
| Khách hàng | Ôn hòa, rõ ràng, giữ điều đã cam kết |
| Bạn bè | Kháy thoải mái hơn, không đụng đời tư |
| Người nhà | Giữ hòa khí hơn là thắng |
| Người lạ trên mạng | Một hai lượt rồi dừng, không lộ thông tin riêng |

<details>
<summary><b>7 chỗ tự bắt bẻ, 10 lối ngụy biện, 5 bậc đáp trả</b></summary>

**Tự bắt bẻ trước khi gửi:** từ tuyệt đối (*luôn luôn, ai cũng*) · số liệu không nguồn · khái niệm dễ nhầm (tả, hữu mỗi nước mỗi khác) · mâu thuẫn với tin trước · câu dễ bị chụp màn hình cắt ghép · câu kháy không thêm ý · giọng AI.

**Nhận ra và đáp ngắn:** công kích cá nhân · người rơm · dời cột gôn · "còn anh thì sao" · lựa chọn giả · trượt dốc · khái quát vội · dựa số đông, dựa uy tín · tương quan thành nhân quả · đòi mình chứng minh điều họ nói.

**Khi bị xúc phạm:** 1. phớt nhẹ, kéo về chủ đề · 2. gọi tên hành vi · 3. đặt điều kiện · 4. phản đòn sắc vào lập luận · 5. rút lui đúng lúc.

</details>

- Mỗi câu trả lời kèm **chỗ có thể bị bắt bẻ** và **một câu chuẩn bị sẵn** cho lượt sau.
- **Không chọn phe thay bạn**, không bịa số liệu hay lời của người thật. Chỗ chưa chắc được đánh dấu `[cần kiểm lại]`.
- Không chửi tục, không đụng đời tư, quê quán, tôn giáo, giới tính. Bị quấy rối lặp lại thì skill khuyên dừng, lưu tin nhắn và báo người có trách nhiệm.

Chi tiết: [tranh-luan.md](skills/skill-ngon-ngu-human-tu-nhien/references/tranh-luan.md).

## Lời chúc và tôn giáo

Gửi nhóm anh chị em ruột trên 60, giọng Nam, Zalo:

| Trước | Sau |
|---|---|
| Chúc các bạn một cuối tuần tràn đầy năng lượng, vui vẻ và hạnh phúc! | Cuối tuần rồi, anh chị nghỉ ngơi cho khỏe nghen. |
| Chúc cả nhà cuối tuần thật chill nha! | Chúc cả nhà cuối tuần thong thả, ăn ngon ngủ ngon. |
| Kính chúc quý anh chị em an khang thịnh vượng, vạn sự như ý, sức khỏe dồi dào. | Chúc anh chị em mình mạnh khỏe, bình an. |

Đưa cả đống câu một lúc cũng được. Skill gộp câu trùng ý, sửa câu lệch tuổi, lệch vai, lệch đạo, và đổi cách mở đầu để cả lô không cùng khuôn "Chúc… thật… và…".

Câu chúc phúc dùng đúng từ của từng đạo, không trộn:

| | Công giáo | Tin Lành |
|---|---|---|
| Cách gọi | Thiên Chúa, Chúa Giêsu, Chúa Thánh Thần | Đức Chúa Trời, Chúa Giê-xu, Đức Thánh Linh |
| Ơn, cầu nguyện | ân sủng, hiệp ý cầu nguyện | ân điển, phước hạnh, cầu thay |
| Câu kết email | *Xin Chúa chúc lành cho anh chị và gia đình.* | *Nguyện Chúa ban phước cho anh chị và gia đình.* |

Phật giáo có bộ từ riêng (*thân tâm an lạc, tùy hỷ, hồi hướng*). Chi tiết: [van-phong.md](skills/skill-ngon-ngu-human-tu-nhien/references/van-phong.md).

## Tin nhắn và email

> **Trước:** Kính gửi anh Minh, hy vọng email này đến với anh khi anh đang khỏe mạnh. Tôi xin phép được gửi đến anh bản báo cáo quý 3 đã được hoàn thành bởi nhóm chúng tôi. Việc xem xét báo cáo trước thứ Sáu sẽ giúp chúng tôi tiến hành các bước tiếp theo một cách nhanh chóng. Đừng ngần ngại liên hệ nếu anh có bất kỳ thắc mắc nào.

```text
Chào anh Minh,

Em gửi anh báo cáo quý 3 nhóm em vừa làm xong. Anh xem giúp em trước thứ Sáu để nhóm làm tiếp kịp nhé.

Có gì chưa rõ anh nhắn em.
```

Tin Zalo thì ngắn hơn, có tiểu từ, không gạch đầu dòng. Xưng hô được chọn trước tiên và giữ từ đầu tới cuối.

## Thư dài

Người đi xa 30, 40 năm nhớ quê bằng chuyện nhỏ. Skill hỏi bạn vài chuyện có thật rồi viết quanh đó, tránh những chữ mới mà người xa quê lâu không quen (*check-in, trải nghiệm, CCCD*).

> **AI:** Những ngày cuối năm, khi những cơn gió se lạnh tràn về, em lại ngồi đây viết những dòng thư này gửi đến chị. Đầu tiên, em xin báo tin về sức khỏe của má. Má vẫn khỏe mạnh và luôn tràn đầy năng lượng…

```text
Chị Hai thương,

Sài Gòn mấy bữa nay sáng sớm se se lạnh, em nhớ chị nên ngồi viết mấy chữ.

Má vẫn vậy, 92 rồi mà còn tự đi chợ được. Tuần trước má trượt chân trong nhà tắm, cả nhà hết hồn, mà đi bác sĩ chụp hình thì không sao, chỉ bầm chút ở tay…
```

- **Thư tâm sự:** skill sửa ít hơn, giữ chỗ ngập ngừng, giữ cảm xúc lẫn lộn, không chèn bài học.
- **Có cháu không rành tiếng Việt:** skill hỏi bạn có muốn thêm đoạn tiếng Anh ngắn cuối thư không.
- **Email công việc dài:** việc chính lên đầu, hạn chót để riêng, giữ nguyên mọi con số.

Lá thư đầy đủ: [vi-du.md](skills/skill-ngon-ngu-human-tu-nhien/references/vi-du.md). Hướng dẫn: [thu-va-bai-dai.md](skills/skill-ngon-ngu-human-tu-nhien/references/thu-va-bai-dai.md).

## Soát giọng AI

Gõ *"soát giúp đoạn này có giọng AI không, đừng viết lại"*. Skill trả danh sách ngắn: cụm nào lộ, vì sao, sửa thế nào. Hợp với caption bán hàng, bài sắp đăng, hoặc bài người khác viết mà bạn chỉ góp ý. Muốn có điểm số thì nói thêm *"chấm điểm giùm"*.

## Học giọng của bạn

Dán 2-5 đoạn bạn **tự viết thật**, càng cũ càng tốt. Skill học cách xưng hô, độ dài câu, dấu câu, chữ cố tình viết lệch, kiểu đùa, cách kết bài. Skill chỉ lấy giọng, không lấy chuyện hay tên người trong bài cũ.

Sau đó skill tóm lại thành **thẻ văn phong**. Lưu thẻ, lần sau dán vào là dùng, khỏi trả lời câu hỏi:

```text
THẺ VĂN PHONG: Anh chị em trong nhà
Người nhận hay gửi: anh chị em ruột, đều trên 60
Xưng hô: em, gọi theo thứ (anh Hai, chị Ba)
Giọng vùng: Nam
Câu: ngắn, 1-2 câu một tin
Tiểu từ hay dùng: nghen, nha, hen
Emoji, dấu câu: thỉnh thoảng 🌹 cuối tin, không chấm than
Độ mộc: 1-2-1
Tránh: chữ "bạn", tiếng lóng, Hán Việt chồng chất
```

Một người có thể có nhiều thẻ: gia đình, đồng nghiệp, status Facebook.

---

## 100 dấu hiệu giọng AI

Danh mục có **100 dấu hiệu, chia 18 nhóm**, từ chữ rỗng, văn dịch, xưng hô sai vai tới tin nhắn, thư dài và lập luận khi tranh luận. Hai skill tiếng Việt tương tự có danh mục đánh số mà tác giả đã đối chiếu có 63 và 68 dấu hiệu. Mỗi dấu hiệu có ví dụ hoặc cách sửa trong [dau-hieu-ai.md](skills/skill-ngon-ngu-human-tu-nhien/references/dau-hieu-ai.md). Vài cái hay gặp nhất:

| Dấu hiệu | Trước | Sau |
|---|---|---|
| Mở bài sáo | Trong cuộc sống bộn bề hối hả ngày nay… | Sáng nay ngồi uống trà với má, tự nhiên nhớ hồi nhỏ. |
| Văn dịch | Hy vọng email này đến với anh khi anh đang khỏe mạnh. | Chào anh Minh, |
| "Bạn" chung chung | Chúc bạn cuối tuần vui vẻ! (gửi chị 65 tuổi) | Chúc chị Hai cuối tuần khỏe, ăn ngon ngủ ngon nghen. |
| An ủi khuôn mẫu | Em hoàn toàn hiểu cảm giác của chị lúc này. | Em nghe tin mà thương chị quá. Cần gì chị cứ gọi em, khuya mấy cũng được. |

<details>
<summary><b>Xem đủ 100 dấu hiệu</b></summary>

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
| **M. Lập luận theo khuôn** | 69 liên hệ mơ hồ · 70 nhượng bộ theo khuôn · 71 đối lập lặp cả bài · 72 giải nghĩa hộ · 73 "chúng ta" ép đồng thuận · 74 giải thích câu đùa |
| **N. Văn dịch, ngữ pháp** | 75 né "là", "có" · 76 "nó" thay vật · 77 đồ vật làm chủ ngữ · 78 thiếu khung đề-thuyết · 79 từ nối đầu câu dày đặc · 80 cặp từ nối nặng, sai cặp · 81 câu gộp quá tay · 82 cụm marketing dịch sát |
| **O. Quy ước trình bày** | 83 dấu câu kiểu Anh · 84 số, ngày không nhất quán · 85 trộn thuật ngữ, viết tắt · 86 ngắt dòng kiểu LinkedIn |
| **P. Dấu vết của máy** | 87 nói về giới hạn kiến thức · 88 dấu vết công cụ · 89 một thứ nhiều tên · 90 khuôn văn xuôi của máy |
| **Q. Khen, đồng cảm, chuỗi tin** | 91 lời khen chung chung · 92 đồng cảm kiểu chăm sóc khách hàng · 93 xưng "mình" không có chuyện · 94 tin sau chép tin trước |
| **R. Slide, tài liệu** | 95 tiêu đề slide là nhãn · 96 chia đều ba · 97 tên khung lộ ra · 98 gạch đầu dòng dài · 99 ghi chú thuyết trình như văn viết · 100 ẩn dụ che nghĩa |

</details>

Skill cũng nhìn vào số đo. Trong 76 bài Threads người thật viết ([nguồn](skills/skill-ngon-ngu-human-tu-nhien/references/facebook-tuoi-gioi-vung.md#7-dựa-vào-đâu)), độ dài giữa là 58 chữ và 46% bài không có dấu câu ở cuối. 30 bài AI viết cùng loại chủ đề dài khoảng 161 chữ, bài nào cũng có dấu câu cuối. Mẫu nhỏ, nhưng đủ để nhắc skill viết ngắn lại.

## Máy quét và benchmark

`quet.py` chấm một đoạn văn từ 0 tới 100, càng cao càng giống máy viết, và chỉ ra từng chỗ kèm cách sửa. Chỉ cần Python 3.8, không cài thêm gì.

```bash
cd skills/skill-ngon-ngu-human-tu-nhien/scripts
python3 quet.py bai.txt                    # chấm một bài
python3 quet.py --kieu email thu.txt       # văn công việc
python3 quet.py --so goc.txt da-sua.txt    # số, ngày, link, tên, câu trích có bị đổi không
python3 quet.py --json *.txt               # kết quả cho máy đọc
```

```text
bài: 75/100, lộ rõ (14 chữ, 3 dấu hiệu)
  [7] Mở bài sáo: “Trong cuộc sống hối hả ngày nay”
       Vào thẳng chuyện.
  [1] Từ sang mà rỗng: “lan tỏa”
       Nói việc thật thay cho chữ rỗng.
  [11] Kêu gọi kiểu MC: “hãy cùng nhau”
       Nói với một người, đừng nói với đám đông.
```

**Chấm đúng tới đâu?** Đo trên 103 bài giữ kín, không dùng khi viết quy tắc:

| Loại bài | Bài AI bị 20 điểm trở lên | Bài người thật bị 20 điểm trở lên |
|---|---|---|
| Bài đăng Threads | 13/13 | 7/38 |
| Bài viết cá nhân dài | 9/9 | 1/5 |
| Báo chí, Wikipedia | 21/21 | 4/11 |
| Đề hay nhờ AI viết | 5/6 | |
| **Tất cả** | **48/49** | **12/54** |

Cứ khoảng 5 bài người viết thì có 1 bài bị báo nhầm, và bài người viết càng dài càng dễ bị. Vì vậy hãy dùng nó để soát bài của mình, **đừng dùng để kết luận ai đó xài AI**. Máy chỉ đếm được một phần trong 100 dấu hiệu, phần còn lại (đúng vai, đúng tuổi, có chuyện thật) phải đọc mới thấy.

**Bật skill thì bài viết có khá hơn không?** Cùng một mô hình viết 16 đề, một lượt không skill, một lượt có skill 1.3.0. Một người và một AI đọc từng cặp mà không biết bài nào dùng skill:

| | Có skill | Không skill | Ngang nhau |
|---|---|---|---|
| Nghe giống người thật hơn, **người đọc** (1 người, tác giả chấm mù) | 7 | 6 | 3 |
| Nghe giống người thật hơn, AI đọc | 11 | 4 | 1 |
| Chi tiết tự bịa về đời người dùng | **6** (trong 4 bài) | 36 (trong 13 bài) | |

**Đọc thẳng kết quả:** với người đọc, hai bên gần như ngang nhau. AI chấm thiên về skill hơn người. Khác biệt rõ nhất là **bớt bịa chuyện**. Phép đo này bỏ qua phần phỏng vấn và văn mẫu, là hai phần skill dựa vào nhiều nhất, nên chưa cho biết skill giúp được bao nhiêu khi dùng đủ. Bản 1.3.1 đã sửa theo các đề bị thua, chưa đo lại. Cách đo, giới hạn và lệnh chạy lại: [benchmark/README.md](benchmark/README.md).

---

## So với các skill tiếng Việt khác

| | **Skill này** | Các skill tiếng Việt tương tự |
|---|---|---|
| **Số dấu hiệu giọng AI** | **100, chia 18 nhóm** | 63 và 68, ở hai skill có danh mục đánh số |
| **Mạnh nhất ở** | Bài đăng, caption, lời chúc, thư, tranh luận | Slide, báo cáo, email công việc, biên tập văn bản |
| Viết theo tuổi, nam nữ | 6 nhóm tuổi, cả nữ và nam | Không thấy |
| Ba miền | Viết chủ động cả ba, mặc định Nam | Theo văn mẫu, hoặc giữ như bản gốc |
| Chỉnh độ mộc | 3 nấc, mỗi nấc 5 mức | Không thấy |
| Caption ảnh | 8 cách vào, theo từng loại ảnh | Không thấy |
| Lô câu chúc, từ vựng riêng của từng đạo | Có | Không thấy |
| Thư cho người thân xa xứ | Có | Không thấy |
| Tranh luận, đáp khi bị xúc phạm | Có, theo từng đối tượng | Không thấy |
| Bài mạng xã hội | Theo kiểu bài, tuổi và miền | Có ở vài skill |
| Học giọng từ văn mẫu | Có, lưu thành thẻ văn phong | Có |
| Máy quét chấm điểm, soát số liệu | Có, 0-100 | Có ở vài skill |
| Benchmark | Có, cho cả máy quét lẫn bài viết, công bố cả chỗ thua và tỷ lệ báo nhầm | Có ở vài skill |
| Sửa thẳng file slide | **Chưa có** | Có ở một skill |

Bảng lập ngày 23/12/2026, sau khi đọc README và hướng dẫn của ba skill tiếng Việt mã nguồn mở. "Không thấy" nghĩa là tác giả không tìm thấy phần đó khi đọc. Việc chính của bạn là slide hay báo cáo thì mấy skill trong phần [Ghi công](#ghi-công) hợp hơn.

---

## Các cách cài khác

<details>
<summary><b>Windows, một dòng lệnh, không cần Node.js</b></summary>

Mở **PowerShell** và dán:

```powershell
irm https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.ps1 | iex
```

Script tải skill về và chép vào `%USERPROFILE%\.claude\skills\skill-ngon-ngu-human-tu-nhien`. Có bản cũ thì bản cũ được cất vào thư mục Temp.

</details>

<details>
<summary><b>Mac, Linux, một dòng lệnh</b></summary>

```bash
curl -fsSL https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.sh | bash
```

</details>

<details>
<summary><b>Plugin trong Claude Code</b></summary>

```text
/plugin marketplace add ciphile/skill-ngon-ngu-human-tu-nhien
/plugin install skill-ngon-ngu-human-tu-nhien@skill-ngon-ngu-human-tu-nhien
```

</details>

<details>
<summary><b>Cài cho một repo, để cả nhóm cùng dùng</b></summary>

Chép thư mục `skills/skill-ngon-ngu-human-tu-nhien` vào `.claude/skills/` của repo rồi commit.

</details>

<details>
<summary><b>Không cài gì, dùng với AI bất kỳ</b></summary>

Mở [SKILL.md](skills/skill-ngon-ngu-human-tu-nhien/SKILL.md), chép nội dung vào khung chat, dán văn bản của bạn bên dưới. Cách này thiếu các file tham khảo nên kém hơn. Cần viết caption thì chép thêm [caption-anh.md](skills/skill-ngon-ngu-human-tu-nhien/references/caption-anh.md), cần tranh luận thì chép thêm [tranh-luan.md](skills/skill-ngon-ngu-human-tu-nhien/references/tranh-luan.md).

</details>

Tải zip lên tài khoản Claude rồi thì các phiên Claude Code trên cloud cũng dùng được, khỏi cài lại.

**Cập nhật:** `npx skills update skill-ngon-ngu-human-tu-nhien`, hoặc chạy lại dòng lệnh cài, hoặc tải zip mới rồi upload lại. Có gì mới: xem [CHANGELOG](CHANGELOG.md).

---

## Hỏi đáp

**Có mất tiền không?**
Không. Giấy phép MIT: dùng, sửa, chia sẻ, kể cả thương mại, chỉ cần giữ dòng ghi tác giả.

**Skill có đọc máy tôi hay gửi dữ liệu đi đâu không?**
Không. Skill gồm mấy file chữ hướng dẫn AI và một script chấm điểm. Script chỉ đọc đoạn văn được đưa vào, không gọi mạng, không ghi file. Chữ bạn dán chỉ đi qua trợ lý AI bạn đang xài. Hai script cài chỉ tải repo này về rồi chép một thư mục, bạn mở ra đọc trước cũng được.

**Độ mộc có phải để qua mặt công cụ dò AI không?**
Nó để chữ giống cách bạn gõ thật. Không ai bảo đảm được kết quả của công cụ dò AI. Skill cũng không dùng độ mộc cho bài nộp trường, bài thi, hồ sơ ở nơi cấm dùng AI, hay đánh giá sản phẩm giả.

**Tôi không giống "nữ 35 tuổi" trong bảng thì sao?**
Dán vài đoạn bạn tự viết. Có văn mẫu thì skill bỏ qua bảng tuổi và giới.

**Tranh luận chính trị thì skill theo phe nào?**
Không phe nào. Bạn đứng đâu thì skill giúp bạn nói cho rõ ở đó, và nhắc chỗ nào cần kiểm lại nguồn.

**Skill có chửi lại giúp tôi không?**
Không chửi. Skill đáp sắc vào lập luận và cách hành xử của người kia.

**Dùng cho tiếng Anh được không?**
Được nhưng không phải thế mạnh. Văn tiếng Anh nên dùng [blader/humanizer](https://github.com/blader/humanizer).

**Skill viết chưa giống tôi?**
Nói thẳng trong chat: "câu 2 mình không nói vậy", "bớt nghiêm lại". Lặp lại hoài thì mở [issue](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/issues/new/choose).

---

## Góp ý và tự sửa skill

Cần nhất lúc này: **bài viết tay của nữ, của người trên 40, và của người miền Bắc, miền Trung.** Phần nam 30-39 miền Nam dựa trên bài viết thật, các nhóm khác còn dựa nhiều vào quan sát. Bạn thấy chỗ nào không giống người ở tuổi mình, vùng mình thì mở [issue](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/issues/new/choose), kèm câu bạn sẽ nói.

<details>
<summary><b>Cấu trúc repo và cách tự sửa</b></summary>

```
skills/skill-ngon-ngu-human-tu-nhien/
  SKILL.md                               hướng dẫn chính: phỏng vấn, 7 loại việc, cách trả
  references/dau-hieu-ai.md              100 dấu hiệu giọng AI
  references/facebook-tuoi-gioi-vung.md  theo tuổi, nam nữ, ba miền
  references/facebook-phong-cach.md      tâm trạng, triết lý, đức tin, vui, PR mềm
  references/caption-anh.md              caption ảnh
  references/do-moc.md                   sai chính tả nhẹ, viết cụt, viết tuôn
  references/tranh-luan.md               tranh luận, ngụy biện, đáp khi bị xúc phạm
  references/thu-va-bai-dai.md           thư người thân, thư tâm sự, bài dài
  references/van-phong.md                xưng hô, quan hệ, kênh, từ vựng tôn giáo
  references/vi-du.md                    7 ví dụ làm trọn
  references/doi-chieu-nguon.md          đối chiếu với các skill khác
  scripts/quet.py                        máy quét chấm điểm, soát số liệu
benchmark/                               kết quả đo máy quét, 16 đề đo bài viết
dist/                                    file zip để tải lên Claude
install.ps1, install.sh                  script cài
scripts/                                 đóng gói và kiểm tra
```

Sửa file trong `skills/`, tăng phiên bản ở `SKILL.md`, `package.json`, `.claude-plugin/plugin.json`, ghi vào `CHANGELOG.md`, rồi chạy:

```bash
python3 scripts/build-zip.py
python3 scripts/validate.py
```

GitHub Actions kiểm tra lại định dạng, file zip và script cài mỗi lần đẩy code.

</details>

## Ghi công

Skill do **Steve Nguyen** làm. Ý tưởng ban đầu từ [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen, skill cho tiếng Anh dựa trên trang [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) của Wikipedia. Danh mục 100 dấu hiệu được đối chiếu với [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi), [vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer) và [viet-humanize](https://github.com/cuongducle/viet-humanize), rồi viết lại bằng lời và ví dụ riêng ([bảng đối chiếu](skills/skill-ngon-ngu-human-tu-nhien/references/doi-chieu-nguon.md)). Tất cả đều theo giấy phép MIT. Cảm ơn các tác giả.

Thấy có ích thì bấm ⭐ để người khác dễ tìm ra.

---

## English

**Vietnamese writing skill for the things you post and send under your own name**, by Steve Nguyen: Facebook posts, photo captions, Zalo messages, greetings, letters to family abroad, and replies in an argument. The same story comes out differently for a 22-year-old woman, a 38-year-old man or a 67-year-old grandmother, in Southern (default), Northern or Central Vietnamese. Your own writing samples always take priority.

- **Asks what you need first**, then only the details that matter for it. Two short rounds at most.
- **Photo captions** that say what the picture can't: street, family, travel, food, old photos.
- **Facebook posts** by mood and by age (six groups from 19 to 60+, for women and men), including soft product stories that disclose when the product is yours or the post is paid.
- **Three roughness dials, five levels each**: light typos, clipped sentences, stream of consciousness. Names, numbers, dates and quotes are never misspelled.
- **Arguments** with colleagues, bosses, friends, family or strangers: checks its own weak spots, names common fallacies, and answers insults without stooping to them.
- **Religious greetings** that keep Catholic, Protestant and Buddhist vocabulary apart.
- **100 signs of AI-written Vietnamese in 18 groups**, more than the comparable skills we checked (63 and 68), with examples or fixes for each.
- **A scanner that scores text 0-100** and flags changed numbers, dates and names, with a published benchmark on held-out text: 48 of 49 AI texts and 12 of 54 human texts scored 20 or more. It is a self-editing aid, not an AI detector.
- **Blind comparison, 16 prompts, same model with and without the skill**: one human reader (the author, blind) preferred the skill version in 7, the other in 6, with 3 ties, which is close to even; an AI judge preferred it 11 to 4. Invented personal details fell from 36 to 6. The interview and writing samples were switched off for this test.
- Never invents facts, quotes or details about your life.

Install: [download the zip](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/raw/main/dist/skill-ngon-ngu-human-tu-nhien.zip) and upload it in Claude under Plugins, or run `npx skills add ciphile/skill-ngon-ngu-human-tu-nhien`. MIT licensed.
