#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENV="$ROOT/.venv"

cd "$ROOT"

if [[ -x "$VENV/bin/python" ]]; then
  PYTHON="$VENV/bin/python"
else
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install -q Pillow
  PYTHON="$VENV/bin/python"
fi

exec "$PYTHON" "$ROOT/scripts/convert-to-webp.py"
