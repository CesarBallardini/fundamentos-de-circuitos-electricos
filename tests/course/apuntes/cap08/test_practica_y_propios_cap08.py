"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 8.

Cada uno tiene su .py, su .m y, si ngspice puede calcular lo pedido, su .cir, y su caja en los apuntes; las versiones
se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios),
escritos aquí con sus fórmulas cerradas.
Las netlists son análisis .tran: miden con el paso de tiempo de la simulación, con una tolerancia de 2e-3.
"""

import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap08'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap08-circuitos-de-segundo-orden.md'
E = math.e
exp, cos, sin, sqrt = math.exp, math.cos, math.sin, math.sqrt


def sub(alfa, wd, a, b, t, final=0.0):
    """final + e^(−αt)(a cos ωd·t + b sen ωd·t)."""
    return final + exp(-alfa * t) * (a * cos(wd * t) + b * sin(wd * t))


# Problema de práctica 8.12: dos tramos sobreamortiguados (pulso de 2.4 A de Norton).
S1, S2 = -100 + sqrt(9500), -100 - sqrt(9500)
A1_12 = -2.4 * S2 / (S2 - S1)
A2_12 = -2.4 - A1_12
I2_12 = 2.4 + A1_12 * exp(2 * S1) + A2_12 * exp(2 * S2)
DI2_12 = S1 * A1_12 * exp(2 * S1) + S2 * A2_12 * exp(2 * S2)
B1_12 = (S2 * I2_12 - DI2_12) / (S2 - S1)
B2_12 = I2_12 - B1_12


def i_8_12(t):
    if t <= 2:
        return 2.4 + A1_12 * exp(S1 * t) + A2_12 * exp(S2 * t)
    return B1_12 * exp(S1 * (t - 2)) + B2_12 * exp(S2 * (t - 2))


# Problema de práctica 8.16: el lazo del ejemplo 8.16 (12 V, 4 Ω, 1 µF, 8 mH).
WD_16 = sqrt(1 / (8e-3 * 1e-6) - 250**2)
B_16 = (3e6 - 250 * 12) / WD_16


def g_8_17(t):
    """Respuesta unitaria del suavizador del ejemplo 8.17 (1 Ω, 1 H, 1 F)."""
    if t <= 0:
        return 0.0
    w = sqrt(3) / 2
    return 1 - exp(-t / 2) * (cos(w * t) + sin(w * t) / sqrt(3))


def vo_8_17(t):
    saltos = ((0, 8), (1, -1), (2, -10), (3, 2), (4, 1))
    return sum(altura * g_8_17(t - t0) for t0, altura in saltos)


# Ejemplos propios 8.3, 8.4 y 8.7: barra de 13.2 kV, 50 Hz; banco de 6 Mvar; Scc = 250 MVA.
W = 100 * math.pi
VM = sqrt(2) * 13.2e3 / sqrt(3)
C_BANCO = 6e6 / (W * 13.2e3**2)
LS = 13.2e3**2 / 250e6 / W


def pico_sub(alfa, w0):
    """Instante y valor del máximo de e^(−αt)·sen ωd·t / ωd (respuesta a un impulso de derivada unitaria)."""
    wd = sqrt(w0**2 - alfa**2)
    t = math.atan(wd / alfa) / wd
    return t, exp(-alfa * t) * sin(wd * t) / wd


# Ejemplo propio 8.3: lazo de 20 µH y 0.05 Ω entre dos bancos; Ceq = C/2.
CEQ = C_BANCO / 2
W0_3 = 1 / sqrt(20e-6 * CEQ)
T_3, F_3 = pico_sub(1250, W0_3)
L_MIN = (VM / 6e3) ** 2 * CEQ
# Ejemplo propio 8.4: Rs = Xs/10.
ALFA_4 = 0.1 * W * LS / (2 * LS)
W0_4 = 1 / sqrt(LS * C_BANCO)
WD_4 = sqrt(W0_4**2 - ALFA_4**2)
T_4, F_4 = pico_sub(ALFA_4, W0_4)
K_4 = exp(-ALFA_4 * math.pi / WD_4)
# Ejemplo propio 8.5: 1 mH, 2 mF, 100 A; α = 500 = ωd, de modo que el máximo de e^(−500t)·sen 500t está en π/2000.
CAIDA_5 = 100 * exp(-math.pi / 4) * sin(math.pi / 4)
# Ejemplo propio 8.7: TTR con Ls, 20 nF y R en paralelo.
W0_7 = 1 / sqrt(LS * 20e-9)


def ttr(r):
    alfa = 0.0 if r is None else 1 / (2 * r * 20e-9)
    wd = sqrt(W0_7**2 - alfa**2)
    return 1 + exp(-alfa * math.pi / wd), math.pi / wd


# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_8_1': (
        'problema de práctica 8.1',
        {
            'i(0+) [A]': 2.0,
            'v(0+) [V]': 4.0,
            'di/dt(0+) [A/s]': 50.0,
            'dv/dt(0+) [V/s]': 0.0,
            'i(∞) [A]': 12.0,
            'v(∞) [V]': 24.0,
            'α [Np/s]': 5.0,
            'ω0 [rad/s]': sqrt(50),
            'v(0.2 s) [V]': 24 - 20 * exp(-1) * (cos(1) + sin(1)),
        },
        1e-9,
    ),
    'problema_de_practica_8_2': (
        'problema de práctica 8.2',
        {
            'iL(0+) [A]': -3.0,
            'vC(0+) [V]': 0.0,
            'vR(0+) [V]': 0.0,
            'diL/dt(0+) [A/s]': 0.0,
            'dvC/dt(0+) [V/s]': 10.0,
            'dvR/dt(0+) [V/s]': 0.0,
            'iL(∞) [A]': -1.0,
            'vC(∞) [V]': 10.0,
            'vR(∞) [V]': 10.0,
            'α [Np/s]': 1.25,
            'ω0 [rad/s]': sqrt(2.5),
            'vC(1 s) [V]': sub(1.25, sqrt(0.9375), -10, -2.5 / sqrt(0.9375), 1, final=10),
        },
        1e-9,
    ),
    'problema_de_practica_8_3': (
        'problema de práctica 8.3',
        {
            'α [Np/s]': 1.0,
            'ω0 [rad/s]': 10.0,
            'Re s1,2 [Np/s]': -1.0,
            'ωd [rad/s]': sqrt(99),
            'caso': 'subamortiguado',
        },
        1e-9,
    ),
    'problema_de_practica_8_4': (
        'problema de práctica 8.4',
        {
            'i(0) [A]': 5.0,
            'di/dt(0+) [A/s]': -25.0,
            'α [Np/s]': 2.5,
            'ω0 [rad/s]': 3.0,
            'ωd [rad/s]': sqrt(2.75),
            'B1 [A]': 5.0,
            'B2 [A]': -12.5 / sqrt(2.75),
            'i(0.5 s) [A]': sub(2.5, sqrt(2.75), 5, -12.5 / sqrt(2.75), 0.5),
            'i(1 s) [A]': sub(2.5, sqrt(2.75), 5, -12.5 / sqrt(2.75), 1),
        },
        1e-9,
    ),
    'problema_de_practica_8_5': (
        'problema de práctica 8.5',
        {
            'α [Np/s]': 10.0,
            'ω0 [rad/s]': 10.0,
            'dv/dt(0) [V/s]': -120.0,
            'A1 [V]': 0.0,
            'A2 [V/s]': -120.0,
            'v(0.1 s) [V]': -12 * exp(-1),
            'v(0.3 s) [V]': -36 * exp(-3),
        },
        1e-9,
    ),
    'problema_de_practica_8_6': (
        'problema de práctica 8.6',
        {
            'i(0) [A]': 2.0,
            'dv/dt(0+) [V/s]': -500.0,
            'α [Np/s]': 6.25,
            'ω0 [rad/s]': 5.0,
            's1 [1/s]': -2.5,
            's2 [1/s]': -10.0,
            'A1 [V]': -200 / 3,
            'A2 [V]': 200 / 3,
            'v(0.2 s) [V]': 200 / 3 * (exp(-2) - exp(-0.5)),
        },
        1e-9,
    ),
    'problema_de_practica_8_7': (
        'problema de práctica 8.7',
        {
            'v(0) [V]': 8.0,
            'i(0) [A]': 0.0,
            'v(∞) [V]': 10.0,
            'α [Np/s]': 2.0,
            'ω0 [rad/s]': 4.0,
            'ωd [rad/s]': sqrt(12),
            'A [V]': -2.0,
            'B [V]': -4 / sqrt(12),
            'coeficiente de vR [V]': 8 / sqrt(12),
            'v(0.5 s) [V]': sub(2, sqrt(12), -2, -4 / sqrt(12), 0.5, final=10),
            'vR(0.5 s) [V]': 8 / sqrt(12) * exp(-1) * sin(sqrt(12) / 2),
        },
        1e-9,
    ),
    'problema_de_practica_8_8': (
        'problema de práctica 8.8',
        {
            'ω0 [rad/s]': 1.0,
            'i(∞) [A]': 20.0,
            'amplitud de v [V]': 100.0,
            'i(1 s) [A]': 20 * (1 - cos(1)),
            'v(1 s) [V]': 100 * sin(1),
            'i máxima [A]': 40.0,
        },
        1e-9,
    ),
    'problema_de_practica_8_9': (
        'problema de práctica 8.9',
        {
            'dv/dt(0+) [V/s]': 40.0,
            'di/dt(0+) [A/s]': 10.0,
            'v(∞) [V]': 8.0,
            'i(∞) [A]': 2.0,
            'α [Np/s]': 3.5,
            'ω0 [rad/s]': sqrt(10),
            's1 [1/s]': -2.0,
            's2 [1/s]': -5.0,
            'v: coeficiente de e^(s1·t) [V]': 0.0,
            'v: coeficiente de e^(s2·t) [V]': -8.0,
            'i: coeficiente de e^(s1·t) [A]': 0.0,
            'i: coeficiente de e^(s2·t) [A]': -2.0,
            'v(0.2 s) [V]': 8 * (1 - exp(-1)),
            'i(0.2 s) [A]': 2 * (1 - exp(-1)),
        },
        1e-9,
    ),
    'problema_de_practica_8_10': (
        'problema de práctica 8.10',
        {
            's1 [1/s]': -1.0,
            's2 [1/s]': -6.0,
            'vo(0+) [V]': 0.0,
            'dvo/dt(0+) [V/s]': 10.0,
            'A [V]': 2.0,
            'B [V]': -2.0,
            'vo(0.5 s) [V]': 2 * (exp(-0.5) - exp(-3)),
            'vo(2 s) [V]': 2 * (exp(-2) - exp(-12)),
        },
        1e-9,
    ),
    'problema_de_practica_8_11': (
        'problema de práctica 8.11',
        {
            'τ1 [s]': 0.2,
            'τ2 [s]': 1.0,
            'α [Np/s]': 3.0,
            'ω0 [rad/s]': sqrt(5),
            's1 [1/s]': -1.0,
            's2 [1/s]': -5.0,
            'vo(∞) [V]': 4.0,
            'A1 [V]': -5.0,
            'A2 [V]': 1.0,
            'vo(1 s) [V]': 4 - 5 * exp(-1) + exp(-5),
        },
        1e-9,
    ),
    'problema_de_practica_8_12': (
        'problema de práctica 8.12',
        {
            'α [Np/s]': 100.0,
            'ω0 [rad/s]': sqrt(500),
            's1 [1/s]': S1,
            's2 [1/s]': S2,
            'i final del pulso [A]': 2.4,
            'i(1 s) [A]': i_8_12(1),
            'i(2 s) [A]': i_8_12(2),
            'i(3 s) [A]': i_8_12(3),
            'i(4 s) [A]': i_8_12(4),
        },
        1e-9,
    ),
    'problema_de_practica_8_13': (
        'problema de práctica 8.13',
        {
            't del máximo [s]': math.pi / sqrt(12),
            'v máxima [V]': 10 + 2 * exp(-2 * math.pi / sqrt(12)),
            'v(0.5 s) [V]': sub(2, sqrt(12), -2, -4 / sqrt(12), 0.5, final=10),
            'v(2 s) [V]': sub(2, sqrt(12), -2, -4 / sqrt(12), 2, final=10),
        },
        1e-9,
    ),
    'problema_de_practica_8_14': (
        'problema de práctica 8.14',
        {
            'fuente de tensión [mV]': 50.0,
            'inductor [H]': 3.0,
            'resistor [Ω]': 0.1,
            'capacitor [F]': 4.0,
            'α del original [Np/s]': 1.25,
            'α del dual [Np/s]': 1.25,
            'ω0 del original [rad/s]': 1 / sqrt(12),
            'ω0 del dual [rad/s]': 1 / sqrt(12),
            'iL(∞) del original [mA]': 50.0,
            'vC(∞) del dual [mV]': 50.0,
        },
        1e-9,
    ),
    'problema_de_practica_8_15': (
        'problema de práctica 8.15',
        {
            'fuente de tensión [V]': 2.0,
            'inductor [H]': 0.2,
            'resistor del nodo 2 [Ω]': 0.2,
            'capacitor [F]': 4.0,
            'resistor entre los nodos 1 y 3 [Ω]': 1 / 3,
            'fuente de corriente [A]': 20.0,
            'α del original [Np/s]': 35 / 64,
            'α del dual [Np/s]': 35 / 64,
            'ω0 del original [rad/s]': sqrt(15 / 32),
            'ω0 del dual [rad/s]': sqrt(15 / 32),
        },
        1e-9,
    ),
    'problema_de_practica_8_16': (
        'problema de práctica 8.16',
        {
            'dvC/dt(0+) [V/s]': 3e6,
            'α [Np/s]': 250.0,
            'ωd [rad/s]': WD_16,
            'A [V]': -12.0,
            'B [V]': B_16,
            'vC(50 µs) [V]': sub(250, WD_16, -12, B_16, 50e-6, final=12),
            'vC(100 µs) [V]': sub(250, WD_16, -12, B_16, 100e-6, final=12),
        },
        1e-9,
    ),
    'problema_de_practica_8_17': (
        'problema de práctica 8.17',
        {f'vo({t} s) [V]': vo_8_17(t) for t in range(1, 7)},
        1e-9,
    ),
    'propio_8_3': (
        'ejemplo propio 8.3',
        {
            'Vm [kV]': VM / 1e3,
            'C [µF]': C_BANCO * 1e6,
            'pico nominal [A]': sqrt(2) * 6e6 / (sqrt(3) * 13.2e3),
            'di/dt(0+) [A/µs]': VM / 20e-6 * 1e-6,
            'α [Np/s]': 1250.0,
            'ω0 [rad/s]': W0_3,
            'f0 [Hz]': W0_3 / (2 * math.pi),
            'ζ': 1250 / W0_3,
            'Z0 [Ω]': sqrt(20e-6 / CEQ),
            'Vm/Z0 [kA]': VM / sqrt(20e-6 / CEQ) / 1e3,
            'i pico [kA]': VM / 20e-6 * F_3 / 1e3,
            't del pico [µs]': T_3 * 1e6,
            'tensión final [kV]': VM / 2e3,
            'energía inicial [J]': C_BANCO * VM**2 / 2,
            'energía disipada [J]': C_BANCO * VM**2 / 4,
            'L mínima [µH]': L_MIN * 1e6,
            'reactor [µH]': L_MIN * 1e6 - 20,
            'f con el reactor [kHz]': 1 / (2 * math.pi * sqrt(L_MIN * CEQ)) / 1e3,
        },
        1e-9,
    ),
    'propio_8_4': (
        'ejemplo propio 8.4',
        {
            'Ls [mH]': LS * 1e3,
            'Rs [Ω]': 0.1 * W * LS,
            'α [Np/s]': ALFA_4,
            'ω0 [rad/s]': W0_4,
            'f0 [Hz]': W0_4 / (2 * math.pi),
            'Z0 [Ω]': sqrt(LS / C_BANCO),
            'Vm/Z0 [A]': VM / sqrt(LS / C_BANCO),
            'i máxima [A]': VM / LS * F_4,
            't de i máxima [ms]': T_4 * 1e3,
            'v máxima [kV]': VM * (1 + K_4) / 1e3,
            'v máxima/Vm': 1 + K_4,
            't de v máxima [ms]': math.pi / WD_4 * 1e3,
            'i máxima con −Vm [A]': 2 * VM / LS * F_4,
            'v máxima con −Vm [kV]': VM * (1 + 2 * K_4) / 1e3,
        },
        1e-9,
    ),
    'propio_8_5': (
        'ejemplo propio 8.5',
        {
            'α [Np/s]': 500.0,
            'ω0 [rad/s]': sqrt(5e5),
            'ωd [rad/s]': 500.0,
            'ζ': 1 / sqrt(2),
            'caída máxima [V]': CAIDA_5,
            't de la caída máxima [ms]': math.pi / 2,
            'vo mínima [V]': 800 - CAIDA_5,
            'i máxima [A]': 100 * (1 + exp(-math.pi)),
            't de i máxima [ms]': 2 * math.pi,
            'energía en Rd [J]': 5.0,
            'caída sin Rd [V]': 100 / sqrt(2),
            'Rd crítica [Ω]': 0.5 / sqrt(2),
            'caída crítica [V]': 100 / (2e-3 * E * sqrt(5e5)),
            't de la caída crítica [ms]': 1e3 / sqrt(5e5),
        },
        1e-9,
    ),
    'propio_8_7': (
        'ejemplo propio 8.7',
        {
            'falla [kA]': VM / (W * LS) / 1e3,
            'α [Np/s]': 25000.0,
            'ω0 [rad/s]': W0_7,
            'f0 [kHz]': W0_7 / (2 * math.pi) / 1e3,
            'ζ': 25000 / W0_7,
            'ωd [rad/s]': sqrt(W0_7**2 - 25000**2),
            'v máxima [kV]': VM * ttr(1000)[0] / 1e3,
            'factor de amplitud': ttr(1000)[0],
            't del pico [µs]': ttr(1000)[1] * 1e6,
            'velocidad media [kV/µs]': VM * ttr(1000)[0] / ttr(1000)[1] * 1e-9,
            'factor con R = 300 Ω': ttr(300)[0],
            't del pico con R = 300 Ω [µs]': ttr(300)[1] * 1e6,
            'factor con R = 3000 Ω': ttr(3000)[0],
            't del pico con R = 3000 Ω [µs]': ttr(3000)[1] * 1e6,
            'factor sin R': 2.0,
            't del pico sin R [µs]': ttr(None)[1] * 1e6,
        },
        1e-9,
    ),
}
# Los que no tienen netlist: ngspice no calcula lo pedido (raíces de la ecuación característica, dibujo del dual).
SIN_CIRCUITO = {f'problema_de_practica_8_{n}' for n in (3, 14, 15)}
CON_CIRCUITO = [archivo for archivo in ESPERADO if archivo not in SIN_CIRCUITO]


def test_los_resultados_redondeados_del_libro():
    # Respuestas del libro, con las cifras que imprime.
    assert ESPERADO['problema_de_practica_8_4'][1]['B2 [A]'] == pytest.approx(-7.5378, abs=1e-4)
    assert ESPERADO['problema_de_practica_8_7'][1]['B [V]'] == pytest.approx(-1.1547, abs=1e-4)
    assert ESPERADO['problema_de_practica_8_7'][1]['coeficiente de vR [V]'] == pytest.approx(2.31, abs=5e-3)
    # El libro escribe 267.7 (268 − 0.268, con el coeficiente de vL redondeado); el valor exacto es 268.13.
    assert abs(B_16 - 268.13) < 5e-3
    # Ejemplos propios: los valores que citan los apuntes.
    assert abs(VM / 20e-6 * F_3 - 16746) < 1
    assert abs(VM / LS * F_4 - 2367) < 1
    assert abs(CAIDA_5 - 32.24) < 5e-3
    assert abs(VM * ttr(1000)[0] - 17118) < 1


def test_cada_item_del_inventario_tiene_sus_archivos():
    inventario = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))
    for clave, veredicto in inventario.items():
        clase, numero = clave.split(' ')
        if clase == 'ejemplo':
            continue
        prefijo = 'problema_de_practica' if clase == 'práctica' else 'propio'
        archivo = f'{prefijo}_{numero.replace(".", "_")}'
        assert archivo in ESPERADO, clave
        assert (archivo not in SIN_CIRCUITO) == bool(veredicto['spice']), clave


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert (HERE / f'{archivo}.cir').exists() == (archivo not in SIN_CIRCUITO)
    apuntes = APUNTES.read_text(encoding='utf-8')
    assert f'??? example "Código del {titulo}"' in apuntes
    for ruta in re.findall(rf'--8<-- "([^"]*/{archivo}\.\w+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', CON_CIRCUITO)
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 2e-3))
