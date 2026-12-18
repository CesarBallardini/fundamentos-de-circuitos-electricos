"""Hook de MkDocs: pone en <sitio>/octave/ el sitio de JupyterLite con Octave que usan los bloques de Octave.

El sitio lo construye coursetools.construir_octave_lite en .cache/octave-lite/dist/ (make octave-lite). Este hook lo
copia después de cada build, también con mkdocs serve, sin los mapas de fuentes (*.map: unos 50 MB que el navegador
nunca pide). Usa enlaces duros cuando puede, para que la copia sea instantánea; si no, copia.

Si el sitio de Octave no está construido, lo avisa y sigue sin él: los bloques de Octave muestran que la consola no
está disponible. MKDOCS_OCTAVE_OBLIGATORIO=1 (en CI) hace que falte sea un error.
"""

import logging
import os
import shutil
from pathlib import Path
from typing import TYPE_CHECKING

from mkdocs.exceptions import PluginError

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from mkdocs.config.defaults import MkDocsConfig

DIST = Path(__file__).resolve().parents[3] / '.cache' / 'octave-lite' / 'dist'
log = logging.getLogger('mkdocs.hooks.octave_lite')


def _copiar(origen: str, destino: str) -> None:
    """Enlace duro de origen en destino o, si el sistema de archivos no lo permite, una copia."""
    try:
        os.link(origen, destino)
    except OSError:
        shutil.copy2(origen, destino)


def on_post_build(config: MkDocsConfig, **kwargs: object) -> None:
    """Copia el sitio de Octave a <sitio>/octave/."""
    if not (DIST / 'repl' / 'index.html').exists():
        if os.environ.get('MKDOCS_OCTAVE_OBLIGATORIO') == '1':
            raise PluginError(f'Falta el sitio de Octave en {DIST}: correr make octave-lite')
        log.info('Sin Octave en el navegador: falta %s (make octave-lite)', DIST)
        return
    destino = Path(config['site_dir']) / 'octave'
    shutil.rmtree(destino, ignore_errors=True)
    shutil.copytree(DIST, destino, ignore=shutil.ignore_patterns('*.map', '.huella'), copy_function=_copiar)
