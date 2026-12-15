"""Construye el sitio de JupyterLite con GNU Octave que usan los bloques de Octave para ejecutarse en el navegador.

Uso: python tools/construir_octave_lite.py [--forzar]

- Lee la configuración de tools/octave-lite/ (proyecto de uv aparte, environment.yml con xeus-octave y Octave de
  emscripten-forge, empack.yaml con lo que se descarta del paquete de Octave).
- Baja micromamba, con versión y suma SHA-256 fijas, a .cache/octave-lite/bin/ (JupyterLite lo usa para armar el
  entorno del núcleo).
- Construye el sitio en .cache/octave-lite/dist/. El sitio no lleva archivos de contenido: cada bloque le pasa a la
  consola el texto del archivo .m (tools/octave_lite_hook.py lo copia al sitio en octave/ en cada build de MkDocs).
- Si dist/ ya fue construido con la misma configuración (la huella de los archivos de tools/octave-lite/ y de la
  versión de micromamba), no hace nada; --forzar lo construye igual.

Lleva unos 2 min (baja unos 200 MB de paquetes) y deja unos 200 MB en .cache/octave-lite/.
"""

import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = RAIZ / 'tools' / 'octave-lite'
CACHE = RAIZ / '.cache' / 'octave-lite'
DIST = CACHE / 'dist'
HUELLA = DIST / '.huella'
ARCHIVOS_CONFIG = (
    'pyproject.toml',
    'uv.lock',
    '.python-version',
    'environment.yml',
    'empack.yaml',
    'jupyter_lite_config.json',
    'jupyter-lite.json',
)

MICROMAMBA_VERSION = '2.10.0-0'
# Sumas publicadas junto a cada binario en github.com/mamba-org/micromamba-releases (micromamba-<plataforma>.sha256).
MICROMAMBA_SHA256 = {
    'linux-64': '701f39c06f8e6a670a0e186c8479b9e5c0502a2f0cda6cef65d83bdd2875e8bd',
    'win-64': 'f8b4284bd4eb1134122eaf93b3ea6c7be567e596de5829e1a6f478e34e41974a',
}


def plataforma() -> str:
    """Devuelve el nombre de plataforma de micromamba para esta máquina."""
    maquina = platform.machine().lower()
    if sys.platform == 'win32' and maquina in {'amd64', 'x86_64'}:
        return 'win-64'
    if sys.platform.startswith('linux') and maquina in {'amd64', 'x86_64'}:
        return 'linux-64'
    raise SystemExit(f'micromamba: plataforma no prevista ({sys.platform}, {maquina}); agregarla a MICROMAMBA_SHA256')


def huella() -> str:
    """Devuelve la huella de la configuración: cambia si cambia cualquier archivo de tools/octave-lite/."""
    h = hashlib.sha256(MICROMAMBA_VERSION.encode())
    for nombre in ARCHIVOS_CONFIG:
        h.update(nombre.encode())
        h.update((CONFIG / nombre).read_bytes().replace(b'\r\n', b'\n'))
    return h.hexdigest()


def micromamba() -> Path:
    """Devuelve la carpeta con micromamba; lo baja y verifica su suma si no está."""
    plat = plataforma()
    carpeta = CACHE / 'bin'
    destino = carpeta / ('micromamba.exe' if plat == 'win-64' else 'micromamba')
    esperada = MICROMAMBA_SHA256[plat]
    if destino.exists() and hashlib.sha256(destino.read_bytes()).hexdigest() == esperada:
        return carpeta
    url = f'https://github.com/mamba-org/micromamba-releases/releases/download/{MICROMAMBA_VERSION}/micromamba-{plat}'
    print(f'Bajando {url}', flush=True)
    with urllib.request.urlopen(url, timeout=120) as respuesta:  # noqa: S310 (URL https fija)
        datos = respuesta.read()
    obtenida = hashlib.sha256(datos).hexdigest()
    if obtenida != esperada:
        raise SystemExit(f'micromamba: suma SHA-256 {obtenida}, se esperaba {esperada}')
    carpeta.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(datos)
    destino.chmod(0o755)
    return carpeta


def corregir_logos(dist: Path) -> None:
    """En Windows, JupyterLite escribe las rutas de los logos del núcleo con barras invertidas: las pasa a /."""
    for archivo in (dist / 'xeus').rglob('*.json'):
        texto = archivo.read_text(encoding='utf-8')
        if '\\\\' not in texto:
            continue
        datos = json.loads(texto)
        especificaciones = datos if isinstance(datos, list) else [datos]
        for spec in especificaciones:
            recursos = spec.get('resources', {}) if isinstance(spec, dict) else {}
            for clave, valor in recursos.items():
                recursos[clave] = valor.replace('\\', '/')
        archivo.write_text(json.dumps(datos, ensure_ascii=False), encoding='utf-8')


def construir() -> None:
    """Construye el sitio en una carpeta temporal y, si termina bien, reemplaza dist/ por ella."""
    bin_dir = micromamba()
    nueva = CACHE / 'dist-nueva'
    shutil.rmtree(nueva, ignore_errors=True)
    entorno = {k: v for k, v in os.environ.items() if k != 'VIRTUAL_ENV'}  # el entorno es el de tools/octave-lite
    entorno['PATH'] = f'{bin_dir}{os.pathsep}{entorno.get("PATH", "")}'
    entorno['MAMBA_ROOT_PREFIX'] = str(CACHE / 'mamba-root')
    comando = ['uv', 'run', '--frozen', 'jupyter', 'lite', 'build', '--output-dir', str(nueva)]
    print(f'En {CONFIG.relative_to(RAIZ)}: {" ".join(comando)}', flush=True)
    try:
        subprocess.run(comando, cwd=CONFIG, env=entorno, check=True)  # noqa: S603 (comando fijo)
    finally:
        (CONFIG / '.jupyterlite.doit.db').unlink(missing_ok=True)
    if not (nueva / 'repl' / 'index.html').exists():
        raise SystemExit(f'La construcción no dejó {nueva / "repl" / "index.html"}')
    corregir_logos(nueva)
    shutil.rmtree(DIST, ignore_errors=True)
    nueva.rename(DIST)


def main() -> None:
    """Construye el sitio de Octave si la configuración cambió desde la última vez (o con --forzar)."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--forzar', action='store_true', help='construir aunque la configuración no haya cambiado')
    args = parser.parse_args()
    actual = huella()
    if not args.forzar and HUELLA.exists() and HUELLA.read_text(encoding='utf-8').strip() == actual:
        print(f'{DIST.relative_to(RAIZ)} está al día')
        return
    construir()
    HUELLA.write_text(actual + '\n', encoding='utf-8')
    print(f'Listo: {DIST.relative_to(RAIZ)}')


if __name__ == '__main__':
    main()
