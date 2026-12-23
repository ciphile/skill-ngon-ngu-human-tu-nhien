#!/usr/bin/env bash
# Cài skill-ngon-ngu-human-tu-nhien cho Claude Code trên Mac / Linux.
# Tác giả: Steve Nguyen - https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien
#
# Cách dùng:
#   curl -fsSL https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.sh | bash
# Hoặc, khi đã tải repo về máy:
#   bash install.sh
#
# Tùy chọn:
#   SKILL_DEST=/duong/dan/.claude/skills bash install.sh   # cài vào thư mục khác
#
# Script chỉ làm 3 việc: tải repo từ GitHub (nếu cần), cất bản cũ vào /tmp, chép thư mục skill.

set -euo pipefail

REPO="${SKILL_REPO:-ciphile/skill-ngon-ngu-human-tu-nhien}"
BRANCH="${SKILL_BRANCH:-main}"
NAME="skill-ngon-ngu-human-tu-nhien"
SKILLS_ROOT="${SKILL_DEST:-$HOME/.claude/skills}"
DEST="$SKILLS_ROOT/$NAME"

# 1. Tìm thư mục skill: ưu tiên bản nằm cạnh script, nếu không có thì tải từ GitHub.
SRC=""
TMP=""
SCRIPT_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi
if [ -n "$SCRIPT_DIR" ] && [ -f "$SCRIPT_DIR/skills/$NAME/SKILL.md" ]; then
  SRC="$SCRIPT_DIR/skills/$NAME"
else
  TMP="$(mktemp -d)"
  trap '[ -n "$TMP" ] && rm -rf "$TMP"' EXIT
  echo "Đang tải $REPO từ GitHub..."
  curl -fsSL "https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz" | tar -xz -C "$TMP"
  SRC="$(find "$TMP" -path "*/skills/$NAME/SKILL.md" -print -quit | xargs -r dirname)"
  if [ -z "$SRC" ]; then
    echo "Không tìm thấy skills/$NAME/SKILL.md trong bản tải về." >&2
    exit 1
  fi
fi

# 2. Bản cũ (nếu có) được cất vào /tmp, không để lại trong thư mục skills.
if [ -e "$DEST" ]; then
  BACKUP="${TMPDIR:-/tmp}/$NAME-ban-cu-$(date +%Y%m%d-%H%M%S)"
  mv "$DEST" "$BACKUP"
  echo "Đã cất bản cũ vào: $BACKUP"
fi

# 3. Chép skill.
mkdir -p "$DEST"
cp -R "$SRC/." "$DEST/"

echo ""
echo "Xong! Skill đã nằm ở: $DEST"
echo "Mở lại Claude Code rồi thử: /$NAME"
