"""Problema 13.52 (Alexander y Sadiku, 3.ª ed., sección 13.5): relación para la máxima potencia.

Fuente de 120∠0° V (eficaz) con 40 Ω, ideal 1:n y carga de 10 Ω. Máxima potencia cuando la carga reflejada
iguala a la resistencia de la fuente: 10/n² = 40, n = 0.5; Pmáx = V²/(4R).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'n': math.sqrt(10 / 40), 'Pmáx [W]': 120**2 / (4 * 40)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
