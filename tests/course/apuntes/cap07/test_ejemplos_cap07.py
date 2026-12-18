"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 7 (ejemplo_7_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata). Las respuestas que son funciones del tiempo se
comparan como texto (la fórmula que imprime cada archivo); sus valores numéricos (τ, valores inicial y final) van
en claves aparte, que el .cir mide con un análisis .tran.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap07'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap07-circuitos-de-primer-orden.md'
EJEMPLOS = range(1, 23)  # el capítulo tiene los ejemplos 7.1 a 7.22

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'R_eq [Ω]': 4.0,
            'τ [s]': 0.4,
            'vC(t) [V]': '$15e^{-2.5t}$',
            'vx(t) [V]': '$9e^{-2.5t}$',
            'ix(t) [A]': '$0.75e^{-2.5t}$',
            'vx(0) [V]': 9.0,
            'ix(0) [A]': 0.75,
        },
        1e-9,
    ),
    2: ({'v(0) [V]': 15.0, 'τ [s]': 0.2, 'v(t) [V]': '$15e^{-5t}$', 'wC(0) [J]': 2.25}, 1e-9),
    # El libro escribe i = 10e^(−(2/3)t) A e ix = −1.667e^(−(2/3)t) A; ix(0+) = −5/3 A.
    3: (
        {
            'R_Th [Ω]': 1 / 3,
            'τ [s]': 1.5,
            'i(t) [A]': '$10e^{-0.6667t}$',
            'ix(t) [A]': '$-1.667e^{-0.6667t}$',
            'ix(0+) [A]': -5 / 3,
        },
        1e-9,
    ),
    4: ({'i(0) [A]': 6.0, 'τ [s]': 0.25, 'i(t) [A]': '$6e^{-4t}$'}, 1e-9),
    5: (
        {
            'i(0) [A]': 2.0,
            'vo(0−) [V]': 6.0,
            'io(0−) [A]': 0.0,
            'τ [s]': 1.0,
            'i(t) [A]': '$2e^{-t}$',
            'vo(t) [V]': '$4e^{-t}$',
            'io(t) [A]': '$-0.6667e^{-t}$',
            'vo(0+) [V]': 4.0,
            'io(0+) [A]': -2 / 3,
        },
        1e-9,
    ),
    6: (
        {
            'v(t) [V]': '$10[u(t-2) - u(t-5)]$',
            'dv/dt [V/s]': r'$10[\delta(t-2) - \delta(t-5)]$',
            'v(3.5) [V]': 10.0,
            'v(6) [V]': 0.0,
        },
        1e-9,
    ),
    7: ({'v(t) [V]': '$5r(t) - 5r(t-2) - 10u(t-2)$', 'v(1) [V]': 5.0, 'v(3) [V]': 0.0}, 1e-9),
    8: ({'g(t)': '$3 - 5u(t) + 2r(t-1)$', 'g(-1)': 3.0, 'g(0.5)': -2.0, 'g(3)': 2.0}, 1e-9),
    # Errata del libro: trunca e·sen 1 = 2.28736 a 2.2873 y escribe −2.0885; el valor es −2.08859.
    9: ({'a)': 10.0, 'b)': -2.0886}, 1e-4),
    10: (
        {
            'v(0) [V]': 15.0,
            'v(∞) [V]': 30.0,
            'τ [s]': 2.0,
            'v(t) [V]': '$30 - 15e^{-0.5t}$',
            'v(1) [V]': 20.902,
            'v(4) [V]': 27.97,
        },
        1e-4,  # el libro redondea v(1) y v(4)
    ),
    11: (
        {
            'v, t < 0 [V]': 10.0,
            'i, t < 0 [A]': -1.0,
            'τ [s]': 5 / 3,
            'v(t), t > 0 [V]': '$20 - 10e^{-0.6t}$',
            'i(t), t > 0 [A]': '$1 + e^{-0.6t}$',
            'i(0+) [A]': 2.0,
            'v(∞) [V]': 20.0,
            'i(∞) [A]': 1.0,
        },
        1e-9,
    ),
    12: ({'i(0) [A]': 5.0, 'i(∞) [A]': 2.0, 'τ [s]': 1 / 15, 'i(t) [A]': '$2 + 3e^{-15t}$'}, 1e-9),
    # El libro redondea i(4) a 4 A y escribe 1.273 en lugar de 1.271 en la segunda exponencial.
    13: (
        {
            'τ1 [s]': 0.5,
            'i(t), 0 < t < 4 [A]': '$4 - 4e^{-2t}$',
            'i(4) [A]': 3.9987,
            'τ2 [s]': 15 / 22,
            'i(t), t > 4 [A]': '$2.727 + 1.271e^{-1.467(t-4)}$',
            'i(2) [A]': 3.93,
            'i(5) [A]': 3.02,
        },
        1e-3,  # el libro redondea i(2) e i(5) a tres cifras
    ),
    14: ({'τ [s]': 0.1, 'v(t) [V]': '$3e^{-10t}$', 'vo(t) [V]': '$12e^{-10t}$', 'vo(0+) [V]': 12.0}, 1e-9),
    15: ({'vo(0+) [V]': 2.0, 'vo(∞) [V]': 7.0, 'τ [s]': 0.05, 'vo(t) [V]': '$7 - 5e^{-20t}$'}, 1e-9),
    16: (
        {
            'V_Th [V]': -2.5,
            'R_Th [kΩ]': 5.0,
            'τ [s]': 0.01,
            'vo(t) [V]': '$2.5(e^{-100t} - 1)u(t)$',
            'vo(∞) [V]': -2.5,
        },
        1e-9,
    ),
    17: ({'i(∞) [A]': 2.0, 'τ [s]': 0.5, 'i(t) [A]': '$2(1 - e^{-2t})$'}, 1e-9),
    18: ({'v(0) [V]': -8.0, 'v(∞) [V]': 10.0, 'τ [s]': 1.0, 'v(t) [V]': '$10 - 18e^{-t}$'}, 1e-9),
    19: ({'τ mínimo [s]': 0.15, 'τ máximo [s]': 0.4, 't0 [s]': 0.4046}, 2e-4),  # el libro redondea t0
    20: (
        {
            'a) i carga máx [mA]': 40.0,
            'b) t carga [s]': 60.0,
            'c) i descarga máx [A]': 20.0,
            'd) w [J]': 57.6,
            'e) p media [W]': 480.0,
        },
        1e-9,
    ),
    21: ({'i(∞) [mA]': 80.0, 'τ [ms]': 0.2, 'td [ms]': 0.1962}, 3e-4),  # el libro redondea td
    22: ({'I [A]': 3.0, 'w [mJ]': 27.0, 'v [kV]': 18.0}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_7_{n}.cir').exists()]


def tolerancia_spice(n, rel):
    """Un .tran mide con el paso de tiempo de la simulación: 2e-3; un .op, 1e-6 (o la del libro, si es mayor)."""
    transitorio = re.search(r'(?im)^\s*\.tran\b', (HERE / f'ejemplo_7_{n}.cir').read_text(encoding='utf-8'))
    return max(rel, 2e-3 if transitorio else 1e-6)


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_7_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 7.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_7_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_7_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_7_{n}.cir', esperado, rel=tolerancia_spice(n, rel))
