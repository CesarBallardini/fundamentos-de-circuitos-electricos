"""Problema 13.64 (Alexander y Sadiku, 3.ª ed., sección 13.5): relación para la máxima potencia en 30 kΩ.

Fuente de 12∠0° V (eficaz) con 8 kΩ, ideal 1:n y carga de 30 kΩ. 30 kΩ/n² = 8 kΩ; Pmáx = V²/(4R).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'n': math.sqrt(30 / 8), 'Pmáx [W]': 12**2 / (4 * 8e3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
