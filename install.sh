#!/usr/bin/env bash
# Link every skill in this repo into ~/.claude/skills (or $1).
# Edits made through Claude Code then land in this repo directly.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/.claude/skills}"
mkdir -p "$DEST"
for d in "$REPO"/skills/*/; do
  name="$(basename "$d")"
  target="$DEST/$name"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    # Back up outside the skills directory, so the copy is not loaded as a duplicate skill.
    bak="$(dirname "$DEST")/skills-backup-$(date +%Y%m%d%H%M%S)"
    mkdir -p "$bak" && mv "$target" "$bak/$name"
    echo "backed up existing $target to $bak/$name"
  fi
  ln -sfn "$REPO/skills/$name" "$target"
  echo "linked $target -> $REPO/skills/$name"
done
