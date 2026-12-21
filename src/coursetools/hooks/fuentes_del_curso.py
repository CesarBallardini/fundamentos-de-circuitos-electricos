"""Hook de MkDocs: publica el código del curso (src/course/) en <parte>/src/, las URL que tenía dentro de docs/.

Las páginas incluyen cada archivo con pymdownx.snippets, y el sitio sirve además los archivos sueltos: los ejercicios
resueltos enlazan a los programas de sus carpetas (exercises/src/cap01/practica_1_7.py), y quien tenga guardada la
dirección de uno la sigue encontrando. src/course/<parte>/<resto> se publica como <parte>/src/<resto>; lo que Python
genera al correr el código (__pycache__/) y los archivos ocultos quedan afuera, como en docs/. También el Markdown
(los desarrollos de las respuestas, desarrollo/problema_N_M.md): las páginas lo incluyen con un snippet, y publicado
MkDocs lo convertiría en una página suelta fuera de la navegación.
"""

import pathlib
from typing import TYPE_CHECKING

from mkdocs.structure.files import File

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from mkdocs.config.defaults import MkDocsConfig
    from mkdocs.structure.files import Files

CURSO = pathlib.Path(__file__).resolve().parents[3] / 'src' / 'course'


def fuentes(curso: pathlib.Path) -> list[tuple[str, pathlib.Path]]:
    """Cada archivo publicable de `curso`, con la ruta que lleva en el sitio, en orden."""
    resultado = []
    for ruta in sorted(curso.rglob('*')):
        partes = ruta.relative_to(curso).parts
        if not ruta.is_file() or ruta.suffix == '.md' or any(p == '__pycache__' or p.startswith('.') for p in partes):
            continue
        parte, *resto = partes
        resultado.append(('/'.join([parte, 'src', *resto]), ruta))
    return resultado


def on_files(files: Files, config: MkDocsConfig, **kwargs: object) -> Files:
    """Agrega al sitio los archivos de src/course/."""
    for destino, ruta in fuentes(CURSO):
        files.append(File.generated(config, destino, abs_src_path=str(ruta)))
    return files
