"""Construye el sitio de JupyterLite con GNU Octave que usan los bloques de Octave para ejecutarse en el navegador.

Uso: python tools/construir_octave_lite.py [--forzar]

- Lee la configuración de tools/octave-lite/ (proyecto de uv aparte, environment.yml con xeus-octave y Octave de
  emscripten-forge, empack.yaml con lo que se descarta del paquete de Octave).
- Baja micromamba, con versión y suma SHA-256 fijas, a .cache/octave-lite/bin/ (JupyterLite lo usa para armar el
  entorno del núcleo).
- Baja el paquete de Octave recompilado con todo LAPACK en -O1 (ver OCTAVE_PAQUETE), con suma SHA-256 fija, y lo
  deja en un canal local, .cache/octave-lite/canal/, que va primero en la lista de canales del entorno. Durante la
  construcción lo sirve en http://127.0.0.1: con un canal file://, micromamba desempaqueta bajo una carpeta con la
  ruta entera del canal y en Windows se pasa del largo máximo de ruta.
- Construye el sitio en .cache/octave-lite/dist/. El sitio no lleva archivos de contenido: cada bloque le pasa a la
  consola el texto del archivo .m (tools/octave_lite_hook.py lo copia al sitio en octave/ en cada build de MkDocs).
- Si dist/ ya fue construido con la misma configuración (la huella de los archivos de tools/octave-lite/ y de la
  versión de micromamba), no hace nada; --forzar lo construye igual.

Lleva unos 2 min (baja unos 200 MB de paquetes) y deja unos 200 MB en .cache/octave-lite/.
"""

import argparse
import functools
import hashlib
import http.server
import json
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import threading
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

# Octave 10.3.0 de emscripten-forge vuelto a compilar con todo LAPACK en -O1: flang 20.1.7 compila mal DZSUM1 e
# IZMAX1 con -O2 y -O3, y con ellas rcond de toda matriz compleja de 2×2 o más daba basura (tools/RESPUESTAS.md).
# Misma receta, mismas versiones de cada dependencia y mismo compilador que el paquete publicado
# (octave 10.3.0 pl5321h996e327_3); la receta usada va dentro del paquete, en info/recipe/. LAPACK va enlazado
# dentro de Octave, así que alcanza con este paquete.
OCTAVE_PAQUETE = 'octave-10.3.0-hc286ada_100.tar.bz2'
OCTAVE_SHA256 = '1e75bad4a72ac25743afdd11130c6f5ecd77d7beb921cb901bc97e12740f4455'
OCTAVE_URL = (
    'https://github.com/CesarBallardini/fundamentos-de-circuitos-electricos/releases/download/'
    f'octave-wasm-10.3.0-100/{OCTAVE_PAQUETE}'
)
SUBDIR = 'emscripten-wasm32'


def plataforma() -> str:
    """Devuelve el nombre de plataforma de micromamba para esta máquina."""
    maquina = platform.machine().lower()
    if sys.platform == 'win32' and maquina in {'amd64', 'x86_64'}:
        return 'win-64'
    if sys.platform.startswith('linux') and maquina in {'amd64', 'x86_64'}:
        return 'linux-64'
    raise SystemExit(f'micromamba: plataforma no prevista ({sys.platform}, {maquina}); agregarla a MICROMAMBA_SHA256')


def huella() -> str:
    """Devuelve la huella de la configuración: cambia con los archivos de tools/octave-lite/ o el paquete de Octave."""
    h = hashlib.sha256(MICROMAMBA_VERSION.encode())
    h.update(OCTAVE_SHA256.encode())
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


def sha256_de(archivo: Path) -> str:
    """Devuelve la suma SHA-256 de un archivo, leído por partes."""
    h = hashlib.sha256()
    with archivo.open('rb') as f:
        for parte in iter(lambda: f.read(1 << 20), b''):
            h.update(parte)
    return h.hexdigest()


