#!/usr/bin/env python3
"""Kiểm tra repo trước khi phát hành. Không cần thư viện ngoài."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "skill-ngon-ngu-human-tu-nhien"
SKILL_DIR = ROOT / "skills" / NAME
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail("SKILL.md phải bắt đầu bằng dòng '---'.")
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md thiếu dòng '---' đóng phần frontmatter.")
        return {}
    data: dict[str, str] = {}
    current_top = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            key, _, value = line.strip().partition(":")
            data[f"{current_top}.{key.strip()}"] = value.strip().strip('"')
        else:
            key, _, value = line.partition(":")
            current_top = key.strip()
            data[current_top] = value.strip().strip('"')
    return data


skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
fm = frontmatter(skill_text)

# Chỉ các khóa claude.ai chấp nhận khi tải lên.
allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
for key in (k for k in fm if "." not in k):
    if key not in allowed:
        fail(f"Khóa frontmatter '{key}' sẽ làm claude.ai từ chối file zip.")

name = fm.get("name", "")
if name != NAME:
    fail(f"name trong SKILL.md phải là '{NAME}', đang là '{name}'.")
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
    fail("name chỉ được gồm chữ thường, số, dấu gạch ngang, tối đa 64 ký tự.")
if re.search(r"claude|anthropic", name):
    fail("name không được chứa 'claude' hoặc 'anthropic'.")

desc = fm.get("description", "")
if not desc:
    fail("Thiếu description.")
if len(desc) > 1024:
    fail(f"description dài {len(desc)} ký tự, tối đa 1024.")
if "<" in desc or ">" in desc:
    fail("description không được có dấu < hoặc >.")

version = fm.get("metadata.version", "")
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    fail("metadata.version trong SKILL.md phải có dạng x.y.z.")


def load_json(rel: str) -> dict:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        fail(f"Lỗi đọc {rel}: {e}")
        return {}


pkg = load_json("package.json")
plugin = load_json(".claude-plugin/plugin.json")
market = load_json(".claude-plugin/marketplace.json")
for label, v in (("package.json", pkg.get("version")), (".claude-plugin/plugin.json", plugin.get("version"))):
    if v != version:
        fail(f"Phiên bản trong {label} ({v}) khác SKILL.md ({version}).")
if plugin.get("name") != NAME:
    fail(".claude-plugin/plugin.json phải có name = tên skill.")
if not any(p.get("name") == NAME for p in market.get("plugins", [])):
    fail(".claude-plugin/marketplace.json chưa khai báo plugin.")

changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
if f"## {version}" not in changelog:
    fail(f"CHANGELOG.md chưa có mục '## {version}'.")

# Máy quét phải tự kiểm được, và README phải ghi đúng phiên bản, đúng số dấu hiệu.
import subprocess  # noqa: E402

chay = subprocess.run([sys.executable, "-B", str(SKILL_DIR / "scripts" / "quet.py"), "--tu-kiem"], capture_output=True, text=True, encoding="utf-8")
if chay.returncode:
    fail(f"scripts/quet.py: {chay.stdout.strip() or chay.stderr.strip()[-300:]}")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
so_dau_hieu = len(re.findall(r"^### \d+\.", (SKILL_DIR / "references" / "dau-hieu-ai.md").read_text(encoding="utf-8"), re.M))
if f"{so_dau_hieu} dấu hiệu" not in readme:
    fail(f"README chưa ghi đúng số dấu hiệu ({so_dau_hieu}).")
if f"-{version}-" not in readme:
    fail(f"Huy hiệu phiên bản trong README chưa phải {version}.")

# Mọi file references được nhắc trong SKILL.md phải tồn tại.
for ref in sorted(set(re.findall(r"(?:references|scripts)/[\w.-]+\.(?:md|py)", skill_text))):
    if not (SKILL_DIR / ref).is_file():
        fail(f"SKILL.md nhắc tới {ref} nhưng file không tồn tại.")

# File zip trong dist/ phải khớp với thư mục skills/.
spec = importlib.util.spec_from_file_location("build_zip", ROOT / "scripts" / "build-zip.py")
build_zip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_zip)
zip_path = ROOT / "dist" / f"{NAME}.zip"
if not zip_path.is_file():
    fail("Thiếu dist/skill-ngon-ngu-human-tu-nhien.zip. Chạy: python3 scripts/build-zip.py")
else:
    import io
    import zipfile

    def contents(data: bytes) -> dict[str, bytes]:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return {n: zf.read(n) for n in zf.namelist()}

    # So nội dung từng file, không so byte: mỗi máy nén (zlib) có thể ra byte khác nhau.
    if contents(zip_path.read_bytes()) != contents(build_zip.build_bytes()):
        fail("File zip trong dist/ đã cũ. Chạy: python3 scripts/build-zip.py")

if errors:
    print("Có lỗi:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"OK: {NAME} {version}")
