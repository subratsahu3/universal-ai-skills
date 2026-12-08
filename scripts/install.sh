#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: $0 <target-project-dir> [--include-claude]" >&2
  exit 1
fi

TARGET="$1"
INCLUDE_CLAUDE="${2:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SOURCE_SKILLS="$REPO_ROOT/.agents/skills"

mkdir -p "$TARGET/.agents/skills"
cp -R "$SOURCE_SKILLS"/. "$TARGET/.agents/skills/"

if [ ! -f "$TARGET/AGENTS.md" ]; then
  cp "$REPO_ROOT/AGENTS.md" "$TARGET/AGENTS.md"
fi

if [ "$INCLUDE_CLAUDE" = "--include-claude" ]; then
  mkdir -p "$TARGET/.claude/skills"
  cp -R "$SOURCE_SKILLS"/. "$TARGET/.claude/skills/"
  if [ ! -f "$TARGET/CLAUDE.md" ]; then
    cp "$REPO_ROOT/CLAUDE.md" "$TARGET/CLAUDE.md"
  fi
fi

echo "Installed universal skills into $TARGET"
