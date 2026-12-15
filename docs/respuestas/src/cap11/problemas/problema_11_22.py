"""Problema 11.22 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una senoide en onda completa.

La corriente es |4 sen t| A: arcos de 0 a 4 A cada π s. i² = 16 sen²t es igual al de la senoide completa, así
que el valor eficaz no cambia con la rectificación: Irms = 4/√2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Im = 4.0  # A, pico
    return {'Irms [A]': Im / math.sqrt(2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
