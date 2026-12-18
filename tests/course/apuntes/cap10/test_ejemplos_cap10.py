"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 10 (ejemplo_10_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata). Los fasores son de pico, con referencia coseno. Los
ejemplos que también muestra la página de ejercicios resueltos (10.1 a 10.4) imprimen además la suma de las potencias
complejas absorbidas, que es cero.
"""

import cmath
import math
import pathlib
import re

import ejemplo_10_4
import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap10'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap10-analisis-senoidal-en-estado-estable.md'
EJEMPLOS = range(1, 17)  # el capítulo tiene los ejemplos 10.1 a 10.16
SUMA = 'suma de potencias complejas absorbidas [VA]'


def ang(modulo, grados):
    """El fasor modulo∠grados°."""
    return cmath.rect(modulo, math.radians(grados))


# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo (casi siempre, 4 cifras).
LIBRO = {
    # Errata del libro: imprime V2 = 13.91∠198.3° V; es 13.91∠198.43° = 13.91∠−161.57° V.
    1: (
        {
            'V1 [V]': ang(18.97, 18.43),
            'V2 [V]': ang(13.91, -161.57),
            'Ix [A]': ang(7.59, 108.4),
            'ix(t) [A]': r'$7.589\cos(4t + 108.4^\circ)$',  # el libro escribe 7.59
            SUMA: 0j,
        },
        1e-3,
    ),
    2: ({'V1 [V]': ang(25.78, -70.48), 'V2 [V]': ang(31.41, -87.18), SUMA: 0j}, 1e-3),
    3: ({'I2 [A]': ang(6.12, -35.22), 'Io [A]': ang(6.12, 144.78), SUMA: 0j}, 1e-3),
    # El libro opera con I1 redondeado; su resultado con MATLAB, −7.2138 − j6.5655 V, es el exacto.
    4: ({'I1 [A]': ang(3.618, 274.5), 'Vo [V]': ang(9.756, 222.32), SUMA: 0j}, 1e-3),
    5: (
        {
            'Io con la fuente de tensión [A]': -2.353 + 2.353j,
            'Io con la fuente de corriente [A]': -2.647 + 1.176j,
            'Io [A]': -5 + 3.529j,
        },
        1e-3,
    ),
    # Errata del libro: imprime V3 = 2.328∠−80° V y v3 = 2.33 sen(5t + 10°) V; es 2.328∠−77.91° V.
    6: (
        {
            'v1 [V]': -1.0,
            'V2 [V]': ang(2.498, -30.79),
            'V3 [V]': ang(2.328, -77.91),
            'vo(t) [V]': r'$-1 + 2.498\cos(2t - 30.78^\circ) + 2.328\cos(5t - 77.91^\circ)$',
        },
        1e-3,
    ),
    7: ({'Vx [V]': ang(5.519, -28)}, 1e-3),
    8: ({'Zth [Ω]': 6.48 - 2.64j, 'Vth [V]': ang(37.95, 220.31)}, 1e-3),
    9: ({'Vth [V]': -55j, 'Zth [Ω]': 4 - 0.667j, 'IN [A]': ang(13.56, -80.54)}, 1e-3),
    10: ({'ZN [Ω]': 5.0, 'IN [A]': 3 + 8j, 'Io [A]': ang(1.465, 38.48)}, 1e-3),
    11: ({'Vo [V]': ang(1.029, 59.04), 'vo(t) [V]': r'$1.029\cos(1000t + 59.04^\circ)$'}, 1e-3),
    12: ({'G': ang(0.434, 130.6)}, 1e-3),
    # Errata del libro: imprime Io = 3.264∠−37.43° mA (el listado, −3.743E+01 por −3.743E+00); es 3.264∠−3.74° mA.
    13: ({'Vo [V]': ang(1.55, -95.18), 'Io [mA]': ang(3.264, -3.74)}, 1e-3),
    # Errata del libro: imprime V2 = 6.911∠−80.72° V y V1 con −56.74°; son 6.914∠−80.70° V y 2.708∠−56.73° V.
    14: ({'V1 [V]': ang(2.708, -56.73), 'V2 [V]': ang(6.914, -80.70)}, 1e-3),
    15: ({'Ceq [nF]': 101.0}, 1e-9),
    # El libro redondea a 3 cifras: RC = 1.59 µs y C = 159 pF (son 1.5915 µs y 159.15 pF).
    16: ({'RC [µs]': 1.59, 'C [pF]': 159.0, 'Rf [kΩ]': 20.0, 'Rg [kΩ]': 10.0, 'V2/Vo en fo': 1 / 3}, 2e-3),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_10_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_10_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 10.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_10_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_10_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_10_{n}.cir', esperado, rel=max(rel, 1e-6))


def test_ejemplo_10_4_coincide_con_matlab_del_libro():
    # La sesión de MATLAB del libro imprime Vo = −7.2138 − 6.5655i, el valor exacto.
    assert ejemplo_10_4.resolver()['Vo [V]'] == pytest.approx(-7.2138 - 6.5655j, abs=1e-4)
