"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 15 (ejemplo_15_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m; sólo el 15.14 (un pulso en un circuito RL) tiene circuito y .cir. Las tres
versiones se comparan con el resultado del libro (corregido donde hay errata); las transformadas y las funciones del
tiempo son texto y se comparan tal cual. Como en los problemas, Python y Octave tienen que imprimir las mismas líneas
(también las comprobaciones de comprobar()), y las claves «X por …» tienen que coincidir con X.
"""

import contextlib
import importlib.util
import io
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap15'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap15-introduccion-a-la-transformada-de-laplace.md'
EJEMPLOS = range(1, 17)  # el capítulo tiene los ejemplos 15.1 a 15.16
E = math.e

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'a) F(s)': '1/s', 'b) F(s)': '1/(s + a)', 'c) F(s)': '1'}, 1e-9),
    2: ({'F(s)': 'ω/(s² + ω²)'}, 1e-9),
    3: ({'F(s)': '(s² + s + 4)/(s(s + 2))'}, 1e-9),
    4: ({'F(s)': '(12s² − 16)/(s² + 4)³'}, 1e-9),
    5: ({'G(s)': '10(e^(−2s) − e^(−3s))/s'}, 1e-9),
    6: ({'F(s)': '2(1 − e^(−s) − se^(−s))/(s²(1 − e^(−2s)))'}, 1e-9),
    7: ({'h(0)': 0.0, 'h(∞)': 0.0, 'polos': '−4 ± j3, −3'}, 1e-9),
    8: ({'f(t)': '3 − 5e^(−t) + 3 sen 2t', 'f(1)': 3 - 5 / E + 3 * math.sin(2)}, 1e-9),
    # Errata del libro: imprime −7e^(−3t); el residuo del polo en −3 es C = +7.
    9: (
        {'f(t)': '2 − 8e^(−2t) + 7e^(−3t)', 'f(1)': 2 - 8 * E**-2 + 7 * E**-3, 'A': 2.0, 'B': -8.0, 'C': 7.0},
        1e-9,
    ),
    # Errata del libro: imprime +14e^(−t); el residuo del polo en −1 es B = −14.
    10: (
        {
            'v(t)': '1 − 14e^(−t) + 13e^(−2t) + 22t·e^(−2t)',
            'v(1)': 1 - 14 / E + 13 * E**-2 + 22 * E**-2,
            'A': 1.0,
            'B': -14.0,
            'C': 22.0,
            'D': 13.0,
        },
        1e-9,
    ),
    # h(1) con la forma de seno y coseno del libro, sin el redondeo de 2.108 y 18.43°.
    11: (
        {
            'h(t)': '2e^(−3t) − 2.108e^(−4t)cos(3t − 18.43°)',
            'h(1)': 2 * E**-3 - 2 * E**-4 * math.cos(3) - 2 / 3 * E**-4 * math.sin(3),
            'A': 2.0,
            'B': -2.0,
            'C': -10.0,
            'amplitud 2∣r∣': math.hypot(2, 2 / 3),
            'fase ∠r − 180° [°]': -math.degrees(math.atan(1 / 3)),
        },
        1e-9,
    ),
    12: (
        {
            'y(t)': 'trapecio: 0 hasta 1 s, sube a 2 en 2 s, 2 hasta 3 s, baja a 0 en 4 s',
            'y en t = 1, 1.5, 2, 2.5, 3, 3.5, 4 s': [0.0, 1.0, 2.0, 2.0, 2.0, 1.0, 0.0],
        },
        1e-9,
    ),
    13: ({'y(t)': 't²/2 entre 0 y 1 s; 1/2 después', 'y en t = 0.5, 1, 2 s': [0.125, 0.5, 0.5]}, 1e-9),
    # El .tran de ngspice, con el pulso PWL de flancos de 1 µs, se aparta unas partes en un millón.
    14: (
        {
            'io(t)': '(1 − e^(−t))u(t) − (1 − e^(−(t−2)))u(t − 2)',
            'io(1) [A]': 1 - 1 / E,
            'io(2) [A]': 1 - E**-2,
            'io(3) [A]': (E**2 - 1) * E**-3,
        },
        1e-5,
    ),
    15: ({'v(t)': '1/4 + e^(−2t)/2 + e^(−4t)/4', 'v(1)': 0.25 + E**-2 / 2 + E**-4 / 4}, 1e-9),
    16: ({'y(t)': '−3e^(−2t) + 5e^(−3t)', 'y(1)': -3 * E**-2 + 5 * E**-3}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_15_{n}.cir').exists()]


def modulo(n):
    """El archivo ejemplo_15_N.py, importado por su ruta."""
    spec = importlib.util.spec_from_file_location(f'suelto_cap15_ejemplo_{n}', HERE / f'ejemplo_15_{n}.py')
    cargado = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cargado)
    return cargado


def lineas(texto):
    """[(nombre, valor)] de las líneas «nombre = valor» (el nombre termina en el último « = »)."""
    return [tuple(linea.rsplit(' = ', 1)) for linea in texto.splitlines() if ' = ' in linea]


def numero(texto):
    """Uno o varios números impresos («1.5, -2+3j», con una unidad al final), o None si no es numérico."""
    try:
        return [complex(parte.strip().split(' ')[0]) for parte in texto.split(',')]
    except ValueError:
        return None


def sin_unidad(clave):
    """'io(1) [A]' da 'io(1)'."""
    return re.sub(r' \[[^\]]*\]$', '', clave)


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_15_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 15.{n}"' in apuntes, n
    assert CON_CIRCUITO == [14]
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_15_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_15_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_15_{n}.cir', esperado, rel=max(rel, 1e-6))


@pytest.mark.parametrize('n', list(LIBRO))
def test_python_y_octave_imprimen_lo_mismo(n, cajas):
    salida = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
    with contextlib.redirect_stdout(salida):
        modulo(n).main()
    salida.flush()
    python = lineas(salida.buffer.getvalue().decode('utf-8'))
    octave = lineas(cajas.salida_octave(HERE / f'ejemplo_15_{n}.m'))
    assert [nombre for nombre, _ in python] == [nombre for nombre, _ in octave]
    for (nombre, valor_py), (_, valor_m) in zip(python, octave, strict=True):
        if numero(valor_py) is None:
            assert valor_py == valor_m, nombre
        else:
            assert numero(valor_py) == pytest.approx(numero(valor_m), rel=1e-5, abs=1e-9), nombre


@pytest.mark.parametrize('n', list(LIBRO))
def test_comprobaciones_coinciden(n):
    """Cada clave «X por …» de comprobar() da lo mismo que las demás «X por …» y que X, si X es una magnitud."""
    archivo = modulo(n)
    todo = {sin_unidad(k): v for k, v in {**archivo.resolver(), **archivo.comprobar()}.items()}
    grupos = {}
    for clave, valor in todo.items():
        if ' por ' in clave:
            grupos.setdefault(clave.split(' por ')[0], []).append(valor)
    for base, valores in grupos.items():
        if base in todo:
            valores = [todo[base], *valores]
        for valor in valores[1:]:
            assert valor == pytest.approx(valores[0], rel=1e-7, abs=1e-10), base
