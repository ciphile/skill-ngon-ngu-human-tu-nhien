# Nhật ký thay đổi

## 1.3.1 - 2026-12-23

Sửa theo lượt chấm mù 16 đề (người đọc chọn 7 có skill, 6 không skill, 3 ngang nhau):
- Không cắt ngắn tới mất chuyện. Thiếu chi tiết thì hỏi hoặc để chỗ trống, không thay bằng câu dí dỏm.
- Caption kiểu ngẫm phải còn một sợi nối thấy được với ảnh.
- Lời chúc người trên 60: viết theo đời sống người đã nghỉ làm.
- Thêm chữ quen của người Công giáo dịp Giáng Sinh.
- Sửa văn dịch cho hết, không để sót "thắc mắc".
- Công bố kết quả đo trong README và benchmark.

## 1.3.0 - 2026-12-23

- **Máy quét** `scripts/quet.py`: chấm giọng AI 0-100, chỉ từng chỗ kèm cách sửa; `--so` soát số, ngày, link, tên riêng, câu trích có bị đổi không. Chỉ cần Python 3.8, không gọi mạng.
- **Benchmark** cho máy quét trên 103 bài giữ kín, công bố cả tỷ lệ báo nhầm, chạy lại được. Thêm 16 đề để đo bài viết của skill (chưa có kết quả).
- README nêu rõ 100 dấu hiệu, 18 nhóm. Bảng so sánh gọn lại.
- Kiểm tra tự động soát thêm: máy quét tự kiểm, số dấu hiệu và phiên bản ghi trong README.

## 1.2.0 - 2026-12-23

Thêm:
- **Bài Facebook theo tuổi, nam nữ, ba miền** (`references/facebook-tuoi-gioi-vung.md`): 6 nhóm tuổi từ 19 tới trên 60, 12 người kể cùng một chuyện, bảng từ Nam, Bắc, Trung. Mặc định giọng Nam. Ghi rõ chỗ nào có số liệu, chỗ nào là quan sát.
- **Caption ảnh** (`references/caption-anh.md`): 8 cách vào, theo từng loại ảnh, có quy tắc tôn trọng người lạ và trẻ con trong ảnh.
- **Độ mộc** (`references/do-moc.md`): sai chính tả nhẹ, viết cụt, viết tuôn, mỗi nấc 5 mức, 5 bộ có sẵn.
- **Phỏng vấn hai lượt**: hỏi việc trước, chi tiết sau.
- Tranh luận: hỏi đang tranh luận với ai, kèm cách đáp cho đồng nghiệp, sếp, khách, bạn, người nhà, người lạ.
- README viết lại, có ảnh trước và sau, bảng tùy chỉnh, cách skill chạy.

Sửa:
- Dấu hiệu 80 từng coi "mặc dù… nhưng…", "tuy… nhưng…" là thừa. Đó là tiếng Việt chuẩn, nay giữ nguyên.
- Bảng so sánh từng ghi thiếu tính năng của viet-nhu-nguoi và vietnamese-humanizer.
- Link tải zip từng dẫn tới trang Releases trống, nay tải thẳng file.

## 1.1.0 - 2026-12-23

- Định vị lại: skill cho chuyện trò giữa người với người (lời chúc, tin nhắn, thư, bài Facebook, tranh luận), phân biệt với các skill biên tập văn công sở.
- Danh mục dấu hiệu từ 34 lên **100**. Giữ nguyên 34 dấu hiệu gốc (1-34). Thêm 66 dấu hiệu (35-100) sau khi đối chiếu với viet-nhu-nguoi, vietnamese-humanizer, viet-humanize (đều MIT), viết lại bằng lời và ví dụ riêng. Thêm `references/doi-chieu-nguon.md`.
- Loại việc mới **E. Thư và bài dài**: thư gửi người thân ở nước ngoài, thư tâm sự, email dài, bài Facebook dài (`references/thu-va-bai-dai.md`).
- Loại việc mới **F. Tranh luận**: tự bắt bẻ 7 chỗ, 10 lối ngụy biện kèm câu đáp, kháy nhẹ, bậc thang 5 nấc khi bị xúc phạm (`references/tranh-luan.md`).
- Mặc định giọng miền Nam cho thư gửi người thân lớn tuổi ở nước ngoài và tranh luận với đồng nghiệp 30-40.
- Thêm quy tắc giữ ý khi sửa (không bỏ chữ rào, không đổi quan hệ nhân quả, không mất điều kiện), sửa lỗi chính tả rõ ràng.
- Bài Facebook theo phong cách (`references/facebook-phong-cach.md`): tâm trạng, triết lý, ngẫm nghĩ pha đức tin, vui, thơ vui, giới thiệu sản phẩm tự nhiên có minh bạch; 10 khuôn bài người thật hay viết; nguyên tắc "cú hạ cánh đời thường".
- Thêm 3 ví dụ trọn: thư gửi chị ở Mỹ, tranh luận về AI có đoạn bị xúc phạm, bài Facebook triết lý.
- README viết lại: bảng so sánh với các skill tiếng Việt khác, 17 tình huống sử dụng.

## 1.0.0 - 2026-12-23

- Bản đầu tiên, tác giả Steve Nguyen.
- Bốn loại việc: lô câu ngắn, đoạn / bài, viết mới, chỉ soát.
- Phỏng vấn một lượt (tối đa 4 câu), học giọng từ văn mẫu, thẻ văn phong.
- 34 dấu hiệu giọng AI và văn dịch tiếng Việt, có ví dụ trước / sau.
- Văn phong theo tuổi, quan hệ, vùng miền (Bắc, Trung, Nam), kênh (Facebook, Zalo, email, thiệp).
- Từ vựng tôn giáo Công giáo, Tin Lành, Phật giáo, không trộn lẫn.
- Script cài một dòng lệnh cho Windows (PowerShell) và Mac / Linux.
