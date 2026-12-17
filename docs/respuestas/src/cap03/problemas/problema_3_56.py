"""Problema 3.56 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos de 2 Ω.

Figura 3.101: 12 V (+ arriba) a la izquierda; 2 Ω arriba (v1); en la fila media, 2 Ω, nodo M y 2 Ω; 2 Ω de M a
tierra y 2 Ω a la derecha (v2). Lazos: i1 abajo a la izquierda, i2 abajo a la derecha, i3 arriba. LTK en los tres
lazos; v1 = 2i3 y v2 = 2i2.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1     i2         i3
    A = np.array([[2 + 2, -2,        -2],          # lazo 1
                  [-2,    2 + 2 + 2, -2],          # lazo 2
                  [-2,    -2,        2 + 2 + 2]])  # lazo 3
    # fmt: on
    b = np.array([12, 0, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': 2 * i3,
        'v2 [V]': 2 * i2,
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
