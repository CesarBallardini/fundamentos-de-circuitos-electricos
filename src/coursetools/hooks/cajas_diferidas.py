"""Hook de MkDocs: el contenido de cada caja «Código del …» se carga recién cuando el lector la abre.

Las cajas (`??? example "Código del ejemplo N.M"` o `"Código del problema N.M"`, con sus pestañas SPICE, Python y
Octave) eran casi el 90 % del HTML de las páginas: 6.6 MB en las respuestas del capítulo 8. Este hook, después de
convertir cada página a HTML, saca lo que hay dentro de cada caja a un archivo propio, `cajas/<ejemplo-N-M>.html`
junto a la página, y deja en la caja un enlace a ese archivo. docs/assets/js/cajas-diferidas.js lo trae al abrir la
caja y prepara ahí los botones «Ejecutar», el simulador y el de copiar. Sin JavaScript, el enlace abre el archivo.

El Markdown no cambia: las cajas se siguen escribiendo con `--8<--`, y el resaltado de Pygments, las pestañas y los
nombres de archivo quedan como estaban. La búsqueda del sitio ya no indexa el código de las cajas.
"""

import html
import re
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from mkdocs.config.defaults import MkDocsConfig
    from mkdocs.structure.files import Files
    from mkdocs.structure.pages import Page

CAJA = re.compile(
    r'(?P<apertura><details class="example">\s*<summary>(?P<titulo>Código del (?P<que>[^<]+))</summary>)'
    r'(?P<cuerpo>.*?)(?P<cierre></details>)',
    re.S,
)


def nombre_de_archivo(que: str) -> str:
    """'ejemplo 13.3' -> 'ejemplo-13-3'; 'problema B.4' -> 'problema-b-4'."""
    return re.sub(r'[^a-z0-9]+', '-', que.lower()).strip('-')


def diferir(contenido: str) -> tuple[str, dict[str, str]]:
    """Devuelve el HTML de la página con las cajas vacías y, por archivo, el HTML de cada caja."""
    archivos: dict[str, str] = {}

    def reemplazo(m: re.Match[str]) -> str:
        base = nombre_de_archivo(m['que'])
        nombre, n = f'{base}.html', 2
        while nombre in archivos:
            nombre, n = f'{base}-{n}.html', n + 1
        titulo = html.escape(m['titulo'], quote=False)
        archivos[nombre] = f'<!DOCTYPE html>\n<meta charset="utf-8">\n<title>{titulo}</title>\n{m["cuerpo"].strip()}\n'
        enlace = f'<p class="caja-diferida"><a href="cajas/{nombre}">Ver el código</a></p>'
        return f'{m["apertura"]}\n{enlace}\n{m["cierre"]}'

    return CAJA.sub(reemplazo, contenido), archivos


def on_page_content(html_pagina: str, page: Page, config: MkDocsConfig, files: Files, **kwargs: object) -> str:
    """Escribe las cajas de la página en cajas/ junto a ella y las deja vacías en la página."""
    contenido, archivos = diferir(html_pagina)
    if archivos:
        carpeta = Path(page.file.abs_dest_path).parent / 'cajas'
        carpeta.mkdir(parents=True, exist_ok=True)
        for nombre, texto in archivos.items():
            (carpeta / nombre).write_text(texto, encoding='utf-8', newline='\n')
    return contenido
