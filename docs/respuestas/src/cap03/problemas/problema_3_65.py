"""Problema 3.65 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos.

Figura 3.109, cinco lazos. Arriba, 6 V (+ a la derecha) y 3 Ω, luego 4 Ω y 10 V (+ a la derecha), con 2 Ω vertical
entre los lazos i4 e i5; cuatro resistores de 1 Ω en la fila media; abajo, 5 Ω y 12 V (+ arriba) a la izquierda,
6 Ω y 8 Ω verticales, 6 Ω y 9 V (+ abajo) a la derecha. i1, i2, i3 abajo; i4, i5 arriba. LTK en los cinco lazos.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3  i4  i5
    A = np.array([[12, -6, 0,  -1, 0],   # lazo 1
                  [-6, 16, -8, -1, -1],  # lazo 2
                  [0,  -8, 15, 0,  -1],  # lazo 3
                  [-1, -1, 0,  7,  -2],  # lazo 4
                  [0,  -1, -1, -2, 8]])  # lazo 5
    # fmt: on
    b = np.array([12, 0, 9, 6, 10])
    i1, i2, i3, i4, i5 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'i4 [A]': i4,
        'i5 [A]': i5,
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
