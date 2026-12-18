"""Problema 14.53 (Alexander y Sadiku, 3.ª ed., sección 14.7): diseño de un pasabanda RLC en serie de 10 a 11 kHz.

Pasabanda RLC en serie (la salida en R) con esquinas en 10 y 11 kHz y C = 80 pF. ω0 = √(ω1ω2) = 1/√(LC) da L;
B = ω2 − ω1 = R/L da R, y Q = ω0/B.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega1, omega2, C = 2 * math.pi * 10e3, 2 * math.pi * 11e3, 80e-12
    omega0 = math.sqrt(omega1 * omega2)
    L = 1 / (omega0**2 * C)
    return {'R [Ω]': (omega2 - omega1) * L, 'L [H]': L, 'Q': omega0 / (omega2 - omega1)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