def canal_local() -> Path:
    """Devuelve el canal local con el paquete de Octave; lo baja y verifica su suma si no está."""
    canal = CACHE / 'canal'
    paquete = canal / SUBDIR / OCTAVE_PAQUETE
    if not (paquete.exists() and sha256_de(paquete) == OCTAVE_SHA256):
        print(f'Bajando {OCTAVE_URL}', flush=True)
        with urllib.request.urlopen(OCTAVE_URL, timeout=600) as respuesta:  # noqa: S310 (URL https fija)
            datos = respuesta.read()
        obtenida = hashlib.sha256(datos).hexdigest()
        if obtenida != OCTAVE_SHA256:
            raise SystemExit(f'{OCTAVE_PAQUETE}: suma SHA-256 {obtenida}, se esperaba {OCTAVE_SHA256}')
        paquete.parent.mkdir(parents=True, exist_ok=True)
        paquete.write_bytes(datos)
    # El índice del canal sale del propio paquete (info/index.json) más su tamaño y sus sumas.
    with tarfile.open(paquete) as tar:
        miembro = tar.extractfile('info/index.json')
        if miembro is None:
            raise SystemExit(f'{OCTAVE_PAQUETE}: no trae info/index.json')
        ficha = json.load(miembro)
    ficha['sha256'] = OCTAVE_SHA256
    ficha['md5'] = hashlib.md5(paquete.read_bytes(), usedforsecurity=False).hexdigest()
    ficha['size'] = paquete.stat().st_size
    indices = {
        SUBDIR: {'info': {'subdir': SUBDIR}, 'packages': {OCTAVE_PAQUETE: ficha}, 'packages.conda': {}},
        'noarch': {'info': {'subdir': 'noarch'}, 'packages': {}, 'packages.conda': {}},
    }
    for subdir, indice in indices.items():
        (canal / subdir).mkdir(parents=True, exist_ok=True)
        (canal / subdir / 'repodata.json').write_text(json.dumps(indice | {'repodata_version': 1}), encoding='utf-8')
    return canal


class SinRegistro(http.server.SimpleHTTPRequestHandler):
    """Sirve archivos sin escribir cada pedido en la salida."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002 (firma de la clase base)
        """No registra los pedidos."""


def servir(canal: Path) -> http.server.ThreadingHTTPServer:
    """Sirve el canal en un puerto libre de 127.0.0.1, en un hilo aparte; quien llama lo cierra con shutdown()."""
    servidor = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(SinRegistro, directory=str(canal)))
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor


def entorno_con_canal(url: str) -> Path:
    """Escribe en la caché una copia de environment.yml con el canal local primero y devuelve su ruta."""
    texto = (CONFIG / 'environment.yml').read_text(encoding='utf-8')
    if texto.count('\nchannels:\n') != 1:
        raise SystemExit('environment.yml: se esperaba una sola línea «channels:»')
    destino = CACHE / 'environment.yml'
    destino.write_text(texto.replace('\nchannels:\n', f'\nchannels:\n  - {url}\n'), encoding='utf-8')
    return destino


def corregir_canal(dist: Path, url_local: str) -> None:
    """Cambia, en los datos del entorno, la dirección local del canal (con un puerto distinto cada vez) por la fija."""
    publicada = OCTAVE_URL.rsplit('/', 1)[0]
    for archivo in (dist / 'xeus').rglob('empack_env_meta.json'):
        texto = archivo.read_text(encoding='utf-8')
        archivo.write_text(texto.replace(url_local, publicada), encoding='utf-8')
    restos = [a for a in (dist / 'xeus').rglob('*.json') if '127.0.0.1' in a.read_text(encoding='utf-8')]
    if restos:
        raise SystemExit(f'Quedó la dirección local del canal en {restos}')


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
    servidor = servir(canal_local())
    url_local = f'http://127.0.0.1:{servidor.server_address[1]}'
    entorno_yml = entorno_con_canal(url_local)
    nueva = CACHE / 'dist-nueva'
    shutil.rmtree(nueva, ignore_errors=True)
    entorno = {k: v for k, v in os.environ.items() if k != 'VIRTUAL_ENV'}  # el entorno es el de tools/octave-lite
    entorno['PATH'] = f'{bin_dir}{os.pathsep}{entorno.get("PATH", "")}'
    entorno['MAMBA_ROOT_PREFIX'] = str(CACHE / 'mamba-root')
    comando = ['uv', 'run', '--frozen', 'jupyter', 'lite', 'build', '--output-dir', str(nueva)]
    comando.append(f'--XeusAddon.environment_file={entorno_yml}')
    print(f'En {CONFIG.relative_to(RAIZ)}: {" ".join(comando)}', flush=True)
    try:
        subprocess.run(comando, cwd=CONFIG, env=entorno, check=True)  # noqa: S603 (comando fijo)
    finally:
        servidor.shutdown()
        (CONFIG / '.jupyterlite.doit.db').unlink(missing_ok=True)
    if not (nueva / 'repl' / 'index.html').exists():
        raise SystemExit(f'La construcción no dejó {nueva / "repl" / "index.html"}')
    corregir_logos(nueva)
    corregir_canal(nueva, url_local)
    shutil.rmtree(DIST, ignore_errors=True)
    nueva.rename(DIST)


def main() -> None:
    """Construye el sitio de Octave si la configuración cambió desde la última vez (o con --forzar)."""
    # Con python -OO no hay docstrings: __doc__ es None y la ayuda queda sin descripción.
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else None)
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
