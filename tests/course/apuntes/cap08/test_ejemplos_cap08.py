"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 8 (ejemplo_8_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata). Los .cir son análisis transitorios: miden con
.meas los valores en 0+ (a los 100 ns de la maniobra, que el .cir hace en 1 ns), los finales y los de algunos
instantes, y ωd entre dos cruces de un nivel.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap08'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap08-circuitos-de-segundo-orden.md'
EJEMPLOS = range(1, 18)  # el capítulo tiene los ejemplos 8.1 a 8.17

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'i(0+) [A]': 2.0,
            'v(0+) [V]': 4.0,
            'di/dt(0+) [A/s]': 0.0,
            'dv/dt(0+) [V/s]': 20.0,
            'i(∞) [A]': 0.0,
            'v(∞) [V]': 12.0,
        },
        1e-9,
    ),
    2: (
        {
            'iL(0+) [A]': 0.0,
            'vC(0+) [V]': -20.0,
            'vR(0+) [V]': 4.0,
            'diL/dt(0+) [A/s]': 0.0,
            'dvC/dt(0+) [V/s]': 2.0,
            'dvR/dt(0+) [V/s]': 2 / 3,
            'iL(∞) [A]': 1.0,
            'vC(∞) [V]': -20.0,
            'vR(∞) [V]': 4.0,
        },
        1e-9,
    ),
    3: (
        {'α [Np/s]': 5.0, 'ω0 [rad/s]': 1.0, 's1 [1/s]': -0.101, 's2 [1/s]': -9.899, 'caso': 'sobreamortiguado'},
        1e-3,  # el libro redondea las raíces a tres decimales
    ),
    # i(0.1 s) e i(0.2 s): la fórmula del libro en esos instantes (los apuntes los comparan con la simulación).
    4: (
        {
            'i(0) [A]': 1.0,
            'v(0) [V]': 6.0,
            'α [Np/s]': 9.0,
            'ω0 [rad/s]': 10.0,
            'ωd [rad/s]': 4.359,
            'B1 [A]': 1.0,
            'B2 [A]': 0.6882,
            'i(0.1 s) [A]': 0.48670,
            'i(0.2 s) [A]': 0.19345,
        },
        1e-4,
    ),
    5: (
        {
            'A1 (R = 1.923 Ω) [V]': -0.2083,
            'A2 (R = 1.923 Ω) [V]': 5.208,
            'A1 (R = 5 Ω) [V]': 5.0,
            'A2 (R = 5 Ω) [V/s]': -50.0,
            'B1 (R = 6.25 Ω) [V]': 5.0,
            'B2 (R = 6.25 Ω) [V]': -6.667,
            # Las fórmulas del libro en 0.05 s (la netlist las compara con la simulación).
            'v(0.05 s) (R = 1.923 Ω) [V]': -0.2083 * math.exp(-0.1) + 5.208 * math.exp(-2.5),
            'v(0.05 s) (R = 5 Ω) [V]': (5 - 50 * 0.05) * math.exp(-0.5),
            'v(0.05 s) (R = 6.25 Ω) [V]': (5 * math.cos(0.3) - 6.667 * math.sin(0.3)) * math.exp(-0.4),
        },
        1e-3,  # el libro redondea a cuatro cifras, y R = 1.923 Ω no da α = 26 exacto
    ),
    # El libro redondea ω0 = 353.6 a 354 y con ese valor obtiene −5.156 y 30.16; con ω0 exacto, −5.178 y 30.18.
    6: (
        {
            'i(0) [A]': -0.5,
            'v(0) [V]': 25.0,
            'dv/dt(0) [V/s]': 0.0,
            'α [Np/s]': 500.0,
            'ω0 [rad/s]': 354.0,
            's1 [1/s]': -854.0,
            's2 [1/s]': -146.0,
            'A1 [V]': -5.156,
            'A2 [V]': 30.16,
        },
        5e-3,
    ),
    7: (
        {
            'i(0) (R = 5 Ω) [A]': 4.0,
            'v(0) (R = 5 Ω) [V]': 4.0,
            'A1 (R = 5 Ω) [V]': -64 / 3,
            'A2 (R = 5 Ω) [V]': 4 / 3,
            'i(0) (R = 4 Ω) [A]': 4.8,
            'v(0) (R = 4 Ω) [V]': 4.8,
            'A1 (R = 4 Ω) [V]': -19.2,
            'A2 (R = 4 Ω) [V/s]': -19.2,
            'i(0) (R = 1 Ω) [A]': 12.0,
            'v(0) (R = 1 Ω) [V]': 12.0,
            'B1 (R = 1 Ω) [V]': -12.0,
            'B2 (R = 1 Ω) [V]': 21.69,
            'v(∞) [V]': 24.0,
        },
        1e-3,  # el libro redondea 21.69
    ),
    8: (
        {
            'i(0) [A]': 4.0,
            'v(0) [V]': 15.0,
            'di/dt(0) [A/s]': 0.75,
            'α [Np/s]': 6.25,
            'ω0 [rad/s]': 2.5,
            's1 [1/s]': -11.978,
            's2 [1/s]': -0.5218,
            'A [A]': 0.0655,
            'i(∞) [A]': 4.0,
            'iR, término en s1 [A]': 0.785,  # el libro lo calcula con A ya redondeado; exacto, 0.784
            'iR, término en s2 [A]': -0.0342,
        },
        2e-3,
    ),
    9: (
        {
            'i(0+) [A]': 0.0,
            'v(0+) [V]': 12.0,
            'di/dt(0+) [A/s]': 0.0,
            'dv/dt(0+) [V/s]': -12.0,
            'i(∞) [A]': 2.0,
            'v(∞) [V]': 4.0,
            's1 [1/s]': -2.0,
            's2 [1/s]': -3.0,
            'A1 [V]': 12.0,
            'A2 [V]': -4.0,
            'B1 [A]': -6.0,
            'B2 [A]': 4.0,
        },
        1e-9,
    ),
    10: (
        {
            's1 [1/s]': -3.0,
            's2 [1/s]': -10.0,
            'vo(0+) [V]': 0.0,
            'dvo/dt(0+) [V/s]': 14.0,
            'vo(∞) [V]': 0.0,
            'A [V]': 2.0,
            'B [V]': -2.0,
            'i1(∞) [A]': 7 / 3,
        },
        1e-9,
    ),
    11: (
        {
            'α [Np/s]': 1.0,
            'ω0 [rad/s]': math.sqrt(5),
            'ωd [rad/s]': 2.0,
            'vo(∞) [mV]': 10.0,
            'A [mV]': -10.0,
            'B [mV]': -5.0,
        },
        1e-9,
    ),
    # Errata del libro: imprime v(1) = −3.552 V; la suma −2.483 + 0.0001 + 6 da 3.517 V.
    12: (
        {
            'A1 [V]': -6.75,
            'A2 [V]': 0.75,
            'v(1 s) [V]': 3.517,
            'v(2 s) [V]': 5.086,
            'v(3 s) [V]': 2.147,
            'v(4 s) [V]': 0.790,
        },
        1e-3,  # el libro redondea a tres decimales
    ),
    # i(1 s): la fórmula del libro, 4.8e^(−t) − 0.8e^(−6t), en t = 1 s.
    13: (
        {
            'i(0) [A]': 4.0,
            'v(0) [V]': 0.0,
            'α [Np/s]': 3.5,
            'ω0 [rad/s]': math.sqrt(6),
            's1 [1/s]': -1.0,
            's2 [1/s]': -6.0,
            'A1 [A]': 4.8,
            'A2 [A]': -0.8,
            'i(1 s) [A]': 4.8 * math.exp(-1) - 0.8 * math.exp(-6),
        },
        1e-9,
    ),
    14: ({'fuente de corriente [A]': 6.0, 'resistor [Ω]': 0.5, 'capacitor [F]': 2.0, 'inductor [mH]': 10.0}, 1e-9),
    15: (
        {
            'fuente de corriente [A]': 10.0,
            'inductor [H]': 2.0,
            'capacitor [F]': 5.0,
            'resistor [Ω]': 1 / 20,
            'fuente de tensión [V]': 3.0,
        },
        1e-9,
    ),
    16: (
        {
            'i(0) [A]': 3.0,
            'vC(0) [V]': 0.0,
            'di/dt(0+) [A/s]': 0.0,
            'i(∞) [A]': 0.0,
            'vC(∞) [V]': 12.0,
            'α [Np/s]': 250.0,
            'ω0 [rad/s]': 11180.0,
            'A [A]': 3.0,
            'B [A]': 0.0671,
            't0 [µs]': 140.5,
            'vL(t0) [V]': -259.0,
        },
        2e-3,  # el libro redondea a tres o cuatro cifras
    ),
    # El libro sólo da la curva de PSpice (figura 8.57): los valores son los del cálculo exacto, que la siguen.
    17: (
        {'vo(1 s) [V]': 1.3611994, 'vo(2 s) [V]': 5.4395016, 'vo(3 s) [V]': 5.5103747, 'vo(4 s) [V]': 1.8461118},
        1e-7,
    ),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_8_{n}.cir').exists()]
# Tolerancia de ngspice cuando es mayor que la del redondeo del libro: el .tran integra con su paso y su reltol,
# y ngspice imprime los resultados de .meas con seis cifras.
TOLERANCIA_SPICE = {4: 1e-4, 10: 1e-5, 11: 1e-4, 13: 1e-4, 17: 1e-4}


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_8_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 8.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_8_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_8_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_8_{n}.cir', esperado, rel=max(rel, TOLERANCIA_SPICE.get(n, 1e-6)))
