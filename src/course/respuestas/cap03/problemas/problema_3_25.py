"""Problema 3.25 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos sólo con resistores.

Figura 3.74: 4 A que entran a v1; 1 Ω de v1 a v2; 20 Ω de v1 a v4; 8 Ω de v2 a tierra; 10 Ω de v2 a v3 y de v4 a
v3; 20 Ω de v3 y 30 Ω de v4 a tierra. LCK en los cuatro nodos: G·v = i de 4 × 4, formada por inspección.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1        v2              v3                  v4
    A = np.array([[1 + 1/20, -1,             0,                  -1/20],                # nodo v1
                  [-1,       1 + 1/8 + 1/10, -1/10,              0],                    # nodo v2
                  [0,        -1/10,          1/10 + 1/10 + 1/20, -1/10],                # nodo v3
                  [-1/20,    0,              -1/10,              1/20 + 1/10 + 1/30]])  # nodo v4
    # fmt: on
    b = np.array([4, 0, 0, 0])
    v1, v2, v3, v4 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'v4 [V]': v4,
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
