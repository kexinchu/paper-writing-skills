#!/usr/bin/env bash
# Copy the installed skills (~/.claude/skills) back into this repo.
# Only needed where the skills were not installed as symlinks by install.sh.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
SRC="${1:-$HOME/.claude/skills}"
for d in "$REPO"/skills/*/; do
  name="$(basename "$d")"
  [ -L "$SRC/$name" ] && continue
  [ -d "$SRC/$name" ] && rsync -a --delete "$SRC/$name/" "$REPO/skills/$name/" && echo "synced $name"
done
