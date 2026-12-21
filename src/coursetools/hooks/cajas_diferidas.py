"""Hook de MkDocs: el contenido de cada caja «Código del …» o «Desarrollo del …» se carga recién al abrirla.

Las cajas (`??? example "Código del ejemplo N.M"` o `"Código del problema N.M"`, con sus pestañas SPICE, Python y
Octave) eran casi el 90 % del HTML de las páginas: 6.6 MB en las respuestas del capítulo 8. Este hook, después de
convertir cada página a HTML, saca lo que hay dentro de cada caja a un archivo propio, `cajas/<ejemplo-N-M>.html`
junto a la página, y deja en la caja un enlace a ese archivo. docs/assets/js/cajas-diferidas.js lo trae al abrir la
caja y prepara ahí los botones «Ejecutar», el simulador y el de copiar. Sin JavaScript, el enlace abre el archivo.

Lo mismo vale para el desarrollo paso a paso de cada respuesta (`??? note "Desarrollo del problema N.M"`, que escribe
coursetools.generar_respuestas): va a `cajas/desarrollo-problema-N-M.html`, y el script renderiza sus fórmulas al
traerlo.

El Markdown no cambia: las cajas se siguen escribiendo con `--8<--`, y el resaltado de Pygments, las pestañas y los
nombres de archivo quedan como estaban. La búsqueda del sitio ya no indexa el contenido de las cajas.
"""

import html
import re
import unicodedata
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from mkdocs.config.defaults import MkDocsConfig
    from mkdocs.structure.files import Files
    from mkdocs.structure.pages import Page

CAJA = re.compile(
    r'(?P<apertura><details class="(?P<clase>example|note)">\s*'
    r'<summary>(?P<titulo>(?P<tipo>Código|Desarrollo) del (?P<que>[^<]+))</summary>)'
    r'(?P<cuerpo>.*?)(?P<cierre></details>)',
    re.S,
)
# Las cajas que se difieren: (clase de la admonición, primera palabra del título) -> (prefijo del archivo, enlace).
DIFERIDAS = {
    ('example', 'Código'): ('', 'Ver el código'),
    ('note', 'Desarrollo'): ('desarrollo-', 'Ver el desarrollo'),
}


def nombre_de_archivo(que: str) -> str:
    """'ejemplo 13.3' -> 'ejemplo-13-3'; 'problema B.4' -> 'problema-b-4'.

    Sin tildes: 'problema de práctica 3.1' -> 'problema-de-practica-3-1'.
    """
    sin_tildes = unicodedata.normalize('NFKD', que).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', sin_tildes.lower()).strip('-')


def diferir(contenido: str) -> tuple[str, dict[str, str]]:
    """Devuelve el HTML de la página con las cajas vacías y, por archivo, el HTML de cada caja."""
    archivos: dict[str, str] = {}

    def reemplazo(m: re.Match[str]) -> str:
        if (m['clase'], m['tipo']) not in DIFERIDAS:
            return m[0]
        prefijo, texto_enlace = DIFERIDAS[m['clase'], m['tipo']]
        base = prefijo + nombre_de_archivo(m['que'])
        nombre, n = f'{base}.html', 2
        while nombre in archivos:
            nombre, n = f'{base}-{n}.html', n + 1
        titulo = html.escape(m['titulo'], quote=False)
        archivos[nombre] = f'<!DOCTYPE html>\n<meta charset="utf-8">\n<title>{titulo}</title>\n{m["cuerpo"].strip()}\n'
        enlace = f'<p class="caja-diferida"><a href="cajas/{nombre}">{texto_enlace}</a></p>'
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
