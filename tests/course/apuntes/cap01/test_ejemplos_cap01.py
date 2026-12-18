"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 1 (ejemplo_1_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve (1.7 y 1.10); las tres
versiones se comparan con el resultado del libro (corregido donde hay errata). Los ejemplos que también muestra la
página de ejercicios resueltos (1.7 y 1.10) imprimen además la suma de las potencias absorbidas, que es cero.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap01'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap01-conceptos-basicos.md'
EJEMPLOS = range(1, 11)  # el capítulo tiene los ejemplos 1.1 a 1.10

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'q [C]': -7.369e-16}, 1e-4),
    2: ({'i(0.5 s) [mA]': 10 * math.pi}, 1e-9),  # el libro: 10π = 31.42 mA
    3: ({'Q [C]': 5.5}, 1e-9),
    4: ({'Δq [C]': 20.0, 'v [V]': 115.0}, 1e-9),
    # El libro imprime 53.48 W en a); 75 cos² 0.18π da 53.47 W.
    5: ({'a) p [W]': 53.47, 'b) p [kW]': -6.396}, 1e-4),
    6: ({'w [kJ]': 720.0, 'w (en Wh) [Wh]': 200.0}, 1e-9),
    7: (
        {'p1 [W]': -100.0, 'p2 [W]': 60.0, 'p3 [W]': 48.0, 'p4 [W]': -8.0, 'suma de potencias absorbidas [W]': 0.0},
        1e-9,
    ),
    8: ({'i [mA]': -0.16, 'Vo [kV]': 25.0}, 1e-9),
    # Errata del libro: imprime un costo medio de 10.2 centavos/kWh; 72/700 da 10.29.
    9: ({'factura [USD]': 72.0, 'costo medio [centavos/kWh]': 10.29}, 1e-3),
    10: (
        {'i8 [A]': 0.25, 'v1 [V]': 2.0, 'i1 [A]': -1.5, 'i3 [A]': 1.25, 'suma de potencias absorbidas [W]': 0.0},
        1e-9,
    ),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_1_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_1_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 1.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_1_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_1_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_1_{n}.cir', esperado, rel=max(rel, 1e-6))
