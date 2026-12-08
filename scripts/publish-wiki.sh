#!/usr/bin/env bash
# Publish reviewed wiki source from a clean main checkout after human review.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ "$(git branch --show-current)" = main ] || { echo 'Publish wiki from reviewed main only.' >&2; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo 'Commit reviewed documentation first.' >&2; exit 1; }
WIKI_DIR="$(mktemp -d)"
trap 'rm -rf "$WIKI_DIR"' EXIT
git clone https://github.com/open-build/health-assistant-observatory.wiki.git "$WIKI_DIR"
python3 - "$ROOT/docs/wiki" "$WIKI_DIR" <<'PY'
from pathlib import Path
import re,sys
for source in Path(sys.argv[1]).glob('*.md'):
    text=re.sub(r'\]\(([A-Za-z0-9-]+)\.md\)',r'](\1)',source.read_text())
    (Path(sys.argv[2])/source.name).write_text(text)
PY
git -C "$WIKI_DIR" add '*.md'
if ! git -C "$WIKI_DIR" diff --cached --quiet; then
  git -C "$WIKI_DIR" commit -m "docs: sync reviewed central wiki"
  git -C "$WIKI_DIR" push origin HEAD
fi
