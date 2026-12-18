"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 16 (ejemplo_16_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve en el tiempo; las tres
versiones se comparan con el resultado del libro. Las respuestas en el tiempo se evalúan en un instante con la
expresión que da el libro; las funciones de transferencia y las matrices se comparan como texto. Los ejemplos que
el libro resuelve en forma literal (16.3, 16.13) se calculan con datos supuestos.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap16'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap16-aplicaciones-de-la-transformada-de-laplace.md'
EJEMPLOS = range(1, 17)  # el capítulo tiene los ejemplos 16.1 a 16.16
REL_SPICE = 1e-4  # el .tran de ngspice, con paso de 1 ms y los impulsos como pulsos de 1 µs

e = math.exp

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'alfa [1/s]': 4.0,
            'omega [rad/s]': math.sqrt(2),
            'amplitud [V]': 3 / math.sqrt(2),
            'vo(0.5 s) [V]': 3 / math.sqrt(2) * e(-2) * math.sin(math.sqrt(2) * 0.5),
        },
        1e-9,
    ),
    2: ({'A [V]': 10.0, 'B [V]': 15.0, 'vo(0+) [V]': 25.0, 'vo(0.5 s) [V]': 10 * e(-0.5) + 15 * e(-1)}, 1e-9),
    # Datos supuestos: R = 2 Ω, L = 1 H, Io = 1 A, Vo = 10 V.
    3: ({'tau [s]': 0.5, 'i final [A]': 5.0, 'i(0.5 s) [A]': (1 - 10 / 2) * e(-1) + 10 / 2}, 1e-9),
    4: ({'K1 (polo −1) [V]': 35.0, 'K2 (polo −2) [V]': -30.0, 'v1(1 s) [V]': 35 * e(-1) - 30 * e(-2)}, 1e-9),
    5: (
        {
            'v1(1 s) [V]': 30 * e(-1) - 30 * e(-2),
            'v2(1 s) [V]': 10 * e(-1) - 10 * e(-2),
            'v3(1 s) [V]': -5 * e(-1) + 10 * e(-2),
            'suma (1 s) [V]': 35 * e(-1) - 30 * e(-2),
        },
        1e-9,
    ),
    6: ({'polo [1/s]': -4.0, 'vo final [V]': 31.25, 'vo(0.5 s) [V]': 31.25 * (1 - e(-2))}, 1e-9),
    7: ({'coeficiente de δ(t)': 10.0, 'h(0.5 s) [1/s]': -40 * e(-0.5) * math.sin(2.0)}, 1e-9),
    8: ({'H(s) [Ω]': '(4s^2 + 16s)/(2s^2 + 12s + 1)'}, 1e-9),
    9: (
        {
            'H(s)': '1/(2s + 3)',
            'impulso: vo(1 s) [V]': 0.5 * e(-1.5),
            'escalón: vo(1 s) [V]': (1 - e(-1.5)) / 3,
            'coseno: vo(1 s) [V]': 24 / 25 * (-e(-1.5) + math.cos(2.0) + 4 / 3 * math.sin(2.0)),
        },
        1e-9,
    ),
    10: ({'A': '[-4 4; -2 0]', 'B': '[0; 2]', 'C': '[1 0]', 'H(s)': '8/(s^2 + 4s + 8)'}, 1e-9),
    # El libro da C y D con fracciones (−2/3, 1/3, 2/3, −1/3); el texto las muestra con seis cifras.
    11: (
        {
            'A': '[-2 -1; 2 -4]',
            'B': '[1 1; 4 0]',
            'C': '[-0.666667 -0.666667; 0.333333 0]',
            'D': '[0.666667 0; 0 -0.333333]',
        },
        1e-9,
    ),
    12: ({'A': '[0 1; -2 -3]', 'B': '[0; 5]', 'C': '[1 0]', 'H(s)': '5/(s^2 + 3s + 2)'}, 1e-9),
    # Datos supuestos: R = 1 Ω, C = 1 F; el polo es (k − 2R)/(R²C).
    13: ({'polo, k de 1 Ω [1/s]': -1.0, 'polo, k de 3 Ω [1/s]': 1.0, 'k límite [Ω]': 2.0}, 1e-9),
    14: (
        {'k límite': 4.0, 'Im p, k de 4 [rad/s]': 1.0, 'Re p, k de 5 [1/s]': 0.5, 'Im p, k de 5 [rad/s]': 0.866},
        1e-4,  # el libro redondea a 0.866
    ),
    15: (
        {
            'C con R de 5 Ω [mF]': 66.67,
            'L con R de 5 Ω [H]': 1.5,
            'C con R de 1 Ω [mF]': 333.3,
            'L con R de 1 Ω [H]': 0.3,
        },
        2e-4,  # el libro redondea a 66.67 mF y 333.3 mF
    ),
    16: ({'C1 [µF]': 2.0, 'C2 [nF]': 5.0}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_16_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_16_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 16.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_16_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_16_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_16_{n}.cir', esperado, rel=max(rel, REL_SPICE))
