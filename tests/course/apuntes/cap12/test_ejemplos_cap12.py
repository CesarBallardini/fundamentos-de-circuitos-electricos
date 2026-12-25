"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 12 (ejemplo_12_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata), con la tolerancia que admite su redondeo. Los
fasores se comparan como complejos: la tolerancia relativa vale para el módulo de la diferencia.
"""

import cmath
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap12'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap12-circuitos-trifasicos.md'
EJEMPLOS = range(1, 16)  # el capítulo tiene los ejemplos 12.1 a 12.15


def f(modulo, angulo_grados):
    """Fasor del libro, en forma polar."""
    return cmath.rect(modulo, math.radians(angulo_grados))


# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'Van adelanta a Vcn [°]': 120.0, 'Vcn adelanta a Vbn [°]': 120.0, 'secuencia': 'acb'}, 1e-9),
    2: ({'ZY [Ω]': 15 + 6j, 'Ia [A]': f(6.81, -21.8), 'Ib [A]': f(6.81, -141.8), 'Ic [A]': f(6.81, 98.2)}, 1e-3),
    # El libro da Ia = 33.53 A por la delta y 33.54 A por fase; las otras dos, 33.53 A.
    3: (
        {
            'IAB [A]': f(19.36, 13.43),
            'IBC [A]': f(19.36, -106.57),
            'ICA [A]': f(19.36, 133.43),
            'Ia [A]': f(33.54, -16.57),
            'Ib [A]': f(33.53, -136.57),
            'Ic [A]': f(33.53, 103.43),
            'Ia por fase [A]': f(33.54, -16.57),
        },
        1e-3,
    ),
    4: (
        {
            'IAB [A]': f(13.2, 36.87),
            'IBC [A]': f(13.2, -83.13),
            'ICA [A]': f(13.2, 156.87),
            'Ia [A]': f(22.86, 6.87),
            'Ib [A]': f(22.86, -113.13),
            'Ic [A]': f(22.86, 126.87),
        },
        1e-3,
    ),
    # Errata del libro: imprime Ib = 2.57∠−178° A; Ia∠−120° = 2.57∠−182° = 2.57∠178° A.
    5: ({'Van [V]': f(121.24, -30), 'Ia [A]': f(2.57, -62), 'Ib [A]': f(2.57, 178), 'Ic [A]': f(2.57, 58)}, 1e-3),
    # El libro redondea Ia a 6.81 A; escribe SL = (1392 = j1113) VA, con = por +.
    6: (
        {
            'S fuente [VA]': -(2087 + 834.6j),
            'S carga [VA]': 1392 + 1113j,
            'S línea [VA]': 695.6 - 278.3j,
            'suma de potencias absorbidas [VA]': 0.0,
        },
        1e-3,
    ),
    7: ({'S [VA]': 6935.13, 'fp': 0.8075}, 1e-4),
    # El libro redondea QC a 41.4 kvar y obtiene C = 635.5 pF (635.7 pF sin redondear).
    8: (
        {
            'S [VA]': 90e3 + 85e3j,
            'fp': 0.727,
            'IL [mA]': 297.82,
            'Ia [mA]': f(297.82, -43.36),
            'Ib [mA]': f(297.82, -163.36),
            'Ic [mA]': f(297.82, 76.64),
            'QC [kvar]': 41.4,
            'QC por capacitor [kvar]': 13.8,
            'C [pF]': 635.5,
            'fp con el banco': 0.9,
        },
        1e-3,
    ),
    # El libro da In = 10.06∠178.4° A (178.47° sin redondear): de ahí la tolerancia.
    9: (
        {'Ia [A]': f(6.667, 0), 'Ib [A]': f(8.944, 93.43), 'Ic [A]': f(10, -66.87), 'In [A]': f(10.06, 178.4)},
        2e-3,
    ),
    # El libro redondea las corrientes: SL = 6480 − j2156 VA (6480 − j2160 VA sin redondear).
    10: (
        {
            'Ia [A]': f(56.78, 0),
            'Ib [A]': f(25.46, 135),
            'Ic [A]': f(42.75, -155.1),
            'S carga [VA]': 6480 - 2156j,
            'S fuente [VA]': -6480 + 2156j,
        },
        1e-3,
    ),
    11: ({'IaA [A]': f(2.35, -36.2), 'VAB [V]': f(169.9, 30.81), 'IAC [A]': f(1.357, -66.2)}, 1e-3),
    # Errata del libro: imprime Iab = 5.595∠−177.2° A; su salida de PSpice dice 5.959.
    12: ({'Iab [A]': f(5.959, -177.2), 'IbB [A]': f(9.106, 168.5), 'IBC [A]': f(5.5, 172.5)}, 1e-3),
    13: (
        {'W1 [W]': 667.0, 'W2 [W]': 800.0, 'W3 [W]': 600.0, 'PT [W]': 2067.0, 'PT por resistores [W]': 2067.0},
        1e-3,
    ),
    14: (
        {
            'PT [W]': 3660.0,
            'Pp [W]': 1220.0,
            'QT [var]': 935.3,
            'Qp [var]': 311.77,
            'θ [°]': 14.33,
            'fp': 0.9689,
            'Ip [A]': 5.723,
            'Zp [Ω]': f(38.44, 14.33),
        },
        1e-3,
    ),
    # El libro redondea IL a 12 A (12.009 A) y arrastra ese redondeo a las lecturas.
    15: ({'IL [A]': 12.0, 'P1 [W]': 980.48, 'P2 [W]': 2478.1, 'PT [W]': 3459.0, 'QT [var]': 2594.0}, 1e-3),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_12_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_12_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 12.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_12_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_12_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_12_{n}.cir', esperado, rel=max(rel, 1e-6))
