#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PARENT_DIR="$(dirname "$REPO_ROOT")"

if [[ -n "${1:-}" ]]; then
  PROJECT_ROOT="$(cd "$1" && pwd)"
elif [[ "$(basename "$PARENT_DIR")" == ".agents" ]]; then
  PROJECT_ROOT="$(dirname "$PARENT_DIR")"
else
  PROJECT_ROOT="$(pwd)"
fi

SKILLS_SRC="$REPO_ROOT/skills"
TARGETS=("$PROJECT_ROOT/.agents/skills")
if [[ -d "$PROJECT_ROOT/.claude" ]]; then
  TARGETS+=("$PROJECT_ROOT/.claude/skills")
fi

for dest_base in "${TARGETS[@]}"; do
  mkdir -p "$dest_base"
  for skill_dir in "$SKILLS_SRC"/*/; do
    [[ -f "${skill_dir}SKILL.md" ]] || continue
    skill_name="$(basename "$skill_dir")"
    link_path="$dest_base/$skill_name"
    rm -rf "$link_path"
    ln -s "${skill_dir%/}" "$link_path"
    echo "LINKED: $link_path -> ${skill_dir%/}"
  done
done
