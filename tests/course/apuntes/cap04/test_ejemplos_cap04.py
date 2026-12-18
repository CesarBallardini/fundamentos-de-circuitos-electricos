"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 4 (ejemplo_4_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata, o con el valor exacto donde el libro lee un gráfico).
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap04'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap04-teoremas-de-circuitos.md'
EJEMPLOS = range(1, 19)  # el capítulo tiene los ejemplos 4.1 a 4.18

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    # Errata del libro: imprime Io = 12/16 A con 12 V; la línea anterior da i2 = vs/76.
    1: ({'Io con 12 V [A]': 12 / 76, 'Io con 24 V [A]': 24 / 76}, 1e-9),
    2: ({'Is para Io = 1 A [A]': 5.0, 'Io [A]': 3.0}, 1e-9),
    3: ({'v [V]': 10.0, 'v por 6 V [V]': 2.0, 'v por 3 A [V]': 8.0}, 1e-9),
    4: ({'io [A]': -8 / 17, 'io por 4 A [A]': 52 / 17, 'io por 20 V [A]': -60 / 17}, 1e-9),
    5: ({'i [A]': 2.0, 'i por 12 V [A]': 2.0, 'i por 24 V [A]': -1.0, 'i por 3 A [A]': 1.0}, 1e-9),
    6: ({'i [A]': 0.4, 'vo [V]': 3.2}, 1e-9),
    7: ({'i [A]': -4.5, 'vx [V]': 7.5}, 1e-9),
    8: (
        {'VTh [V]': 30.0, 'RTh [Ω]': 4.0, 'IL con 6 Ω [A]': 3.0, 'IL con 16 Ω [A]': 1.5, 'IL con 36 Ω [A]': 0.75},
        1e-9,
    ),
    9: ({'VTh [V]': 20.0, 'RTh [Ω]': 6.0}, 1e-9),
    10: ({'VTh [V]': 0.0, 'RTh [Ω]': -4.0, 'i con el circuito [A]': -2.0, 'i con el equivalente [A]': -2.0}, 1e-9),
    11: ({'RN [Ω]': 4.0, 'IN [A]': 1.0, 'isc [A]': 1.0, 'VTh [V]': 4.0}, 1e-9),
    12: ({'RN [Ω]': 5.0, 'IN [A]': 7.0}, 1e-9),
    13: ({'VTh [V]': 22.0, 'RTh [Ω]': 9.0, 'RL [Ω]': 9.0, 'p máx [W]': 13.44}, 1e-3),  # el libro redondea 13.44 W
    # El libro lee del gráfico IN = 3.335 A y GN = 0.17 S; los exactos son 10/3 A y 1/6 S.
    14: ({'VTh [V]': 20.0, 'RTh [Ω]': 6.0, 'IN [A]': 10 / 3, 'GN [S]': 1 / 6}, 1e-9),
    # El libro da la máxima potencia; los 222 µW con 500 Ω y con 2 kΩ son 2000/9 µW, de la misma curva.
    15: (
        {
            'RL de máxima potencia [kΩ]': 1.0,
            'p máx [µW]': 250.0,
            'p con 500 Ω [µW]': 2000 / 9,
            'p con 2 kΩ [µW]': 2000 / 9,
        },
        1e-9,
    ),
    16: ({'vs [V]': 12.4, 'RL [Ω]': 72.0, 'iL [A]': 1 / 6, 'Rs [Ω]': 2.4, 'v con 8 Ω [V]': 9.538}, 1e-4),
    17: ({'Rx [Ω]': 50.0, 'v1/v = v2/v': 0.2}, 1e-9),
    18: ({'RTh [Ω]': 990.0, 'VTh [V]': -77.0, 'I [mA]': -74.76}, 1e-4),  # el libro redondea −74.76 mA
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_4_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_4_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 4.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_4_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_4_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_4_{n}.cir', esperado, rel=max(rel, 1e-6))
