"""Pruebas de los archivos sueltos de los ejemplos del libro del apéndice A (ejemplo_A_N.{py,m}).

Cada ejemplo tiene su .py y su .m (ninguno tiene un circuito: son sistemas de ecuaciones, sin .cir); las dos
versiones se comparan con el resultado del libro. Los ejemplos A.2 y A.4 tienen erratas en el texto (el subíndice
de x3 y la expresión de |A|), no en los valores, que se usan tal cual.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'apA'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'apA-ecuaciones-simultaneas-e-inversion-de-matrices.md'
EJEMPLOS = range(1, 5)  # el apéndice tiene los ejemplos A.1 a A.4

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'Δ': 11.0, 'Δ1': 22.0, 'Δ2': -33.0, 'x1': 2.0, 'x2': -3.0}, 1e-9),
    2: ({'Δ': 125.0, 'Δ1': 3700.0, 'Δ2': 3250.0, 'Δ3': 3500.0, 'x1': 29.6, 'x2': 26.0, 'x3': 28.0}, 1e-9),
    3: (
        {
            '|A|': 16.0,
            'A⁻¹ 11': 3 / 16,
            'A⁻¹ 12': -10 / 16,
            'A⁻¹ 21': 1 / 16,
            'A⁻¹ 22': 2 / 16,
            'x1': -4.0,
            'x2': 1.0,
        },
        1e-9,
    ),
    # Errata del libro: escribe |A| = −1(2) + 2(5−5) = −12; el segundo término es 2(−5), porque c22 = −5.
    4: (
        {
            'c11': -2.0,
            'c12': -1.0,
            'c13': -9.0,
            'c21': 2.0,
            'c22': -5.0,
            'c23': 3.0,
            'c31': -2.0,
            'c32': -1.0,
            'c33': 3.0,
            '|A|': -12.0,
            'x1': -1.0,
            'x2': 4.0,
            'x3': 2.0,
            'x1 por eliminación': -1.0,
            'x2 por eliminación': 4.0,
            'x3 por eliminación': 2.0,
        },
        1e-9,
    ),
}


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_A_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo A.{n}"' in apuntes, n
    # Ningún archivo sobrante, y cada snippet de los apuntes apunta a un archivo que existe.
    sueltos = {p.name for p in HERE.glob('ejemplo_A_*.*')}
    assert sueltos == {f'ejemplo_A_{n}.{extension}' for n in EJEMPLOS for extension in ('py', 'm')}
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_A_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_A_{n}.m', esperado, rel=max(rel, 1e-5))
