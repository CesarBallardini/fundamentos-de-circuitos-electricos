"""Problema 14.52 (Alexander y Sadiku, 3.ª ed., sección 14.7): resistencia de un pasaaltas RL de 100 kHz.

Pasaaltas RL (R en serie y la salida en la bobina) con fc = 100 kHz y L = 40 mH: ωc = R/L, así que R = 2πfc·L.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, fc = 40e-3, 100e3
    return {'R [Ω]': 2 * math.pi * fc * L}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
