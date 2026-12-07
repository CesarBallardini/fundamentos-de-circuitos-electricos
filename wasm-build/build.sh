#!/usr/bin/env bash
# Compila ngspice a WebAssembly con Docker y copia ngspice.js y ngspice.wasm a
# docs/assets/js/ngspice/.
#
# Uso, desde cualquier carpeta (también desde Git Bash en Windows):
#   wasm-build/build.sh
#
# Variables opcionales:
#   OUT_DIR       carpeta de destino (por omisión <repo>/docs/assets/js/ngspice)
#   DOCKER_ARGS   argumentos extra para "docker build" (p. ej. --no-cache)
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo="$(cd "$here/.." && pwd)"
out_dir="${OUT_DIR:-$repo/docs/assets/js/ngspice}"

# En Git Bash (MSYS), las rutas que empiezan con / se convierten a rutas de
# Windows al pasarlas a programas nativos; docker debe recibirlas tal cual.
export MSYS_NO_PATHCONV=1

# Docker en Windows necesita rutas C:/... y no /c/...
to_docker_path() {
  if command -v cygpath > /dev/null 2>&1; then
    cygpath -m "$1"
  else
    printf '%s\n' "$1"
  fi
}

tmp_out="$(mktemp -d)"
trap 'rm -rf "$tmp_out"' EXIT

echo "Compilando ngspice a WebAssembly (puede tardar varios minutos la primera vez)..."
# shellcheck disable=SC2086
DOCKER_BUILDKIT=1 docker build \
  --target artifacts \
  --output "type=local,dest=$(to_docker_path "$tmp_out")" \
  ${DOCKER_ARGS:-} \
  "$(to_docker_path "$here")"

for f in ngspice.js ngspice.wasm; do
  if [[ ! -s "$tmp_out/$f" ]]; then
    echo "Error: la compilación no produjo $f" >&2
    exit 1
  fi
done

mkdir -p "$out_dir"
cp "$tmp_out/ngspice.js" "$tmp_out/ngspice.wasm" "$out_dir/"

echo "Listo. Archivos copiados a $out_dir:"
ls -l "$out_dir/ngspice.js" "$out_dir/ngspice.wasm"
