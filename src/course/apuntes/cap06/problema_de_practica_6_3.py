"""Problema de práctica 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): tensión a partir de la corriente.

Por un capacitor de 100 µF circula i = 50 sen 120πt mA, con v(0) = 0. De (6.6),
v(t) = (1/C)∫₀ᵗ i dτ = Im/(ωC)·(1 − cos ωt).

Respuesta del libro: 93.14 mV en 1 ms y 1.736 V en 5 ms.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 100e-6  # F
    Im, omega = 50e-3, 120 * math.pi  # A, rad/s
    k = Im / (omega * C)  # V, amplitud de la parte variable

    def v(t):
        return k * (1 - math.cos(omega * t))

    return {'k [V]': k, 'v(1 ms) [mV]': v(1e-3) * 1e3, 'v(5 ms) [V]': v(5e-3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
