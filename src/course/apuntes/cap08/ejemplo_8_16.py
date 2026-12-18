"""Ejemplo 8.16 (Alexander y Sadiku, 3.ª ed., sección 8.11, pp. 353–355): sistema de encendido de un automóvil.

La batería de 12 V, 4 Ω, el capacitor de 1 µF (tensión vC) en paralelo con un interruptor que se abre en t = 0, y
la bobina de 8 mH (corriente i, tensión vL). Antes, i(0) = 12/4 A y vC(0) = 0; al abrir, vL(0+) = 0, así que
di(0+)/dt = 0, e i(∞) = 0. RLC serie muy subamortiguado: i = e^(−αt)(A cos ωd·t + B sen ωd·t) y
vL = L·di/dt = −L(αB + ωd·A)·e^(−αt)·sen ωd·t. Como el libro, se toma el pico donde el seno vale 1,
t0 = π/(2ωd).

Respuesta del libro: i(0) = 3 A, vC(0) = 0; di(0+)/dt = 0; i(∞) = 0, vC(∞) = 12 V; α = 250, ω0 = 11 180 rad/s,
A = 3, B = 0.0671; t0 = 140.5 µs y vL(t0) = −259 V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R, C, L = 12.0, 4.0, 1e-6, 8e-3  # V, Ω, F, H
    i0, vc0 = Vs / R, 0.0  # t < 0: el interruptor cerrado pone el capacitor en cortocircuito
    di0 = (Vs - R * i0 - vc0) / L  # LTK en 0+
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    a, b = i0, (di0 + alfa * i0) / omega_d
    t0 = math.pi / (2 * omega_d)  # s
    vl_t0 = -L * (alfa * b + omega_d * a) * math.exp(-alfa * t0) * math.sin(omega_d * t0)
    return {
        'i(0) [A]': i0,
        'vC(0) [V]': vc0,
        'di/dt(0+) [A/s]': di0,
        'i(∞) [A]': 0.0,
        'vC(∞) [V]': Vs,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'A [A]': a,
        'B [A]': b,
        't0 [µs]': t0 * 1e6,
        'vL(t0) [V]': vl_t0,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
