# Fundamentos de circuitos eléctricos

[![sitio](https://img.shields.io/github/deployments/CesarBallardini/fundamentos-de-circuitos-electricos/github-pages?label=sitio)](https://cesarballardini.github.io/fundamentos-de-circuitos-electricos/)
[![build](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/build.yml?query=branch%3Amain)
[![diapositivas](https://img.shields.io/github/check-runs/CesarBallardini/fundamentos-de-circuitos-electricos/main?nameFilter=diapositivas&label=diapositivas)](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/build.yml?query=branch%3Amain)
[![test](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/test.yml?query=branch%3Amain)
[![check](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/actions/workflows/check.yml?query=branch%3Amain)
[![Python 3.14](https://img.shields.io/badge/python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-%23FE5196?logo=conventionalcommits&logoColor=white)](https://conventionalcommits.org)
[![Material for MkDocs](https://img.shields.io/badge/Material%20for%20MkDocs-526CFE?logo=materialformkdocs&logoColor=white)](https://squidfunk.github.io/mkdocs-material/)

Material de estudio previo al curso *Power Grid Topology Optimization*, sobre el libro de Alexander y Sadiku,
*Fundamentos de circuitos eléctricos*, 3.ª edición en español.

## Contenido

- **Apuntes** (`docs/apuntes/`): los capítulos 1 a 19 y los apéndices A y B, con fórmulas en KaTeX y diagramas en
  Mermaid, todos los ejemplos del libro y los esquemas de sus circuitos. Cada ejemplo del libro tiene una caja
  «Código del ejemplo» con su solución en Python y Octave, y en SPICE si tiene un circuito. Cada errata del libro que
  se encontró está señalada.
- **Diapositivas** (`slides/`): un mazo por capítulo en Quarto reveal.js, para teléfono, tableta y portátil, con notas
  del presentador; también se exportan a `.pptx`.
- **Respuestas** (`docs/respuestas/`): todos los problemas de fin de capítulo, pares e impares, resueltos en Python y
  verificados con pruebas, muchas de ellas en ngspice, cada uno con la figura del libro cuando la tiene y una caja
  «Código del problema» con su solución en Python y Octave, y en ngspice si tiene un circuito. Dos páginas
  reúnen las erratas probables de los enunciados y las del apéndice G, las respuestas impresas del libro.
- **Ejercicios** (`docs/exercises/`): ejemplos de los capítulos 1, 2, 3 y 10 en SPICE, Python y Octave.
- **En el navegador**: ngspice compilado a WebAssembly simula los bloques `spice` dentro de las páginas, y los
  programas de Python (Pyodide) y Octave (JupyterLite) de las cajas de código tienen «Ejecutar» y «Editar». Cada caja
  se carga al abrirla. Dos botones del encabezado ocultan el índice del curso y el de la página
  (`docs/assets/js/ocultar-indices.js`).
- **Libro** (`docs/libro/`): los capítulos convertidos a Markdown; se publican fuera de la navegación.
- **Código** (`src/`): los programas de los ejemplos, los ejercicios y los problemas (`src/course/`), que las
  páginas incluyen y el sitio publica en `<parte>/src/`, y las herramientas que construyen el material
  (`src/coursetools/`, un paquete: `uv run --frozen python -I -X utf8 -m coursetools.<módulo>`). Sus pruebas están
  en `tests/`, con la misma estructura.

El PDF del libro y sus páginas escaneadas no forman parte del repositorio.

## Requisitos

- [uv](https://docs.astral.sh/uv/), que instala Python 3.14 y las dependencias desde `uv.lock`.
- Docker, para las imágenes de Quarto y Playwright, las mismas de CI, cuando no están instalados en la máquina.
- Opcional, para no usar Docker con las diapositivas: [Quarto](https://quarto.org/) 1.10.20 (en Windows,
  `choco install quarto --version 1.10.20 -y`) y Node 24 en el `PATH` con Playwright (`npm ci` y
  `npx playwright install chromium` en `tools/`). `make slides` y `make slides-check` los usan si los encuentran;
  `DOCKER=1` obliga a usar las imágenes. Las fuentes de Windows no son las de Linux, así que el diseño puede diferir
  apenas del de CI, que sigue siendo la referencia.
- ngspice, para las pruebas; en Windows, `choco install ngspice`. Las pruebas usan `ngspice_con`, la versión de
  consola, porque `ngspice.exe` es la gráfica y no escribe en la salida estándar. Sin ngspice en el `PATH` las
  pruebas usan la imagen Docker `fundamentos/ngspice-cli`, mucho más lenta: la suite completa tarda unos 25
  minutos en vez de 3.
- `make`.

`make docs` y `make docs-serve` construyen antes, si hace falta, Octave en el navegador (`make octave-lite`): el sitio
de JupyterLite con GNU Octave en WebAssembly que usan los botones «Ejecutar» de los bloques de Octave. La primera vez
tarda unos 2 min y deja unos 200 MB en `.cache/octave-lite/`; después sólo se reconstruye si cambia
`tools/octave-lite/`. Con `mkdocs serve` a secas el sitio funciona igual, pero los bloques de Octave avisan que la
consola no está disponible. Python corre con Pyodide desde jsDelivr y no necesita nada.

## Uso

```sh
make install       # entorno y hooks de git
make docs-serve    # sitio con recarga en vivo en http://127.0.0.1:8000/
make test          # pruebas de las herramientas, los ejercicios y las respuestas
make test-js       # pruebas de JavaScript de la salida de «Ejecutar» (Node con Playwright: npm ci en tools/)
make lint          # ruff; pyright revisa los tipos de src/coursetools/ y tests/coursetools/ (hook de pre-commit)
make pr-check      # antes de un commit: pre-commit, pruebas, y el sitio y los mazos que cambian (TODO=1: todo)
make ejecutar-check PAGINAS="respuestas/cap02-leyes-basicas/"  # corre en el navegador sus bloques y compara
make slides-serve  # diapositivas con recarga en vivo en http://127.0.0.1:4200/
make slides-check  # verifica las diapositivas en teléfono, tableta y portátil
make letra-cajas   # vuelve a medir las imágenes propias en los mazos (después de make slides; MAZOS="…": algunos)
make slides-pptx   # un .pptx por capítulo en slides/_pptx
make help          # todos los objetivos
```

El sitio se publica en GitHub Pages en cada push a `main`, con las diapositivas en
[`diapositivas/`](https://cesarballardini.github.io/fundamentos-de-circuitos-electricos/diapositivas/). Los `.pptx` se
generan localmente.

## Guías de trabajo

- `tools/APUNTES.md`: cómo se escriben los apuntes.
- `tools/DIAPOSITIVAS.md`: cómo se arman y verifican los mazos.
- `tools/REVISION.md`: cómo se revisa un capítulo contra el libro.
- `tools/RESPUESTAS.md`: cómo se resuelven y prueban los problemas.
- `tools/AGENTES.md`: el protocolo de progreso reanudable de los trabajos largos.
