#!/usr/bin/env python3
"""Đo lại máy quét trên hai corpus mở. Không kèm dữ liệu trong repo này.

  git clone https://github.com/cuongducle/viet-humanize
  git clone https://github.com/anhnx000/viet-nhu-nguoi
  python3 benchmark/do-may-quet.py viet-humanize viet-nhu-nguoi

Bài được chia đôi theo mã băm của tên file: nửa "viet" dùng để viết quy tắc,
nửa "cham" giữ kín. Chỉ nửa "cham" đáng tin. Repo nguồn đổi bài thì số sẽ lệch.
"""
import glob
import hashlib
import os
import statistics
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "skill-ngon-ngu-human-tu-nhien", "scripts"))
import quet  # noqa: E402

if len(sys.argv) != 3:
    raise SystemExit(__doc__)
C, V = os.path.join(sys.argv[1], "corpus"), os.path.join(sys.argv[2], "tests", "fixtures")
NGUON = [
    ("nguoi", "Bài Threads", C, "v4-threads/human-threads"), ("ai", "Bài Threads", C, "v4-threads/ai-threads"),
    ("nguoi", "Bài viết cá nhân", C, "v2/human-casual"), ("ai", "Bài viết cá nhân", C, "v2/ai-casual"), ("ai", "Bài viết cá nhân", C, "v3-luna/ai-casual"),
    ("nguoi", "Báo chí, Wikipedia", C, "v2/human"), ("ai", "Báo chí, Wikipedia", C, "v2/ai"), ("ai", "Báo chí, Wikipedia", C, "v3-luna/ai-formal"),
    ("ai", "Đề hay nhờ AI viết", V, "ai-opus"),
]
bai = []
for ai_viet, nhom, goc, tm in NGUON:
    for f in sorted(glob.glob(os.path.join(goc, *tm.split("/"), "*.md"))):
        b = os.path.basename(f)
        if "manifest" in b.lower() or b == "README.md":
            continue
        nua = "viet" if int(hashlib.sha256(b.encode()).hexdigest(), 16) % 2 else "cham"
        with open(f, encoding="utf-8") as h:
            d = quet.quet(h.read(), "email" if "Báo" in nhom else "ca-nhan")["diem"]
        bai.append((nua, nhom, ai_viet, d))
if not bai:
    raise SystemExit("Không thấy bài nào. Kiểm tra lại hai đường dẫn.")


def auc(a, h):
    return sum((i > j) + 0.5 * (i == j) for i in a for j in h) / (len(a) * len(h))


for nua, ten in (("cham", "NỬA GIỮ KÍN"), ("viet", "nửa dùng để viết quy tắc")):
    print(f"\n{ten}")
    for nhom in list(dict.fromkeys(n[1] for n in NGUON)) + ["Tất cả"]:
        chon = [b for b in bai if b[0] == nua and nhom in (b[1], "Tất cả")]
        a, h = [b[3] for b in chon if b[2] == "ai"], [b[3] for b in chon if b[2] == "nguoi"]
        dong = f"  {nhom:20} AI: {sum(d >= 20 for d in a)}/{len(a)} bài từ 20 điểm, giữa {statistics.median(a):.0f}" if a else f"  {nhom:20}"
        if a and h:
            dong += f" | người: {sum(d >= 20 for d in h)}/{len(h)} bài, giữa {statistics.median(h):.0f} | AUC {auc(a, h):.2f}"
        print(dong)
