"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 14 (ejemplo_14_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito cuya simulación da alguno de sus resultados; las
tres versiones se comparan con el resultado del libro (corregido donde hay errata), con la tolerancia relativa que
admite el redondeo impreso. Las mediciones de ngspice (.meas) salen con 6 cifras.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap14'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap14-respuestas-en-frecuencia.md'
EJEMPLOS = range(1, 20)  # el capítulo tiene los ejemplos 14.1 a 14.19

FASES_LIMITE = 'fase en ω → 0 y en ω → ∞ [°]'
PENDIENTES = 'pendientes de la asíntota [dB/década]'

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    # La tabla 14.1 da dos cifras: 0.71, −45°, 0.1 y −84°.
    1: ({'H en ω0': 0.71, 'φ en ω0 [°]': -45.0, 'H en 10ω0': 0.1, 'φ en 10ω0 [°]': -84.0}, 6e-3),
    # En ω = 1 rad/s, Io/Ii = 1 + j0.5 (apuntes, comprobación con las impedancias).
    2: (
        {
            'numerador': [1, 2, 0],
            'denominador': [1, 2, 1],
            'ceros': [0, -2],
            'polos': [-1, -1],
            '|Io/Ii| en 1 rad/s': abs(1 + 0.5j),
            'fase de Io/Ii en 1 rad/s [°]': math.degrees(math.atan(0.5)),
        },
        1e-9,
    ),
    3: ({'K': 10.0, 'esquinas [rad/s]': [2, 10], PENDIENTES: [20, 0, -20], FASES_LIMITE: [90, -90]}, 1e-9),
    4: ({'K': 0.4, 'esquinas [rad/s]': [5, 10], PENDIENTES: [-20, -60, -40], FASES_LIMITE: [-90, -180]}, 1e-9),
    # Erratas del libro: dice ζ = 6 (es 3) e imprime 39.91 dB en ω = 100 (es −39.91 dB).
    5: (
        {
            'K': 0.01,
            'ωn [rad/s]': 10.0,
            'ζ': 3.0,
            'HdB en ω = 0 [dB]': -40.0,
            'HdB en ω = 1 con ζ = 0 [dB]': -36.9,
            'HdB en ω = 100 con ζ = 0 [dB]': -39.91,
        },
        1e-4,
    ),
    6: ({'K': 100.0, 'esquinas [rad/s]': [1, 5, 20], 'coeficiente del numerador': 1e4}, 1e-9),
    # El libro redondea ω1 y ω2 a 49 y 51 krad/s (valen 49.01 y 51.01).
    7: (
        {
            'ω0 [krad/s]': 50.0,
            'ω1 [krad/s]': 49.0,
            'ω2 [krad/s]': 51.0,
            'B [krad/s]': 2.0,
            'Q': 25.0,
            'I en ω0 [A]': 10.0,
            'I en ω1 y ω2 [A]': 7.071,
        },
        3e-4,
    ),
    # Errata del libro: da 3.125 mW en ω1 y ω2; con la fuente de tensión sobre R la potencia es siempre 6.25 mW.
    8: (
        {
            'ω0 [krad/s]': 25.0,
            'Q': 1600.0,
            'B [rad/s]': 15.625,
            'ω1 [rad/s]': 24992.0,
            'ω2 [rad/s]': 25008.0,
            'P en ω0 [mW]': 6.25,
            'P en ω1 y ω2 [mW]': 6.25,
        },
        1e-5,
    ),
    9: ({'ω0 [rad/s]': 2.0}, 1e-9),
    10: ({'H(0)': 1.0, 'H(∞)': 0.0, 'ωc [rad/s]': 742.0}, 5e-4),
    # f1, f2 y B: las frecuencias de media potencia de los elementos hallados (apuntes).
    11: (
        {'L [H]': 0.2387, 'C [µF]': 2.653, 'f0 [Hz]': 200.0, 'f1 [Hz]': 156.16, 'f2 [Hz]': 256.16, 'B [Hz]': 100.0},
        2e-4,
    ),
    # El libro calcula Ri con Rf redondeada a 1.59 kΩ (397.5 Ω; sin redondear, 397.9 Ω).
    12: ({'Rf [kΩ]': 1.59, 'Ri [Ω]': 397.5, 'H(0)': -4.0}, 1.5e-3),
    # El libro aproxima por 1 el segundo factor en 250 Hz y redondea: sin aproximar, |H| = 7.634 en las dos.
    13: (
        {
            'C2 [nF]': 31.83,
            'C1 [nF]': 2.65,
            'Rf/Ri': 10.83,
            'Rf [kΩ]': 108.3,
            '|H| en 250 Hz': 0.7071 * 10.829,
            '|H| en 3000 Hz': 0.7071 * 10.791,
        },
        4e-3,
    ),
    14: (
        {
            'Km': 1e4,
            'Kf': math.pi * 1e5,
            "L1' [mH]": 58.82,
            "L2' [mH]": 24.35,
            "C1' [pF]": 243.5,
            "C2' [pF]": 588.2,
            '|H| en 50 kHz': 0.35346,  # apuntes: la escalera escalada, la del prototipo en 1 y en 2 rad/s
            '|H| en 100 kHz': 0.03120,
        },
        1e-4,
    ),
    # Errata del libro: H = 1/(9 + j16π × 10⁻³) sin la frecuencia; con f, H(0) = 1/9 y fc = 9/(16π × 10⁻³).
    15: ({'H(0)': 1 / 9, 'fc [Hz]': 179.05}, 1e-5),
    16: ({'ω0 [krad/s]': 5.0, 'f0 [Hz]': 795.8}, 5e-5),
    # f0: la resonancia de cada capacitor hallado con la bobina (apuntes).
    17: (
        {
            'C en 1600 kHz [nF]': 9.9,
            'C en 540 kHz [nF]': 86.9,
            'f0 con la C menor [kHz]': 1600.0,
            'f0 con la C mayor [kHz]': 540.0,
        },
        1e-3,
    ),
    # El libro calcula C con L redondeada a 0.616 H (69.36 nF; sin redondear, 69.35 nF).
    # f0, f1 y f2 con L y C: la resonancia y la media potencia de los elementos hallados (apuntes).
    18: (
        {
            'B [rad/s]': 973.89,
            'L [H]': 0.616,
            'C [nF]': 69.36,
            'f0 con L y C [Hz]': 770.0,
            'f1 con L y C [Hz]': 696.39,
            'f2 con L y C [Hz]': 851.39,
        },
        3e-4,
    ),
    # El corte de cada rama con el elemento hallado (apuntes).
    19: ({'C [µF]': 10.61, 'L [µH]': 382.0, 'fc del pasaaltas [kHz]': 2.5, 'fc del pasabajas [kHz]': 2.5}, 1e-4),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_14_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_14_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 14.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_14_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_14_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_14_{n}.cir', esperado, rel=max(rel, 1e-6))
