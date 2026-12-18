"""Problema 14.35 (Alexander y Sadiku, 3.ª ed., sección 14.6): ω0, B y Q de un RLC en paralelo.

RLC en paralelo con R = 5 kΩ, L = 8 mH y C = 60 µF: ω0 = 1/√(LC), B = 1/RC y Q = ω0/B.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 5e3, 8e-3, 60e-6
    omega0 = 1 / math.sqrt(L * C)
    B = 1 / (R * C)
    return {'ω0 [rad/s]': omega0, 'B [rad/s]': B, 'Q': omega0 / B}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
