#!/usr/bin/env bash
# Lo que va antes de cada commit (make pr-check): en un PR, CI no construye el sitio ni revisa las diapositivas.
# Corre sólo lo que tocan los cambios de la rama desde PR_BASE (por defecto origin/main), con lo que aún no está en
# un commit y lo nuevo:
#
# 1. pre-commit sobre esos archivos, salvo no-commit-to-branch (xargs los reparte en tandas si no entran en una
#    línea de comandos de Windows);
# 2. las pruebas, siempre, en paralelo (pytest-xdist; cada archivo de pruebas en un mismo proceso, para que los
#    lotes de Octave de una carpeta corran una sola vez);
# 3. las pruebas de JavaScript (make test-js), si cambió un script del sitio, de tools/ o de tests/js/;
# 4. el sitio (make docs), si cambió algo de lo que lo construye;
# 5. las diapositivas, si cambió algo de lo que las genera: se generan todas (nunca un mazo suelto dentro de
#    slides/) y se revisan sólo los mazos cambiados, o todos si cambió algo común (_quarto.yml, estilo.scss, una
#    imagen fuera de img/capNN/, check_slides.mjs, medir_mazos.mjs o la imagen de Quarto);
# 6. con las diapositivas, las cajas de las imágenes propias en esos mazos (make letra-cajas): si alguna se movió
#    más de medio px, tests/coursetools/data/cajas_mazos.json cambia y la prueba de la letra se repite con ella
#    (falla si un texto queda bajo 16 px en el portátil).
#
# TODO=1 corre todo, como antes: todas las pruebas, el sitio y todos los mazos.
set -euo pipefail

make=${MAKE:-make}
base=$(git merge-base "${PR_BASE:-origin/main}" HEAD)
mapfile -t cambiados < <(
  { git diff --name-only --diff-filter=d "$base"; git ls-files --others --exclude-standard; } | sort -u
)
todo=${TODO:-0}

hay() { [ "$todo" = 1 ] || printf '%s\n' "${cambiados[@]}" | grep -q -E "$1"; }

echo "pr-check: ${#cambiados[@]} archivos cambiados desde $(git rev-parse --short "$base")"

echo '== pre-commit'
if [ ${#cambiados[@]} -gt 0 ]; then
  # no-commit-to-branch no va: revisar no es hacer un commit, y en main se revisa antes de crear la rama.
  printf '%s\n' "${cambiados[@]}" \
    | SKIP="${SKIP:+$SKIP,}no-commit-to-branch" xargs -r -d '\n' uv run --frozen python -m pre_commit run --files
else
  echo 'ningún archivo cambiado'
fi

echo '== pruebas'
"$make" test PYTEST_ARGS='-n auto --dist loadfile'

echo '== pruebas de JavaScript'
if hay '^(docs/assets/js/|tools/[a-z_]+\.mjs$|tools/package|tests/js/)'; then
  "$make" test-js
else
  echo 'sin cambios que las afecten: no se corren'
fi

echo '== sitio'
# src/: el código del curso que incluyen las páginas, los hooks y el constructor de Octave en el navegador.
sitio='^(docs/|mkdocs\.yml$|src/|tools/octave-lite/'
if hay "$sitio|pyproject\.toml$|uv\.lock$)"; then
  "$make" docs
else
  echo 'sin cambios que lo afecten: no se construye'
fi

echo '== diapositivas'
if ! hay '^(slides/|tools/quarto/|tools/check_slides\.mjs$|tools/medir_mazos\.mjs$)'; then
  echo 'sin cambios que las afecten: no se generan'
  exit 0
fi
"$make" slides
# Un .qmd cambiado o una imagen de img/capNN/ (o img/apX/) señalan su mazo; cualquier otro cambio en slides/ o en
# lo que las revisa, todos (la lista vacía de mazos es «todos»).
mazos=()
if [ "$todo" != 1 ]; then
  for f in "${cambiados[@]}"; do
    case $f in
      slides/*.qmd) mazos+=("$(basename "$f" .qmd).html") ;;
      slides/img/*/*)
        q=$(compgen -G "slides/$(cut -d/ -f3 <<<"$f")-*.qmd" | head -1 || true)
        if [ -n "$q" ]; then mazos+=("$(basename "$q" .qmd).html"); else mazos=(); break; fi
        ;;
      slides/* | tools/quarto/* | tools/check_slides.mjs | tools/medir_mazos.mjs) mazos=(); break ;;
    esac
  done
  mapfile -t mazos < <(printf '%s\n' "${mazos[@]}" | sort -u | grep -v '^$' || true)
fi
echo "mazos a revisar: ${mazos[*]:-todos}"
"$make" slides-check MAZOS="${mazos[*]}"

echo '== letra de las imágenes propias'
# Se vuelven a medir las cajas de las imágenes propias en los mazos revisados y en todo mazo que muestre una imagen
# propia cambiada (la red de tres barras de cap10 sale también en otros mazos). La lista vacía sigue siendo «todos».
letra=("${mazos[@]}")
if [ ${#mazos[@]} -gt 0 ]; then
  for f in "${cambiados[@]}"; do
    case $f in
      slides/img/*/grafica-*.png | slides/img/*/esquema-*.png)
        while IFS= read -r q; do
          letra+=("$(basename "$q" .qmd).html")
        done < <(grep -l -F "${f#slides/}" slides/*.qmd || true)
        ;;
    esac
  done
  mapfile -t letra < <(printf '%s\n' "${letra[@]}" | sort -u)
fi
cajas=tests/coursetools/data/cajas_mazos.json
antes=$(sha256sum "$cajas")
"$make" letra-cajas MAZOS="${letra[*]}"
if [ "$(sha256sum "$cajas")" != "$antes" ]; then
  echo "$cajas cambió (entra en el commit); la prueba de la letra, con las cajas nuevas:"
  uv run --frozen --group graficas pytest tests/coursetools/test_letra.py -q -p no:xdist
fi
