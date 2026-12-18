"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 6 (ejemplo_6_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro. Donde el libro da una fórmula, el valor esperado en un instante sale de esa
fórmula; en el 6.15 el libro da sólo el circuito, y el esperado es la solución exacta de la ecuación.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap06'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap06-capacitores-e-inductores.md'
EJEMPLOS = range(1, 16)  # el capítulo tiene los ejemplos 6.1 a 6.15

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'q [pC]': 60.0, 'w [pJ]': 600.0}, 1e-9),
    2: ({'i(t) [A]': r'$-0.3\sin 6000t$', 'i máx [A]': 0.3}, 1e-9),
    3: ({'v(t) [V]': '$1-e^{-3000t}$', 'v final [V]': 1.0, 'v(1 ms) [V]': 1 - math.exp(-3)}, 1e-9),
    4: (
        {
            'i en 0 < t < 1 s [mA]': 10.0,
            'i en 1 < t < 3 s [mA]': -10.0,
            'i en 3 < t < 4 s [mA]': 10.0,
            'i en t > 4 s [mA]': 0.0,
        },
        1e-9,
    ),  # fmt: skip
    5: ({'v1 [V]': 4.0, 'v2 [V]': 8.0, 'w1 [mJ]': 16.0, 'w2 [mJ]': 128.0}, 1e-9),
    6: ({'Ceq [µF]': 20.0}, 1e-9),
    7: ({'Ceq [mF]': 10.0, 'q [C]': 0.3, 'v1 [V]': 15.0, 'v2 [V]': 10.0, 'v3 [V]': 5.0}, 1e-9),
    8: ({'v(t) [V]': '$e^{-5t}(1-5t)$', 'w(t) [J]': '$5t^2e^{-10t}$', 't con v = 0 [s]': 0.2}, 1e-9),
    9: (
        {'i(t) [A]': '$2t^3$', 'i(5 s) [A]': 250.0, 'w(5 s) [kJ]': 156.25, 'w por la potencia [kJ]': 156.25},
        1e-9,
    ),
    10: ({'i [A]': 2.0, 'vC [V]': 10.0, 'iL [A]': 2.0, 'wC [J]': 50.0, 'wL [J]': 4.0}, 1e-9),
    11: ({'Leq [H]': 18.0}, 1e-9),
    12: (
        {
            'i1(0) [mA]': 5.0,
            'v(t) [mV]': '$200e^{-10t}$',
            'v1(t) [mV]': '$80e^{-10t}$',
            'v2(t) [mV]': '$120e^{-10t}$',
            'i1(t) [mA]': '$8-3e^{-10t}$',
            'i2(t) [mA]': '$-e^{-10t}$',
            'i1(0.1 s) [mA]': 8 - 3 * math.exp(-1),  # las fórmulas del libro en t = 0.1 s
            'v(0.1 s) [mV]': 200 * math.exp(-1),
        },
        1e-9,
    ),
    # El libro redondea 1/6·10/2 a 0.833; el valor en t = 1 s sale de los coeficientes exactos 5/6 y 1.25.
    13: (
        {'vo(t) [mV]': r'$-0.833\sin 2t-1.25t^2$', 'vo(1 s) [mV]': -5 / 6 * math.sin(2) - 1.25},
        1e-9,
    ),
    14: ({'vo mientras vi sube [V]': -2.0, 'vo mientras vi baja [V]': 2.0}, 1e-9),
    # El libro da sólo el circuito: el esperado es la solución exacta de vo'' + 2vo' + vo = 10 sen 4t (apuntes).
    15: (
        {
            'vo(0.5 s) [V]': -2.8112127115,
            'vo(1 s) [V]': -1.0339787897,
            'vo(2 s) [V]': -1.1522487716,
            'vo(5 s) [V]': -0.6336967611,
        },
        1e-9,
    ),
}
# Tolerancia de las simulaciones de ngspice: los .tran integran con paso finito y los amplificadores tienen ganancia
# 1e6; los .op y las rampas sobre redes de capacitores o inductores dan el valor exacto.
SPICE = {2: 1e-4, 3: 1e-5, 8: 1e-5, 9: 1e-5, 12: 1e-5, 13: 1e-5, 14: 1e-5, 15: 1e-4}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_6_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_6_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 6.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_6_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_6_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_6_{n}.cir', esperado, rel=max(rel, SPICE.get(n, 1e-6)))
