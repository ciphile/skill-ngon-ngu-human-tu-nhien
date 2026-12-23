#!/usr/bin/env python3
"""Quét giọng AI trong văn bản tiếng Việt, chấm 0-100 (càng cao càng giống máy viết).

  python3 quet.py bai.txt                quét một file, hoặc nhiều file
  python3 quet.py < bai.txt              quét từ bàn phím, từ lệnh khác
  python3 quet.py --kieu email bai.txt   văn công việc: bỏ các mục chỉ đúng với bài cá nhân
  python3 quet.py --so truoc.txt sau.txt số, ngày, link, tên riêng, câu trích có bị đổi không
  python3 quet.py --json bai.txt         kết quả cho máy đọc
  python3 quet.py --tu-kiem              tự kiểm tra script

Chỉ cần Python 3.8 trở lên. Không cài thêm gì, không gọi mạng, không ghi file.
Đây là công cụ soát bài của chính mình, KHÔNG phải máy phát hiện AI: người viết cũng
có thể bị điểm cao, và bài AI viết khéo có thể được 0 điểm.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
import unicodedata

# (số dấu hiệu trong dau-hieu-ai.md, tên, điểm mỗi lần gặp, mẫu tìm, cách sửa)
MAU = [
    (1, "Từ sang mà rỗng", 5, r"lan t[oỏ]?[aả]|tràn đầy (?:năng lượng|yêu thương|niềm vui|cảm hứng)|nâng tầm|bứt phá|kiến tạo|giá trị cốt lõi|không thể phủ nhận|đóng vai trò (?:quan trọng|then chốt|không thể thiếu)|(?:trên|trong) hành trình|hành trình (?:cuộc đời|phía trước|của mỗi)|điểm nhấn|chìa khóa (?:của|để|cho)|đầy ý nghĩa|vô cùng ý nghĩa|bến đỗ|điều bình dị|chữa lành|phiên bản tốt (?:nhất|hơn)|năng lượng tích cực", "Nói việc thật thay cho chữ rỗng."),
    (2, "Hán Việt chồng chất", 6, r"(?:an khang thịnh vượng|vạn sự như ý|phúc lộc song toàn|sức khỏe dồi dào|tấn tài tấn lộc)[,;]? (?:và )?(?:an khang thịnh vượng|vạn sự như ý|phúc lộc song toàn|sức khỏe dồi dào|tấn tài tấn lộc)", "Giữ một cụm quen là đủ."),
    (3, "Từ nhấn thừa", 2, r"thực sự|vô cùng|hết sức|một cách sâu sắc|đáng kể|đáng kinh ngạc", "Bỏ, hoặc thay bằng chi tiết."),
    (4, "Giọng quảng cáo", 5, r"không thể bỏ lỡ|trải nghiệm (?:tuyệt vời|khó quên|đáng nhớ|không thể nào quên|trọn vẹn)|(?:nằm )?giữa lòng (?:thành phố|sài gòn|hà nội|đà lạt|phố)|thiên đường (?:cho|của|ẩm thực)|điểm đến lý tưởng|lựa chọn (?:lý tưởng|hoàn hảo)|mộng mơ", "Kể mình thấy gì, dùng thấy sao."),
    (5, "Không chỉ… mà còn", 6, r"không chỉ [^.!?\n]{3,90}?mà còn|không (?:phải|nằm ở|chỉ là)[^.!?\n]{2,60}?,? mà (?:là|nằm ở|còn là|chính là)|không đơn thuần là", "Nói thẳng ý chính."),
    (6, "Bộ ba ép", 3, r"\b\w+(?: \w+){0,2}, \w+(?: \w+){0,2} và (?:hạnh phúc|bình an|ý nghĩa|yêu thương|thành công|trọn vẹn|bền vững|hiệu quả|đáng nhớ|gần gũi|chân thành)", "Giữ một ý, bỏ hai."),
    (7, "Mở bài sáo", 8, r"trong (?:cuộc sống|nhịp sống|thời đại|bối cảnh|xã hội)[^.!?\n]{0,30}(?:bộn bề|hối hả|vội vã|hiện đại|hiện nay|ngày nay|4\.0|số hóa|phát triển)|có lẽ ai trong chúng ta", "Vào thẳng chuyện."),
    (8, "Câu hỏi tu từ mở đầu", 4, r"(?:bạn|ai) (?:đã|có) (?:bao giờ|từng) (?:tự hỏi|nghĩ|cảm thấy)|đã bao giờ bạn", "Bỏ câu hỏi, kể luôn."),
    (9, "Câu chốt triết lý", 6, r"(?:hạnh phúc|bình yên|yêu thương|thành công|gia đình|cuộc sống)[^.!?\n]{0,20}(?:đôi khi )?(?:chỉ )?(?:đơn giản là|giản đơn là|chính là)|(?:và )?đó (?:chính )?là (?:điều|lý do|món quà|cách) (?:quý giá|quan trọng|tuyệt vời|đáng)|điều (?:quý giá|quan trọng) nhất (?:là|không phải)", "Dừng ở việc cuối cùng được kể."),
    (10, "Kết sáo", 4, r"(?:^|[.!?\n]\s*)(?:tóm lại|nhìn chung|có thể nói(?: rằng)?|như vậy có thể thấy|kết luận)[,: ]", "Bỏ, hoặc kết bằng một việc."),
    (11, "Kêu gọi kiểu MC", 5, r"hãy (?:cùng(?: nhau)?|luôn|trân trọng|để|dành|nhớ rằng)|còn chần chừ gì|bạn đã sẵn sàng|cùng (?:nhau )?khám phá", "Nói với một người, đừng nói với đám đông."),
    (13, "Rào đón dịch thẳng", 8, r"hy vọng (?:tin nhắn|email|thư|bức thư|lá thư) này|(?:đừng|không) (?:ngần )?ngại (?:liên hệ|cho|để lại|chia sẻ|hỏi|nhắn)|(?:rất )?mong (?:sớm )?nhận được (?:sự|phản hồi|ý kiến|góp ý|câu trả lời)", "Vào việc luôn. Cuối thư: \"Có gì anh nhắn em.\""),
    (14, "Bị động được… bởi", 4, r"\bđược [^.!?\n,]{2,40}? bởi\b", "Đưa người làm lên đầu câu."),
    (15, "Một cách + tính từ", 3, r"một cách (?!nào|đây|là|để|khác)\w+", "Bỏ \"một cách\"."),
    (16, "Việc, điều này đầu câu", 2, r"(?:^|[.!?\n]\s*)(?:việc \w+ [^.!?\n]{5,80}? (?:là|giúp|khiến|sẽ|không|cho)|điều (?:này|đó) (?:cho thấy|giúp|khiến|có nghĩa|chứng tỏ|đồng nghĩa|nhắc))", "Nói ai làm gì."),
    (17, "Động từ rỗng", 3, r"tiến hành (?:thực hiện|việc|các|kiểm|xử|triển)|thực hiện (?:việc|công tác|hoạt động)|(?:mang lại|đem lại|mang đến|đem đến) (?:cho|những|sự|nhiều|cảm|một|giá trị)", "Dùng động từ thật."),
    (22, "Kết kiểu chatbot", 8, r"chúc bạn (?:có )?(?:một )?(?:ngày|trải nghiệm|buổi)[^.!?\n]{0,20}(?:tốt lành|tuyệt vời)|hy vọng (?:những )?(?:thông tin|chia sẻ|bài viết)[^.!?\n]{0,25}(?:hữu ích|giúp)|nếu (?:bạn )?cần (?:thêm|hỗ trợ)|bạn có muốn (?:tôi|mình) (?:giúp|viết|chỉnh)", "Xóa."),
    (35, "Cãi với người không tồn tại", 4, r"nhiều người (?:nghĩ|cho|tin|lầm tưởng)(?: rằng)?[^.!?\n]{3,80}[.,!?] ?(?:nhưng|thực ra|tuy nhiên|thế nhưng)", "Bỏ ý dựng lên để bác."),
    (36, "Thổi phồng ý nghĩa", 5, r"cột mốc|bước ngoặt|dấu ấn|chương mới|minh chứng (?:cho|rõ)|để lại (?:ấn tượng|dấu ấn)", "Nói đúng tầm chuyện."),
    (37, "Đuôi bình luận", 4, r", (?:qua đó |từ đó )?(?:góp phần|cho thấy|thể hiện|khẳng định|tạo nên|mang lại|phản ánh) ", "Cắt vế đuôi."),
    (38, "Mượn uy tín mơ hồ", 5, r"(?:các|nhiều) (?:chuyên gia|nghiên cứu|nhà khoa học|khảo sát)[^.!?\n]{0,15}(?:cho rằng|chỉ ra|cho thấy|khẳng định|nhận định)|theo nhiều nguồn", "Nói rõ ai, ở đâu, hoặc bỏ."),
    (39, "Rào đón chồng chất", 3, r"ở một mức độ nào đó|phần nào (?:đó )?(?:giúp|làm|khiến)|dường như (?:phần nào|cũng)|có lẽ (?:phần nào|cũng nên)", "Giữ một chữ \"chắc\"."),
    (41, "Nhãn báo giọng", 4, r"thành thật mà nói|nói (?:thật|cho đúng|một cách đơn giản|ngắn gọn|cách khác)[,:]|phải (?:công nhận|thừa nhận) rằng|thật ra mà nói|điều đáng (?:nói|chú ý|buồn|mừng) là", "Bỏ nhãn, nói luôn."),
    (43, "Chúng ta chép từ tiếng Anh", 4, r"chúng ta (?:có thể thấy|đều|cần|thường|hãy|nên|đang|không thể)|mỗi (?:chúng ta|người trong chúng ta|con người)|bạn sẽ (?:nhận ra|thấy rằng)", "Nói về mình hoặc một người cụ thể."),
    (46, "Thành ngữ dịch thẳng", 5, r"phá vỡ lớp băng|ở cùng một trang|điều tuyệt vời nhất là|bước ra khỏi vùng an toàn|ra khỏi vùng an toàn|nhìn vào bức tranh lớn|vào cuối ngày,|câu chuyện dài ngắn", "Dùng cách nói Việt."),
    (54, "Lời chúc dán máy móc", 3, r"chúc (?:các bạn|mọi người|bạn|cả nhà) (?:một |có một )?(?:ngày|tuần|cuối tuần|buổi)[^.!?\n]{0,15}(?:tràn đầy|thật (?:vui|nhiều)|vui vẻ, )", "Hỏi thăm một câu, hoặc bỏ."),
    (55, "An ủi khuôn mẫu", 6, r"hoàn toàn (?:hiểu|thấu hiểu) (?:cảm giác|cảm xúc|điều)|(?:mọi chuyện|mọi thứ|tất cả) rồi sẽ ổn|bạn không (?:hề )?(?:cô đơn|đơn độc)|hãy mạnh mẽ", "Nói một việc mình làm được cho họ."),
    (56, "Tự kể dàn ý", 5, r"(?:^|[.!?\n]\s*)(?:đầu tiên|trước hết|thứ nhất),[\s\S]{10,900}?(?:tiếp theo|thứ hai|bên cạnh đó|cuối cùng|sau cùng),", "Kể theo mạch nhớ."),
    (60, "Bài học tự chèn", 6, r"bài học (?:ở đây|rút ra|lớn nhất|mà)|(?:tôi|mình|em) (?:chợt )?nhận ra (?:rằng|một điều)|qua (?:chuyện|câu chuyện|lần) này,? (?:tôi|mình|em|chúng ta)|ai (?:rồi )?cũng (?:cần|xứng đáng|có (?:một )?(?:hành trình|câu chuyện))", "Kể mình đã làm gì khác đi."),
    (62, "Mở thư dựng cảnh", 6, r"những ngày (?:cuối|đầu) (?:năm|tháng|thu|đông|xuân|hạ)[^.!?\n]{0,60}(?:gió|nắng|se lạnh|mưa)|khi những cơn (?:gió|mưa)|viết những dòng (?:này|thư này)", "Gọi tên, hỏi thăm, vào chuyện."),
    (63, "Câu dẫn báo trước", 5, r"trong bài (?:viết|đăng) này|hôm nay,? (?:mình|tôi|em) (?:sẽ|muốn|xin) (?:chia sẻ|kể|giới thiệu|gửi)|sau đây là|dưới đây là|hãy cùng (?:mình |tôi )?(?:tìm hiểu|điểm qua)|(?:mình|tôi) (?:muốn|xin) (?:được )?chia sẻ", "Kể luôn."),
    (64, "Tự hỏi tự trả lời", 5, r"\?\s*(?:câu trả lời (?:là|nằm|rất|đơn giản)|đơn giản (?:vì|là vì|thôi)|bởi vì)|vậy (?:tại sao|điều gì|làm thế nào)[^?\n]{3,80}\?", "Nói thẳng câu trả lời."),
    (69, "Liên hệ mơ hồ", 4, r"liên quan (?:đến|tới) nhiều yếu tố|xét trên nhiều (?:phương diện|khía cạnh)|ở (?:nhiều|một) khía cạnh|nhiều yếu tố khác nhau", "Nói rõ yếu tố nào."),
    (70, "Nhượng bộ theo khuôn", 3, r"(?:tất nhiên|dĩ nhiên|đúng là|không thể phủ nhận)[^.!?\n]{3,120}[.,;] ?(?:nhưng|tuy nhiên|song|thế nhưng)", "Nhận một lần bằng lời của mình."),
    (75, "Né \"là\", \"có\"", 3, r"đóng vai trò là|được (?:xem|coi|đánh giá) (?:là|như)|sở hữu (?!nhà|đất|xe)|mang trong mình|không khỏi", "Dùng \"là\", \"có\"."),
    (77, "Đồ vật làm chủ ngữ", 2, r"cho phép (?:bạn|người dùng|chúng ta|mọi người)|giúp (?:bạn|chúng ta|mỗi người) (?:có thể |dễ dàng )", "Nói người làm gì được."),
    (79, "Từ nối đầu câu dày đặc", 2, r"(?:^|[.!?\n]\s*)(?:bên cạnh đó|ngoài ra|hơn nữa|đồng thời|thêm vào đó|tuy nhiên|do đó|chính vì vậy|vì vậy|đặc biệt|ngược lại|trong khi đó)[, ]", "Bỏ phần lớn."),
    (82, "Cụm marketing dịch sát", 5, r"mở khóa (?:tiềm năng|cánh cửa)|tác động có ý nghĩa|ở cấp độ cốt lõi|tận dụng tối đa|trải nghiệm liền mạch|giải pháp toàn diện|tối ưu hóa (?:trải nghiệm|hiệu quả|quy trình)", "Nói kết quả cụ thể."),
    (87, "Nói về giới hạn kiến thức", 10, r"tính đến (?:thời điểm|lần cập nhật)[^.!?\n]{0,30}(?:tôi|mình|dữ liệu)|là một (?:mô hình ngôn ngữ|trợ lý ai)|dữ liệu (?:huấn luyện|của tôi)", "Xóa."),
    (88, "Dấu vết công cụ", 10, r"(?:dưới|sau) đây là (?:phiên bản|bản)[^.!?\n]{0,30}(?:chỉnh sửa|viết lại|cải thiện)|chắc chắn rồi[!,]|\[(?:tên|ngày|số|địa chỉ)[^\]\n]{0,25}\]|^#{1,4} |\[\d+\]", "Xóa, điền chỗ trống."),
    (91, "Lời khen chung chung", 4, r"(?:bài viết|sản phẩm|chất lượng|dịch vụ) (?:rất |thật |quá )?(?:hay và ý nghĩa|tuyệt vời)|sẽ ủng hộ dài dài", "Khen đúng một chỗ cụ thể."),
    (92, "Đồng cảm kiểu chăm sóc khách hàng", 6, r"(?:rất|vô cùng) tiếc (?:về|vì) (?:trải nghiệm|sự bất tiện)|sự hài lòng của (?:quý khách|bạn)|xin lỗi (?:vì|về) (?:mọi |bất kỳ )?sự bất tiện", "Nói lỗi gì, sẽ làm gì."),
]
MAU = [(so, ten, diem, re.compile(mau, re.M), sua) for so, ten, diem, mau, sua in MAU]

TIEU_TU = re.compile(r"\b(?:nha|nhé|nhá|nè|nghen|nhen|hen|ạ|á|à|ha|hả|hỉ|hí|nhỉ|đấy|cơ|chứ|chớ|thôi|luôn|mà|vậy|đó|rồi|quá|lắm|ghê|dữ|í|ấy)\b")
NGOI = re.compile(r"\b(?:mình|tôi|tui|em|anh|chị|tớ|tao|má|mẹ|ba|bố|con)\b")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def chuan(s: str) -> str:
    return unicodedata.normalize("NFC", s).replace("\r\n", "\n").replace("\ufeff", "").strip()


def cau(s: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<=[.!?…])\s+|\n+", s) if len(c.split()) > 1]


def quet(vb: str, kieu: str = "ca-nhan") -> dict:
    vb = chuan(vb)
    thuong = vb.lower()
    chu = len(re.findall(r"\w+", vb))
    thay: list[dict] = []

    def them(so, ten, diem, vi_du, sua, lan=1):
        thay.append({"so": so, "ten": ten, "lan": lan, "diem": round(diem, 1), "vi_du": vi_du, "sua": sua})

    for so, ten, diem, mau, sua in MAU:
        khop = [m for m in mau.finditer(thuong)]
        if khop:
            m = khop[0]
            vd = re.sub(r"\s+", " ", vb[m.start():m.end()]).strip(" .,\n")
            # lần thứ hai trở đi tính nửa điểm, tối đa 4 lần
            them(so, ten, diem * (1 + 0.5 * (min(len(khop), 4) - 1)), vd[:70], sua, len(khop))

    cs = cau(vb)
    dai = [len(c.split()) for c in cs]
    if len(dai) >= 6:
        do_lech = statistics.pstdev(dai) / statistics.mean(dai)
        if do_lech < 0.35:
            them(12, "Câu đều tăm tắp", 5, f"{len(dai)} câu, độ lệch {do_lech:.2f}", "Xen câu cụt với câu dài.")
    if vb.count("—") + len(re.findall(r" – ", vb)) >= 2:
        them(24, "Gạch ngang dài", 4, "—", "Thay bằng dấu phẩy, dấu chấm.")

    if kieu == "ca-nhan":
        dong = [d for d in vb.split("\n") if d.strip()]
        danh_sach = [d for d in dong if re.match(r"\s*(?:[-*•]|\d+[.)]) ", d)]
        ca_lo = len(danh_sach) == len(dong)  # lô câu chúc đánh số thì không tính
        if re.search(r"\*\*[^*\n]+\*\*", vb) or (len(danh_sach) >= 3 and not ca_lo):
            them(25, "In đậm, gạch đầu dòng", 6, "", "Viết thành đoạn.")
        the = len(re.findall(r"#\w+", vb))
        if the >= 3:
            them(28, "Hashtag dài", 6, f"{the} hashtag", "Bỏ, hoặc giữ một.")
        if len(EMOJI.findall(vb)) >= 4:
            them(27, "Emoji rải đều", 4, f"{len(EMOJI.findall(vb))} emoji", "Giữ một, ở chỗ quen dùng.")
        if chu >= 50 and len(NGOI.findall(thuong)) >= 2:
            tt = 100 * len(TIEU_TU.findall(thuong)) / chu
            if tt < 1.2:
                them(20, "Thiếu tiểu từ", 6 if tt < 0.6 else 3, f"{tt:.1f} tiểu từ mỗi 100 chữ", "Thêm nha, nhé, đó, mà, thôi đúng chỗ.")
        if chu >= 90 and len(cs) >= 5 and all(re.search(r"[.!?…:][\"”)]*$", d.strip()) for d in vb.split("\n") if d.strip()):
            tb = statistics.mean(dai)
            if 9 <= tb and not re.search(r"\.\.|\)\)|\b(?:ko|k|đc|dc|r|t|mn|vs|kbt|hok)\b|haha|=\)|:v", thuong):
                them(33, "Quá trơn", 5, f"{chu} chữ, câu nào cũng tròn", "Cắt ngắn, để vài chỗ gồ ghề.")

    tong = sum(t["diem"] for t in thay)
    # chia theo căn bậc hai độ dài: bài dài có nhiều chỗ để dính hơn
    diem = round(100 * (1 - math.exp(-tong / (17 * math.sqrt(max(chu, 60) / 100)))))
    muc = "ổn" if diem < 20 else "nên xem lại" if diem < 45 else "lộ rõ"
    return {"diem": diem, "muc": muc, "so_chu": chu, "dau_hieu": sorted(thay, key=lambda t: -t["diem"])}


SO_RE = re.compile(r"\d+(?:[.,:/-]\d+)*%?")
LINK_RE = re.compile(r"https?://\S+|\b[\w.+-]+@[\w-]+\.[\w.]+")
TRICH_RE = re.compile(r"[\"“]([^\"“”\n]{8,})[\"”]")


def ten_rieng(vb: str) -> set[str]:
    kq = set()
    for c in cau(vb):
        tu = c.split()
        for i, w in enumerate(tu):
            w = w.strip(".,!?…:;\"“”()'")
            if i > 0 and w[:1].isupper() and len(w) > 1 and not w.isupper():
                kq.add(w)
    return kq


def so_sanh(truoc: str, sau: str) -> dict:
    truoc, sau = chuan(truoc), chuan(sau)
    kq = {}
    for ten, lay in (
        ("số, ngày giờ", lambda s: set(SO_RE.findall(LINK_RE.sub(" ", s)))),
        ("link, email", lambda s: set(x.rstrip(".,)") for x in LINK_RE.findall(s))),
        ("câu trích", lambda s: set(x.strip() for x in TRICH_RE.findall(s))),
    ):
        a, b = lay(truoc), lay(sau)
        kq[ten] = {"mat": sorted(a - b), "them": sorted(b - a)}
    a, b = ten_rieng(truoc), ten_rieng(sau)
    kq["tên riêng"] = {"mat": sorted(x for x in a if x not in sau), "them": sorted(x for x in b if x.lower() not in truoc.lower())}
    kq["on"] = not any(v["mat"] or v["them"] for v in kq.values())
    return kq


def in_quet(ten: str, k: dict) -> None:
    print(f"{ten}: {k['diem']}/100, {k['muc']} ({k['so_chu']} chữ, {len(k['dau_hieu'])} dấu hiệu)")
    for t in k["dau_hieu"]:
        lan = f" x{t['lan']}" if t["lan"] > 1 else ""
        vd = f": “{t['vi_du']}”" if t["vi_du"] else ""
        print(f"  [{t['so']}] {t['ten']}{lan}{vd}\n       {t['sua']}")


def tu_kiem() -> int:
    ai = ("Trong cuộc sống bộn bề hối hả ngày nay, đôi khi chúng ta quên mất giá trị của gia đình. Buổi họp mặt không chỉ là dịp "
          "gặp gỡ mà còn là cơ hội để lan tỏa yêu thương. Hãy trân trọng từng khoảnh khắc nhé! #binhyen #giadinh #yeuthuong")
    nguoi = "thứ sáu mà mưa là sao trời\nđứng trú 40 phút với bịch bánh tráng trộn, ăn hết r mà mưa chưa tạnh\nthôi coi như tối nay khỏi ăn =)))"
    loi = []
    if quet(ai)["diem"] < 60: loi.append("bài AI mẫu phải từ 60 điểm")
    if quet(nguoi)["diem"] != 0: loi.append("bài người mẫu phải 0 điểm")
    if quet(unicodedata.normalize("NFD", ai))["diem"] != quet(ai)["diem"]: loi.append("chữ tổ hợp phải cho cùng điểm")
    if quet("Mặc dù trời mưa nhưng em vẫn đi.")["dau_hieu"]: loi.append("'mặc dù… nhưng' là tiếng Việt chuẩn")
    s = so_sanh("Gửi anh Minh 5 triệu ngày 20/12.", "Gửi anh Minh 6 triệu ngày 20/12 nha.")
    if s["on"] or s["số, ngày giờ"] != {"mat": ["5"], "them": ["6"]}: loi.append("--so phải bắt được số bị đổi")
    if not so_sanh("Mai 7 giờ gặp ở Bến Thành.", "7 giờ mai gặp ở Bến Thành nha")["on"]: loi.append("--so báo nhầm khi không đổi gì")
    if quet("")["diem"] != 0: loi.append("bài trống phải 0 điểm")
    print("Tự kiểm: " + ("OK" if not loi else "; ".join(loi)))
    return 1 if loi else 0


def main() -> int:
    for luong in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(luong, "reconfigure"):
            luong.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Quét giọng AI trong văn bản tiếng Việt, chấm 0-100.")
    p.add_argument("file", nargs="*")
    p.add_argument("--kieu", choices=["ca-nhan", "email"], default="ca-nhan")
    p.add_argument("--so", nargs=2, metavar=("TRUOC", "SAU"))
    p.add_argument("--json", action="store_true")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()

    def doc(f: str) -> str:
        try:
            with open(f, encoding="utf-8-sig") as h:
                return h.read()
        except (OSError, UnicodeDecodeError) as e:
            raise SystemExit(f"Không đọc được {f}: {e}")

    if a.so:
        k = so_sanh(doc(a.so[0]), doc(a.so[1]))
        if a.json:
            print(json.dumps(k, ensure_ascii=False, indent=2))
        else:
            print("Giữ đủ số, ngày, link, câu trích, tên riêng." if k["on"] else "Có chỗ khác bản gốc, xem lại:")
            for ten, v in k.items():
                if ten != "on" and (v["mat"] or v["them"]):
                    print(f"  {ten}: mất {v['mat'] or 'không'}, thêm {v['them'] or 'không'}")
        return 0 if k["on"] else 1
    kq = [(f, quet(doc(f), a.kieu)) for f in a.file] or [("bài", quet(sys.stdin.read(), a.kieu))]
    if a.json:
        print(json.dumps([{"file": f, **k} for f, k in kq], ensure_ascii=False, indent=2))
    else:
        for f, k in kq:
            in_quet(f, k)
    return 0


if __name__ == "__main__":
    sys.exit(main())
