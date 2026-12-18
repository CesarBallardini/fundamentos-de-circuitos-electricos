"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 17 (ejemplo_17_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si un circuito o una simulación da alguno de sus valores; las tres
versiones se comparan con el resultado del libro: sus fórmulas cerradas donde las da, y sus valores impresos
(corregidos donde hay errata) con la tolerancia de su redondeo. Los .cir de circuitos resuelven una copia del
circuito por armónica con un .ac; los de señales (17.12 y 17.13) integran el último período de un .tran.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap17'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap17-las-series-de-fourier.md'
EJEMPLOS = range(1, 15)  # el capítulo tiene los ejemplos 17.1 a 17.14
PI = math.pi

# Ejemplo 17.2: fasores an − j·bn de la rampa, con an = ((−1)^n − 1)/(n²π²) y bn = (−1)^(n+1)/(nπ).
_FASORES_17_2 = [((-1) ** n - 1) / (n * PI) ** 2 - 1j * (-1) ** (n + 1) / (n * PI) for n in range(1, 6)]
# Ejemplo 17.10: cn = (e^(2π) − 1)/(2π(1 − jn)).
_C_17_10 = [(math.exp(2 * PI) - 1) / (2 * PI * (1 - 1j * n)) for n in range(5)]

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'a0': 0.5,
            'a1…a5': [0.0] * 5,
            'b1…b5': [2 / PI, 0.0, 2 / (3 * PI), 0.0, 2 / (5 * PI)],
            'φn (n impar) [°]': -90.0,
            'suma hasta n = 11 en t = 1/12 s': 1.0907,  # el pico de Gibbs de los apuntes
        },
        1e-4,
    ),
    # Errata del libro: la figura 17.8b rotula 237.8° la fase de la fundamental; es 237.5°.
    2: (
        {
            'a0': 0.25,
            'a1…a5': [z.real for z in _FASORES_17_2],
            'b1…b5': [-z.imag for z in _FASORES_17_2],
            'A1…A5': [abs(z) for z in _FASORES_17_2],
            'φ1, φ3, φ5 [°]': [180 + math.degrees(math.atan(n * PI / 2)) for n in (1, 3, 5)],
        },
        1e-9,
    ),
    3: ({'a0': 0.0, 'b1…b4': [2 / PI, 2 / PI, 2 / (3 * PI), 0.0]}, 1e-9),
    4: ({'a0': 1 / PI, 'a1…a4': [0.5, 2 / (3 * PI), 0.0, -2 / (15 * PI)], 'bn': 0.0}, 1e-9),
    5: (
        {'a0': 0.0, 'b1…b5': [8 * (-1) ** ((n - 1) // 2) / (n * PI) ** 2 if n % 2 else 0.0 for n in range(1, 6)]},
        1e-9,
    ),
    6: (
        {
            'vo cd [V]': 0.0,
            **{f'A{n} [V]': 4 / math.sqrt(25 + 4 * n**2 * PI**2) for n in (1, 3, 5, 7)},
            **{f'φ{n} [°]': -math.degrees(math.atan(2 * n * PI / 5)) for n in (1, 3, 5, 7)},
        },
        1e-9,
    ),
    7: ({'io cd [A]': 0.25, **{f'Io{n} [A]': (-1) ** n / (2 * (1 + n**2)) for n in range(1, 5)}}, 1e-9),
    # Errata del libro: dice P = 41.5 W como resultado de 40 + 1.247 + 0.05; es 41.30 W.
    8: (
        {
            'Vdc [V]': 20.0,
            'V1 amplitud [V]': 4.994,
            'V1 fase [°]': -77.14,
            'V3 amplitud [V]': 0.9999,
            'V3 fase [°]': -54.05,
            'P [W]': 41.30,
        },
        2e-4,  # el libro redondea a cuatro cifras
    ),
    9: ({'Vrms con n ≤ 4 [V]': 1.649, 'Vrms exacto [V]': math.sqrt(PI / math.tanh(PI))}, 5e-4),
    10: (
        {
            '∣cn∣ (n = 0…4)': [abs(c) for c in _C_17_10],
            'θn (n = 0…4) [°]': [math.degrees(math.atan(n)) for n in range(5)],
            'c2 por integración': _C_17_10[2],
        },
        1e-9,
    ),
    # Errata del libro: dice θn = 90° también para n < 0; es −90°.
    11: (
        {
            'c0': 0.5,
            'c1…c3': [1j / (2 * n * PI) for n in range(1, 4)],
            'θn (n > 0) [°]': 90.0,
            'θn (n < 0) [°]': -90.0,
        },
        1e-9,
    ),
    12: (
        {'f0 [Hz]': 0.5, 'cd [V]': 0.5, **{f'A{n} [V]': 2 / (n * PI) for n in (1, 3, 5, 7)}, 'ψn [°]': 0.0},
        1e-9,
    ),
    # Errata del libro: imprime el paréntesis de i(t) mal; la cd del último período, 9.106 mA, es la de los apuntes.
    13: ({'I amplitud [mA]': 9.549, 'τ [s]': 2.0, 'cd del último período [mA]': 9.106}, 1e-4),
    14: ({'armónica más alta que pasa': 1.0, 'cd de la salida': 0.5, 'b1 de la salida': -1 / PI}, 1e-9),
}

# (rel, abs) de cada .cir. Los .ac por armónica son exactos; 17.12 integra un .tran con paso de 1 ms, y 17.13 promedia
# la corriente de un .tran con paso de 1 µs.
TOLERANCIA_SPICE = {6: (1e-5, 1e-9), 7: (1e-5, 1e-9), 8: (2e-4, 1e-9), 12: (1e-4, 1e-6), 13: (1e-4, 1e-9)}
FACTOR_SI = {'': 1.0, 'V': 1.0, 'A': 1.0, 'mA': 1e-3}


def separar(clave):
    nombre, _, unidad = clave.removesuffix(']').partition(' [')
    return nombre, unidad


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_17_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 17.{n}"' in apuntes, n
    assert set(TOLERANCIA_SPICE) == {n for n in EJEMPLOS if (HERE / f'ejemplo_17_{n}.cir').exists()}
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_17_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_17_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', list(TOLERANCIA_SPICE))
def test_spice(n, cajas):
    esperado, _ = LIBRO[n]
    rel, absoluta = TOLERANCIA_SPICE[n]
    por_nombre = {separar(clave)[0]: clave for clave in esperado}
    medidos = cajas.respuestas_spice(HERE / f'ejemplo_17_{n}.cir')
    assert medidos
    for nombre, valor in medidos.items():
        assert nombre in por_nombre, (n, nombre)
        clave = por_nombre[nombre]
        si = esperado[clave] * FACTOR_SI[separar(clave)[1]]
        assert valor == pytest.approx(si, rel=rel, abs=absoluta), (n, clave)
