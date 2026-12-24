"""Problema de práctica 8.8 (Alexander y Sadiku, 3.ª ed., sección 8.6, p. 339): un LC en paralelo sin pérdidas.

Figura 8.24: la fuente 20u(t) A alimenta el capacitor de 0.2 F (tensión v) y el inductor de 5 H (i hacia abajo),
en paralelo, sin resistor. i(0) = 0, v(0) = 0, i(∞) = 20 A; α = 0 y ω0 = 1/√(LC): i = 20(1 − cos ω0·t) y
v = L·di/dt.

Respuesta del libro: i(t) = 20(1 − cos t) A, v(t) = 100 sen t V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is, C, L = 20.0, 0.2, 5.0  # A, F, H
    omega0 = 1 / math.sqrt(L * C)
    amplitud_v = L * Is * omega0  # v = L·di/dt = L·Is·ω0·sen ω0·t
    return {
        'ω0 [rad/s]': omega0,
        'i(∞) [A]': Is,
        'amplitud de v [V]': amplitud_v,
        'i(1 s) [A]': Is * (1 - math.cos(omega0 * 1.0)),
        'v(1 s) [V]': amplitud_v * math.sin(omega0 * 1.0),
        'i máxima [A]': 2 * Is,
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
