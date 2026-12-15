"""Problema 14.102 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pasabajas RC con fuente y carga.

Fuente con Rs; R = 4 kΩ en serie; C = 40 nF y RL a la salida. El capacitor ve el Thevenin (Rs + R) ∥ RL:
fc = 1/(2πC·RTh). a) Rs = 0 y RL infinita: RTh = R. b) Rs = 1 kΩ y RL = 5 kΩ: RTh = 5 kΩ ∥ 5 kΩ.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C = 4e3, 40e-9
    Rs, RL = 1e3, 5e3
    Rth = (Rs + R) * RL / (Rs + R + RL)
    return {'a) fc [Hz]': 1 / (2 * math.pi * R * C), 'b) fc [Hz]': 1 / (2 * math.pi * Rth * C)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
