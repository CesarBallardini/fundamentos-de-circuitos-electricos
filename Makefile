.DEFAULT_GOAL := help

PDF ?= fundamentos-de-circuitos-electricos-3ed-sadiku.pdf
PDF_UNICODE := book/work/sadiku-unicode.pdf
NGSPICE_IMAGE ?= fundamentos/ngspice-cli
QUARTO_IMAGE ?= fundamentos/quarto
PLAYWRIGHT_IMAGE ?= fundamentos/playwright
# Rutas para los contenedores: en Windows (Git Bash) Docker necesita la forma C:/...
HOST_DIR := $(shell cygpath -m "$(CURDIR)" 2>/dev/null || echo "$(CURDIR)")
DOCKER_RUN := MSYS_NO_PATHCONV=1 docker run --rm
# Quarto y Playwright locales si están instalados (Playwright: npm ci en tools/); si no, las imágenes Docker, que son
# las mismas de CI. DOCKER=1 obliga a usar Docker.
QUARTO := $(if $(filter 1,$(DOCKER)),,$(shell command -v quarto 2>/dev/null))
NODE := $(if $(filter 1,$(DOCKER)),,$(if $(wildcard tools/node_modules/playwright),$(shell command -v node 2>/dev/null)))
# pr-check: rama contra la que busca los archivos cambiados (tools/pr_check.sh).
PR_BASE ?= origin/main
# Argumentos extra de pytest (pr-check pasa -n auto --dist loadfile) y mazos que revisa slides-check (todos si
# está vacío), p. ej. MAZOS="cap13-circuitos-magneticamente-acoplados.html".
PYTEST_ARGS ?=
MAZOS ?=
PPTX_LOOP := for f in cap*.qmd ap*.qmd; do [ -e "$$f" ] || continue; quarto render "$$f" --to pptx --output-dir _pptx || exit 1; done

.PHONY: help install lint format test test-js docs docs-serve octave-lite ejecutar-check precommit pr-check book-unicode \
        book-extract book-check ngspice-image wasm clean quarto-image playwright-image slides slides-serve slides-pptx \
        slides-check letra-cajas letra-medir

help: ## Muestra la lista de objetivos
	@grep -E '^[a-zA-Z0-9_-]+:.*## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*## "}; {printf "\033[36m%-16s\033[0m %s\n", $$1, $$2}'

install: ## Sincroniza el entorno desde el lockfile e instala los hooks de git
	uv sync --all-groups --frozen
	uv run --frozen python -m pre_commit install

lint: ## Verifica formato y reglas de estilo sin modificar archivos
	uv run --frozen ruff check .
	uv run --frozen ruff format --check .

format: ## Corrige formato y reglas de estilo
	uv run --frozen ruff format .
	uv run --frozen ruff check --fix .

test: ngspice-image ## Corre las pruebas: herramientas y ejercicios (Python, Octave y ngspice)
	uv run --frozen pytest $(PYTEST_ARGS)
	@find src tests tools -name __pycache__ -prune -exec rm -rf {} +

docs: octave-lite ## Construye el sitio (--strict: toda advertencia es un error)
	@find docs -name __pycache__ -prune -exec rm -rf {} +
	uv run --frozen mkdocs build --strict

docs-serve: octave-lite ## Sirve el sitio con recarga en vivo en http://127.0.0.1:8000/
	@find docs -name __pycache__ -prune -exec rm -rf {} +
	uv run --frozen mkdocs serve

octave-lite: ## Construye Octave en el navegador (JupyterLite) en .cache/octave-lite/dist si su configuración cambió
	uv run --frozen python -I -X utf8 -m coursetools.construir_octave_lite

