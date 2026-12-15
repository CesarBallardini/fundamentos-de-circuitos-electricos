"""Problema 14.101 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R de un pasaaltas RC de 15 Hz.

Pasaaltas RC con corte en 15 Hz y C = 10 µF: ωc = 1/RC, así que R = 1/(ωcC).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    fc, C = 15.0, 10e-6
    return {'R [Ω]': 1 / (2 * math.pi * fc * C)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
