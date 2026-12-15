"""Problema 14.32 (Alexander y Sadiku, 3.ª ed., sección 14.6): Q, ω0 y B de un RLC en paralelo.

RLC en paralelo con R = 60 Ω, L = 1 mH y C = 50 µF: ω0 = 1/√(LC), Q = ω0RC y B = 1/RC.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 60.0, 1e-3, 50e-6
    omega0 = 1 / math.sqrt(L * C)
    return {'Q': omega0 * R * C, 'ω0 [rad/s]': omega0, 'B [rad/s]': 1 / (R * C)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
