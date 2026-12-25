"""Ejemplo propio 14.1: el filtro antialiasing de una unidad de medición fasorial (datos supuestos).

Muestreo de 48 muestras por ciclo de 50 Hz (fs = 2400 Hz, Nyquist 1200 Hz) y un pasabajas Butterworth de segundo
orden con fc = 400 Hz: H(f) = 1/(1 + j√2 f/fc − (f/fc)²), con |H| = 1/√(1 + (f/fc)⁴). a) Atenuación en 1200 Hz y
en 2350 Hz (la frecuencia que se confundiría con 50 Hz), contra la asíntota de −40 dB/década y contra un filtro de
primer orden con el mismo corte. b) Ganancia y fase en 50 Hz, y la fase en 49.5 y 50.5 Hz. c) Realización como RLC
en serie con la salida en C = 1 µF: L = 1/(ωn²C) y R = 2ζ√(L/C), con ωn = 2π·400 y ζ = 1/√2.

Resultado de los apuntes: −19.14 dB en 1200 Hz (asíntota −19.08 dB), −30.76 dB en 2350 Hz (primer orden −15.5 dB),
ganancia 0.99988 y fase −10.18° en 50 Hz, −10.08° y −10.28° en 49.5 y 50.5 Hz, L = 158.31 mH, R = 562.70 Ω.
"""

import cmath
import math
import sys

from scipy.optimize import brentq

FC = 400.0  # frecuencia de corte del Butterworth
C = 1e-6  # capacitor elegido para la realización


def h(f):
    """Función de transferencia del Butterworth de segundo orden con corte en FC."""
    x = f / FC
    return 1 / (1 + 1j * math.sqrt(2) * x - x * x)


def db(x):
    """Módulo de x en decibeles."""
    return 20 * math.log10(abs(x))


def fase(f):
    """Fase de H en grados."""
    return math.degrees(cmath.phase(h(f)))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    wn = 2 * math.pi * FC
    L = 1 / (wn**2 * C)
    return {
        'f de −3.01 dB [Hz]': brentq(lambda f: abs(h(f)) - 1 / math.sqrt(2), 100, 1000),
        'H en 1200 Hz [dB]': db(h(1200)),
        'asíntota en 1200 Hz [dB]': -40 * math.log10(1200 / FC),
        'H en 2350 Hz [dB]': db(h(2350)),
        'primer orden en 2350 Hz [dB]': db(1 / (1 + 1j * 2350 / FC)),
        'ganancia en 50 Hz': abs(h(50)),
        'fase en 50 Hz [°]': fase(50),
        'fase en 49.5 Hz [°]': fase(49.5),
        'fase en 50.5 Hz [°]': fase(50.5),
        'L [mH]': L * 1e3,
        'R [Ω]': 2 / math.sqrt(2) * math.sqrt(L / C),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
