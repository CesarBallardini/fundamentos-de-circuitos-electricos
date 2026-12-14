#!/usr/bin/env bash
# Corre tools/check_markdown.mjs en un contenedor de Node (para máquinas sin Node en el PATH).
# Uso, desde la raíz del proyecto: tools/check_markdown.sh docs/libro/cap03-*.md
# NODE_IMAGE elige la imagen (por defecto node:24.22.2-bookworm-slim). La primera vez instala KaTeX en tools/node_modules.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
image="${NODE_IMAGE:-node:24.22.2-bookworm-slim}"
mount="$root"
if command -v cygpath >/dev/null 2>&1; then
  mount="$(cygpath -m "$root")"
fi

MSYS_NO_PATHCONV=1 docker run --rm -v "$mount:/w" -w /w "$image" sh -c \
  'test -d tools/node_modules/katex || (cd tools && npm ci --omit=dev --no-audit --no-fund --silent) && node tools/check_markdown.mjs "$@"' \
  check "$@"
