"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 13 (ejemplo_13_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve (las bobinas acopladas con
L y K; el transformador ideal con un subcircuito de fuentes controladas); las tres versiones se comparan con el
resultado del libro, corregido donde hay errata o donde el libro aproxima.
"""

import cmath
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap13'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap13-circuitos-magneticamente-acoplados.md'
EJEMPLOS = range(1, 18)  # el capítulo tiene los ejemplos 13.1 a 13.17


def fasor(modulo, grados):
    """El fasor módulo∠grados, como lo imprime el libro."""
    return cmath.rect(modulo, math.radians(grados))


# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'I1 [A]': fasor(13.01, -49.39), 'I2 [A]': fasor(2.91, 14.04)}, 1e-3),
    2: ({'I1 [A]': fasor(20.3, 3.5), 'I2 [A]': fasor(8.693, 19)}, 1e-3),
    3: (
        {
            'k': 0.559,
            'I1 [A]': fasor(3.905, -19.4),
            'I2 [A]': fasor(3.254, 160.6),
            'i1(1 s) [A]': -3.389,
            'i2(1 s) [A]': 2.824,
            'w(1 s) [J]': 20.73,
        },
        1e-3,
    ),
    4: ({'ZR [Ω]': fasor(0.14, -51.84), 'Zent [Ω]': fasor(100.14, -53.1), 'I1 [A]': fasor(0.5, 113.1)}, 3e-3),
    5: ({'La [H]': 8.0, 'Lb [H]': 2.0, 'Lc [H]': 2.0}, 1e-9),
    # El libro aproxima 100 − j ≈ 100 y da I2 = j0.06 A, I1 = 0.6 + j0.3 A y Vo = 0.6∠−90° V; aquí, sin aproximar.
    # (La fuente es de 6∠90° V: la figura 13.27 dice 60∠90°, errata.)
    6: ({'I1 [A]': fasor(0.671, 27.14), 'I2 [A]': fasor(0.0600, 90.57), 'Vo [V]': fasor(0.600, -89.43)}, 1e-3),
    7: ({'n': 0.05, 'N1 [vueltas]': 1000.0, 'I1 [A]': 4.0, 'I2 [A]': 80.0}, 1e-9),
    8: ({'I1 [A]': fasor(11.09, 33.69), 'Vo [V]': fasor(110.9, 213.69), 'S [VA]': fasor(1330.8, -33.69)}, 1e-3),
    # Errata del libro en la LTK del lazo 2 (13.9.2); desde (13.9.6) los signos son los correctos.
    9: ({'I2 [A]': -0.7272, 'P 10 Ω [W]': 5.3}, 3e-3),
    10: ({'S dos devanados [VA]': 48.0, 'S autotransformador [VA]': 1008.0}, 1e-9),
    # Errata de la figura 13.44: 80 vueltas abajo (la fuente) y 120 arriba, como toma la solución.
    11: (
        {
            'I1 [A]': fasor(75, -6.87),
            'I2 [A]': fasor(30, -6.87),
            'Io [A]': fasor(45, 173.13),
            'S carga [kVA]': fasor(9, 36.87),
        },
        2e-4,
    ),
    12: (
        {'conexión': 'Y-Δ', 'ILs [A]': 101.0, 'ILp [A]': 292.0, 'VLp [V]': 83.14, 'S por transformador [kVA]': 14.0},
        2e-3,
    ),
    # El libro da I1 = 0.4654∠−70.25° A e I3 = 0.1095∠17.15° A, que no salen de la figura 13.53 (nota «De dónde
    # salen los valores del libro» de los apuntes); aquí, los de la figura. I2 coincide con el libro.
    13: ({'I1 [A]': fasor(0.4173, -72.61), 'I2 [A]': fasor(0.2114, -75.75), 'I3 [A]': fasor(0.2378, 115.69)}, 5e-4),
    # La comprobación por lazos del libro; su PSpice, con k = 0.99999, da V1 = 91.12∠37.92° V.
    14: ({'V1 [V]': fasor(91.1, 37.81), 'V2 [V]': fasor(22.78, -142.19)}, 1e-3),
    15: ({'vL1 (cd) [V]': 0.0, 'VL2 (ca) [V]': 40.0}, 1e-9),
    16: ({'n': 0.25, 'P sin transformador [µW]': 288.0, 'P con transformador [µW]': 1302.0}, 2e-3),
    17: ({'Np [vueltas]': 720.0, 'Ip [A]': 6.729}, 1e-4),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_13_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_13_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 13.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_13_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_13_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_13_{n}.cir', esperado, rel=max(rel, 1e-6))
