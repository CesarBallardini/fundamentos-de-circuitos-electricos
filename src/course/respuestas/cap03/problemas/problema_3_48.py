"""Problema 3.48 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cuatro lazos en kΩ y mA.

Figura 3.93, en kΩ y mA: 3 kΩ arriba; fila media 4 kΩ, 2 kΩ, 5 kΩ; 12 V (+ arriba) a la izquierda; 1 kΩ y 8 V
(+ arriba) en una rama vertical; 10 kΩ en otra; 6 V (− arriba) a la derecha. Lazos i1, i2, i3 abajo e i4 arriba.
LTK en los cuatro lazos (resistencias en kΩ, corrientes en mA); la corriente que baja por el 10 kΩ es i2 − i3.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2   i3   i4
    A = np.array([[5,  -1,  0,   -4],   # lazo 1
                  [-1, 13,  -10, -2],   # lazo 2
                  [0,  -10, 15,  -5],   # lazo 3
                  [-4, -2,  -5,  14]])  # lazo 4
    # fmt: on
    b = np.array([4, 8, 6, 0])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'i 10 kΩ [mA]': i2 - i3,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
