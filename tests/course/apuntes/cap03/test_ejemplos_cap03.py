"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 3 (ejemplo_3_N.{py,m,cir}).

Cada ejemplo tiene su .py, su .m y su .cir; las tres versiones se comparan con el resultado del libro. Los ejemplos
3.8 y 3.9 sólo plantean el sistema en el libro: se comparan con la solución de los apuntes. Los que también muestra
la página de ejercicios resueltos (3.3, 3.10, 3.11) imprimen además la suma de las potencias absorbidas, que es
cero.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap03'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap03-metodos-de-analisis.md'
EJEMPLOS = range(1, 14)  # el capítulo tiene los ejemplos 3.1 a 3.13

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'v1 [V]': 13.33, 'v2 [V]': 20.0, 'i2 [A]': -1.6667, 'i3 [A]': 6.666, 'i5 [A]': 3.333}, 3e-4),
    2: ({'v1 [V]': 4.8, 'v2 [V]': 2.4, 'v3 [V]': -2.4}, 1e-9),
    3: ({'v1 [V]': -7.333, 'v2 [V]': -5.333, 'suma de potencias absorbidas [W]': 0.0}, 1e-4),
    4: ({'v1 [V]': 26.67, 'v2 [V]': 6.667, 'v3 [V]': 173.33, 'v4 [V]': -46.67}, 2e-4),
    5: ({'I1 [A]': 1.0, 'I2 [A]': 1.0, 'I3 [A]': 0.0}, 1e-9),
    6: ({'i1 [A]': 2.25, 'i2 [A]': 0.75, 'i3 [A]': 1.5, 'Io [A]': 1.5}, 1e-9),
    7: ({'i1 [A]': -7.5, 'i2 [A]': -2.5, 'i3 [A]': 3.93, 'i4 [A]': 2.143}, 1e-3),
    # El libro sólo plantea el sistema; la solución es la de los apuntes.
    8: ({'v1 [V]': 13.90, 'v2 [V]': 5.845, 'v3 [V]': 3.348, 'v4 [V]': 7.547}, 1e-3),
    9: ({'i1 [A]': 0.3829, 'i2 [A]': 0.2110, 'i3 [A]': -0.4878, 'i4 [A]': -0.7184, 'i5 [A]': -1.986}, 1e-3),
    10: ({'V1 [V]': 120.0, 'V2 [V]': 81.29, 'V3 [V]': 89.032, 'suma de potencias absorbidas [W]': 0.0}, 1e-4),
    11: ({'i1 [A]': 1.333, 'i2 [A]': 1.333, 'i3 [A]': 2.67, 'suma de potencias absorbidas [W]': 0.0}, 2e-3),
    12: ({'IB [μA]': 165.0, 'IC [mA]': 8.25, 'vo [V]': 5.175}, 1e-9),
    13: ({'I1 [μA]': 13.0, 'I2 [μA]': 9.5, 'vo [V]': 14.575}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_3_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_3_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 3.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_3_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_3_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_3_{n}.cir', esperado, rel=max(rel, 1e-6))
