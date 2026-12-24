"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 9 (ejemplo_9_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve (un .ac de un punto); las
tres versiones se comparan con el resultado del libro (corregido donde hay errata). Los fasores se comparan como
complejos: la tolerancia relativa acota |obtenido − libro|/|libro|, así que cubre también el redondeo del ángulo.
"""

import cmath
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap09'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap09-senoides-y-fasores.md'
EJEMPLOS = range(1, 16)  # el capítulo tiene los ejemplos 9.1 a 9.15


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados, como los imprime el libro."""
    return cmath.rect(modulo, math.radians(angulo_grados))


# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'Vm [V]': 12.0, 'φ [°]': 10.0, 'ω [rad/s]': 50.0, 'T [s]': 0.1257, 'f [Hz]': 7.958}, 5e-4),
    2: ({'V1 [V]': fasor(10, -130), 'V2 [V]': fasor(12, -100), 'adelanto de v2 sobre v1 [°]': 30.0}, 1e-9),
    3: ({'a) z': fasor(6.91, 12.81), 'b) z': fasor(0.565, -160.13)}, 5e-4),
    4: ({'a) I [A]': fasor(6, -40), 'b) V [V]': fasor(4, 140)}, 1e-9),
    5: ({'a) Im [A]': 5.0, 'a) φ [°]': 126.87, 'b) Vm [V]': 8.0, 'b) φ [°]': 70.0}, 1e-4),
    6: ({'I [A]': fasor(3.218, -56.97), 'Im [A]': 3.218, 'φ [°]': -56.97}, 2e-4),
    7: ({'I [A]': fasor(4.642, 143.2), 'Im [A]': 4.642, 'φ [°]': 143.2}, 1e-4),
    8: ({'I [A]': fasor(2, -45), 'Im [A]': 2.0, 'φ [°]': -45.0}, 1e-9),
    9: ({'I [A]': fasor(1.789, 26.57), 'V [V]': fasor(4.47, -63.43)}, 1e-3),  # el libro da 4.47 V
    10: ({'Zent [Ω]': 3.22 - 11.07j}, 5e-4),
    11: ({'Vo [V]': fasor(17.15, 15.96)}, 2e-4),
    # El libro redondea el paralelo a j0.2 Ω y el ángulo queda en −4.204°; sin redondear es −4.199°.
    12: ({'I [A]': fasor(3.666, -4.204)}, 2e-4),
    13: ({'Vo/Vi': fasor(1 / 3, 90), 'adelanto [°]': 90.0}, 1e-9),
    # El libro redondea: 0.1906∠100°; sin redondear, 0.1905∠99.87°.
    14: ({'Vo/Vi': fasor(0.1906, 100), 'adelanto [°]': 100.0}, 3e-3),
    # Errata del libro: imprime Cx = 2.852 µF para el paralelo; son 2.857 pF (12 pF/4.2).
    15: (
        {
            'Zx [MΩ]': 5.993 - 1.356j,
            'Rx serie [MΩ]': 5.993,
            'Cx serie [pF]': 58.69,
            'Rx paralelo [MΩ]': 6.3,
            'Cx paralelo [pF]': 2.857,
            # Con Vs = 10 V (la del listado de PSpice del libro), los dos puntos medios quedan a 10·4.2/5.2 V.
            'V1 [V]': 10 * 4.2 / 5.2,
            'V2 serie [V]': 10 * 4.2 / 5.2,
            'V2 paralelo [V]': 10 * 4.2 / 5.2,
        },
        5e-4,
    ),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_9_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_9_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 9.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_9_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_9_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_9_{n}.cir', esperado, rel=max(rel, 1e-6))
