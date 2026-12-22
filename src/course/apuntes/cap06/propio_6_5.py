"""Ejemplo propio 6.5 (apuntes del capítulo 6, sección 6.4): la bobina de un contactor en un sistema de 110 V cd.

Bobina de L = 1.5 H y Rw = 220 Ω alimentada por la batería de 110 V. a) En cd, I0 = 110/Rw y W0 = L·I0²/2.
b) Al conectar, i(0) = 0 y toda la tensión queda en L: di/dt = 110/L; la corriente real es
I0·(1 − e^(−t/τ)), τ = L/Rw. c) Si el contacto corta 0.5 A en 50 µs, vL ≈ L·Δi/Δt. La verificación integra
Rw·i² con la corriente del lazo bobina-diodo ideal, I0·e^(−t/τ).

Resultado de los apuntes: a) 0.5 A y 0.1875 J; b) 73.3 A/s, 6.8 ms, 0.26 A a los 5 ms (0.37 A con la rampa);
c) 15 kV (750 V con 1 ms); energía disipada con el diodo: 0.1875 J.
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    E, L, Rw = 110.0, 1.5, 220.0  # V, H, Ω
    I0 = E / Rw  # A
    tau = L / Rw  # s
    # Verificación: integral numérica de Rw·i² con i = I0·e^(−t/τ), hasta 20 constantes de tiempo.
    t = np.linspace(0.0, 20 * tau, 200001)
    disipada = float(np.trapezoid(Rw * (I0 * np.exp(-t / tau)) ** 2, t))
    return {
        'a) I0 [A]': I0,
        'a) W0 [J]': 0.5 * L * I0**2,
        'b) di/dt [A/s]': E / L,
        'b) τ [ms]': tau * 1e3,
        'b) i(5 ms) [A]': I0 * (1 - math.exp(-5e-3 / tau)),
        'b) rampa en 5 ms [A]': E / L * 5e-3,
        'c) vL [kV]': L * I0 / 50e-6 / 1e3,
        'c) vL con 1 ms [V]': L * I0 / 1e-3,
        'verificación: energía disipada [J]': disipada,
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
