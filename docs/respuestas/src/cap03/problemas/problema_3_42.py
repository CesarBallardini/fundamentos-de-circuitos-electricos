"""Problema 3.42 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos en fila.

Figura 3.88: 12 V (+ arriba), 20 Ω, 30 Ω vertical, 30 Ω, 40 Ω vertical, 10 Ω y 6 V (− arriba); en el borde inferior
del lazo central, 8 V (+ a la izquierda). Lazos horarios i1, i2, i3 de izquierda a derecha. LTK en los tres lazos.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1       i2            i3
    A = np.array([[20 + 30, -30,          0],         # lazo 1
                  [-30,     30 + 30 + 40, -40],       # lazo 2
                  [0,       -40,          40 + 10]])  # lazo 3
    # fmt: on
    b = np.array([12, 8, 6])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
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
