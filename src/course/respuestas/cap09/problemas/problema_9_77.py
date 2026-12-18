"""Problema 9.77 (Alexander y Sadiku, 3.ª ed., sección 9.8): un desfasador RC.

RC con 5 Ω en serie y la salida en 20 nF: Vo/Vi = 1/(1 + jωRC), que se atrasa arctan(ωRC). a) El desfase a
2 MHz; b) la frecuencia en la que el atraso es 45° (ωRC = 1).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C = 5.0, 20e-9
    omega = 2 * math.pi * 2e6
    H = 1 / (1 + 1j * omega * R * C)
    return {'a) desfase [°]': math.degrees(cmath.phase(H)), 'b) f [MHz]': 1 / (2 * math.pi * R * C) / 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