test-js: ## Pruebas de JavaScript (node --test, con Playwright y KaTeX de tools/node_modules)
	@test -n "$(NODE)" || { echo 'Hace falta Node con Playwright (npm ci en tools/)'; exit 2; }
	"$(NODE)" --test tests/js/*.test.mjs

# Ejemplo: make ejecutar-check PAGINAS="respuestas/cap02-leyes-basicas/ apuntes/cap02-leyes-basicas/"
ejecutar-check: docs ## Corre en el navegador los bloques de Python y Octave de PAGINAS y compara con la corrida local
	@test -n "$(PAGINAS)" || { echo 'Falta PAGINAS="respuestas/capNN-<tema>/ ..."'; exit 2; }
	@test -n "$(NODE)" || { echo 'Hace falta Node con Playwright (npm ci en tools/)'; exit 2; }
	"$(NODE)" tools/check_ejecutar.mjs site $(PAGINAS)

precommit: ## Corre todos los hooks de pre-commit sobre todos los archivos
	uv run --frozen python -m pre_commit run --all-files

# En un PR, CI no construye el sitio ni revisa las diapositivas (sólo en main): esto va antes de cada commit.
# Corre sólo lo que tocan los cambios de la rama (ver tools/pr_check.sh); TODO=1 corre todo.
pr-check: ## Antes de un commit: pre-commit, pruebas en paralelo, y el sitio y los mazos que cambian
	PR_BASE='$(PR_BASE)' MAKE='$(MAKE)' tools/pr_check.sh

book-unicode: $(PDF_UNICODE) ## Agrega mapas /ToUnicode a las fuentes matemáticas del PDF

$(PDF_UNICODE): $(PDF) src/coursetools/fix_pdf_unicode.py
	@mkdir -p $(@D)
	uv run --frozen python -I -m coursetools.fix_pdf_unicode $(PDF) $@

book-extract: $(PDF_UNICODE) ## Etapa 1: páginas, texto y figuras por capítulo (KEYS="cap03 cap10" limita las claves)
	uv run --frozen python -I -m coursetools.extract_pages $(PDF_UNICODE) book/work docs/libro $(KEYS)

book-check: ## Verifica fórmulas KaTeX e imágenes del libro, los ejercicios y las diapositivas
	tools/check_markdown.sh $$(find docs/libro docs/exercises docs/apuntes -name '*.md' 2>/dev/null | sort) $$(find slides -maxdepth 1 -name '*.qmd' | sort)

ngspice-image: ## Construye la imagen de ngspice de línea de comandos que usan las pruebas
	@docker image inspect $(NGSPICE_IMAGE) >/dev/null 2>&1 || docker build -t $(NGSPICE_IMAGE) tools/ngspice-cli

wasm: ## Compila ngspice a WebAssembly (Docker) y copia ngspice.js y ngspice.wasm a docs/assets/js/ngspice/
	wasm-build/build.sh

quarto-image: ## Construye la imagen de Quarto (con navegador para los diagramas del .pptx)
	@docker image inspect $(QUARTO_IMAGE) >/dev/null 2>&1 || docker build -t $(QUARTO_IMAGE) tools/quarto

playwright-image: ## Construye la imagen de Playwright (Linux) que verifica las diapositivas
	@docker image inspect $(PLAYWRIGHT_IMAGE) >/dev/null 2>&1 || docker build -t $(PLAYWRIGHT_IMAGE) tools/playwright

ifeq ($(QUARTO),)
slides: quarto-image ## Genera las diapositivas HTML (reveal.js) en slides/_site
	$(DOCKER_RUN) -v "$(HOST_DIR)/slides:/slides" -w /slides $(QUARTO_IMAGE) quarto render

slides-serve: quarto-image ## Sirve las diapositivas con recarga en vivo en http://127.0.0.1:4200/
	$(DOCKER_RUN) -it -p 127.0.0.1:4200:4200 -v "$(HOST_DIR)/slides:/slides" -w /slides $(QUARTO_IMAGE) \
	  quarto preview --host 0.0.0.0 --port 4200 --no-browser

slides-pptx: quarto-image ## Genera un .pptx por capítulo en slides/_pptx (para LibreOffice Impress)
	$(DOCKER_RUN) -v "$(HOST_DIR)/slides:/slides" -w /slides $(QUARTO_IMAGE) sh -c '$(PPTX_LOOP)'
else
slides:
	cd slides && quarto render

slides-serve:
	cd slides && quarto preview --port 4200 --no-browser

slides-pptx:
	cd slides && $(PPTX_LOOP)
endif

ifeq ($(NODE),)
slides-check: playwright-image ## Verifica las diapositivas HTML en teléfono, tableta y portátil (capturas en slides/_capturas)
	@mkdir -p slides/_capturas
	$(DOCKER_RUN) --init --ipc=host -v "$(HOST_DIR)/slides/_site:/site:ro" \
	  -v "$(HOST_DIR)/tools/check_slides.mjs:/opt/check/check_slides.mjs:ro" -v "$(HOST_DIR)/slides/_capturas:/out" \
	  -w /opt/check $(PLAYWRIGHT_IMAGE) node check_slides.mjs /site /out $(MAZOS)
else
slides-check:
	@mkdir -p slides/_capturas
	"$(NODE)" tools/check_slides.mjs slides/_site slides/_capturas $(MAZOS)
endif

# La letra de las imágenes propias se revisa con tests/coursetools/test_letra.py contra las cajas que mide esto: se
# miden los MAZOS pedidos (todos si está vacío) en slides/_medidas/ y se funden con tests/coursetools/data/cajas_mazos.json,
# que sólo cambia donde una caja se movió más de medio px (make pr-check lo corre después de slides-check).
letra-cajas: letra-medir ## Mide en slides/_site las cajas de las imágenes propias (tests/coursetools/data/cajas_mazos.json)
	uv run --frozen --group graficas python -I -X utf8 -m coursetools.medir_letra --actualizar slides/_medidas/cajas.json

ifeq ($(NODE),)
letra-medir: playwright-image
	@mkdir -p slides/_medidas
	$(DOCKER_RUN) --init --ipc=host -v "$(HOST_DIR)/slides/_site:/site:ro" \
	  -v "$(HOST_DIR)/tools/medir_mazos.mjs:/opt/check/medir_mazos.mjs:ro" -v "$(HOST_DIR)/slides/_medidas:/out" \
	  -w /opt/check $(PLAYWRIGHT_IMAGE) node medir_mazos.mjs /site /out/cajas.json $(MAZOS)
else
letra-medir:
	"$(NODE)" tools/medir_mazos.mjs slides/_site slides/_medidas/cajas.json $(MAZOS)
endif

clean: ## Borra el sitio construido, las diapositivas generadas y las cachés
	rm -rf site/ .pytest_cache/ .ruff_cache/ .cache/ slides/_site/ slides/_pptx/ slides/_capturas/ slides/_medidas/ slides/.quarto/
	find src tests tools -name __pycache__ -prune -exec rm -rf {} +
