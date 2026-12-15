"""Problema 6.41 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente y energía de un inductor en t = 1 s.

Inductor de 2 H con v = 20(1 − e^(−2t)) V e i(0) = 0.3 A. i(t) = i(0) + (1/L)∫₀ᵗ v dτ (integral numérica) y
w = Li²/2, en t = 1 s.
"""

import math
import sys

from scipy import integrate


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 2.0  # H

    def v(t):
        return 20 * (1 - math.exp(-2 * t))  # V

    i1 = 0.3 + integrate.quad(v, 0.0, 1.0)[0] / L  # A
    return {'i(1 s) [A]': i1, 'w(1 s) [J]': 0.5 * L * i1**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
