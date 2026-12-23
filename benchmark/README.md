# Benchmark

Có hai phần: đo **máy quét** (đã có kết quả) và đo **bài viết của skill** (đã có lượt chấm mù đầu tiên, một người và một AI).

## 1. Máy quét phân biệt được tới đâu

Đo ngày 23/12/2026 trên bài có sẵn trong hai repo mở [viet-humanize](https://github.com/cuongducle/viet-humanize) và [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi). Bài được chia đôi: một nửa để viết quy tắc, một nửa giữ kín và chỉ dùng để chấm. Số dưới đây là của **nửa giữ kín**.

| Loại bài | Bài AI từ 20 điểm trở lên | Bài người từ 20 điểm trở lên | Điểm giữa (AI / người) | AUC |
|---|---|---|---|---|
| Bài Threads | 13/13 | 7/38 | 43 / 0 | 0.98 |
| Bài viết cá nhân dài | 9/9 | 1/5 | 42 / 15 | 0.82 |
| Báo chí, Wikipedia | 21/21 | 4/11 | 27 / 16 | 0.82 |
| Đề hay nhờ AI viết | 5/6 | | 56 | |
| **Tất cả** | **48/49** | **12/54** | **38 / 0** | **0.91** |

AUC là xác suất một bài AI lấy ngẫu nhiên bị điểm cao hơn một bài người lấy ngẫu nhiên: 0.5 là đoán mò, 1.0 là luôn đúng.

**Đọc số này cho đúng:**

- **Độ dài có giúp máy quét.** Bài AI trong dữ liệu dài hơn bài người. Chỉ so với bài cá nhân của người từ 80 chữ trở lên thì AUC còn 0.91, và 7/17 bài người bị báo nhầm.
- **Phần lớn điểm đến từ nhịp câu**, không phải từ danh sách chữ. Chỉ dùng mẫu chữ thì bắt được 32/49 bài AI, và cũng dính 14/54 bài người.
- **Mẫu nhỏ**, và bài AI chỉ do vài mô hình viết ở chế độ mặc định. Mô hình khác, đề khác thì số sẽ khác.
- **Đây không phải máy phát hiện AI.** Đừng dùng điểm này để kết luận ai đó có xài AI hay không: cứ khoảng 5 bài người viết thì có 1 bài bị quá 20 điểm.

Chạy lại:

```bash
git clone https://github.com/cuongducle/viet-humanize
git clone https://github.com/anhnx000/viet-nhu-nguoi
python3 benchmark/do-may-quet.py viet-humanize viet-nhu-nguoi
```

Bài viết trong hai corpus là của người khác nên không chép vào repo này.

## 2. Skill viết có khá hơn không

[de-bai.json](de-bai.json) có 16 đề: caption, status, giới thiệu sản phẩm, lời chúc theo đạo, email, chia buồn, thư đi xa, tranh luận, sửa văn dịch. Mỗi đề ghi sẵn chi tiết phải giữ (tên, số, ngày) và chữ không được có (ví dụ từ của đạo khác, từ của miền khác).

Cách đo: đưa cùng một đề cho cùng một mô hình, một lượt tắt skill, một lượt bật skill, lưu mỗi câu trả lời thành `<id>.txt`, rồi:

```bash
python3 benchmark/cham.py khong-skill/ co-skill/
```

### Lượt đo 23/12/2026, skill 1.3.0

Hai trợ lý AI cùng mô hình viết đủ 16 đề, một bên đọc skill, một bên không, không thấy bài của nhau. Các cặp được xáo trộn (skill đứng ở vị trí A đúng 8 lần). Trợ lý thứ ba đọc và chọn, không được cho biết có skill. Sau đó một người đọc chấm mù cùng các cặp đó (nam, 41 tuổi, chính là tác giả skill).

| | Có skill | Không skill | Ngang nhau |
|---|---|---|---|
| Nghe giống người thật hơn, **người đọc** | 7 | 6 | 3 |
| Nghe giống người thật hơn, AI đọc | 11 | 4 | 1 |
| Sẽ chọn để dùng, AI đọc | 12 | 4 | 0 |
| Chi tiết tự bịa về đời người dùng | 6, trong 4 bài | 36, trong 13 bài | |
| Đạt yêu cầu bắt buộc (tên, số, từ của đạo) | 16/16 | 16/16 | |
| Điểm máy quét trung bình | 0 | 6 | |
| Tổng số chữ | 1.041 | 1.604 | |

**Kết luận:** với người đọc, bài có skill và không skill gần như ngang nhau. Người và AI chỉ chọn giống nhau ở 8 trong 12 cặp mà cả hai cùng có lựa chọn, nên đừng lấy điểm AI chấm thay cho người.

Skill thua vì ba lý do: cắt quá ngắn nên mất chuyện, có câu khéo mà lửng, và thiếu chữ quen của đúng nhóm người (người Công giáo, người trên 60). Bản 1.3.1 sửa ba điểm này, **chưa đo lại**. Lần đo sau cần đề mới, vì các đề cũ đã dùng để sửa skill.

**Giới hạn:**

- **Phần phỏng vấn và văn mẫu bị tắt** để hai bên viết cùng một đề. Đó là hai phần skill dựa vào nhiều nhất.
- **Một lượt, 16 đề, một người đọc.** Ngay cả tỷ lệ 11-4 của AI cũng xảy ra khoảng 12% số lần do may rủi, nếu hai bên thật ra ngang nhau.
- **Lời dặn hai bên không giống hệt.** Khi thiếu chi tiết, bên không skill được dặn "tự quyết như bình thường", bên có skill được dặn làm theo skill. Điều này có thể làm bên không skill bịa nhiều hơn.
- **Đừng dựa vào điểm máy quét ở đây.** Bên có skill được dùng máy quét khi viết, và bên không skill vốn cũng chỉ 6 điểm.
- Các đề do chính tác giả skill soạn.

Từng cặp bài và kết quả từng đề sẽ công bố khi có thêm người đọc, để không làm lộ đáp án.

Điểm thấp cũng chỉ nói bài ít dấu hiệu máy, chưa nói bài hay. Muốn biết có giống người thật không thì vẫn phải nhờ người đọc, tốt nhất là người quen của người viết. Ai chạy thử xin gửi kết quả qua [issue](https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien/issues/new/choose).
