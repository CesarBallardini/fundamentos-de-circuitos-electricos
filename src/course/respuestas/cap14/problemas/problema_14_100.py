"""Problema 14.100 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R de un pasabajas RC de 20 kHz.

Pasabajas RC con esquina en 20 kHz y C = 0.5 µF: ωc = 1/RC, así que R = 1/(ωcC).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    fc, C = 20e3, 0.5e-6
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
