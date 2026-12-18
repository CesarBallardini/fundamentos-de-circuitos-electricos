"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 5 (ejemplo_5_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro. En las netlists el amplificador ideal es una fuente controlada de ganancia
10⁶, que se aparta del ideal en una parte en 10⁵ o menos: la tolerancia de SPICE es al menos 1e-4.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap05'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap05-amplificadores-operacionales.md'
EJEMPLOS = range(1, 14)  # el capítulo tiene los ejemplos 5.1 a 5.13 (el libro rotula el 5.12 «Ejemplo 4.12»)
IDEAL = 1e-4  # tolerancia de las netlists con amplificadores de ganancia 10⁶

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    # El libro da v1 = 20.066667 µV porque redondea una ecuación (200vs = 301v1 − 100vo pasa a 2vs ≃ 3v1 − vo);
    # sin redondear, v1 = 20.05 µV (nota de los apuntes). La ganancia y la corriente no cambian.
    1: ({'v1 [µV]': 20.05, 'vo [V]': -3.9999398, 'vo/vs': -1.9999699, 'i [mA]': 0.19999}, 1e-4),
    2: ({'vo/vs': 9.0, 'io [mA]': 0.65}, 1e-9),
    3: ({'vo [V]': -1.25, 'i [µA]': 50.0}, 1e-9),
    4: ({'vo [V]': -6.0}, 1e-9),
    5: ({'vo1 [V]': -15.0, 'vo2 [V]': 14.0, 'vo [V]': -1.0}, 1e-9),
    6: ({'vo [V]': -8.0, 'io [mA]': -4.8}, 1e-9),
    # Los resistores son los del libro; las tensiones, la comprobación con v1 = 1 V y v2 = 2 V (datos supuestos):
    # vo = −5v1 + 3v2 = 1 V y, en el diseño de dos amplificadores, va = −3v2.
    7: (
        {
            'R1 [kΩ]': 10.0,
            'R2 [kΩ]': 50.0,
            'R3 [kΩ]': 20.0,
            'R4 [kΩ]': 20.0,
            'vo con un amplificador [V]': 1.0,
            'va con dos amplificadores [V]': -6.0,
            'vo con dos amplificadores [V]': 1.0,
        },
        1e-9,
    ),
    # La fórmula es la del libro; los valores, la fórmula con datos supuestos: (20/10)(1 + 20/2)(1.1 − 1) = 2.2 V.
    8: (
        {
            'vo': r'$\dfrac{R_2}{R_1}\left(1+\dfrac{2R_3}{R_4}\right)(v_2-v_1)$',
            'vo por la fórmula [V]': 2.2,
            'vo por análisis nodal [V]': 2.2,
        },
        1e-9,
    ),
    9: ({'va [mV]': 100.0, 'vo [mV]': 350.0, 'io [µA]': 25.0}, 1e-9),
    10: ({'v11 [V]': -3.0, 'v22 [V]': -4.0, 'vo [V]': 8.667}, 1e-4),  # el libro redondea vo a 8.667 V
    # El libro usa el macromodelo uA741 de PSpice, que ngspice no trae; el modelo lineal del 741 da −3.99994 V y
    # 0.199998 mA, a 4 y 5 diezmilésimas de lo impreso.
    11: ({'vo [V]': -3.9983, 'vo/vs': -1.99915, 'i [mA]': 0.1999}, 1e-3),
    12: ({f'−Vo ({N:04b}) [V]': 0.125 * N for N in range(16)}, 1e-9),
    13: ({'Av': 41.0, 'vo [mV]': 246.0}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_5_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_5_{n}.{extension}').exists(), (n, extension)
        assert apuntes.count(f'??? example "Código del ejemplo 5.{n}"') == 1, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_5_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_5_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_5_{n}.cir', esperado, rel=max(rel, IDEAL))
