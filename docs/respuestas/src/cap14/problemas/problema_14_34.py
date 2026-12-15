"""Problema 14.34 (Alexander y Sadiku, 3.ª ed., sección 14.6): L y C de un resonante en paralelo a 5.6 MHz.

Un RLC en paralelo resuena en 5.6 MHz con Q = 80 y R = 40 kΩ. En paralelo, Q = R/(ω0L) = ω0RC, así que
L = R/(ω0Q) y C = Q/(ω0R), con ω0 = 2π·5.6 MHz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, Q = 40e3, 80.0
    omega0 = 2 * math.pi * 5.6e6
    return {'L [H]': R / (omega0 * Q), 'C [F]': Q / (omega0 * R)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
