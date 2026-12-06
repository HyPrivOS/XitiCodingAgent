#!/bin/sh
set -e

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
cd "$SCRIPT_DIR"

if command -v python3 >/dev/null 2>&1; then
    PY_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PY_BIN="python"
else
    echo "Error: Python 3.8+ is required." >&2
    exit 1
fi

"$PY_BIN" "$SCRIPT_DIR/install.py" "$@"

echo ""
echo "Reload your shell PATH or open a new terminal:"
echo "  . ~/.profile 2>/dev/null || true"
echo "  xiti -h"
