#!/usr/bin/env python3
"""Chấm bài viết theo 16 đề trong de-bai.json.

  1. Đưa từng đề cho AI, lưu câu trả lời thành <id>.txt trong một thư mục.
     Làm hai lượt, một lượt tắt skill, một lượt bật skill, cùng một mô hình.
  2. python3 benchmark/cham.py khong-skill/ co-skill/
"""
import json
import os
import re
import statistics
import sys

sys.dont_write_bytecode = True
DAY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DAY, "..", "skills", "skill-ngon-ngu-human-tu-nhien", "scripts"))
import quet  # noqa: E402

if len(sys.argv) < 2:
    raise SystemExit(__doc__)
with open(os.path.join(DAY, "de-bai.json"), encoding="utf-8") as f:
    DE = json.load(f)
for tm in sys.argv[1:]:
    diem, dat, thieu = [], 0, 0
    print(f"\n{tm}")
    for d in DE:
        duong = os.path.join(tm, d["id"] + ".txt")
        if not os.path.exists(duong):
            thieu += 1
            continue
        with open(duong, encoding="utf-8-sig") as f:
            bai = quet.chuan(f.read())
        k = quet.quet(bai, d["kieu"])["diem"]
        loi = [f"thiếu “{x}”" for x in d["phai_co"] if x.lower() not in bai.lower()]
        loi += [f"có “{x.strip()}”" for x in d["khong_co"] if re.search(r"(?<!\w)" + re.escape(x.strip().lower()) + r"(?!\w)", bai.lower())]
        diem.append(k)
        dat += not loi
        print(f"  {d['id']:24} {k:3}/100  {'đạt' if not loi else '; '.join(loi)}")
    if diem:
        print(f"  Điểm giọng AI trung bình {statistics.mean(diem):.0f}/100, đạt yêu cầu {dat}/{len(diem)} đề" + (f", thiếu {thieu} bài" if thieu else ""))
