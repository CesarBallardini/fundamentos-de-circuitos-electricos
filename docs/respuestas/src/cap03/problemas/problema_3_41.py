"""Problema 3.41 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos con dos fuentes en la fila media.

Figura 3.87: 10 Ω arriba; en la fila media, 2 Ω y 6 V (+ a la izquierda); rama central con 1 Ω y 8 V (+ arriba),
con i hacia arriba; 4 Ω y 5 Ω en los laterales. Lazos horarios: i1 arriba, i2 abajo a la izquierda, i3 abajo a la
derecha. LTK en los tres lazos; i = i3 − i2.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1      i2         i3
    A = np.array([[10 + 2, -2,        0],       # lazo 1
                  [-2,     2 + 1 + 4, -1],      # lazo 2
                  [0,      -1,        1 + 5]])  # lazo 3
    # fmt: on
    b = np.array([6, -8, 2])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i [A]': i3 - i2,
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
