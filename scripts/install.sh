#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="${1:-codex}"

usage() {
  cat <<'USAGE'
Usage:
  ./scripts/install.sh codex          Install the Codex skill
  ./scripts/install.sh cursor         Install the Cursor project rule into the current directory
  ./scripts/install.sh all            Install both

Environment:
  CODEX_HOME   Optional Codex config directory. Defaults to ~/.codex.
USAGE
}

install_codex() {
  local codex_home="${CODEX_HOME:-$HOME/.codex}"
  local dest="$codex_home/skills/goal-ledger"
  local backup="$codex_home/skills/goal-ledger.backup.$(date +%Y%m%d%H%M%S)"
  mkdir -p "$codex_home/skills"
  if [[ -e "$dest" ]]; then
    mv "$dest" "$backup"
    printf 'Backed up existing skill to %s\n' "$backup"
  fi
  cp -R "$ROOT_DIR/skill" "$dest"
  printf 'Installed Codex skill to %s\n' "$dest"
}

install_cursor() {
  local dest_dir="$PWD/.cursor/rules"
  mkdir -p "$dest_dir"
  cp "$ROOT_DIR/examples/cursor/goal-ledger.mdc" "$dest_dir/goal-ledger.mdc"
  printf 'Installed Cursor rule to %s\n' "$dest_dir/goal-ledger.mdc"
}

case "$TARGET" in
  codex)
    install_codex
    ;;
  cursor)
    install_cursor
    ;;
  all)
    install_codex
    install_cursor
    ;;
  -h|--help|help)
    usage
    ;;
  *)
    usage
    exit 2
    ;;
esac
