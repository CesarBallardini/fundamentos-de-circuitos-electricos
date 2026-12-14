"""Utilidades de prueba de los ejercicios: correr netlists en ngspice y bloques %!test en Octave.

ngspice: se usa el binario `ngspice` del PATH o, si no está, la imagen Docker `fundamentos/ngspice-cli`
(tools/ngspice-cli/Dockerfile). Octave: `octave-cli` del PATH o la instalación de Chocolatey en Windows.
Si falta la herramienta, la prueba se omite con el motivo; nunca se da por buena sin correr.
"""

import glob
import os
import pathlib
import re
import shutil
import subprocess
import sys

import pytest

HERE = pathlib.Path(__file__).resolve().parent
NGSPICE_IMAGE = os.environ.get('NGSPICE_IMAGE', 'fundamentos/ngspice-cli')


# En Windows, ngspice.exe es la versión gráfica y no escribe en stdout; ngspice_con.exe es la de consola.
NGSPICE_NAMES = ('ngspice_con', 'ngspice')


def _ngspice_command():
    for name in NGSPICE_NAMES:
        if shutil.which(name):
            return [name, '-b']
    docker = shutil.which('docker')
    if docker:
        probe = subprocess.run([docker, 'image', 'inspect', NGSPICE_IMAGE], capture_output=True)
        if probe.returncode == 0:
            return [
                docker,
                'run',
                '--rm',
                '-i',
                '--entrypoint',
                'sh',
                NGSPICE_IMAGE,
                '-c',
                'cat > /tmp/c.cir && ngspice -b /tmp/c.cir',
            ]
    return None


def _octave_command():
    found = shutil.which('octave-cli')
    if found:
        return found
    if sys.platform == 'win32':
        candidates = sorted(glob.glob(r'C:\Program Files\GNU Octave\Octave-*\mingw64\bin\octave-cli.exe'))
        if candidates:
            return candidates[-1]
    return None


def correr_spice(netlist):
    """Corre la netlist con un bloque .control que imprime todos los vectores; devuelve {nombre: valor}.

    La netlist trae su análisis: `.op` (valores reales), `.ac` con un único punto de frecuencia (valores
    complejos, que ngspice imprime como `re,im`) o `.tran`, que devuelve sólo los resultados de las líneas `.meas tran`
    de la netlist (con el nombre de cada medición). Los nodos numéricos, que ngspice escribe `v(1)`, se devuelven por
    su nombre (`1`), igual que los demás nodos.
    """
    command = _ngspice_command()
    if command is None:
        pytest.skip('ngspice no está disponible (ni en el PATH ni la imagen Docker fundamentos/ngspice-cli)')
    text = pathlib.Path(netlist).read_text(encoding='utf-8')
    analysis = re.search(r'(?im)^\s*\.(op|ac\b.*|tran\b.*)\s*$', text)
    if analysis is None:
        raise AssertionError(f'{netlist}: falta el análisis (.op, .ac o .tran)')
    transitorio = analysis.group(1).lower().startswith('tran')
    if transitorio and not re.search(r'(?im)^\s*\.meas(ure)?\s+tran\b', text):
        raise AssertionError(f'{netlist}: un .tran necesita al menos una línea .meas tran')
    # Un .ac con líneas .meas ac (un barrido) devuelve sólo las mediciones, igual que un .tran.
    medir = transitorio or bool(re.search(r'(?im)^\s*\.meas(ure)?\s+ac\b', text))
    body = re.sub(r'(?im)^\s*\.(op|ac\b.*|tran\b.*|end)\s*$', '', text)
    imprimir = '' if medir else 'print all\n'
    deck = f'{body.rstrip()}\n.control\nset numdgt=10\n{analysis.group(1)}\n{imprimir}.endc\n.end\n'
    if command[0] in NGSPICE_NAMES:
        tmp = HERE / '_tmp_ngspice.cir'
        tmp.write_text(deck, encoding='utf-8')
        try:
            out = subprocess.run([*command, str(tmp)], capture_output=True, text=True, timeout=60)
        finally:
            tmp.unlink(missing_ok=True)
    else:
        out = subprocess.run(command, input=deck, capture_output=True, text=True, timeout=120)
    number = r'[-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?'
    values = {}
    # Una medición puede terminar con su instante o su frecuencia («at= 1.0e-03»); un vector de .op o .ac, no.
    # Sin saltos de línea dentro de la cola: si no, una medición se come el renglón siguiente.
    cola = r'(?:[ \t]+\S[^\n]*)?' if medir else r'\s*'
    for name, real, imag in re.findall(rf'^\s*(\S+)\s*=\s*({number})(?:,\s*({number}))?{cola}$', out.stdout, re.M):
        if medir and name.lower() == 'stack':  # «Stack = 0 bytes.», el resumen final de ngspice
            continue
        node = re.fullmatch(r'v\((.+)\)', name.lower())
        key = node.group(1) if node else name.lower()
        values[key] = complex(float(real), float(imag)) if imag else float(real)
    if not values:
        raise AssertionError(f'ngspice no devolvió resultados:\n{out.stdout}\n{out.stderr}')
    return values


def correr_octave_tests(archivo):
    """Corre los bloques %!test del archivo .m con Octave; falla si alguno no pasa."""
    octave = _octave_command()
    if octave is None:
        pytest.skip('Octave no está disponible')
    path = pathlib.Path(archivo).resolve()
    script = f"addpath('{path.parent.as_posix()}'); exit(!test('{path.stem}', 'quiet', stdout));"
    out = subprocess.run(
        [octave, '--no-gui', '--quiet', '--eval', script], capture_output=True, text=True, timeout=300
    )
    if out.returncode != 0:
        pytest.fail(f'Octave: fallaron los %!test de {path.name}\n{out.stdout}\n{out.stderr}')


@pytest.fixture
def spice():
    """Fixture: la función correr_spice(netlist)."""
    return correr_spice


@pytest.fixture
def octave_tests():
    """Fixture: la función correr_octave_tests(archivo.m)."""
    return correr_octave_tests
