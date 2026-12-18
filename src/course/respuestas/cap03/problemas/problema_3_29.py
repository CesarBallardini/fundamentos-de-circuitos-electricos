"""Problema 3.29 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos con conductancias.

Figura 3.78, con conductancias en siemens: 1 S de V1 a V4 y de V4 a V3; 2 A que entran a V4 y 3 S de V4 a tierra;
5 A que salen de V1; 2 S de V1 y de V2 a tierra; 1 S de V1 a V2; 4 S de V2 a V3; 6 A que entran a V3. LCK en los
cuatro nodos: G·v = i de 4 × 4, formada por inspección.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              V1         V2         V3     V4
    A = np.array([[1 + 2 + 1, -1,        0,     -1],          # nodo V1
                  [-1,        2 + 1 + 4, -4,    0],           # nodo V2
                  [0,         -4,        1 + 4, -1],          # nodo V3
                  [-1,        0,         -1,    1 + 1 + 3]])  # nodo V4
    # fmt: on
    b = np.array([-5, 0, 6, 2])
    V1, V2, V3, V4 = np.linalg.solve(A, b)
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'V3 [V]': V3,
        'V4 [V]': V4,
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
