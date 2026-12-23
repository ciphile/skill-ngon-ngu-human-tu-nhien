#!/usr/bin/env python3
"""Đóng gói skill thành dist/skill-ngon-ngu-human-tu-nhien.zip để tải lên Claude.

Zip được tạo ổn định (cùng nội dung -> cùng file), nên validate.py có thể
kiểm tra file zip trong repo có khớp với thư mục skills/ hay không.
"""
from __future__ import annotations

import io
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "skill-ngon-ngu-human-tu-nhien"
SKILL_DIR = ROOT / "skills" / NAME
OUT = ROOT / "dist" / f"{NAME}.zip"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def build_bytes() -> bytes:
    buf = io.BytesIO()
    files = sorted(p for p in SKILL_DIR.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name not in {".DS_Store", "Thumbs.db"})
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            arcname = f"{NAME}/{path.relative_to(SKILL_DIR).as_posix()}"
            info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            data = path.read_bytes().replace(b"\r\n", b"\n")
            zf.writestr(info, data)
    return buf.getvalue()


def main() -> None:
    data = build_bytes()
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(data)
    print(f"Đã tạo {OUT.relative_to(ROOT)} ({len(data)} bytes)")


if __name__ == "__main__":
    sys.exit(main())
